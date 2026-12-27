
"""
Remote Control 服务器：通过 WebSocket 桥接 Agent 事件和 Web UI。

使用 websockets 库提供 HTTP（静态 HTML）+ WebSocket 服务，
让用户在浏览器中与 CraftCode Agent 交互。
"""

from __future__ import annotations

import asyncio
import json
import logging
import os
import re
import shutil
import time
from datetime import datetime, timedelta, timezone
from pathlib import Path
from typing import Any

import websockets
import yaml
from websockets.asyncio.server import Server as WSServer, ServerConnection
from websockets.http11 import Request, Response

from craftcode.agent import (
    Agent,
    CompactNotification,
    ErrorEvent,
    HookEvent,
    LoopComplete,
    PermissionRequest,
    PermissionResponse,
    RetryEvent,
    StreamText,
    ThinkingText,
    ToolResultEvent,
    ToolUseEvent,
    TurnComplete,
    UsageEvent,
)
from craftcode.answer_split import classify_turn
from craftcode.client import create_client, resolve_context_window
from craftcode.commands import CommandContext, CommandRegistry, CommandType
from craftcode.commands.handlers import register_all_commands
from craftcode.commands.parser import parse_command
from craftcode.config import (
    MCPServerConfig,
    ProviderConfig,
    SandboxAppConfig,
    load_skill_settings,
    mcp_store_path,
    normalize_model_list,
    save_mcp_store,
    save_provider_store,
    save_settings_store,
    save_skill_settings,
)
from craftcode.conversation import ConversationManager
from craftcode.hooks import HookEngine
from craftcode.mcp import MCPManager
from craftcode.mcp.tool_wrapper import mcp_tool_name_prefix
from craftcode.memory import MemoryManager, load_instructions
from craftcode.memory.session import (
    Session,
    SessionManager,
    SessionMeta,
    SessionRecord,
    generate_session_summary,
    is_context_message,
    parse_compact_boundary,
)
from craftcode.permissions import (
    DangerousCommandDetector,
    PathSandbox,
    PermissionChecker,
    PermissionMode,
    RuleEngine,
)
from craftcode.permissions.rules import (
    load_rule_entries,
    parse_rule,
    save_rule_entries,
)
from craftcode.skills.executor import SkillExecutor
from craftcode.skills.loader import PROJECT_SKILLS_DIR, USER_SKILLS_DIR, SkillLoader
from craftcode.skills.parser import VALID_CONTEXTS, VALID_MODES, VALID_NAME_RE
from craftcode.commands.handlers.skill_register import register_skill_commands
from craftcode.tools import ToolRegistry, create_default_registry
from craftcode.tools.diff import build_change_diff
from craftcode.tools.impl.tool_search import ToolSearchTool
from craftcode.tools.install_skill import InstallSkillTool
from craftcode.tools.mcp_call import McpCallTool
from craftcode.tools.load_skill import LoadSkill
from craftcode.validator import VALID_PROTOCOLS
from craftcode.web_content import INDEX_HTML

log = logging.getLogger(__name__)

# 需要持久化到 <session>.events.jsonl 的会话级事件（供重启后回看「原始事件流」）。
# 连接/状态类噪声（connected / state_changed / session_list / pong 等）不记录。
_RAW_EVENT_TYPES = frozenset({
    "user_message", "permission_response", "ask_user_response", "cancel",
    "stream_text", "thinking_text", "stream_end", "tool_use", "tool_result",
    "permission_request", "ask_user", "turn_complete", "loop_complete", "usage",
    "error", "compact", "retry", "system", "command_done", "clear",
    "file_changes", "context",
})
# 客户端发给服务端的会话级消息（记录为 out 方向）
_RAW_CLIENT_TYPES = frozenset({
    "user_message", "permission_response", "ask_user_response", "cancel",
})


