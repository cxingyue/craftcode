from __future__ import annotations

import os
import re
from dataclasses import dataclass, field
from pathlib import Path

import yaml

from .validator import (
    ConfigError,
    DEFAULT_CONTEXT_WINDOW,
    VALID_PERMISSION_MODES,
    VALID_PROTOCOLS,
    VALID_TEAMMATE_MODES,
    lookup_model_context_window,
    validate_config_structure,
    validate_mcp_servers,
    validate_providers,
)


_ENV_KEY_MAP = {
    "anthropic": "ANTHROPIC_API_KEY",
    "openai": "OPENAI_API_KEY",
    "openai-compat": "OPENAI_API_KEY",
}

_ENV_VAR_RE = re.compile(r"\$\{([^}]+)\}")


@dataclass
class ProviderConfig:
    name: str
    protocol: str
    base_url: str
    model: str
    api_key: str = ""
    thinking: bool = False
    # 0 表示"未设置" — get_context_window() 通过四层 fallback 解析真实窗口大小。
    # 正数表示配置文件里显式指定的覆盖值。
    context_window: int = 0
    max_output_tokens: int = 0
    # 该 provider 下可选的模型列表（界面「获取可用模型」勾选后保存）；model 为当前选中的那个。
    # 为空时视为只有 model 一个模型。
    models: list[str] = field(default_factory=list)
    # 运行时 cache，存放从 provider 的 /v1/models 端点自动拉取的 context window
    # （get_context_window 的第 2 层）。通过 set_fetched_context_window() 写入一次；
    # 0 表示"尚未拉取"。不会持久化。
    _fetched_context_window: int = field(default=0, repr=False)

    def resolve_api_key(self) -> str:
        if self.api_key:
            return self.api_key
        env_var = _ENV_KEY_MAP.get(self.protocol, "")
        return os.environ.get(env_var, "")

    def env_key_var(self) -> str:
        """该协议兜底读取的环境变量名（如 ANTHROPIC_API_KEY）。"""
        return _ENV_KEY_MAP.get(self.protocol, "")

    def set_fetched_context_window(self, window: int) -> None:
        """记录从 provider 自动拉取到的 context window（第 2 层）。

        非正数会被忽略，这样一次失败的拉取就不会污染 cache。在解析
        context window 时，每个 provider 只会调用一次。
        """
        if window > 0:
            self._fetched_context_window = window

    def get_context_window(self) -> int:
        """通过四层 fallback 解析模型的 context window，按优先级从高到低：

          1. 配置文件提供的 context_window（> 0）——显式覆盖，永远优先。
          2. 从 provider 的 /v1/models 端点自动拉取并通过 set_fetched_context_window
             缓存的值（只有 anthropic 协议的 provider 才会设置它；拉取失败或缺失时
             保持为 0 并跳过）。
          3. 内置的「模型名 -> window」映射表（按子串匹配）。
          4. 保守的默认值（claude -> 200000，其他 -> 128000）。
        """
        if self.context_window > 0:
            return self.context_window
        if self._fetched_context_window > 0:
            return self._fetched_context_window
        window = lookup_model_context_window(self.model)
        if window > 0:
            return window
        if "claude" in self.model.lower():
            return DEFAULT_CONTEXT_WINDOW
        return 128_000

    def get_max_output_tokens(self) -> int:
        if self.max_output_tokens > 0:
            return self.max_output_tokens
        if self.thinking:
            return 64000
        return 8192


def resolve_env_vars(value: str) -> str:
    return _ENV_VAR_RE.sub(lambda m: os.environ.get(m.group(1), m.group(0)), value)


def build_child_env(declared_env: dict[str, str] | None) -> dict[str, str]:
    env: dict[str, str] = {}
    path = os.environ.get("PATH", "")
    if path:
        env["PATH"] = path
    for key, value in (declared_env or {}).items():
        env[key] = resolve_env_vars(value)
    return env