class RemoteServer:
    """Remote Control 核心：桥接 Agent 事件和 WebSocket 客户端。"""

    def __init__(
        self,
        providers: list[ProviderConfig],
        mcp_servers: list[MCPServerConfig] | None = None,
        hook_engine: HookEngine | None = None,
        addr: str = "0.0.0.0",
        port: int = 18888,
        config: object | None = None,
        initial_workdir: str | None = None,
    ) -> None:
        self._config = config
        self.providers = providers
        # 当前生效的 provider（按名称在 self.providers 里查；可在设置里切换/编辑）
        active = getattr(config, "active_provider", "") if config is not None else ""
        self._active_provider_name = ""
        if isinstance(active, str) and active and any(p.name == active for p in self.providers):
            self._active_provider_name = active
        elif self.providers:
            self._active_provider_name = self.providers[0].name
        self._mcp_server_configs = mcp_servers or []
        self.hook_engine = hook_engine
        self.addr = addr
        self.port = port

        # WebSocket 连接池（支持多客户端广播）
        self._connections: set[ServerConnection] = set()

        # Agent 相关状态
        self.agent: Agent | None = None
        self.conversation: ConversationManager | None = None
        self.registry: ToolRegistry | None = None
        self.session_id: str = ""
        self._streaming = False
        self._cancel_event: asyncio.Event | None = None
        # 当前正在执行的那次 _handle_user_message 任务（用于用户点「停止」时强制中断）
        self._run_task: asyncio.Task[Any] | None = None

        # 权限请求的 pending 队列：id -> Future；meta 用于状态快照恢复输入框上方的确认条
        self._pending_perms: dict[str, asyncio.Future[PermissionResponse]] = {}
        self._pending_perm_meta: dict[str, dict[str, str]] = {}

        # 本轮（一次用户消息 → 回答结束）被编辑过的文件：
        # 绝对路径 -> {"before": 本轮首次修改前内容, "after": 最新内容, "is_new": 是否新建}
        self._turn_files: dict[str, dict[str, Any]] = {}

        # 命令注册表
        self.command_registry = CommandRegistry()
        register_all_commands(self.command_registry)

        # MCP 相关
        self.mcp_manager: MCPManager | None = None
        self._mcp_instructions: str = ""
        # 每个 MCP 服务器最近一次连接结果：[{name, ok, toolCount, error}]
        self._mcp_status: list[dict[str, Any]] = []
        # MCP 热重载统一交给一个长驻任务串行执行（stdio 的 anyio cancel scope 必须在
        # 创建它的同一任务里退出，不能在不同 WebSocket 连接任务里 close）
        self._mcp_queue: asyncio.Queue | None = None
        self._mcp_worker_task: asyncio.Task[Any] | None = None

        # Skill 加载器 / 执行器
        self.skill_loader: SkillLoader | None = None
        self.skill_executor: SkillExecutor | None = None

        # Memory / Session
        self.memory_manager: MemoryManager | None = None
        self.session_manager: SessionManager | None = None
        self.session: Session | None = None

        # 可切换的运行状态：工作目录 / 权限模式
        # 已做过首轮自动命名的会话 ID，避免重复调用 LLM 总结
        self._titled_sessions: set[str] = set()

        self.work_dir: str = os.getcwd()
        if initial_workdir:
            candidate = Path(initial_workdir).expanduser().resolve()
            if candidate.is_dir():
                self.work_dir = str(candidate)
            else:
                log.warning("Initial workdir %s does not exist, falling back to cwd", candidate)
        # 已知工作目录（前端侧栏按它分组）：默认包含启动时的工作区，可追加，持久化到 ~/.craftcode/workspaces.json
        self.workspaces: list[str] = self._load_workspaces()
        if self.work_dir not in self.workspaces:
            self.workspaces.insert(0, self.work_dir)
        # 权限与安全设置：默认访问模式（持久化到 settings.yaml）与 OS 沙箱配置
        mode_raw = getattr(config, "permission_mode", "default") if config is not None else "default"
        try:
            self._default_permission_mode = PermissionMode(mode_raw).value
        except ValueError:
            self._default_permission_mode = PermissionMode.DEFAULT.value
        self.permission_mode: PermissionMode = PermissionMode(self._default_permission_mode)
        sb_cfg = getattr(config, "sandbox", None) if config is not None else None
        self._sandbox_cfg: SandboxAppConfig = sb_cfg if isinstance(sb_cfg, SandboxAppConfig) else SandboxAppConfig()

    @property
    def _active_provider(self) -> ProviderConfig | None:
        """当前生效的 provider；名称找不到时回退到第一个。"""
        for p in self.providers:
            if p.name == self._active_provider_name:
                return p
        return self.providers[0] if self.providers else None

    def _provider_by_name(self, name: str) -> ProviderConfig | None:
        for p in self.providers:
            if p.name == name:
                return p
        return None

    # ------------------------------------------------------------------
    # 启动入口
    # ------------------------------------------------------------------

    async def run(self) -> None:
        """启动 HTTP + WebSocket 服务器。"""
        # 初始化 Agent
        self._init_agent()

        # 初始化 MCP（如果有配置）
        await self._init_mcp()

        print(f"\n  Remote UI: http://localhost:{self.port}\n")

        # websockets 的 serve 支持 process_request 回调来处理普通 HTTP
        async with websockets.serve(
            self._ws_handler,
            self.addr,
            self.port,
            process_request=self._process_http_request,
            max_size=4 * 1024 * 1024,  # 4MB 消息上限
        ):
            # 服务器启动后永久阻塞
            await asyncio.Future()

    # ------------------------------------------------------------------
    # HTTP 请求处理（为 / 路径提供前端 HTML）
    # ------------------------------------------------------------------

    def _process_http_request(
        self, connection: ServerConnection, request: Request
    ) -> Response | None:
        """拦截 HTTP 请求，对 / 路径返回 HTML 页面。
        返回 None 表示继续走 WebSocket 升级流程。
        """
        path = request.path.split("?", 1)[0]   # 忽略查询串（页面支持 ?ws=... 覆盖 WebSocket 地址）
        if path == "/":
            return Response(
                200,
                "OK",
                websockets.Headers({"Content-Type": "text/html; charset=utf-8"}),
                INDEX_HTML.encode("utf-8"),
            )
        if path != "/ws":
            return Response(404, "Not Found", websockets.Headers(), b"404 Not Found")
        # /ws 路径 → 继续 WebSocket 升级
        return None

    # ------------------------------------------------------------------
    # WebSocket 连接处理
    # ------------------------------------------------------------------

    async def _ws_handler(self, websocket: ServerConnection) -> None:
        """处理单个 WebSocket 连接的全生命周期。"""
        self._connections.add(websocket)
        try:
            # 连接建立时推送会话信息
            await self._broadcast({
                "type": "connected",
                "data": self._state_snapshot(),
            })

            # 推送命令列表
            await self._broadcast({
                "type": "commands",
                "data": self._build_command_list(),
            })

            # 消息循环
            async for raw in websocket:
                try:
                    msg = json.loads(raw)
                except json.JSONDecodeError:
                    continue

                msg_type = msg.get("type", "")
                data = msg.get("data", {})

                if msg_type in _RAW_CLIENT_TYPES:
                    self._record_event("out", msg_type, data)

                if msg_type == "user_message":
                    content = data.get("content", "").strip()
                    if content:
                        # 在后台任务中处理，不阻塞 WebSocket 读循环
                        asyncio.create_task(self._handle_user_message(content))

                elif msg_type == "permission_response":
                    self._handle_permission_response(data)

                elif msg_type == "cancel":
                    # 和切换工作区 / 新建会话走同一套取消逻辑：置取消标记、回绝待确认的权限请求，
                    # 并中断正在跑的 Agent 任务（否则等待权限或长命令时点停止会一直卡住）
                    self._cancel_running()

                elif msg_type == "set_workdir":
                    await self._handle_set_workdir(data)

                elif msg_type == "set_mode":
                    await self._handle_set_mode(data)

                elif msg_type == "list_providers":
                    await self._broadcast({"type": "providers", "data": self._providers_payload()})

                elif msg_type == "save_provider":
                    await self._handle_save_provider(data)

                elif msg_type == "delete_provider":
                    await self._handle_delete_provider(data)

                elif msg_type == "set_provider":
                    await self._handle_set_provider(data)

                elif msg_type == "test_provider":
                    await self._handle_test_provider(data)

                elif msg_type == "list_models":
                    await self._handle_list_models(data)

                elif msg_type == "list_permissions":
                    await self._broadcast({"type": "permissions", "data": self._permissions_payload()})

                elif msg_type == "set_permission_default":
                    await self._handle_set_permission_default(data)

                elif msg_type == "save_rule":
                    await self._handle_save_rule(data)

                elif msg_type == "delete_rule":
                    await self._handle_delete_rule(data)

                elif msg_type == "set_sandbox":
                    await self._handle_set_sandbox(data)

                elif msg_type == "list_mcp":
                    await self._broadcast({"type": "mcp", "data": self._mcp_payload()})

                elif msg_type == "save_mcp_server":
                    await self._handle_save_mcp_server(data)

                elif msg_type == "delete_mcp_server":
                    await self._handle_delete_mcp_server(data)

                elif msg_type == "test_mcp_server":
                    await self._handle_test_mcp_server(data)

                elif msg_type == "get_data_stats":
                    await self._broadcast({"type": "data_stats", "data": self._data_stats_payload()})

                elif msg_type == "cleanup_sessions":
                    await self._handle_cleanup_sessions(data)

                elif msg_type == "clear_file_history":
                    await self._handle_clear_file_history(data)

                elif msg_type == "export_session":
                    await self._handle_export_session(data)

                elif msg_type == "list_skills":
                    await self._broadcast({"type": "skills", "data": self._skills_payload()})

                elif msg_type == "get_skill":
                    await self._handle_get_skill(data)

                elif msg_type == "save_skill":
                    await self._handle_save_skill(data)

                elif msg_type == "delete_skill":
                    await self._handle_delete_skill(data)

                elif msg_type == "set_skill_enabled":
                    await self._handle_set_skill_enabled(data)

                elif msg_type == "reload_skills":
                    await self._handle_reload_skills(data)

                elif msg_type == "install_skill":
                    await self._handle_install_skill(data)

                elif msg_type == "open_skill_dir":
                    await self._handle_open_skill_dir(data)

                elif msg_type == "list_sessions":
                    await self._broadcast({
                        "type": "session_list",
                        "data": {"sessions": self._session_list()},
                    })

                elif msg_type == "new_session":
                    await self._handle_new_session(data)

                elif msg_type == "resume_session":
                    await self._handle_resume_session(data)

                elif msg_type == "add_workspace":
                    await self._handle_add_workspace(data)

                elif msg_type == "remove_workspace":
                    await self._handle_remove_workspace(data)

                elif msg_type == "open_workspace":
                    await self._handle_open_workspace(data)

                elif msg_type == "fork_session":
                    await self._handle_fork_session(data)

                elif msg_type == "delete_session":
                    await self._handle_delete_session(data)

                elif msg_type == "rename_session":
                    await self._handle_rename_session(data)

                elif msg_type == "ping":
                    # 应用层保活
                    await self._broadcast({"type": "pong", "data": None})

        except websockets.ConnectionClosed:
            pass
        finally:
            self._connections.discard(websocket)

    # ------------------------------------------------------------------
    # Agent 初始化（复刻 TUI 的 _select_provider 流程）
    # ------------------------------------------------------------------

    def _init_agent(self, work_dir: str | None = None) -> None:
        """初始化 Agent 及相关子系统。

        work_dir 为空时使用当前 self.work_dir；切换工作区时传入新目录重建。
        """
        provider = self._active_provider
        if provider is None:
            raise RuntimeError("没有可用的模型配置（providers 为空）")
        if work_dir is not None:
            self.work_dir = str(Path(work_dir).expanduser().resolve())
        work_dir = self.work_dir
        home = Path.home()

        # 工具（Bash / ReadFile / Glob / Grep 等）的相对路径和子进程工作目录都基于进程 cwd：
        # TUI 模式下 cwd 就是启动目录，天然等于 work_dir；remote 模式下进程 cwd 是项目目录
        # （启动时为了读 .craftcode/config.yaml），这里对齐到 Agent 工作区，
        # 否则「列出当前目录」列出来的是项目目录而不是 --workdir 指定的工作区。
        try:
            os.chdir(work_dir)
        except OSError:
            log.warning("Failed to chdir to work dir %s", work_dir)

        # 权限系统
        checker = PermissionChecker(
            detector=DangerousCommandDetector(),
            sandbox=PathSandbox(work_dir),
            rule_engine=RuleEngine(
                user_rules_path=home / ".craftcode" / "permissions.yaml",
                project_rules_path=Path(work_dir) / ".craftcode" / "permissions.yaml",
                local_rules_path=Path(work_dir) / ".craftcode" / "permissions.local.yaml",
            ),
            mode=self.permission_mode,
            sandbox_enabled=self._sandbox_auto_allow_effective(),
        )

        # 加载自定义指令和记忆
        instructions = load_instructions(work_dir)
        self.memory_manager = MemoryManager(work_dir)
        self.session_manager = SessionManager(work_dir)
        self.session = self.session_manager.create()
        self.session_id = self.session.session_id

        # 创建 LLM 客户端
        client = create_client(provider)

        # 工具注册表
        self.registry = create_default_registry()
        self.registry.register(ToolSearchTool(self.registry, protocol=provider.protocol))
        self.registry.register(McpCallTool(self.registry))

        # Skill 加载（用户级 + 项目级；禁用列表来自 ~/.craftcode/skill_settings.yaml）
        self.skill_loader = SkillLoader(work_dir)
        self.skill_loader.load_all(disabled=self._load_disabled_skills())
        load_skill_tool = LoadSkill()
        self.registry.register(load_skill_tool)
        install_skill_tool = InstallSkillTool()
        self.registry.register(install_skill_tool)

        # 创建 Agent
        self.agent = Agent(
            client=client,
            registry=self.registry,
            protocol=provider.protocol,
            work_dir=work_dir,
            permission_checker=checker,
            context_window=provider.get_context_window(),
            instructions_content=instructions,
            memory_manager=self.memory_manager,
            hook_engine=self.hook_engine,
        )
        self.agent.session_id = self.session_id

        # 团队工具在 remote 模式下同样可用，Lead 能在浏览器会话里组建团队把活派出去
        from craftcode.agents.loader import AgentLoader
        from craftcode.agents.task_manager import TaskManager
        from craftcode.agents.trace import TraceManager
        from craftcode.config import WorktreeConfig
        from craftcode.teams.manager import TeamManager
        from craftcode.tools.agent_tool import AgentTool
        from craftcode.tools.synthetic_output import SyntheticOutputTool
        from craftcode.tools.task_stop import TaskStopTool
        from craftcode.tools.team_create import TeamCreateTool
        from craftcode.tools.team_delete import TeamDeleteTool
        from craftcode.worktree import WorktreeManager

        cfg = self._config
        enable_fork = getattr(cfg, "enable_fork", False)
        enable_verification = getattr(cfg, "enable_verification_agent", False)
        enable_coordinator = getattr(cfg, "enable_coordinator_mode", False)
        wt_cfg = getattr(cfg, "worktree", None) or WorktreeConfig()

        wt_manager = WorktreeManager(
            repo_root=work_dir,
            symlink_directories=wt_cfg.symlink_directories,
        )
        trace_manager = TraceManager()
        self.task_manager = TaskManager()
        agent_loader = AgentLoader(work_dir, enable_verification=enable_verification)
        agent_loader.load_all()
        self.team_manager = TeamManager(
            worktree_manager=wt_manager, trace_manager=trace_manager
        )

        self.registry.register(AgentTool(
            agent_loader=agent_loader,
            task_manager=self.task_manager,
            trace_manager=trace_manager,
            parent_agent=self.agent,
            enable_fork=enable_fork,
            provider_config=provider,
            worktree_manager=wt_manager,
            team_manager=self.team_manager,
        ))
        self.registry.register(TeamCreateTool(
            team_manager=self.team_manager,
            parent_agent=self.agent,
            teammate_mode="in-process",
            is_interactive=False,
            enable_coordinator_mode=enable_coordinator,
        ))
        self.registry.register(TeamDeleteTool(
            team_manager=self.team_manager, parent_agent=self.agent
        ))
        self.registry.register(TaskStopTool(team_manager=self.team_manager))
        self.registry.register(SyntheticOutputTool())

        # 队员干完活的回传落在 lead 信箱里，每轮排空成 system-reminder 交给 Lead
        self.agent.notification_fn = self.team_manager.drain_lead_mailbox

        # 连接 Skill 到 Agent（含 fork 执行器 / URL 安装工具 / 斜杠命令）
        self.skill_executor = SkillExecutor(
            agent=self.agent,
            client=client,
            protocol=provider.protocol,
        )
        load_skill_tool.set_loader(self.skill_loader)
        load_skill_tool.set_agent(self.agent)
        load_skill_tool.set_executor(self.skill_executor)
        install_skill_tool.set_loader(self.skill_loader)
        install_skill_tool.set_on_installed(self._on_skill_installed)
        self._apply_skill_catalog()
        register_skill_commands(
            self.command_registry, self.skill_loader, self.skill_executor
        )

        # 初始化对话管理器
        self.conversation = ConversationManager()

        # 按沙箱配置为 Bash 工具挂载 OS 级沙箱（Windows 等不支持时自动跳过）
        self._apply_sandbox_to_tools()

        log.info("Agent initialized: session=%s, model=%s", self.session_id, provider.model)

    # ------------------------------------------------------------------
    # MCP 初始化与热重载
    # ------------------------------------------------------------------

    def _build_mcp_instructions(self, servers: list[Any]) -> str:
        """根据已连接服务器生成注入对话的 MCP 指令段。"""
        if not servers or self.registry is None:
            return ""
        parts = []
        for srv_info in servers:
            section = f"## {srv_info.name}\n"
            if srv_info.instructions:
                section += srv_info.instructions
            else:
                prefix = mcp_tool_name_prefix(srv_info.name)
                tool_names = [
                    t.name for t in self.registry.list_tools()
                    if t.name.startswith(prefix)
                ]
                if tool_names:
                    section += "Available tools: " + ", ".join(tool_names)
            parts.append(section)
        return (
            "# MCP Server Instructions\n\n"
            "The following MCP servers have provided instructions "
            "for how to use their tools and resources:\n\n"
            + "\n\n".join(parts)
        )

    def _ensure_mcp_worker(self) -> asyncio.Queue:
        if self._mcp_queue is None:
            self._mcp_queue = asyncio.Queue()
        if self._mcp_worker_task is None or self._mcp_worker_task.done():
            self._mcp_worker_task = asyncio.create_task(self._mcp_worker_loop())
        return self._mcp_queue

    async def _mcp_worker_loop(self) -> None:
        """所有 MCP 连接 / 断开都在这一个长驻任务里串行执行。

        MCP 的 stdio 传输基于 anyio 的 cancel scope，必须在创建它的同一个任务里
        退出；如果在不同 WebSocket 连接的处理任务里调用 shutdown()，会触发
        "exit cancel scope in a different task" 并连带取消主任务导致服务退出。
        """
        assert self._mcp_queue is not None
        while True:
            configs, fut = await self._mcp_queue.get()
            try:
                result = await self._reload_mcp_inner(configs)
                if not fut.done():
                    fut.set_result(result)
            except asyncio.CancelledError:
                if not fut.done():
                    fut.cancel()
                raise
            except Exception as exc:  # noqa: BLE001
                log.exception("MCP reload failed")
                if not fut.done():
                    fut.set_exception(exc)

    async def _apply_mcp_configs(self, configs: list[MCPServerConfig]) -> dict[str, Any]:
        """请求 MCP worker 按新配置重载并等待完成。"""
        q = self._ensure_mcp_worker()
        fut: asyncio.Future[dict[str, Any]] = asyncio.get_running_loop().create_future()
        await q.put((list(configs), fut))
        return await fut

    async def _reload_mcp_inner(self, configs: list[MCPServerConfig]) -> dict[str, Any]:
        """按新配置重连全部 MCP 服务器并重新注册工具（只在 MCP worker 任务里调用）。"""
        if self.registry is None:
            return {"servers": [], "errors": []}
        # 1) 清掉旧的 MCP 工具（按服务器前缀，新旧配置的服务器名都清一遍）
        old_names = {c.name for c in self._mcp_server_configs} | {c.name for c in configs}
        for name in old_names:
            self.registry.unregister_prefix(mcp_tool_name_prefix(name))
        # 2) 关闭旧连接
        if self.mcp_manager is not None:
            try:
                await self.mcp_manager.shutdown()
            except Exception:
                log.debug("mcp shutdown failed", exc_info=True)
            self.mcp_manager = None

        self._mcp_server_configs = list(configs)
        statuses: list[dict[str, Any]] = []
        errors: list[str] = []
        if not configs:
            self._mcp_status = []
            self._mcp_instructions = ""
            return {"servers": [], "errors": []}

        # 3) 连接并注册
        manager = MCPManager()
        manager.load_configs(configs)
        connect_result = await manager.register_all_tools(self.registry)
        self.mcp_manager = manager
        connected = {s.name for s in connect_result.servers}
        err_map: dict[str, str] = {}
        for err in connect_result.errors:
            log.warning("MCP error: %s", err)
            m = re.match(r"MCP server '([^']+)': (.*)", err)
            if m:
                err_map[m.group(1)] = m.group(2)
            else:
                errors.append(err)
        for cfg in configs:
            prefix = mcp_tool_name_prefix(cfg.name)
            count = sum(1 for t in self.registry.list_tools() if t.name.startswith(prefix))
            if cfg.name in connected:
                statuses.append({"name": cfg.name, "ok": True, "toolCount": count, "error": ""})
            else:
                statuses.append({
                    "name": cfg.name,
                    "ok": False,
                    "toolCount": 0,
                    "error": err_map.get(cfg.name, "连接失败"),
                })

        # 4) 工具都在位了才算得准 schema 总量跟上下文窗口的比例
        provider = self._active_provider
        if provider is not None:
            try:
                from craftcode.mcp.loading_strategy import decide_and_apply

                decide_and_apply(
                    self.registry,
                    base_url=provider.base_url,
                    context_window=provider.get_context_window(),
                )
            except Exception:
                log.debug("decide_and_apply after mcp reload failed", exc_info=True)

        # 5) 构建 MCP 指令（下一条用户消息时注入 conversation）
        self._mcp_instructions = self._build_mcp_instructions(connect_result.servers)
        self._mcp_status = statuses
        return {"servers": statuses, "errors": errors}

    async def _init_mcp(self) -> None:
        """启动时连接所有配置的 MCP 服务器，注册工具。"""
        await self._apply_mcp_configs(list(self._mcp_server_configs))

    # ------------------------------------------------------------------
    # 本轮文件变更统计（「已编辑 N 个文件」卡片 / 变更侧栏）
    # ------------------------------------------------------------------

    def _note_file_change(self, event: Any) -> None:
        """记录一次成功的文件编辑：同一文件多轮编辑合并为「本轮开始前 → 最新」的净变更。"""
        fc = getattr(event, "file_change", None)
        if fc is None or getattr(event, "is_error", False):
            return
        path = getattr(fc, "path", "") or ""
        if not path:
            return
        new_content = fc.new_content if fc.new_content is not None else ""
        entry = self._turn_files.get(path)
        if entry is None:
            self._turn_files[path] = {
                "before": fc.old_content if fc.old_content is not None else "",
                "after": new_content,
                "is_new": bool(getattr(fc, "is_new", False)),
            }
        else:
            entry["after"] = new_content
            if getattr(fc, "is_new", False):
                entry["is_new"] = True

    def _display_path(self, path: str) -> str:
        """工作目录内的文件显示相对路径（正斜杠），目录外的保留绝对路径。"""
        try:
            rel = os.path.relpath(path, self.work_dir)
        except ValueError:
            rel = path
        if rel.startswith(".."):
            return Path(path).as_posix()
        return Path(rel).as_posix()

    async def _emit_turn_changes(self) -> None:
        """把本轮编辑过的文件汇总成 file_changes 事件下发给前端（并写入事件流）。"""
        files = self._turn_files
        self._turn_files = {}
        if not files:
            return
        changes: list[dict[str, Any]] = []
        for path, info in files.items():
            before, after = info["before"], info["after"]
            if before == after:
                continue
            diff = build_change_diff(before, after)
            if diff["additions"] == 0 and diff["removals"] == 0 and not diff["hunks"]:
                continue
            changes.append({
                "path": self._display_path(path),
                "absPath": path,
                "isNew": info["is_new"],
                "additions": diff["additions"],
                "removals": diff["removals"],
                "oldLines": diff["oldLines"],
                "newLines": diff["newLines"],
                "hunks": diff["hunks"],
                "truncated": diff["truncated"],
            })
        if not changes:
            return
        await self._broadcast({"type": "file_changes", "data": {"changes": changes}})

    # ------------------------------------------------------------------
    # 用户消息处理
    # ------------------------------------------------------------------

    async def _handle_user_message(self, content: str) -> None:
        """处理来自 Web UI 的用户消息或斜杠命令。"""
        if self._streaming:
            return

        # 技能目录被外部改动（新增/删除）时自动重载并刷新目录与命令
        if self._refresh_skills_if_needed():
            await self._broadcast_skills()

        # 斜杠命令
        if content.startswith("/"):
            await self._handle_slash_command(content)
            return

        # 普通消息 → 发给 Agent
        self._streaming = True
        self._run_task = asyncio.current_task()
        assert self.conversation is not None
        assert self.agent is not None

        # 记录本轮开始前的历史位置，结束后把新增消息持久化到会话文件。
        # （TUI 模式在 app.py 里做同样的事，remote 桥接层此前遗漏了这一步，
        #  导致所有会话 jsonl 都是空的，重开后看不到历史对话。）
        history_cursor = len(self.conversation.history)

        # 新的一轮开始：清空上一轮的文件变更统计
        self._turn_files = {}

        self.conversation.add_user_message(content)

        # 首次注入 MCP 指令
        if self._mcp_instructions:
            self.conversation.add_system_reminder(self._mcp_instructions)
            self._mcp_instructions = ""

        # 创建取消事件
        self._cancel_event = asyncio.Event()
        start_time = time.monotonic()
        stream_buf = ""
        iter_text = ""              # 当前这次 LLM 迭代输出的全文（用于轮末分类）
        iterations: list[str] = []  # 本轮所有迭代输出（前面的都是工具调用前的说明）
        cancelled_by_user = False

        try:
            async for event in self.agent.run(self.conversation):
                # 检查取消信号
                if self._cancel_event.is_set():
                    cancelled_by_user = True
                    break

                if isinstance(event, StreamText):
                    stream_buf += event.text
                    iter_text += event.text
                    await self._broadcast({
                        "type": "stream_text",
                        "data": {"text": event.text},
                    })

                elif isinstance(event, ThinkingText):
                    await self._broadcast({
                        "type": "thinking_text",
                        "data": {"text": event.text},
                    })

                elif isinstance(event, ToolUseEvent):
                    await self._broadcast({
                        "type": "tool_use",
                        "data": {
                            "toolId": event.tool_id,
                            "toolName": event.tool_name,
                            "args": event.arguments,
                        },
                    })

                elif isinstance(event, ToolResultEvent):
                    # 如果之前有累积的流式文本，先结束它
                    if stream_buf:
                        await self._broadcast({
                            "type": "stream_end",
                            "data": {"text": stream_buf},
                        })
                        stream_buf = ""
                    await self._broadcast({
                        "type": "tool_result",
                        "data": {
                            "toolId": event.tool_id,
                            "toolName": event.tool_name,
                            "output": event.output,
                            "isError": event.is_error,
                            "elapsed": event.elapsed,
                        },
                    })
                    # 记录本轮被编辑的文件（EditFile / WriteFile 成功时会带 file_change）
                    self._note_file_change(event)

                elif isinstance(event, PermissionRequest):
                    # 生成唯一 ID，等待 Web 端回复
                    perm_id = f"perm_{time.time_ns()}"
                    self._pending_perms[perm_id] = event.future
                    self._pending_perm_meta[perm_id] = {
                        "toolName": event.tool_name,
                        "description": event.description,
                    }
                    await self._broadcast({
                        "type": "permission_request",
                        "data": {
                            "id": perm_id,
                            "toolName": event.tool_name,
                            "description": event.description,
                        },
                    })

                elif isinstance(event, TurnComplete):
                    if stream_buf:
                        await self._broadcast({
                            "type": "stream_end",
                            "data": {"text": stream_buf},
                        })
                        stream_buf = ""
                    iterations.append(iter_text)
                    iter_text = ""
                    await self._broadcast({
                        "type": "turn_complete",
                        "data": {"turn": event.turn},
                    })

                elif isinstance(event, LoopComplete):
                    if stream_buf:
                        await self._broadcast({
                            "type": "stream_end",
                            "data": {"text": stream_buf},
                        })
                        stream_buf = ""
                    iterations.append(iter_text)
                    iter_text = ""
                    final_text = iterations[-1] if iterations else ""
                    preamble = iterations[:-1] if len(iterations) > 1 else []
                    split = classify_turn(
                        final_text,
                        preamble=preamble,
                        user_text=content,
                        had_tools=len(iterations) > 1,
                    )
                    elapsed = time.monotonic() - start_time
                    # 记录本轮注入的上下文（system-reminder / 环境信息等），供「轨迹」页展示
                    try:
                        for m in self.conversation.history[history_cursor:]:
                            if getattr(m, "role", "") != "user":
                                continue
                            c = m.content if isinstance(m.content, str) else ""
                            if not c or not is_context_message(c):
                                continue
                            await self._broadcast({
                                "type": "context",
                                "data": {"text": c[:4000]},
                            })
                    except Exception:
                        log.debug("emit turn context failed", exc_info=True)
                    # 回答结束前先下发本轮的文件变更卡片，再发 loop_complete 收尾
                    await self._emit_turn_changes()
                    await self._broadcast({
                        "type": "loop_complete",
                        "data": {
                            "totalTurns": event.total_turns,
                            "elapsed": elapsed,
                            "answer": split.answer,
                            "thinking": split.thinking,
                            "processNotes": split.process,
                        },
                    })

                elif isinstance(event, UsageEvent):
                    await self._broadcast({
                        "type": "usage",
                        "data": {
                            "inputTokens": event.input_tokens,
                            "outputTokens": event.output_tokens,
                        },
                    })

                elif isinstance(event, ErrorEvent):
                    await self._broadcast({
                        "type": "error",
                        "data": {"message": event.message},
                    })

                elif isinstance(event, CompactNotification):
                    await self._broadcast({
                        "type": "compact",
                        "data": {"message": event.message},
                    })

                elif isinstance(event, RetryEvent):
                    await self._broadcast({
                        "type": "retry",
                        "data": {
                            "reason": event.reason,
                            "waitMs": int(event.wait * 1000),
                        },
                    })

                elif isinstance(event, HookEvent):
                    status = "ok" if event.success else "error"
                    await self._broadcast({
                        "type": "system",
                        "data": {
                            "message": f"Hook [{event.hook_id}] {status}: {event.output}"
                        },
                    })

        except asyncio.CancelledError:
            # 用户点了「停止」：任务被 cancel 时从这里退出，同样要补发结束事件
            cancelled_by_user = True
            await self._broadcast({
                "type": "error",
                "data": {"message": "Operation cancelled"},
            })
        except Exception as exc:
            log.exception("Agent run error")
            await self._broadcast({
                "type": "error",
                "data": {"message": str(exc)},
            })
        finally:
            # 取消 / 出错退出时也要把本轮已经产生的文件变更发出去（正常结束时上面已发过，这里是空操作）
            try:
                await self._emit_turn_changes()
            except Exception:
                log.debug("emit turn changes failed", exc_info=True)
            # 用户主动取消时，循环是 break 退出的，不会走上面的 error/loop_complete
            # 广播；必须在这里补发一个结束事件，否则前端 streaming 标志永远不复位。
            if cancelled_by_user:
                if stream_buf:
                    await self._broadcast({
                        "type": "stream_end",
                        "data": {"text": stream_buf},
                    })
                elapsed = time.monotonic() - start_time
                await self._broadcast({
                    "type": "loop_complete",
                    "data": {
                        "totalTurns": 0,
                        "elapsed": elapsed,
                        "cancelled": True,
                        "answer": "",
                        "thinking": "",
                        "processNotes": [],
                    },
                })
            # 把本轮新增的消息写入会话文件（对话持久化）
            if self.session is not None and self.conversation is not None:
                # append 会把第一条真实用户消息设成标题，所以要在写入前记录原标题，
                # 用它判断"首轮"——否则写入后标题已非默认值，自动总结永不触发。
                title_before = self.session.meta.title
                try:
                    for msg in self.conversation.history[history_cursor:]:
                        self.session.append(msg)
                except Exception:
                    log.exception("Failed to persist session messages")

                # 首轮对话正常结束后，异步生成一次会话标题（复用当前 provider）。
                # 只在写入前标题仍为默认值时触发，且每个会话只做一次，避免重复消耗 token。
                sid = self.session_id
                if (
                    not cancelled_by_user
                    and sid not in self._titled_sessions
                    and self._needs_auto_title(title_before)
                ):
                    snapshot = [m for m in self.conversation.history if not is_context_message(m.content)]
                    if any(m.role == "user" for m in snapshot):
                        self._titled_sessions.add(sid)
                        asyncio.create_task(self._auto_title_session(sid, snapshot))

            # 刷新前端状态：本轮落盘后侧栏的 message_count / title 变了
            try:
                await self._broadcast_state()
            except Exception:
                pass
            self._streaming = False
            self._cancel_event = None
            if self._run_task is asyncio.current_task():
                self._run_task = None

    # ------------------------------------------------------------------
    # 斜杠命令处理
    # ------------------------------------------------------------------

    async def _handle_slash_command(self, input_text: str) -> None:
        """分发斜杠命令。"""
        name, args, is_command = parse_command(input_text)
        if not is_command or not name:
            return

        cmd = self.command_registry.find(name)
        if cmd is None:
            await self._broadcast({
                "type": "error",
                "data": {"message": f"Unknown command: /{name} — type /help to see available commands"},
            })
            await self._broadcast({"type": "command_done", "data": None})
            return

        # 需要参数但没给
        if not args and cmd.arg_prompt:
            await self._broadcast({
                "type": "system",
                "data": {"message": cmd.arg_prompt},
            })
            await self._broadcast({"type": "command_done", "data": None})
            return

        if cmd.type == CommandType.LOCAL:
            # 本地命令直接执行
            ctx = self._build_command_context(args)
            try:
                await cmd.handler(ctx)
            except Exception as exc:
                await self._broadcast({
                    "type": "error",
                    "data": {"message": f"Command error: {exc}"},
                })
            await self._broadcast({"type": "command_done", "data": None})

        elif cmd.type == CommandType.LOCAL_UI:
            # UI 命令需要特殊处理
            if name == "clear":
                self.conversation = ConversationManager()
                if self.agent is not None:
                    self.agent.clear_active_skills()
                await self._broadcast({"type": "clear", "data": None})

            elif name == "compact":
                await self._handle_compact()
                return

            else:
                await self._broadcast({
                    "type": "system",
                    "data": {"message": f"/{name} is not fully supported in remote mode."},
                })

            await self._broadcast({"type": "command_done", "data": None})

        elif cmd.type == CommandType.PROMPT:
            # Prompt 类命令：handler 返回 prompt 文本，注入给 agent
            ctx = self._build_command_context(args)
            try:
                await cmd.handler(ctx)
            except Exception as exc:
                await self._broadcast({
                    "type": "error",
                    "data": {"message": f"Command error: {exc}"},
                })
                await self._broadcast({"type": "command_done", "data": None})

    def _build_command_context(self, args: str) -> CommandContext:
        """构建命令上下文。"""
        return CommandContext(
            args=args,
            agent=self.agent,
            conversation=self.conversation,
            session=self.session,
            session_manager=self.session_manager,
            memory_manager=self.memory_manager,
            ui=self,  # type: ignore[arg-type]
            config={
                "registry": self.command_registry,
                "skill_loader": self.skill_loader,
                "skill_executor": self.skill_executor,
            },
        )

    async def _handle_compact(self) -> None:
        """处理 /compact 命令。"""
        if self.agent is None or self.conversation is None:
            await self._broadcast({
                "type": "error",
                "data": {"message": "Compact requires an active agent."},
            })
            await self._broadcast({"type": "command_done", "data": None})
            return

        await self._broadcast({
            "type": "system",
            "data": {"message": "Compacting conversation..."},
        })

        result = await self.agent.manual_compact(self.conversation)
        if isinstance(result, CompactNotification):
            await self._broadcast({
                "type": "system",
                "data": {"message": result.message},
            })
        elif isinstance(result, ErrorEvent):
            await self._broadcast({
                "type": "error",
                "data": {"message": result.message},
            })

        await self._broadcast({"type": "command_done", "data": None})

    # ------------------------------------------------------------------
    # UIController 协议实现（供命令系统回调）
    # ------------------------------------------------------------------

    def add_system_message(self, text: str) -> None:
        """同步接口 — 在事件循环中调度广播。"""
        asyncio.ensure_future(self._broadcast({
            "type": "system",
            "data": {"message": text},
        }))

    def send_user_message(self, text: str) -> None:
        """同步接口 — 注入用户消息并触发 agent。"""
        asyncio.create_task(self._handle_user_message(text))

    def set_plan_mode(self, enabled: bool) -> None:
        if self.agent is None:
            return
        if enabled:
            self.agent.set_permission_mode(PermissionMode.PLAN)
        else:
            self.agent.set_permission_mode(PermissionMode.DEFAULT)

    def get_token_count(self) -> tuple[int, int]:
        if self.agent:
            return self.agent.total_input_tokens, self.agent.total_output_tokens
        return 0, 0

    def refresh_status(self) -> None:
        pass  # Remote 模式不需要刷新 TUI 状态栏

    # ------------------------------------------------------------------
    # 权限响应处理
    # ------------------------------------------------------------------

    def _handle_permission_response(self, data: dict[str, Any]) -> None:
        """处理来自 Web UI 的权限回复。"""
        perm_id = data.get("id", "")
        response_str = data.get("response", "deny")

        future = self._pending_perms.pop(perm_id, None)
        self._pending_perm_meta.pop(perm_id, None)
        if future is None or future.done():
            return

        # 映射字符串到枚举
        mapping = {
            "allow": PermissionResponse.ALLOW,
            "deny": PermissionResponse.DENY,
            "allowAlways": PermissionResponse.ALLOW_ALWAYS,
        }
        response = mapping.get(response_str, PermissionResponse.DENY)
        # future 可能已经结束（本轮被取消时会被 cancel），此时不能再回填结果
        if not future.done():
            future.set_result(response)

    # ------------------------------------------------------------------
    # 工作区 / 权限模式 / 会话切换（供 Web UI 调用）
    # ------------------------------------------------------------------

    @staticmethod
    def _needs_auto_title(title: str) -> bool:
        """标题是否仍是默认值，需要自动总结覆盖。"""
        if not title:
            return True
        t = title.strip()
        return (
            t == "未命名会话"
            or t.startswith("Current working directory:")
            or t.startswith("<system-reminder>")
            or t.startswith("session_")
        )

    async def _auto_title_session(self, sid: str, snapshot: list[Any]) -> None:
        """用当前 provider 异步总结会话标题，写回 meta 并广播。失败则静默回退。"""
        if self.agent is None or self.session_manager is None:
            return
        try:
            from craftcode.conversation import ConversationManager

            conv = ConversationManager()
            conv.history = list(snapshot[-10:])
            summary = await generate_session_summary(
                self.agent.client, conv, self.agent.protocol
            )
            if not summary:
                return
            title = summary.strip()[:60].replace("\n", " ")
            if self.session_manager.rename(sid, title):
                await self._broadcast({
                    "type": "title_changed",
                    "data": {"id": sid, "title": title},
                })
                # 若改名的是当前会话，同步 state 快照
                if sid == self.session_id:
                    await self._broadcast_state()
        except Exception:
            log.exception("Failed to auto-generate session title")

    @staticmethod
    def _visible_entries(messages: list[Any]) -> list[tuple[int, str, str]]:
        """挑出可回放的可见消息（user / assistant 且有正文、非系统注入），返回 (原下标, role, 文本)。"""
        out: list[tuple[int, str, str]] = []
        for idx, msg in enumerate(messages):
            if msg.role not in ("user", "assistant"):
                continue
            content = msg.content
            if isinstance(content, list):
                content = "".join(
                    part.get("text", "") if isinstance(part, dict) else str(part)
                    for part in content
                )
            if not isinstance(content, str) or not content.strip():
                continue
            content = content.strip()
            # 过滤注入给模型的系统上下文，这些不是真实对话，回放时不应显示
            if is_context_message(content):
                continue
            out.append((idx, msg.role, content))
        return out

    @staticmethod
    def _messages_to_history(
        messages: list[Any], timestamps: list[float] | None = None
    ) -> list[dict[str, Any]]:
        """把会话消息转成前端可回放的对话历史。

        一轮对话（一次用户消息 → 最终回答）里，模型可能因为多轮工具调用产生多条
        assistant 消息（中间轮次是模型的思考/说明文字，最后一条才是给用户的回答）。
        这里每轮只保留「最后一条有正文的 assistant 消息」作为回答；中间轮次的文字与
        工具调用由事件流（tool_use/tool_result/stream_text）在回放时还原进「思考与执行
        过程」折叠块，避免把模型的内部独白当成回答平铺出来。
        """
        vis = RemoteServer._visible_entries(messages)
        history: list[dict[str, Any]] = []

        def _ts(idx: int) -> int | None:
            if timestamps is not None and idx < len(timestamps) and timestamps[idx]:
                return int(timestamps[idx] * 1000)
            return None

        def _asst_item(idx: int, content: str, split: Any) -> dict[str, Any] | None:
            if not split.answer.strip():
                return None
            item: dict[str, Any] = {"role": "assistant", "content": split.answer}
            ts = _ts(idx)
            if ts is not None:
                item["ts"] = ts
            if split.thinking.strip():
                item["reasoning"] = split.thinking
            return item

        i, n = 0, len(vis)
        while i < n:
            idx, role, content = vis[i]
            if role == "user":
                item = {"role": "user", "content": content}
                ts = _ts(idx)
                if ts is not None:
                    item["ts"] = ts
                history.append(item)
                i += 1
                # 收集本轮（到下一个 user 之前）的所有 assistant 消息
                asst: list[tuple[int, str, str]] = []
                while i < n and vis[i][1] == "assistant":
                    asst.append(vis[i])
                    i += 1
                if not asst:
                    continue
                # 带 tool_uses 的是中间工具轮次的思考/说明；最后一条不带工具调用的才是回答
                preamble = [a[2] for a in asst if getattr(messages[a[0]], "tool_uses", None)]
                finals = [a for a in asst if not getattr(messages[a[0]], "tool_uses", None)]
                if not finals:
                    continue
                fidx, _, fcontent = finals[-1]
                split = classify_turn(
                    fcontent,
                    preamble=preamble,
                    user_text=content,
                    had_tools=bool(preamble) or len(asst) > 1,
                )
                a_item = _asst_item(fidx, fcontent, split)
                if a_item is not None:
                    history.append(a_item)
                continue
            # 没有前置 user 的 assistant（异常数据）：同样清洗后保留
            split = classify_turn(content)
            a_item = _asst_item(idx, content, split)
            if a_item is not None:
                history.append(a_item)
            i += 1
        return history

    @staticmethod
    def _history_prefix_len(history: list[Any], n_display: int) -> int:
        """按「轮」计算前 n_display 条显示消息对应的原始前缀长度。

        前端每轮只渲染 1 个用户气泡 + 1 个回答块（n_display = 2k 表示前 k 轮），
        而原始历史里一轮可能含多条 assistant 消息（中间工具轮次），所以不能按单条
        消息数直接截断，必须整轮整轮地切。
        """
        if n_display <= 0:
            return 0
        vis = RemoteServer._visible_entries(history)
        count = 0
        k = 0
        while k < len(vis):
            if vis[k][1] != "user":
                k += 1
                continue
            j = k + 1
            has_asst = False
            while j < len(vis) and vis[j][1] != "user":
                if vis[j][1] == "assistant" and not getattr(history[vis[j][0]], "tool_uses", None):
                    has_asst = True
                j += 1
            count += 1 + (1 if has_asst else 0)
            if count >= n_display:
                return vis[j - 1][0] + 1
            k = j
        return len(history)

    def _state_snapshot(self) -> dict[str, Any]:
        """当前运行状态的快照，供 connected / state_changed 事件使用。"""
        sessions = self._session_list()
        provider = self._active_provider
        return {
            "session": self.session_id,
            "cwd": self.work_dir,
            "mode": self.permission_mode.value,
            "streaming": bool(self._streaming),
            "sessions": sessions,
            "workdirs": self._workspace_list(),
            "model": provider.model if provider else "",
            "thinking": bool(provider.thinking) if provider else False,
            "provider": provider.name if provider else "",
            "providers": [self._provider_public(p) for p in self.providers],
            "pendingPermissions": [
                {"id": pid, **self._pending_perm_meta.get(pid, {})}
                for pid, fut in self._pending_perms.items()
                if not fut.done()
            ],
        }

    def _workspaces_file(self) -> Path:
        return Path.home() / ".craftcode" / "workspaces.json"

    def _load_workspaces(self) -> list[str]:
        """读取持久化的工作目录列表（只保留仍然存在的目录）。"""
        try:
            data = json.loads(self._workspaces_file().read_text(encoding="utf-8"))
        except (OSError, ValueError):
            return []
        out: list[str] = []
        if isinstance(data, list):
            for item in data:
                if isinstance(item, str) and Path(item).expanduser().is_dir():
                    out.append(str(Path(item).expanduser().resolve()))
        return out

    def _save_workspaces(self) -> None:
        try:
            f = self._workspaces_file()
            f.parent.mkdir(parents=True, exist_ok=True)
            f.write_text(json.dumps(self.workspaces, ensure_ascii=False, indent=2), encoding="utf-8")
        except OSError:
            log.warning("Failed to persist workspace list", exc_info=True)

    def _workspace_list(self) -> list[dict[str, str]]:
        out: list[dict[str, str]] = []
        for wd in self.workspaces:
            p = Path(wd)
            if p.is_dir():
                out.append({"path": wd, "name": p.name or wd})
        return out

    def _session_list(self) -> list[dict[str, Any]]:
        """列出所有已知工作目录下的会话元数据（带 workdir，供前端按分组展示）。"""
        if self.session_manager is None:
            return []
        from craftcode.memory.session import SESSIONS_DIR, SessionMeta

        result: list[dict[str, Any]] = []
        for wd in self.workspaces:
            sdir = Path(wd) / SESSIONS_DIR
            if not sdir.is_dir():
                continue
            for meta_path in sdir.glob("*.meta"):
                meta = SessionMeta.load(meta_path)
                if meta is None:
                    continue
                result.append({
                    "id": meta.id,
                    "title": meta.title or "未命名对话",
                    "messageCount": meta.message_count,
                    "lastActive": meta.last_active.isoformat(),
                    "active": meta.id == self.session_id,
                    "workdir": wd,
                })
        return result

    async def _broadcast_state(self) -> None:
        await self._broadcast({"type": "state_changed", "data": self._state_snapshot()})

    def _cancel_running(self) -> None:
        """若当前有任务在跑，请求取消并清理权限等待。"""
        if self._cancel_event is not None:
            self._cancel_event.set()
        for fut in self._pending_perms.values():
            if not fut.done():
                fut.set_result(PermissionResponse.DENY)
        self._pending_perms.clear()
        self._pending_perm_meta.clear()
        # 直接中断正在执行的协程：否则 Agent 阻塞在「等待权限确认」或「长命令执行」时，
        # 取消标记要等下一个事件才会被检查，表现为点了停止却一直卡在"正在中断"。
        task = self._run_task
        if task is not None and not task.done() and task is not asyncio.current_task():
            task.cancel()

    async def _handle_set_workdir(self, data: dict[str, Any]) -> None:
        """切换工作目录：校验路径 → 重建 Agent → 广播新状态。"""
        raw = str(data.get("path", "")).strip()
        if not raw:
            await self._broadcast({"type": "error", "data": {"message": "工作目录不能为空"}})
            return
        path = Path(raw).expanduser()
        try:
            path = path.resolve()
        except OSError as e:
            await self._broadcast({"type": "error", "data": {"message": f"无效路径: {e}"}})
            return
        if not path.is_dir():
            await self._broadcast({"type": "error", "data": {"message": f"目录不存在: {path}"}})
            return

        self._cancel_running()
        await asyncio.sleep(0)  # 让取消事件有机会被处理
        if str(path) not in self.workspaces:
            self.workspaces.append(str(path))
            self._save_workspaces()
        try:
            self._init_agent(work_dir=str(path))
            await self._init_mcp()
        except Exception as e:
            log.exception("Failed to switch workdir")
            await self._broadcast({
                "type": "error",
                "data": {"message": f"切换工作目录失败: {e}"},
            })
            return

        await self._broadcast({"type": "system", "data": {"message": f"工作目录已切换为 {path}"}})
        await self._broadcast_state()

    async def _handle_set_mode(self, data: dict[str, Any]) -> None:
        """切换权限模式。"""
        raw = str(data.get("mode", "")).strip()
        try:
            mode = PermissionMode(raw)
        except ValueError:
            await self._broadcast({
                "type": "error",
                "data": {"message": f"未知权限模式: {raw}"},
            })
            return
        self.permission_mode = mode
        if self.agent is not None:
            self.agent.set_permission_mode(mode)
        await self._broadcast({"type": "system", "data": {"message": f"访问模式已切换为 {mode.value}"}})
        await self._broadcast_state()

    # ------------------------------------------------------------------
    # 权限与安全（设置 → 权限与安全）
    # ------------------------------------------------------------------

    @staticmethod
    def _sandbox_probe() -> tuple[bool, str]:
        """检测当前系统是否支持 OS 级沙箱，返回 (是否可用, 不可用原因)。"""
        import platform

        try:
            from craftcode.sandbox import create_sandbox

            sb = create_sandbox()
            if sb is not None and sb.available():
                return True, ""
        except Exception:
            log.debug("sandbox probe failed", exc_info=True)
        sysname = platform.system()
        if sysname not in ("Linux", "Darwin"):
            return False, f"当前系统（{sysname}）不支持 OS 级沙箱，仅 Linux（bwrap）/ macOS（sandbox-exec）可用"
        return False, "未检测到可用的沙箱运行时（Linux 需要 bwrap，macOS 需要 sandbox-exec）"

    def _sandbox_auto_allow_effective(self) -> bool:
        """沙箱真正生效且勾选了自动放行时，命令类工具才免确认。"""
        if not (self._sandbox_cfg.enabled and self._sandbox_cfg.auto_allow):
            return False
        available, _ = self._sandbox_probe()
        return available

    def _apply_sandbox_to_tools(self) -> None:
        """把沙箱配置应用到运行中的权限检查器与 Bash 工具（设置修改后即时生效）。"""
        cfg = self._sandbox_cfg
        if self.agent is not None and self.agent.permission_checker is not None:
            self.agent.permission_checker.sandbox_enabled = self._sandbox_auto_allow_effective()
        if self.registry is None:
            return
        bash_tool = self.registry.get("Bash")
        if bash_tool is None:
            return
        bash_tool.sandbox = None
        bash_tool.sandbox_config = None
        if not cfg.enabled:
            return
        try:
            from craftcode.sandbox import SandboxConfig, create_sandbox

            os_sandbox = create_sandbox()
            if os_sandbox is None or not os_sandbox.available():
                return
            work_dir = self.work_dir
            bash_tool.sandbox = os_sandbox
            bash_tool.sandbox_config = SandboxConfig(
                allow_write=[work_dir, "/tmp"],
                deny_write=[
                    f"{work_dir}/.craftcode/config.yaml",
                    f"{work_dir}/.craftcode/permissions.local.yaml",
                ],
                network_enabled=bool(cfg.network_enabled),
            )
        except Exception:
            log.debug("apply sandbox to bash failed", exc_info=True)

    def _permissions_paths(self) -> dict[str, Path]:
        home = Path.home()
        work = Path(self.work_dir)
        return {
            "user": home / ".craftcode" / "permissions.yaml",
            "project": work / ".craftcode" / "permissions.yaml",
            "local": work / ".craftcode" / "permissions.local.yaml",
        }

    def _permissions_payload(self) -> dict[str, Any]:
        paths = self._permissions_paths()
        available, note = self._sandbox_probe()
        cfg = self._sandbox_cfg
        return {
            "mode": self.permission_mode.value,
            "defaultMode": self._default_permission_mode,
            "sandbox": {
                "enabled": bool(cfg.enabled),
                "autoAllow": bool(cfg.auto_allow),
                "networkEnabled": bool(cfg.network_enabled),
                "available": available,
                "note": note,
            },
            "rules": [
                {
                    "scope": scope,
                    "path": str(paths[scope]),
                    "rules": load_rule_entries(paths[scope]),
                }
                for scope in ("user", "project", "local")
            ],
            "tools": ["Bash", "ReadFile", "WriteFile", "EditFile", "Glob", "Grep", "mcp_call"],
        }

    def _persist_settings(self) -> None:
        try:
            save_settings_store(self.permission_mode.value, self._sandbox_cfg)
        except Exception:
            log.exception("Failed to persist settings store")

    async def _handle_set_permission_default(self, data: dict[str, Any]) -> None:
        req_id = str(data.get("reqId", "") or "")
        raw = str(data.get("mode", "")).strip()
        try:
            mode = PermissionMode(raw)
        except ValueError:
            await self._broadcast({
                "type": "permissions_result",
                "data": {"reqId": req_id, "action": "set_default_mode", "ok": False, "message": f"未知权限模式：{raw}"},
            })
            return
        self._default_permission_mode = mode.value
        self.permission_mode = mode
        if self.agent is not None:
            self.agent.set_permission_mode(mode)
        self._persist_settings()
        await self._broadcast({
            "type": "permissions_result",
            "data": {"reqId": req_id, "action": "set_default_mode", "ok": True, "message": f"默认访问模式已设为 {mode.value}"},
        })
        await self._broadcast({"type": "permissions", "data": self._permissions_payload()})
        await self._broadcast({"type": "system", "data": {"message": f"访问模式已切换为 {mode.value}（已保存为默认）"}})
        await self._broadcast_state()

    async def _handle_set_sandbox(self, data: dict[str, Any]) -> None:
        req_id = str(data.get("reqId", "") or "")
        enabled = bool(data.get("enabled", False))
        auto_allow = bool(data.get("autoAllow", False))
        network_enabled = bool(data.get("networkEnabled", False))
        available, note = self._sandbox_probe()
        if enabled and not available:
            await self._broadcast({
                "type": "permissions_result",
                "data": {"reqId": req_id, "action": "set_sandbox", "ok": False, "message": f"无法开启沙箱：{note}"},
            })
            return
        self._sandbox_cfg.enabled = enabled
        self._sandbox_cfg.auto_allow = auto_allow
        self._sandbox_cfg.network_enabled = network_enabled
        self._apply_sandbox_to_tools()
        self._persist_settings()
        state = "已开启" if enabled else "已关闭"
        await self._broadcast({
            "type": "permissions_result",
            "data": {"reqId": req_id, "action": "set_sandbox", "ok": True, "message": f"OS 级沙箱{state}"},
        })
        await self._broadcast({"type": "permissions", "data": self._permissions_payload()})

    async def _handle_save_rule(self, data: dict[str, Any]) -> None:
        req_id = str(data.get("reqId", "") or "")
        scope = str(data.get("scope", "")).strip()
        rule_str = str(data.get("rule", "")).strip()
        effect = str(data.get("effect", "")).strip()

        async def fail(msg: str) -> None:
            await self._broadcast({
                "type": "permissions_result",
                "data": {"reqId": req_id, "action": "save_rule", "ok": False, "message": msg},
            })

        paths = self._permissions_paths()
        if scope not in paths:
            await fail(f"未知的规则范围：{scope}")
            return
        if effect not in ("allow", "ask", "deny"):
            await fail(f"未知的效果：{effect}（可选 allow / ask / deny）")
            return
        try:
            parse_rule(rule_str, effect)
        except ValueError as exc:
            await fail(f"{exc}，正确写法如 Bash(git status*) 或 EditFile(*.py)")
            return
        entries = load_rule_entries(paths[scope])
        if any(e["rule"] == rule_str and e["effect"] == effect for e in entries):
            await fail("规则已存在")
            return
        entries.append({"rule": rule_str, "effect": effect})
        try:
            save_rule_entries(paths[scope], entries)
        except Exception as exc:  # noqa: BLE001
            log.exception("save rule failed")
            await fail(f"写入规则文件失败：{exc}")
            return
        await self._broadcast({
            "type": "permissions_result",
            "data": {"reqId": req_id, "action": "save_rule", "ok": True, "message": f"已添加规则 {effect} {rule_str}"},
        })
        await self._broadcast({"type": "permissions", "data": self._permissions_payload()})

    async def _handle_delete_rule(self, data: dict[str, Any]) -> None:
        req_id = str(data.get("reqId", "") or "")
        scope = str(data.get("scope", "")).strip()
        try:
            index = int(data.get("index", -1))
        except (TypeError, ValueError):
            index = -1

        async def fail(msg: str) -> None:
            await self._broadcast({
                "type": "permissions_result",
                "data": {"reqId": req_id, "action": "delete_rule", "ok": False, "message": msg},
            })

        paths = self._permissions_paths()
        if scope not in paths:
            await fail(f"未知的规则范围：{scope}")
            return
        entries = load_rule_entries(paths[scope])
        if index < 0 or index >= len(entries):
            await fail("规则不存在（可能已被修改，请刷新）")
            return
        removed = entries.pop(index)
        try:
            save_rule_entries(paths[scope], entries)
        except Exception as exc:  # noqa: BLE001
            log.exception("delete rule failed")
            await fail(f"写入规则文件失败：{exc}")
            return
        await self._broadcast({
            "type": "permissions_result",
            "data": {"reqId": req_id, "action": "delete_rule", "ok": True, "message": f"已删除规则 {removed['effect']} {removed['rule']}"},
        })
        await self._broadcast({"type": "permissions", "data": self._permissions_payload()})

    # ------------------------------------------------------------------
    # MCP 服务器管理（设置 → MCP 服务器）
    # ------------------------------------------------------------------

    def _mcp_payload(self) -> dict[str, Any]:
        status_map = {s["name"]: s for s in self._mcp_status}
        servers = []
        for cfg in self._mcp_server_configs:
            st = status_map.get(cfg.name)
            servers.append({
                "name": cfg.name,
                "type": "stdio" if cfg.is_stdio else "http",
                "command": cfg.command or "",
                "args": list(cfg.args),
                "url": cfg.url or "",
                "headers": dict(cfg.headers),
                "env": dict(cfg.env),
                "connected": bool(st and st.get("ok")),
                "toolCount": int(st.get("toolCount", 0) or 0) if st else 0,
                "error": str(st.get("error", "") or "") if st else "",
                "known": st is not None,
            })
        return {"servers": servers, "storePath": str(mcp_store_path())}

    @staticmethod
    def _mcp_config_from_data(data: dict[str, Any]) -> tuple[MCPServerConfig | None, str]:
        """把表单字段校验并转换成 MCPServerConfig；失败返回 (None, 错误信息)。"""
        name = str(data.get("name", "")).strip()
        mtype = str(data.get("type", "stdio")).strip().lower()
        if not name:
            return None, "名称不能为空"
        if mtype not in ("stdio", "http"):
            return None, f"未知类型：{mtype}（可选 stdio / http）"
        env: dict[str, str] = {}
        env_raw = data.get("env")
        if isinstance(env_raw, dict):
            for k, v in env_raw.items():
                ks = str(k).strip()
                if ks:
                    env[ks] = str(v)
        if mtype == "stdio":
            command = str(data.get("command", "")).strip()
            if not command:
                return None, "stdio 类型需要填写启动命令（如 npx / uvx / python）"
            args_raw = data.get("args")
            args = [str(a) for a in args_raw] if isinstance(args_raw, list) else []
            return MCPServerConfig(name=name, command=command, args=args, env=env), ""
        url = str(data.get("url", "")).strip()
        if not url.startswith(("http://", "https://")):
            return None, "http 类型需要填写合法的 URL（http:// 或 https:// 开头）"
        headers: dict[str, str] = {}
        headers_raw = data.get("headers")
        if isinstance(headers_raw, dict):
            for k, v in headers_raw.items():
                ks = str(k).strip()
                if ks:
                    headers[ks] = str(v)
        return MCPServerConfig(name=name, url=url, headers=headers, env=env), ""

    async def _handle_save_mcp_server(self, data: dict[str, Any]) -> None:
        req_id = str(data.get("reqId", "") or "")
        original = str(data.get("originalName", "") or "").strip()
        cfg, err = self._mcp_config_from_data(data)

        async def fail(msg: str) -> None:
            await self._broadcast({
                "type": "mcp_result",
                "data": {"reqId": req_id, "action": "save", "ok": False, "message": msg},
            })

        if cfg is None:
            await fail(err)
            return
        existing_idx = next(
            (i for i, c in enumerate(self._mcp_server_configs) if c.name == original),
            None,
        )
        if any(c.name == cfg.name and i != existing_idx for i, c in enumerate(self._mcp_server_configs)):
            await fail(f"已存在同名 MCP 服务器：{cfg.name}")
            return
        new_list = list(self._mcp_server_configs)
        if existing_idx is not None:
            new_list[existing_idx] = cfg
        else:
            new_list.append(cfg)
        self._cancel_running()
        if self._streaming:
            await asyncio.sleep(0.05)
        self._mcp_server_configs = new_list
        try:
            save_mcp_store(new_list)
        except Exception as exc:  # noqa: BLE001
            log.exception("save mcp store failed")
            await fail(f"写入 mcp_servers.yaml 失败：{exc}")
            return
        try:
            await self._apply_mcp_configs(new_list)
        except Exception as exc:  # noqa: BLE001
            log.exception("MCP reload failed after save")
            await fail(f"已写入配置，但重载 MCP 失败：{exc}")
            return
        st = next((s for s in self._mcp_status if s["name"] == cfg.name), None)
        connected = bool(st and st.get("ok"))
        if connected:
            msg = f"已保存并连接：{cfg.name}（{st['toolCount']} 个工具）"
        else:
            msg = f"已保存，但连接失败：{(st or {}).get('error') or '未知错误'}"
        await self._broadcast({"type": "mcp", "data": self._mcp_payload()})
        await self._broadcast({
            "type": "mcp_result",
            "data": {
                "reqId": req_id,
                "action": "save",
                "ok": True,
                "connected": connected,
                "name": cfg.name,
                "message": msg,
            },
        })
        await self._broadcast({"type": "system", "data": {"message": f"MCP 配置已更新：{cfg.name}"}})

    async def _handle_delete_mcp_server(self, data: dict[str, Any]) -> None:
        req_id = str(data.get("reqId", "") or "")
        name = str(data.get("name", "")).strip()

        async def fail(msg: str) -> None:
            await self._broadcast({
                "type": "mcp_result",
                "data": {"reqId": req_id, "action": "delete", "ok": False, "message": msg},
            })

        if not any(c.name == name for c in self._mcp_server_configs):
            await fail(f"未找到 MCP 服务器：{name}")
            return
        new_list = [c for c in self._mcp_server_configs if c.name != name]
        self._cancel_running()
        if self._streaming:
            await asyncio.sleep(0.05)
        self._mcp_server_configs = new_list
        try:
            save_mcp_store(new_list)
        except Exception as exc:  # noqa: BLE001
            log.exception("save mcp store failed")
            await fail(f"写入 mcp_servers.yaml 失败：{exc}")
            return
        try:
            await self._apply_mcp_configs(new_list)
        except Exception as exc:  # noqa: BLE001
            log.exception("MCP reload failed after delete")
            await fail(f"已写入配置，但重载 MCP 失败：{exc}")
            return
        await self._broadcast({"type": "mcp", "data": self._mcp_payload()})
        await self._broadcast({
            "type": "mcp_result",
            "data": {"reqId": req_id, "action": "delete", "ok": True, "name": name, "message": f"已删除：{name}"},
        })
        await self._broadcast({"type": "system", "data": {"message": f"MCP 服务器已移除：{name}"}})

    async def _handle_test_mcp_server(self, data: dict[str, Any]) -> None:
        """临时连接一次 MCP 服务器并列出工具（不保存配置、不注册工具）。"""
        req_id = str(data.get("reqId", "") or "")
        cfg, err = self._mcp_config_from_data(data)

        async def reply(
            ok: bool,
            message: str,
            tool_count: int = 0,
            tools: list[str] | None = None,
            latency_ms: int = 0,
        ) -> None:
            await self._broadcast({
                "type": "mcp_result",
                "data": {
                    "reqId": req_id,
                    "action": "test",
                    "ok": ok,
                    "message": message,
                    "toolCount": tool_count,
                    "tools": tools or [],
                    "latencyMs": latency_ms,
                },
            })

        if cfg is None:
            await reply(False, err)
            return
        from craftcode.mcp.client import MCPClient

        t0 = time.monotonic()
        client = MCPClient(cfg)
        try:
            await asyncio.wait_for(client.connect(), timeout=20)
            tool_defs = await asyncio.wait_for(client.list_tools(), timeout=10)
            names = [str(getattr(td, "name", "") or "") for td in tool_defs]
            names = [n for n in names if n]
            await reply(
                True,
                f"连接成功，共 {len(names)} 个工具",
                len(names),
                names[:30],
                int((time.monotonic() - t0) * 1000),
            )
        except asyncio.TimeoutError:
            await reply(False, "连接超时（20s），请检查命令 / URL / 网络", 0, [], int((time.monotonic() - t0) * 1000))
        except Exception as exc:  # noqa: BLE001
            await reply(False, self._short_err(exc), 0, [], int((time.monotonic() - t0) * 1000))
        finally:
            try:
                await client.close()
            except Exception:
                pass

    # ------------------------------------------------------------------
    # 技能（Skills）管理（设置 → 技能 / 对话里给 URL 安装）
    # ------------------------------------------------------------------

    def _load_disabled_skills(self) -> set[str]:
        return set(load_skill_settings().get("disabled") or [])

    def _skill_roots(self) -> dict[str, Path]:
        return {
            "project": Path(self.work_dir) / PROJECT_SKILLS_DIR,
            "user": Path(USER_SKILLS_DIR).expanduser(),
        }

    def _apply_skill_catalog(self) -> None:
        if self.agent is None or self.skill_loader is None:
            return
        catalog = self.skill_loader.get_catalog()
        if not catalog:
            self.agent.set_skill_catalog("")
            return
        lines = ["You can use the following Skills:", ""]
        for name, desc in catalog:
            lines.append(f"- {name}: {desc}")
        lines.append("")
        lines.append("If the user's request matches a Skill, call LoadSkill to activate it.")
        self.agent.set_skill_catalog("\n".join(lines))

    def _skills_payload(self) -> dict[str, Any]:
        loader = self.skill_loader
        roots = self._skill_roots()
        skills: list[dict[str, Any]] = []
        errors: list[dict[str, Any]] = []
        if loader is not None:
            project_names = {
                sk.name for sk in loader.all_skills()
                if loader.get_source_label(sk.name) == "project"
            }
            order = {"project": 0, "user": 1, "builtin": 2}
            items = sorted(
                loader.all_skills(),
                key=lambda sk: (order.get(loader.get_source_label(sk.name), 9), sk.name),
            )
            for sk in items:
                source = loader.get_source_label(sk.name)
                path = sk.source_path
                skills.append({
                    "name": sk.name,
                    "description": sk.description,
                    "source": source,
                    "path": str(path) if path else "",
                    "dir": str(path.parent) if path else "",
                    "isDirectory": bool(sk.is_directory),
                    "mode": sk.mode,
                    "context": sk.context,
                    "model": sk.model or "",
                    "enabled": not loader.is_disabled(sk.name),
                    "shadowed": source == "user" and sk.name in project_names,
                })
            errors = loader.list_errors()
        return {
            "skills": skills,
            "errors": errors,
            "projectDir": str(roots["project"]),
            "userDir": str(roots["user"]),
        }

    async def _broadcast_skills(self) -> None:
        await self._broadcast({"type": "skills", "data": self._skills_payload()})
        await self._broadcast({"type": "commands", "data": self._build_command_list()})

    def _reload_skills(self) -> int:
        if self.skill_loader is None:
            return 0
        self.skill_loader.reload(disabled=self._load_disabled_skills())
        self._apply_skill_catalog()
        register_skill_commands(self.command_registry, self.skill_loader, self.skill_executor)
        return len(self.skill_loader.all_skills())

    def _refresh_skills_if_needed(self) -> bool:
        if self.skill_loader is None:
            return False
        try:
            if not self.skill_loader.needs_reload():
                return False
        except Exception:
            return False
        self._reload_skills()
        return True

    def _on_skill_installed(self, name: str) -> None:
        """InstallSkill 工具安装完成后的回调：解除禁用、刷新目录/命令并通知前端。"""
        try:
            disabled = self._load_disabled_skills()
            if name in disabled:
                disabled.discard(name)
                save_skill_settings(sorted(disabled))
            self._reload_skills()
            asyncio.create_task(self._broadcast_skills())
        except Exception:
            log.debug("on_skill_installed failed", exc_info=True)

    @staticmethod
    def _write_skill_file(
        target_dir: Path,
        name: str,
        description: str,
        mode: str,
        context: str,
        model: str,
        body: str,
    ) -> Path:
        target_dir.mkdir(parents=True, exist_ok=True)
        meta: dict[str, Any] = {
            "name": name,
            "description": description,
            "mode": mode,
            "context": context,
        }
        if model:
            meta["model"] = model
        front = yaml.safe_dump(meta, allow_unicode=True, sort_keys=False).rstrip()
        content = f"---\n{front}\n---\n\n{body.strip()}\n"
        path = target_dir / "SKILL.md"
        tmp = target_dir / "SKILL.md.tmp"
        tmp.write_text(content, encoding="utf-8")
        os.replace(tmp, path)
        return path

    async def _handle_get_skill(self, data: dict[str, Any]) -> None:
        req_id = str(data.get("reqId", "") or "")
        name = str(data.get("name", "")).strip()
        loader = self.skill_loader
        skill = loader.get(name) if loader is not None and name else None
        if skill is None:
            await self._broadcast({
                "type": "skill_detail",
                "data": {"reqId": req_id, "ok": False, "name": name, "message": f"未找到技能：{name}"},
            })
            return
        source = loader.get_source_label(name)
        path = skill.source_path
        await self._broadcast({
            "type": "skill_detail",
            "data": {
                "reqId": req_id,
                "ok": True,
                "name": skill.name,
                "description": skill.description,
                "source": source,
                "path": str(path) if path else "",
                "dir": str(path.parent) if path else "",
                "mode": skill.mode,
                "context": skill.context,
                "model": skill.model or "",
                "enabled": not loader.is_disabled(name),
                "body": skill.prompt_body or "",
            },
        })

    async def _handle_save_skill(self, data: dict[str, Any]) -> None:
        req_id = str(data.get("reqId", "") or "")
        original = str(data.get("originalName", "") or "").strip()
        name = str(data.get("name", "")).strip()
        description = str(data.get("description", "") or "").strip()
        scope = str(data.get("scope", "user")).strip()
        mode = str(data.get("mode", "inline")).strip() or "inline"
        context = str(data.get("context", "full")).strip() or "full"
        model = str(data.get("model", "") or "").strip()
        body = str(data.get("body", "") or "")

        async def fail(msg: str) -> None:
            await self._broadcast({
                "type": "skill_result",
                "data": {"reqId": req_id, "action": "save", "ok": False, "message": msg},
            })

        if scope not in ("project", "user"):
            await fail(f"未知作用域：{scope}")
            return
        if not VALID_NAME_RE.match(name):
            await fail("名称只能是小写字母、数字和连字符，且以字母开头（如 code-review）")
            return
        if not description:
            await fail("描述不能为空（模型靠它判断何时使用该技能）")
            return
        if mode not in VALID_MODES:
            await fail(f"mode 只能是 {' / '.join(sorted(VALID_MODES))}")
            return
        if context not in VALID_CONTEXTS:
            await fail(f"context 只能是 {' / '.join(sorted(VALID_CONTEXTS))}")
            return
        if len(body.encode("utf-8")) > 512 * 1024:
            await fail("正文过大（上限 512KB）")
            return
        roots = self._skill_roots()
        root = roots[scope]
        try:
            root.mkdir(parents=True, exist_ok=True)
            root_res = root.resolve()
        except OSError as exc:
            await fail(f"无法创建技能目录：{exc}")
            return
        target_dir = root / name
        if original != name and target_dir.exists():
            await fail(f"该作用域下已存在同名技能：{name}")
            return
        try:
            self._write_skill_file(target_dir, name, description, mode, context, model, body)
            if original and original != name:
                old_dir = root / original
                if old_dir.is_dir() and old_dir.resolve().parent == root_res:
                    shutil.rmtree(old_dir, ignore_errors=True)
                old_file = root / f"{original}.md"
                if old_file.is_file():
                    old_file.unlink()
        except Exception as exc:  # noqa: BLE001
            log.exception("save skill failed")
            await fail(f"保存失败：{exc}")
            return
        disabled = self._load_disabled_skills()
        if name in disabled:
            disabled.discard(name)
            save_skill_settings(sorted(disabled))
        self._reload_skills()
        await self._broadcast_skills()
        label = "项目级" if scope == "project" else "用户级"
        await self._broadcast({
            "type": "skill_result",
            "data": {"reqId": req_id, "action": "save", "ok": True, "name": name, "message": f"已保存技能：{name}（{label}）"},
        })

    async def _handle_delete_skill(self, data: dict[str, Any]) -> None:
        req_id = str(data.get("reqId", "") or "")
        name = str(data.get("name", "")).strip()
        scope = str(data.get("scope", "")).strip()

        async def fail(msg: str) -> None:
            await self._broadcast({
                "type": "skill_result",
                "data": {"reqId": req_id, "action": "delete", "ok": False, "message": msg},
            })

        roots = self._skill_roots()
        if scope not in roots:
            await fail(f"未知作用域：{scope}")
            return
        if not VALID_NAME_RE.match(name):
            await fail("无效的技能名称")
            return
        root = roots[scope]
        try:
            root_res = root.resolve()
        except OSError:
            root_res = root
        removed = False
        try:
            target_dir = root / name
            if target_dir.is_dir() and target_dir.resolve().parent == root_res:
                shutil.rmtree(target_dir)
                removed = True
            target_file = root / f"{name}.md"
            if target_file.is_file():
                target_file.unlink()
                removed = True
        except Exception as exc:  # noqa: BLE001
            log.exception("delete skill failed")
            await fail(f"删除失败：{exc}")
            return
        if not removed:
            await fail(f"未找到技能文件：{name}")
            return
        disabled = self._load_disabled_skills()
        if name in disabled:
            disabled.discard(name)
            save_skill_settings(sorted(disabled))
        self._reload_skills()
        await self._broadcast_skills()
        await self._broadcast({
            "type": "skill_result",
            "data": {"reqId": req_id, "action": "delete", "ok": True, "name": name, "message": f"已删除技能：{name}"},
        })

    async def _handle_set_skill_enabled(self, data: dict[str, Any]) -> None:
        req_id = str(data.get("reqId", "") or "")
        name = str(data.get("name", "")).strip()
        enabled = bool(data.get("enabled", True))

        async def fail(msg: str) -> None:
            await self._broadcast({
                "type": "skill_result",
                "data": {"reqId": req_id, "action": "toggle", "ok": False, "message": msg},
            })

        if not name:
            await fail("缺少技能名称")
            return
        disabled = self._load_disabled_skills()
        if enabled:
            disabled.discard(name)
        else:
            disabled.add(name)
        try:
            save_skill_settings(sorted(disabled))
        except Exception as exc:  # noqa: BLE001
            await fail(f"保存设置失败：{exc}")
            return
        self._reload_skills()
        await self._broadcast_skills()
        await self._broadcast({
            "type": "skill_result",
            "data": {
                "reqId": req_id,
                "action": "toggle",
                "ok": True,
                "name": name,
                "message": f"已{'启用' if enabled else '禁用'}技能：{name}",
            },
        })

    async def _handle_reload_skills(self, data: dict[str, Any]) -> None:
        req_id = str(data.get("reqId", "") or "")
        count = self._reload_skills()
        await self._broadcast_skills()
        await self._broadcast({
            "type": "skill_result",
            "data": {"reqId": req_id, "action": "reload", "ok": True, "message": f"已重新加载 {count} 个技能"},
        })

    async def _handle_install_skill(self, data: dict[str, Any]) -> None:
        req_id = str(data.get("reqId", "") or "")
        url = str(data.get("url", "")).strip()
        scope = str(data.get("scope", "user")).strip() or "user"

        async def fail(msg: str) -> None:
            await self._broadcast({
                "type": "skill_result",
                "data": {"reqId": req_id, "action": "install", "ok": False, "message": msg},
            })

        if scope not in ("project", "user"):
            await fail(f"未知作用域：{scope}")
            return
        from craftcode.skills.install import install_skill, parse_skill_url

        try:
            src = parse_skill_url(url)
        except ValueError as exc:
            await fail(str(exc))
            return
        root = self._skill_roots()[scope]
        try:
            report = await asyncio.wait_for(install_skill(src, install_root=root), timeout=120)
        except asyncio.TimeoutError:
            await fail("安装超时（120s），请检查网络或链接")
            return
        except Exception as exc:  # noqa: BLE001
            log.exception("install skill failed")
            await fail(f"安装失败：{exc}")
            return
        disabled = self._load_disabled_skills()
        if report.skill_name in disabled:
            disabled.discard(report.skill_name)
            save_skill_settings(sorted(disabled))
        self._reload_skills()
        await self._broadcast_skills()
        label = "项目级" if scope == "project" else "用户级"
        await self._broadcast({
            "type": "skill_result",
            "data": {
                "reqId": req_id,
                "action": "install",
                "ok": True,
                "name": report.skill_name,
                "message": f"已安装技能：{report.skill_name}（{label}，{report.file_count} 个文件）",
            },
        })

    async def _handle_open_skill_dir(self, data: dict[str, Any]) -> None:
        scope = str(data.get("scope", "")).strip() or "user"
        name = str(data.get("name", "")).strip()
        roots = self._skill_roots()
        if scope not in roots:
            return
        root = roots[scope]
        target = root / name if name else root
        try:
            root_res = root.resolve()
            target_res = target.resolve()
            if target_res != root_res and root_res not in target_res.parents:
                return
        except OSError:
            pass
        try:
            if not target.exists():
                target.mkdir(parents=True, exist_ok=True)
            if os.name == "nt":
                os.startfile(str(target))  # type: ignore[attr-defined]
            else:
                import subprocess as _sp
                import sys as _sys
                opener = "open" if _sys.platform == "darwin" else "xdg-open"
                _sp.Popen([opener, str(target)])
        except Exception as exc:  # noqa: BLE001
            await self._broadcast({"type": "error", "data": {"message": f"打开技能目录失败: {exc}"}})

    # ------------------------------------------------------------------
    # 数据管理（设置 → 数据管理 / 会话导出 Markdown）
    # ------------------------------------------------------------------

    def _data_stats_payload(self) -> dict[str, Any]:
        items: list[dict[str, Any]] = []
        for wd in self.workspaces:
            p = Path(wd)
            if not p.is_dir():
                continue
            sdir = p / ".craftcode" / "sessions"
            session_count = 0
            message_count = 0
            session_bytes = 0
            if sdir.is_dir():
                for meta_path in sdir.glob("*.meta"):
                    meta = SessionMeta.load(meta_path)
                    if meta is None:
                        continue
                    session_count += 1
                    message_count += int(meta.message_count or 0)
                try:
                    for f in sdir.rglob("*"):
                        if f.is_file():
                            session_bytes += f.stat().st_size
                except OSError:
                    pass
            fh_dir = p / ".craftcode" / "file-history"
            fh_files = 0
            fh_bytes = 0
            if fh_dir.is_dir():
                try:
                    for f in fh_dir.rglob("*"):
                        if f.is_file():
                            fh_files += 1
                            fh_bytes += f.stat().st_size
                except OSError:
                    pass
            items.append({
                "path": str(p),
                "name": p.name or str(p),
                "current": str(p) == self.work_dir,
                "sessionCount": session_count,
                "messageCount": message_count,
                "sessionBytes": session_bytes,
                "fileHistoryFiles": fh_files,
                "fileHistoryBytes": fh_bytes,
            })
        return {"workspaces": items, "currentWorkdir": self.work_dir}

    @staticmethod
    def _purge_session_files(sessions_dir: Path, sid: str) -> None:
        """彻底删除一个会话：meta / jsonl / events.jsonl / 会话目录（溢写文件等）。"""
        for suffix in (".meta", ".jsonl", ".events.jsonl"):
            p = sessions_dir / f"{sid}{suffix}"
            try:
                if p.exists():
                    p.unlink()
            except OSError:
                pass
        sdir = sessions_dir / sid
        if sdir.is_dir():
            shutil.rmtree(sdir, ignore_errors=True)

    async def _handle_cleanup_sessions(self, data: dict[str, Any]) -> None:
        req_id = str(data.get("reqId", "") or "")
        workdir = str(data.get("workdir", "") or self.work_dir)
        mode = str(data.get("mode", "empty")).strip()
        try:
            days = int(data.get("days", 30) or 30)
        except (TypeError, ValueError):
            days = 30

        async def reply(ok: bool, message: str, removed: int = 0) -> None:
            await self._broadcast({
                "type": "data_result",
                "data": {"reqId": req_id, "action": "cleanup", "ok": ok, "message": message, "removed": removed},
            })

        try:
            wd = str(Path(workdir).expanduser().resolve())
        except OSError:
            wd = workdir
        if not Path(wd).is_dir():
            await reply(False, f"工作目录不存在：{workdir}")
            return
        sdir = Path(wd) / ".craftcode" / "sessions"
        if not sdir.is_dir():
            await self._broadcast({"type": "data_stats", "data": self._data_stats_payload()})
            await reply(True, "没有会话可清理", 0)
            return
        current_sid = self.session_id if wd == self.work_dir else ""
        cutoff = datetime.now(timezone.utc) - timedelta(days=max(1, days))
        targets: list[str] = []
        for meta_path in list(sdir.glob("*.meta")):
            meta = SessionMeta.load(meta_path)
            if meta is None or meta.id == current_sid:
                continue
            if mode == "empty":
                if int(meta.message_count or 0) == 0:
                    targets.append(meta.id)
            elif meta.last_active < cutoff:
                targets.append(meta.id)
        for sid in targets:
            self._purge_session_files(sdir, sid)
        label = "空会话" if mode == "empty" else f" {days} 天前的会话"
        await self._broadcast({"type": "data_stats", "data": self._data_stats_payload()})
        await reply(True, f"已清理 {len(targets)} 个{label}" if targets else f"没有需要清理的{label}", len(targets))
        await self._broadcast_state()

    async def _handle_clear_file_history(self, data: dict[str, Any]) -> None:
        req_id = str(data.get("reqId", "") or "")
        workdir = str(data.get("workdir", "") or self.work_dir)

        async def reply(ok: bool, message: str, removed: int = 0) -> None:
            await self._broadcast({
                "type": "data_result",
                "data": {"reqId": req_id, "action": "clear_file_history", "ok": ok, "message": message, "removed": removed},
            })

        try:
            wd = str(Path(workdir).expanduser().resolve())
        except OSError:
            wd = workdir
        if not Path(wd).is_dir():
            await reply(False, f"工作目录不存在：{workdir}")
            return
        fh = Path(wd) / ".craftcode" / "file-history"
        removed = 0
        if fh.is_dir():
            for child in list(fh.iterdir()):
                try:
                    if child.is_dir():
                        shutil.rmtree(child, ignore_errors=True)
                    else:
                        child.unlink()
                    removed += 1
                except OSError:
                    pass
        await self._broadcast({"type": "data_stats", "data": self._data_stats_payload()})
        if removed:
            await reply(True, f"已清空文件历史备份（{removed} 项）", removed)
        else:
            await reply(True, "没有文件历史备份需要清理", 0)

    @staticmethod
    def _export_filename(meta: SessionMeta) -> str:
        title = (meta.title or "").strip() or meta.id
        safe = re.sub(r'[\\/:*?"<>|\r\n\t]+', "_", title).strip(" ._")[:40] or meta.id
        return f"{safe}.md"

    @staticmethod
    def _build_session_markdown(meta: SessionMeta, records: list[SessionRecord]) -> str:
        """把会话记录渲染成可读的 Markdown 导出文本。"""

        def fmt_ts(dt: datetime) -> str:
            try:
                return dt.astimezone().strftime("%Y-%m-%d %H:%M:%S")
            except Exception:
                return str(dt)

        def brief(value: Any, limit: int = 300) -> str:
            text = value if isinstance(value, str) else json.dumps(value, ensure_ascii=False)
            text = " ".join(str(text).split())
            return text if len(text) <= limit else text[:limit] + "…"

        lines: list[str] = []
        title = (meta.title or "").strip() or "未命名对话"
        lines.append(f"# {title}")
        lines.append("")
        lines.append(f"- 会话 ID：`{meta.id}`")
        lines.append(f"- 创建时间：{fmt_ts(meta.created_at)}")
        lines.append(f"- 最后活跃：{fmt_ts(meta.last_active)}")
        lines.append(f"- 消息数：{meta.message_count}")
        lines.append("")
        lines.append("---")
        lines.append("")

        tool_names: dict[str, str] = {}
        for rec in records:
            if rec.is_compact_boundary():
                summary, _keep = parse_compact_boundary(rec)
                if summary.strip():
                    lines.append(f"> 🗜 上下文压缩（{fmt_ts(rec.timestamp)}）：{brief(summary.strip(), 500)}")
                    lines.append("")
                continue
            content = rec.content if isinstance(rec.content, str) else ""
            content = content.strip()
            if rec.role == "assistant":
                if not content and not rec.tool_uses:
                    continue
                lines.append(f"### 🤖 CraftCode · {fmt_ts(rec.timestamp)}")
                lines.append("")
                if content:
                    lines.append(content)
                    lines.append("")
                for tu in rec.tool_uses or []:
                    name = str(tu.get("tool_name", "") or "")
                    tid = str(tu.get("tool_use_id", "") or "")
                    if tid and name:
                        tool_names[tid] = name
                    lines.append(f"> 🔧 调用 `{name or '工具'}`：{brief(tu.get('arguments') or {}, 200)}")
                    lines.append("")
            elif rec.role == "user":
                if content and not is_context_message(content):
                    lines.append(f"### 👤 用户 · {fmt_ts(rec.timestamp)}")
                    lines.append("")
                    lines.append(content)
                    lines.append("")
                for tr in rec.tool_results or []:
                    tid = str(tr.get("tool_use_id", "") or "")
                    name = tool_names.get(tid, "工具")
                    status = "失败" if tr.get("is_error") else "成功"
                    lines.append(f"> 📎 `{name}` 结果（{status}）：{brief(tr.get('content', ''), 240)}")
                    lines.append("")
        lines.append("---")
        lines.append("")
        lines.append(f"_由 CraftCode 导出 · {fmt_ts(datetime.now(timezone.utc))}_")
        return "\n".join(lines).rstrip() + "\n"

    async def _handle_export_session(self, data: dict[str, Any]) -> None:
        req_id = str(data.get("reqId", "") or "")
        sid = str(data.get("id", "")).strip()

        async def fail(message: str) -> None:
            await self._broadcast({
                "type": "session_export",
                "data": {"reqId": req_id, "ok": False, "id": sid, "message": message},
            })

        mgr = self._manager_for_workdir(data.get("workdir"))
        if not sid or mgr is None:
            await fail("会话不存在")
            return
        jsonl_path = mgr._sessions_dir / f"{sid}.jsonl"
        meta_path = mgr._sessions_dir / f"{sid}.meta"
        if not jsonl_path.exists() or not meta_path.exists():
            await fail("会话不存在或缺少元信息")
            return
        meta = SessionMeta.load(meta_path)
        if meta is None:
            await fail("会话不存在或元信息损坏")
            return
        records: list[SessionRecord] = []
        try:
            with open(jsonl_path, encoding="utf-8") as f:
                for line in f:
                    line = line.strip()
                    if not line:
                        continue
                    rec = SessionRecord.from_jsonl(line)
                    if rec is not None:
                        records.append(rec)
        except OSError as exc:
            await fail(f"读取会话失败：{exc}")
            return
        try:
            content = self._build_session_markdown(meta, records)
        except Exception as exc:  # noqa: BLE001
            log.exception("export session failed")
            await fail(f"生成导出内容失败：{exc}")
            return
        await self._broadcast({
            "type": "session_export",
            "data": {
                "reqId": req_id,
                "ok": True,
                "id": sid,
                "filename": self._export_filename(meta),
                "content": content,
            },
        })

    # ------------------------------------------------------------------
    # 模型与 API 配置管理（设置 → 模型与 API / 输入框右下角模型切换）
    # ------------------------------------------------------------------

    @staticmethod
    def _key_hint(p: ProviderConfig) -> str:
        """给前端展示的 Key 提示：永远不返回完整 Key。"""
        raw = (p.api_key or "").strip()
        if raw.startswith("${") and raw.endswith("}"):
            return raw
        if raw:
            return "••••" + raw[-4:] if len(raw) > 8 else "••••"
        env_name = p.env_key_var()
        if env_name and os.environ.get(env_name):
            return f"环境变量 {env_name}"
        return ""

    def _provider_public(self, p: ProviderConfig) -> dict[str, Any]:
        return {
            "name": p.name,
            "protocol": p.protocol,
            "baseUrl": p.base_url,
            "model": p.model,
            "models": normalize_model_list(p.models, p.model),
            "thinking": bool(p.thinking),
            "contextWindow": p.context_window,
            "maxOutputTokens": p.max_output_tokens,
            "hasKey": bool(p.resolve_api_key()),
            "keyHint": self._key_hint(p),
            "active": p.name == self._active_provider_name,
        }

    def _providers_payload(self) -> dict[str, Any]:
        return {
            "providers": [self._provider_public(p) for p in self.providers],
            "active": self._active_provider_name,
        }

    def _persist_providers(self) -> None:
        try:
            save_provider_store(self.providers, self._active_provider_name)
        except Exception:
            log.exception("Failed to persist providers store")

    async def _apply_active_provider(self) -> None:
        """把当前选中的 provider 热更新到运行中的 Agent（保留当前会话与对话历史）。"""
        provider = self._active_provider
        if provider is None or self.agent is None:
            return
        try:
            client = create_client(provider)
        except Exception as exc:  # noqa: BLE001
            log.exception("create client for provider failed")
            await self._broadcast({"type": "error", "data": {"message": f"切换模型失败：{exc}"}})
            return
        self.agent.client = client
        self.agent.protocol = provider.protocol
        self.agent.context_window = provider.get_context_window()
        if self.skill_executor is not None:
            self.skill_executor.client = client
            self.skill_executor.protocol = provider.protocol
        if self.registry is not None:
            # 子 Agent 工具（AgentTool）跟随当前 provider
            agent_tool = self.registry.get("Agent")
            if agent_tool is not None and hasattr(agent_tool, "_provider_config"):
                agent_tool._provider_config = provider
            try:
                from craftcode.mcp.loading_strategy import decide_and_apply

                decide_and_apply(
                    self.registry,
                    base_url=provider.base_url,
                    context_window=provider.get_context_window(),
                )
            except Exception:
                log.debug("re-apply mcp loading strategy failed", exc_info=True)

    async def _handle_save_provider(self, data: dict[str, Any]) -> None:
        """新增或编辑一个模型配置（编辑时 apiKey 留空表示保持原 Key）。"""
        req_id = str(data.get("reqId", "") or "")
        original = str(data.get("originalName", "") or "").strip()
        name = str(data.get("name", "")).strip()
        protocol = str(data.get("protocol", "")).strip()
        base_url = str(data.get("baseUrl", "")).strip()
        model = str(data.get("model", "")).strip()
        thinking = bool(data.get("thinking", False))

        async def fail(msg: str) -> None:
            await self._broadcast({
                "type": "provider_result",
                "data": {"reqId": req_id, "action": "save", "ok": False, "message": msg},
            })

        if not name:
            await fail("配置名称不能为空")
            return
        if protocol not in VALID_PROTOCOLS:
            await fail(f"不支持的协议：{protocol}（可选：{', '.join(sorted(VALID_PROTOCOLS))}）")
            return
        if not base_url.startswith(("http://", "https://")):
            await fail("Base URL 需要以 http:// 或 https:// 开头")
            return
        if not model:
            await fail("模型名不能为空")
            return
        try:
            context_window = int(data.get("contextWindow") or 0)
            max_output_tokens = int(data.get("maxOutputTokens") or 0)
        except (TypeError, ValueError):
            await fail("上下文窗口 / 最大输出需要填整数（留空表示自动）")
            return
        if context_window < 0 or max_output_tokens < 0:
            await fail("上下文窗口 / 最大输出不能为负数")
            return

        existing = self._provider_by_name(original) if original else None
        if any(p.name == name and p is not existing for p in self.providers):
            await fail(f"已存在同名配置：{name}")
            return

        api_key = data.get("apiKey")
        api_key = api_key.strip() if isinstance(api_key, str) else ""
        if not api_key and existing is not None:
            api_key = existing.api_key

        new_provider = ProviderConfig(
            name=name,
            protocol=protocol,
            base_url=base_url,
            model=model,
            api_key=api_key,
            thinking=thinking,
            context_window=context_window,
            max_output_tokens=max_output_tokens,
            models=normalize_model_list(data.get("models"), model),
        )
        was_active = existing is not None and existing.name == self._active_provider_name
        if existing is not None:
            self.providers[self.providers.index(existing)] = new_provider
        else:
            self.providers.append(new_provider)
        if not self._active_provider_name:
            self._active_provider_name = name
        if was_active:
            self._active_provider_name = name
            self._cancel_running()
            if self._streaming:
                await asyncio.sleep(0.05)
            await self._apply_active_provider()
        self._persist_providers()
        await self._broadcast({"type": "providers", "data": self._providers_payload()})
        await self._broadcast({
            "type": "provider_result",
            "data": {
                "reqId": req_id,
                "action": "save",
                "ok": True,
                "name": name,
                "message": f"已保存：{name}（{model}）",
            },
        })
        if was_active:
            await self._broadcast({"type": "system", "data": {"message": f"模型配置已更新：{name} · {model}"}})
        await self._broadcast_state()

    async def _handle_delete_provider(self, data: dict[str, Any]) -> None:
        req_id = str(data.get("reqId", "") or "")
        name = str(data.get("name", "")).strip()
        target = self._provider_by_name(name)
        if target is None:
            await self._broadcast({
                "type": "provider_result",
                "data": {"reqId": req_id, "action": "delete", "ok": False, "message": f"未找到模型配置：{name}"},
            })
            return
        if len(self.providers) <= 1:
            await self._broadcast({
                "type": "provider_result",
                "data": {"reqId": req_id, "action": "delete", "ok": False, "message": "至少保留一个模型配置"},
            })
            return
        was_active = name == self._active_provider_name
        self.providers.remove(target)
        if was_active:
            self._cancel_running()
            if self._streaming:
                await asyncio.sleep(0.05)
            self._active_provider_name = self.providers[0].name
            await self._apply_active_provider()
        self._persist_providers()
        await self._broadcast({"type": "providers", "data": self._providers_payload()})
        await self._broadcast({
            "type": "provider_result",
            "data": {
                "reqId": req_id,
                "action": "delete",
                "ok": True,
                "name": name,
                "message": f"已删除：{name}",
            },
        })
        if was_active:
            cur = self._active_provider
            await self._broadcast({
                "type": "system",
                "data": {"message": f"已切换到模型：{cur.name} · {cur.model}" if cur else "已切换默认模型"},
            })
        await self._broadcast_state()

    async def _handle_set_provider(self, data: dict[str, Any]) -> None:
        """切换当前生效的 provider（可同时改该 provider 的模型名）。"""
        name = str(data.get("name", "")).strip()
        target = self._provider_by_name(name)
        if target is None:
            await self._broadcast({"type": "error", "data": {"message": f"未找到模型配置：{name}"}})
            return
        new_model = str(data.get("model", "") or "").strip()
        model_changed = bool(new_model) and new_model != target.model
        if model_changed:
            target.model = new_model
        if name == self._active_provider_name and not model_changed:
            await self._broadcast({"type": "providers", "data": self._providers_payload()})
            return
        self._cancel_running()
        if self._streaming:
            await asyncio.sleep(0.08)
        self._active_provider_name = name
        self._persist_providers()
        await self._apply_active_provider()
        await self._broadcast({"type": "providers", "data": self._providers_payload()})
        await self._broadcast({"type": "system", "data": {"message": f"已切换模型：{name} · {target.model}"}})
        await self._broadcast_state()

    async def _handle_test_provider(self, data: dict[str, Any]) -> None:
        """用表单里的配置发一次最小请求，验证 Base URL / Key / 模型是否可用。"""
        req_id = str(data.get("reqId", "") or "")
        name = str(data.get("name", "")).strip()
        existing = self._provider_by_name(name) if name else None
        protocol = str(data.get("protocol", "")).strip()
        base_url = str(data.get("baseUrl", "")).strip()
        model = str(data.get("model", "")).strip()
        api_key = data.get("apiKey")
        api_key = api_key.strip() if isinstance(api_key, str) else ""
        if not api_key and existing is not None:
            api_key = existing.api_key

        async def reply(ok: bool, message: str, latency_ms: int = 0) -> None:
            await self._broadcast({
                "type": "provider_result",
                "data": {
                    "reqId": req_id,
                    "action": "test",
                    "ok": ok,
                    "message": message,
                    "latencyMs": latency_ms,
                },
            })

        if protocol not in VALID_PROTOCOLS:
            await reply(False, "请先选择协议")
            return
        if not base_url.startswith(("http://", "https://")):
            await reply(False, "请先填写合法的 Base URL（http:// 或 https:// 开头）")
            return
        if not model:
            await reply(False, "请先填写模型名")
            return
        temp = ProviderConfig(
            name=name or "test",
            protocol=protocol,
            base_url=base_url,
            model=model,
            api_key=api_key,
            thinking=bool(data.get("thinking", False)),
        )
        result = await self._probe_provider(temp)
        await reply(bool(result.get("ok")), str(result.get("message", "")), int(result.get("latencyMs", 0) or 0))

    async def _handle_list_models(self, data: dict[str, Any]) -> None:
        """拉取 provider 的可用模型列表（GET {base_url}/models，或 anthropic 的 /v1/models）。"""
        req_id = str(data.get("reqId", "") or "")
        name = str(data.get("name", "")).strip()
        existing = self._provider_by_name(name) if name else None
        protocol = str(data.get("protocol", "")).strip()
        base_url = str(data.get("baseUrl", "")).strip()
        api_key = data.get("apiKey")
        api_key = api_key.strip() if isinstance(api_key, str) else ""
        if not api_key and existing is not None:
            api_key = existing.api_key

        async def reply(ok: bool, message: str, models: list[str] | None = None) -> None:
            await self._broadcast({
                "type": "provider_result",
                "data": {
                    "reqId": req_id,
                    "action": "models",
                    "ok": ok,
                    "message": message,
                    "models": models or [],
                },
            })

        if protocol not in VALID_PROTOCOLS:
            await reply(False, "请先选择协议")
            return
        if not base_url.startswith(("http://", "https://")):
            await reply(False, "请先填写合法的 Base URL（http:// 或 https:// 开头）")
            return
        temp = ProviderConfig(
            name=name or "models",
            protocol=protocol,
            base_url=base_url,
            model="",
            api_key=api_key,
        )
        result = await self._fetch_models(temp)
        await reply(bool(result.get("ok")), str(result.get("message", "")), result.get("models") or [])

    @staticmethod
    def _parse_model_ids(payload: Any) -> list[str]:
        """从 /models 的响应里提取模型 id（兼容 OpenAI/Anthropic 的 data[].id 与 models[].name）。"""
        items: Any = None
        if isinstance(payload, dict):
            for key in ("data", "models", "items"):
                if isinstance(payload.get(key), list):
                    items = payload[key]
                    break
        elif isinstance(payload, list):
            items = payload
        out: list[str] = []
        for it in items or []:
            mid = ""
            if isinstance(it, str):
                mid = it.strip()
            elif isinstance(it, dict):
                for key in ("id", "name", "model", "model_name"):
                    v = it.get(key)
                    if isinstance(v, str) and v.strip():
                        mid = v.strip()
                        break
            if mid.startswith("models/"):
                mid = mid[len("models/"):]
            if mid and mid not in out:
                out.append(mid)
        return sorted(out)

    async def _fetch_models(self, provider: ProviderConfig) -> dict[str, Any]:
        """请求 provider 的模型列表端点；返回 {"ok", "message", "models"}。"""
        import httpx

        base = provider.base_url.rstrip("/")
        key = provider.resolve_api_key()
        headers: dict[str, str] = {"Accept": "application/json"}
        if provider.protocol == "anthropic":
            url = base + ("/models" if base.endswith("/v1") else "/v1/models")
            if key:
                headers["x-api-key"] = key
            headers["anthropic-version"] = "2023-06-01"
        else:
            url = base + "/models"
            if key:
                headers["Authorization"] = f"Bearer {key}"
        try:
            async with httpx.AsyncClient(timeout=15.0, follow_redirects=True) as client:
                resp = await client.get(url, headers=headers)
        except httpx.TimeoutException:
            return {"ok": False, "message": "请求超时（15s），请检查 Base URL 或网络", "models": []}
        except Exception as exc:  # noqa: BLE001
            return {"ok": False, "message": self._short_err(exc), "models": []}
        if resp.status_code >= 400:
            body = " ".join(resp.text.split())[:160]
            return {
                "ok": False,
                "message": f"HTTP {resp.status_code}：{body}" if body else f"HTTP {resp.status_code}",
                "models": [],
            }
        try:
            payload = resp.json()
        except Exception:
            return {"ok": False, "message": "接口返回的不是 JSON，可能不是 OpenAI/Anthropic 兼容接口", "models": []}
        models = self._parse_model_ids(payload)
        if not models:
            return {"ok": False, "message": "接口返回成功，但没有解析到任何模型 id", "models": []}
        return {"ok": True, "message": f"获取到 {len(models)} 个可用模型", "models": models}

    @staticmethod
    def _short_err(exc: Exception) -> str:
        msg = str(exc) or exc.__class__.__name__
        msg = " ".join(msg.split())
        return msg[:300]

    async def _probe_provider(self, provider: ProviderConfig) -> dict[str, Any]:
        """对 provider 发一次最小请求验证连通性（会消耗极少量 token）。"""
        t0 = time.monotonic()
        try:
            client = create_client(provider)
        except Exception as exc:  # noqa: BLE001
            return {"ok": False, "message": f"初始化客户端失败：{self._short_err(exc)}", "latencyMs": 0}
        sdk = getattr(client, "_client", None)
        if sdk is None:
            return {"ok": False, "message": "该客户端不支持连通性测试", "latencyMs": 0}
        try:
            if provider.protocol == "anthropic":
                await asyncio.wait_for(
                    sdk.messages.create(
                        model=provider.model,
                        max_tokens=1,
                        messages=[{"role": "user", "content": "ping"}],
                    ),
                    timeout=20,
                )
            elif provider.protocol == "openai":
                await asyncio.wait_for(
                    sdk.responses.create(
                        model=provider.model,
                        input="ping",
                        max_output_tokens=16,
                    ),
                    timeout=20,
                )
            else:
                await asyncio.wait_for(
                    sdk.chat.completions.create(
                        model=provider.model,
                        messages=[{"role": "user", "content": "ping"}],
                        max_tokens=1,
                    ),
                    timeout=20,
                )
            return {
                "ok": True,
                "message": "连接成功，模型可正常响应",
                "latencyMs": int((time.monotonic() - t0) * 1000),
            }
        except asyncio.TimeoutError:
            return {
                "ok": False,
                "message": "请求超时（20s），请检查 Base URL 或网络",
                "latencyMs": int((time.monotonic() - t0) * 1000),
            }
        except Exception as exc:  # noqa: BLE001
            return {
                "ok": False,
                "message": self._short_err(exc),
                "latencyMs": int((time.monotonic() - t0) * 1000),
            }

    def _drop_empty_current_session(self) -> None:
        """当前会话一条消息都没有时把它删掉，避免新建/切换后残留空会话。"""
        if self.session is None or self.session_manager is None:
            return
        try:
            if self.session.meta.message_count == 0:
                sid = self.session_id
                self.session.close()
                self.session_manager.delete(sid)
                self.session = None
        except Exception:
            log.debug("drop empty session failed", exc_info=True)

    async def _handle_new_session(self, data: dict[str, Any] | None = None) -> None:
        """新建会话并清空当前对话；data.workdir 可指定工作目录（分组）。"""
        self._cancel_running()
        if self.session_manager is None:
            return
        req = str((data or {}).get("workdir", "")).strip()
        target = self.work_dir
        if req:
            p = Path(req).expanduser()
            try:
                p = p.resolve()
            except OSError:
                p = None
            if p is not None and p.is_dir():
                target = str(p)
                if target not in self.workspaces:
                    self.workspaces.append(target)
                    self._save_workspaces()
        # 先把当前这个空会话清掉，再切/建
        self._drop_empty_current_session()
        if Path(target) != Path(self.work_dir):
            self._init_agent(work_dir=target)
        else:
            self.session = self.session_manager.create()
            self.session_id = self.session.session_id
            if self.agent is not None:
                self.agent.session_id = self.session_id
            if self.conversation is not None:
                self.conversation.replace_history([])
        await self._broadcast({
            "type": "session_new",
            "data": {"session": self.session_id, "workdir": self.work_dir},
        })
        await self._broadcast_state()

    async def _handle_add_workspace(self, data: dict[str, Any]) -> None:
        """把一个新的工作目录加入分组列表。"""
        raw = str(data.get("path", "")).strip()
        if not raw:
            await self._broadcast({"type": "error", "data": {"message": "工作目录不能为空"}})
            return
        p = Path(raw).expanduser()
        try:
            p = p.resolve()
        except OSError as e:
            await self._broadcast({"type": "error", "data": {"message": f"无效路径: {e}"}})
            return
        if not p.is_dir():
            await self._broadcast({"type": "error", "data": {"message": f"目录不存在: {p}"}})
            return
        wd = str(p)
        if wd not in self.workspaces:
            self.workspaces.append(wd)
            self._save_workspaces()
        await self._broadcast({"type": "system", "data": {"message": f"已添加工作目录 {wd}"}})
        await self._broadcast_state()

    async def _handle_remove_workspace(self, data: dict[str, Any]) -> None:
        """把工作目录从分组列表里移除（只移除列表项，不删文件夹和对话文件）。"""
        raw = str(data.get("path", "")).strip()
        if not raw:
            return
        try:
            resolved = str(Path(raw).expanduser().resolve())
        except OSError:
            resolved = raw
        if resolved not in self.workspaces:
            return
        if len(self.workspaces) <= 1:
            await self._broadcast({"type": "error", "data": {"message": "至少保留一个工作目录分组"}})
            return
        self.workspaces.remove(resolved)
        self._save_workspaces()
        if resolved == self.work_dir:
            # 移除的是当前分组：切到剩下的第一个目录并开一个新会话
            self._cancel_running()
            self._drop_empty_current_session()
            self._init_agent(work_dir=self.workspaces[0])
            await self._broadcast({
                "type": "session_new",
                "data": {"session": self.session_id, "workdir": self.work_dir},
            })
        await self._broadcast({"type": "system", "data": {"message": f"已移除分组 {resolved}"}})
        await self._broadcast_state()

    async def _handle_open_workspace(self, data: dict[str, Any]) -> None:
        """在系统文件管理器里打开工作目录。"""
        raw = str(data.get("path", "")).strip()
        p = Path(raw).expanduser() if raw else None
        if p is None or not p.is_dir():
            await self._broadcast({"type": "error", "data": {"message": f"目录不存在: {raw}"}})
            return
        try:
            if os.name == "nt":
                os.startfile(str(p))  # type: ignore[attr-defined]
            else:
                import subprocess as _sp
                import sys as _sys
                opener = "open" if _sys.platform == "darwin" else "xdg-open"
                _sp.Popen([opener, str(p)])
        except Exception as e:  # noqa: BLE001
            await self._broadcast({"type": "error", "data": {"message": f"打开文件夹失败: {e}"}})

    @staticmethod
    def _events_prefix(
        records: list[dict[str, Any]],
        expected_users: list[str],
    ) -> list[dict[str, Any]]:
        """截取原始事件流到分支点为止。

        一轮事件以 out/user_message 开始，按顺序与分支历史里的用户消息逐条对应：
        保留到第 len(expected_users) 条用户消息所在轮次结束为止，后面轮次的事件
        不带过去。斜杠命令（以 / 开头、不进对话历史）只要还在分支点之前就一并保留。
        """
        if not expected_users:
            return []
        out: list[dict[str, Any]] = []
        idx = 0
        for r in records:
            is_start = r.get("dir") == "out" and r.get("type") == "user_message"
            if is_start:
                d = r.get("data")
                content = str(d.get("content") or "").strip() if isinstance(d, dict) else ""
                if content.startswith("/"):
                    if idx >= len(expected_users):
                        break
                else:
                    if idx >= len(expected_users) or content != expected_users[idx]:
                        break
                    idx += 1
            out.append(r)
        return out

    async def _handle_fork_session(self, data: dict[str, Any]) -> None:
        """把当前对话完整复制成一个新会话（分支），并切到新会话继续聊。"""
        if self.session_manager is None or self.conversation is None or self.session is None:
            await self._broadcast({"type": "error", "data": {"message": "当前没有可分支的会话"}})
            return
        self._cancel_running()
        await asyncio.sleep(0.05)
        src_id = self.session_id
        src_title = (self.session.meta.title or "未命名对话").strip() or "未命名对话"
        full_hist = list(self.conversation.history)
        hist = full_hist
        partial = False
        upto = data.get("upto") if isinstance(data, dict) else None
        if isinstance(upto, int) and upto > 0:
            plen = self._history_prefix_len(full_hist, upto)
            if plen < len(full_hist):
                hist = full_hist[:plen]
                partial = True
        # 分支回放时沿用原会话的时间戳，页脚上的完成时间才不会丢
        out_hist: list[dict[str, Any]] | None = None
        try:
            src_res = self.session_manager.resume(src_id)
            if src_res is not None:
                try:
                    src_disp = self._messages_to_history(src_res.messages, src_res.timestamps)
                finally:
                    src_res.session.close()
                if partial and isinstance(upto, int):
                    out_hist = src_disp[:upto]
                else:
                    out_hist = src_disp
        except Exception:
            log.debug("load source history for fork failed", exc_info=True)
        if out_hist is None:
            out_hist = self._messages_to_history(hist)
        try:
            new_sess = self.session_manager.create()
            for m in hist:
                new_sess.append(m)
            new_sess.meta.title = (src_title[:24] + " · 分支")
            new_sess.meta.save(self.session_manager._sessions_dir / f"{new_sess.session_id}.meta")
            # 原始事件流跟着分支走：整段分支直接复制；只分支到某一轮时
            # 截取到该轮回答结束为止（后面轮次的事件不带过去）
            src_ev = self._events_file(src_id)
            if src_ev is not None and src_ev.exists():
                dst_ev = self.session_manager._sessions_dir / f"{new_sess.session_id}.events.jsonl"
                if not partial:
                    import shutil as _shutil
                    _shutil.copyfile(src_ev, dst_ev)
                else:
                    records: list[dict[str, Any]] = []
                    for line in src_ev.read_text(encoding="utf-8").splitlines():
                        line = line.strip()
                        if not line:
                            continue
                        try:
                            rec = json.loads(line)
                        except ValueError:
                            continue
                        if isinstance(rec, dict):
                            records.append(rec)
                    # 按分支历史里的用户消息逐条对齐，截到分支点所在轮次结束
                    expected_users = [
                        str(h.get("content") or "").strip()
                        for h in out_hist
                        if h.get("role") == "user"
                    ]
                    kept = self._events_prefix(records, expected_users)
                    if kept:
                        dst_ev.write_text(
                            "".join(json.dumps(r, ensure_ascii=False) + "\n" for r in kept),
                            encoding="utf-8",
                        )
        except Exception as e:  # noqa: BLE001
            log.exception("fork session failed")
            await self._broadcast({"type": "error", "data": {"message": f"分支失败: {e}"}})
            return
        self.session = new_sess
        self.session_id = new_sess.session_id
        if self.agent is not None:
            self.agent.session_id = self.session_id
        if self.conversation is not None:
            self.conversation.replace_history(list(hist))
        await self._broadcast({
            "type": "session_resumed",
            "data": {
                "session": self.session_id,
                "history": out_hist,
                "events": self._load_events(self.session_id),
                "forked": True,
            },
        })
        await self._broadcast_state()

    async def _handle_resume_session(self, data: dict[str, Any]) -> None:
        """恢复历史会话：必要时先切到该会话所在的工作目录，再回放消息。"""
        sid = str(data.get("id", "")).strip()
        if not sid or self.session_manager is None:
            await self._broadcast({
                "type": "error", "data": {"message": "会话管理器不可用或会话 ID 为空"}
            })
            return
        req = str(data.get("workdir", "")).strip()
        if req:
            p = Path(req).expanduser()
            try:
                p = p.resolve()
            except OSError:
                p = None
            if p is not None and p.is_dir() and str(p) != self.work_dir:
                self._cancel_running()
                self._drop_empty_current_session()
                self._init_agent(work_dir=str(p))
                # _init_agent 会新建一个空会话，恢复完成后清掉它
                fresh = self.session_id
                if fresh:
                    try:
                        if self.session is not None:
                            self.session.close()
                        self.session_manager.delete(fresh)
                    except Exception:
                        log.debug("drop fresh session failed", exc_info=True)
                    self.session = None
                    self.session_id = ""
        result = self.session_manager.resume(sid)
        if result is None:
            await self._broadcast({"type": "error", "data": {"message": f"会话不存在: {sid}"}})
            return

        self._cancel_running()
        self.session = result.session
        self.session_id = sid
        if self.agent is not None:
            self.agent.session_id = sid
        if self.conversation is not None:
            self.conversation.replace_history(list(result.messages))

        # 把历史消息回放到前端对话区，并带上该会话持久化的原始事件流
        await self._broadcast({
            "type": "session_resumed",
            "data": {
                "session": sid,
                "history": self._messages_to_history(result.messages, result.timestamps),
                "events": self._load_events(sid),
            },
        })
        await self._broadcast_state()

    async def _handle_delete_session(self, data: dict[str, Any]) -> None:
        """删除会话；删的是当前正在使用的会话时，删完自动开一个新会话（前端回到空白新对话页）。"""
        sid = str(data.get("id", "")).strip()
        if not sid or self.session_manager is None:
            await self._broadcast({
                "type": "error", "data": {"message": "会话管理器不可用或会话 ID 为空"}
            })
            return
        is_current = sid == self.session_id
        if is_current:
            self._cancel_running()
            await asyncio.sleep(0.05)  # 让被取消的那轮先把结束事件发完
            if self.session is not None:
                try:
                    self.session.close()
                except Exception:
                    pass
                self.session = None
        mgr = self._manager_for_workdir(data.get("workdir"))
        ok = mgr.delete(sid) if mgr is not None else False
        if not ok:
            await self._broadcast({"type": "error", "data": {"message": "会话删除失败"}})
            return
        if mgr is not None:
            try:
                ev = mgr._sessions_dir / f"{sid}.events.jsonl"
                if ev.exists():
                    ev.unlink()
                sdir = mgr._sessions_dir / sid
                if sdir.is_dir():
                    import shutil as _shutil
                    _shutil.rmtree(sdir, ignore_errors=True)
            except OSError:
                pass
        await self._broadcast({"type": "session_deleted", "data": {"id": sid, "workdir": str(data.get("workdir") or self.work_dir)}})
        if is_current:
            # 当前会话被删掉了：新建一个空会话顶替
            self.session = self.session_manager.create()
            self.session_id = self.session.session_id
            if self.agent is not None:
                self.agent.session_id = self.session_id
            if self.conversation is not None:
                self.conversation.replace_history([])
            await self._broadcast({"type": "session_new", "data": {"session": self.session_id, "workdir": self.work_dir}})
        await self._broadcast_state()

    async def _handle_rename_session(self, data: dict[str, Any]) -> None:
        """手动重命名会话；改名后标记为已命名，不再触发自动总结。"""
        sid = str(data.get("id", "")).strip()
        title = str(data.get("title", "")).strip()
        if not sid or self.session_manager is None:
            await self._broadcast({
                "type": "error", "data": {"message": "会话管理器不可用或会话 ID 为空"}
            })
            return
        if not title:
            await self._broadcast({"type": "error", "data": {"message": "标题不能为空"}})
            return
        mgr = self._manager_for_workdir(data.get("workdir"))
        ok = mgr.rename(sid, title) if mgr is not None else False
        if not ok:
            await self._broadcast({"type": "error", "data": {"message": "会话不存在或重命名失败"}})
            return
        self._titled_sessions.add(sid)
        await self._broadcast({"type": "title_changed", "data": {"id": sid, "title": title}})
        await self._broadcast_state()

    def _manager_for_workdir(self, workdir: Any) -> SessionManager | None:
        """按工作目录取会话管理器；不传或就是当前目录时用现成的 self.session_manager。"""
        wd = str(workdir or "").strip()
        if not wd:
            return self.session_manager
        try:
            resolved = str(Path(wd).expanduser().resolve())
        except OSError:
            return None
        if resolved == self.work_dir:
            return self.session_manager
        if not Path(resolved).is_dir():
            return None
        return SessionManager(resolved)

    # ------------------------------------------------------------------
    # 辅助方法
    # ------------------------------------------------------------------

    def _build_command_list(self) -> list[dict[str, str]]:
        """构建命令列表，推送给前端用于斜杠命令菜单。"""
        result = []
        for cmd in self.command_registry.list_commands():
            result.append({
                "name": cmd.name,
                "description": cmd.description,
                "usage": getattr(cmd, "usage", "") or "",
                "kind": "skill" if cmd.description.endswith(" [skill]") else "command",
            })
        return result

    def _events_file(self, session_id: str) -> Path | None:
        if not session_id or self.session_manager is None:
            return None
        return self.session_manager._sessions_dir / f"{session_id}.events.jsonl"

    def _record_event(self, direction: str, mtype: str, data: Any) -> None:
        """把会话级原始事件追加到 <session>.events.jsonl（重启后还能回看原始事件流）。"""
        if mtype not in _RAW_EVENT_TYPES:
            return
        try:
            path = self._events_file(self.session_id)
            if path is None:
                return
            rec = {"ts": int(time.time() * 1000), "dir": direction, "type": mtype, "data": data}
            with open(path, "a", encoding="utf-8") as f:
                f.write(json.dumps(rec, ensure_ascii=False) + "\n")
        except Exception:
            log.debug("record raw event failed", exc_info=True)

    def _load_events(self, session_id: str, limit: int = 4000) -> list[dict[str, Any]]:
        """读取某个会话持久化的原始事件（取最后 limit 条）。"""
        path = self._events_file(session_id)
        if path is None or not path.exists():
            return []
        out: list[dict[str, Any]] = []
        try:
            for line in path.read_text(encoding="utf-8").splitlines():
                line = line.strip()
                if not line:
                    continue
                try:
                    out.append(json.loads(line))
                except ValueError:
                    continue
        except OSError:
            return []
        return out[-limit:]

    async def _broadcast(self, msg: dict[str, Any]) -> None:
        """向所有已连接的 WebSocket 客户端广播消息。"""
        mtype = msg.get("type", "")
        if mtype in _RAW_EVENT_TYPES:
            self._record_event("in", mtype, msg.get("data"))
        if not self._connections:
            return
        data = json.dumps(msg, ensure_ascii=False)
        # 复制集合避免迭代中修改
        closed = []
        for ws in list(self._connections):
            try:
                await ws.send(data)
            except websockets.ConnectionClosed:
                closed.append(ws)
            except Exception:
                closed.append(ws)
        for ws in closed:
            self._connections.discard(ws)