@dataclass
class MCPServerConfig:
    name: str
    command: str | None = None
    args: list[str] = field(default_factory=list)
    url: str | None = None
    headers: dict[str, str] = field(default_factory=dict)
    env: dict[str, str] = field(default_factory=dict)


    @property
    def is_stdio(self) -> bool:
        return self.command is not None


@dataclass
class WorktreeConfig:
    symlink_directories: list[str] = field(default_factory=lambda: ["node_modules", ".venv", "vendor"])
    stale_cleanup_interval: int = 3600
    stale_cutoff_hours: int = 24


@dataclass
class SandboxAppConfig:
    """沙箱相关的配置项。"""
    enabled: bool = False         # 是否启用 OS 级沙箱
    auto_allow: bool = False      # 是否自动放行命令（沙箱兜底）
    network_enabled: bool = False  # 沙箱内是否允许网络访问


@dataclass
class AppConfig:
    providers: list[ProviderConfig]
    permission_mode: str = "default"
    mcp_servers: list[MCPServerConfig] = field(default_factory=list)
    raw_hooks: list[dict] = field(default_factory=list)
    enable_fork: bool = True
    enable_verification_agent: bool = False
    worktree: WorktreeConfig = field(default_factory=WorktreeConfig)
    teammate_mode: str = ""
    enable_coordinator_mode: bool = False
    sandbox: SandboxAppConfig = field(default_factory=SandboxAppConfig)
    # 当前选中的 provider 名称（来自界面保存的 ~/.craftcode/providers.yaml；为空则用第一个）
    active_provider: str = ""


def _load_single_file(path: Path) -> AppConfig:
    try:
        raw = yaml.safe_load(path.read_text(encoding="utf-8"))
    except yaml.YAMLError as e:
        raise ConfigError(f"Failed to parse config {path}: {e}") from e

    validated = validate_config_structure(raw)

    providers = [
        ProviderConfig(
            name=p["name"],
            protocol=p["protocol"],
            base_url=p["base_url"],
            model=p["model"],
            api_key=p["api_key"],
            thinking=p["thinking"],
            context_window=p["context_window"],
            max_output_tokens=p["max_output_tokens"],
            models=normalize_model_list(p.get("models"), p["model"]),
        )
        for p in validated["providers"]
    ]

    mcp_servers = [
        MCPServerConfig(
            name=s["name"],
            command=s["command"],
            args=s["args"],
            url=s["url"],
            headers=s["headers"],
            env=s["env"],
        )
        for s in validated["mcp_servers"]
    ]

    wt = validated["worktree"]
    worktree_cfg = WorktreeConfig(
        symlink_directories=wt["symlink_directories"],
        stale_cleanup_interval=wt["stale_cleanup_interval"],
        stale_cutoff_hours=wt["stale_cutoff_hours"],
    )

    sb = validated["sandbox"]
    sandbox_cfg = SandboxAppConfig(
        enabled=sb["enabled"],
        auto_allow=sb["auto_allow"],
        network_enabled=sb["network_enabled"],
    )

    return AppConfig(
        providers=providers,
        permission_mode=validated["permission_mode"],
        mcp_servers=mcp_servers,
        raw_hooks=validated["hooks"],
        enable_fork=validated["enable_fork"],
        enable_verification_agent=validated["enable_verification_agent"],
        worktree=worktree_cfg,
        teammate_mode=validated["teammate_mode"],
        enable_coordinator_mode=validated["enable_coordinator_mode"],
        sandbox=sandbox_cfg,
    )


def _merge_config(base: AppConfig, override: AppConfig) -> AppConfig:
    if override.providers:
        base.providers = override.providers
    if override.permission_mode != "default":
        base.permission_mode = override.permission_mode

    if override.mcp_servers:
        by_name = {s.name: i for i, s in enumerate(base.mcp_servers)}
        for s in override.mcp_servers:
            if s.name in by_name:
                base.mcp_servers[by_name[s.name]] = s
            else:
                base.mcp_servers.append(s)
                by_name[s.name] = len(base.mcp_servers) - 1

    base.raw_hooks.extend(override.raw_hooks)
    # enable_fork 默认开着，所以这里不能用「非零即覆盖」那套写法，
    # 否则配置里写 false 会被当成没写，永远关不掉。
    base.enable_fork = override.enable_fork
    if override.enable_verification_agent:
        base.enable_verification_agent = True
    if override.teammate_mode:
        base.teammate_mode = override.teammate_mode
    if override.enable_coordinator_mode:
        base.enable_coordinator_mode = True
    # 沙箱配置：后层覆盖前层（任一字段为非默认值即覆盖）
    if override.sandbox.enabled:
        base.sandbox.enabled = True
    if override.sandbox.auto_allow:
        base.sandbox.auto_allow = True
    if override.sandbox.network_enabled:
        base.sandbox.network_enabled = True
    return base


def load_config(path: Path | None = None) -> AppConfig:
    if path is not None:
        if not path.exists():
            raise ConfigError(f"Config file not found: {path}")
        return _load_single_file(path)

    cwd = Path.cwd()
    home = Path.home()
    candidates = [
        home / ".craftcode" / "config.yaml",
        cwd / ".craftcode" / "config.yaml",
        cwd / ".craftcode" / "config.local.yaml",
    ]

    merged: AppConfig | None = None
    for p in candidates:
        if not p.exists():
            continue
        layer = _load_single_file(p)
        if merged is None:
            merged = layer
        else:
            merged = _merge_config(merged, layer)

    if merged is None:
        raise ConfigError(
            "No config file found. Expected .craftcode/config.yaml "
            "in project or ~/.craftcode/config.yaml"
        )

    # 界面（设置 → 模型与 API）保存的配置优先：存在且非空时覆盖 yaml 里的 providers，
    # 这样界面上可以增删改任意 provider（包括 config.yaml 里原有的），又不会改写
    # 用户手写的 config.yaml（保留注释与其它段落）。
    store_providers, store_active = load_provider_store()
    if store_providers:
        merged.providers = store_providers
    if store_active:
        merged.active_provider = store_active
    # 界面「权限与安全」保存的设置同样优先于 config.yaml
    settings = load_settings_store()
    if settings.get("permission_mode"):
        merged.permission_mode = settings["permission_mode"]
    sb = settings.get("sandbox")
    if sb:
        merged.sandbox = SandboxAppConfig(
            enabled=sb["enabled"],
            auto_allow=sb["auto_allow"],
            network_enabled=sb["network_enabled"],
        )
    # 界面「MCP 服务器」保存的列表同样优先于 config.yaml（文件存在即由界面接管，哪怕列表为空）
    if mcp_store_path().exists():
        merged.mcp_servers = load_mcp_store()
    return merged


# ---------------------------------------------------------------------------
# 界面管理的 provider 存储（~/.craftcode/providers.yaml）
# ---------------------------------------------------------------------------

def providers_store_path() -> Path:
    return Path.home() / ".craftcode" / "providers.yaml"


def normalize_model_list(models: object, current: str) -> list[str]:
    """规范化模型列表：去空、去重保序，并保证当前模型在列表里（为空则只含当前模型）。"""
    out: list[str] = []
    if isinstance(models, (list, tuple)):
        for m in models:
            if isinstance(m, str):
                s = m.strip()
                if s and s not in out:
                    out.append(s)
    cur = (current or "").strip()
    if cur and cur not in out:
        out.insert(0, cur)
    return out


def _provider_to_store_dict(p: ProviderConfig) -> dict:
    d: dict = {
        "name": p.name,
        "protocol": p.protocol,
        "base_url": p.base_url,
        "model": p.model,
    }
    if p.api_key:
        d["api_key"] = p.api_key
    if p.thinking:
        d["thinking"] = True
    if p.context_window:
        d["context_window"] = p.context_window
    if p.max_output_tokens:
        d["max_output_tokens"] = p.max_output_tokens
    if p.models:
        d["models"] = normalize_model_list(p.models, p.model)
    return d


def load_provider_store(path: Path | None = None) -> tuple[list[ProviderConfig], str]:
    """读取界面保存的 provider 列表与当前选中项；文件不存在或损坏时返回 ([], "")。"""
    p = path or providers_store_path()
    if not p.exists():
        return [], ""
    try:
        raw = yaml.safe_load(p.read_text(encoding="utf-8"))
    except (OSError, yaml.YAMLError):
        return [], ""
    if isinstance(raw, list):
        entries, active = raw, ""
    elif isinstance(raw, dict):
        entries, active = raw.get("providers"), raw.get("active", "")
    else:
        return [], ""
    if not isinstance(entries, list) or not entries:
        return [], ""
    try:
        validated = validate_providers(entries)
    except ConfigError:
        return [], ""
    providers = [
        ProviderConfig(
            name=x["name"],
            protocol=x["protocol"],
            base_url=x["base_url"],
            model=x["model"],
            api_key=x["api_key"],
            thinking=x["thinking"],
            context_window=x["context_window"],
            max_output_tokens=x["max_output_tokens"],
            models=normalize_model_list(x.get("models"), x["model"]),
        )
        for x in validated
    ]
    active_name = str(active) if isinstance(active, str) else ""
    if active_name and not any(x.name == active_name for x in providers):
        active_name = ""
    return providers, active_name


def save_provider_store(
    providers: list[ProviderConfig],
    active: str = "",
    path: Path | None = None,
) -> Path:
    """把 provider 列表与当前选中项写入 ~/.craftcode/providers.yaml（原子写，权限 600）。"""
    p = path or providers_store_path()
    p.parent.mkdir(parents=True, exist_ok=True)
    data: dict = {"providers": [_provider_to_store_dict(x) for x in providers]}
    if active:
        data["active"] = active
    tmp = p.with_name(p.name + ".tmp")
    tmp.write_text(
        yaml.safe_dump(data, allow_unicode=True, sort_keys=False),
        encoding="utf-8",
    )
    os.replace(tmp, p)
    try:
        os.chmod(p, 0o600)
    except OSError:
        pass
    return p

# ---------------------------------------------------------------------------
# 界面管理的通用设置（~/.craftcode/settings.yaml）：默认访问模式 / 沙箱
# ---------------------------------------------------------------------------

def settings_store_path() -> Path:
    return Path.home() / ".craftcode" / "settings.yaml"


def load_settings_store(path: Path | None = None) -> dict:
    """读取界面保存的通用设置；文件不存在或损坏返回 {}。"""
    p = path or settings_store_path()
    if not p.exists():
        return {}
    try:
        raw = yaml.safe_load(p.read_text(encoding="utf-8"))
    except (OSError, yaml.YAMLError):
        return {}
    if not isinstance(raw, dict):
        return {}
    out: dict = {}
    mode = raw.get("permission_mode")
    if isinstance(mode, str) and mode in VALID_PERMISSION_MODES:
        out["permission_mode"] = mode
    sb = raw.get("sandbox")
    if isinstance(sb, dict):
        out["sandbox"] = {
            "enabled": bool(sb.get("enabled", False)),
            "auto_allow": bool(sb.get("auto_allow", False)),
            "network_enabled": bool(sb.get("network_enabled", False)),
        }
    return out


def save_settings_store(
    permission_mode: str,
    sandbox: SandboxAppConfig,
    path: Path | None = None,
) -> Path:
    """把默认访问模式与沙箱设置写入 ~/.craftcode/settings.yaml（原子写，权限 600）。"""
    p = path or settings_store_path()
    p.parent.mkdir(parents=True, exist_ok=True)
    data = {
        "permission_mode": permission_mode,
        "sandbox": {
            "enabled": bool(sandbox.enabled),
            "auto_allow": bool(sandbox.auto_allow),
            "network_enabled": bool(sandbox.network_enabled),
        },
    }
    tmp = p.with_name(p.name + ".tmp")
    tmp.write_text(yaml.safe_dump(data, allow_unicode=True, sort_keys=False), encoding="utf-8")
    os.replace(tmp, p)
    try:
        os.chmod(p, 0o600)
    except OSError:
        pass
    return p


# ---------------------------------------------------------------------------
# 界面管理的 MCP 服务器存储（~/.craftcode/mcp_servers.yaml）
# ---------------------------------------------------------------------------

def mcp_store_path() -> Path:
    return Path.home() / ".craftcode" / "mcp_servers.yaml"


def _mcp_to_store_dict(s: MCPServerConfig) -> dict:
    d: dict = {"name": s.name}
    if s.command is not None:
        d["command"] = s.command
        if s.args:
            d["args"] = list(s.args)
    if s.url is not None:
        d["url"] = s.url
        if s.headers:
            d["headers"] = dict(s.headers)
    if s.env:
        d["env"] = dict(s.env)
    return d


def load_mcp_store(path: Path | None = None) -> list[MCPServerConfig]:
    """读取界面保存的 MCP 服务器列表；文件不存在或损坏返回 []。"""
    p = path or mcp_store_path()
    if not p.exists():
        return []
    try:
        raw = yaml.safe_load(p.read_text(encoding="utf-8"))
    except (OSError, yaml.YAMLError):
        return []
    entries = raw.get("servers") if isinstance(raw, dict) else raw
    if not isinstance(entries, list) or not entries:
        return []
    try:
        validated = validate_mcp_servers(entries)
    except ConfigError:
        return []
    return [
        MCPServerConfig(
            name=s["name"],
            command=s["command"],
            args=list(s["args"] or []),
            url=s["url"],
            headers=dict(s["headers"] or {}),
            env=dict(s["env"] or {}),
        )
        for s in validated
    ]


def save_mcp_store(servers: list[MCPServerConfig], path: Path | None = None) -> Path:
    """把 MCP 服务器列表写入 ~/.craftcode/mcp_servers.yaml（原子写，权限 600）。"""
    p = path or mcp_store_path()
    p.parent.mkdir(parents=True, exist_ok=True)
    data = {"servers": [_mcp_to_store_dict(s) for s in servers]}
    tmp = p.with_name(p.name + ".tmp")
    tmp.write_text(yaml.safe_dump(data, allow_unicode=True, sort_keys=False), encoding="utf-8")
    os.replace(tmp, p)
    try:
        os.chmod(p, 0o600)
    except OSError:
        pass
    return p


# ---------------------------------------------------------------------------
# 界面管理的技能设置（~/.craftcode/skill_settings.yaml）：禁用列表
# ---------------------------------------------------------------------------

def skill_settings_path() -> Path:
    return Path.home() / ".craftcode" / "skill_settings.yaml"


def load_skill_settings(path: Path | None = None) -> dict:
    """读取技能设置；返回 {"disabled": [name, ...]}，文件不存在返回空结构。"""
    p = path or skill_settings_path()
    if not p.exists():
        return {"disabled": []}
    try:
        raw = yaml.safe_load(p.read_text(encoding="utf-8"))
    except (OSError, yaml.YAMLError):
        return {"disabled": []}
    if not isinstance(raw, dict):
        return {"disabled": []}
    disabled = raw.get("disabled", [])
    if not isinstance(disabled, list):
        disabled = []
    return {"disabled": [str(x) for x in disabled if isinstance(x, str) and x.strip()]}


def save_skill_settings(disabled: list[str], path: Path | None = None) -> Path:
    p = path or skill_settings_path()
    p.parent.mkdir(parents=True, exist_ok=True)
    data = {"disabled": list(dict.fromkeys(disabled))}
    tmp = p.with_name(p.name + ".tmp")
    tmp.write_text(yaml.safe_dump(data, allow_unicode=True, sort_keys=False), encoding="utf-8")
    os.replace(tmp, p)
    try:
        os.chmod(p, 0o600)
    except OSError:
        pass
    return p
