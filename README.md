<div align="center">

# CraftCode

**从零实现的终端 AI 编程助手 —— 每一步都可见。**

[![Python](https://img.shields.io/badge/Python-3.11%2B-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![License](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)
[![Stars](https://img.shields.io/github/stars/cxingyue/craftcode?style=social)](https://github.com/cxingyue/craftcode)

</div>

---

## 为什么做 CraftCode

大多数编程 Agent 是黑盒：你只看到最终答案，看不到它做了什么决定。CraftCode 反过来设计——Agent 的每一次工具调用、每一次权限检查、每一步推理、每一个 token 计数，都会作为结构化事件实时推送到浏览器控制台。你不只是在跟 Agent 对话，而是**看着它思考和干活**。

这是对现代终端编程 Agent 核心机制的干净实现，代码以"可读、可改、可懂"为目标，而不是堆砌功能。

## 能力一览

| 能力 | 说明 |
| :--- | :--- |
| **Agent 主循环** | 流式输出、工具调用解析、并行执行、重试与恢复、会话持久化 |
| **工具系统** | 文件读写改、Bash、Grep/Glob、diff、任务与团队工具，统一注册表管理 |
| **五层权限** | 规则匹配 → 危险命令检测 → 模式策略 → 交互确认 → 沙箱执行 |
| **MCP 生态** | stdio / HTTP / WebSocket 三种传输，按需加载工具以压缩上下文 |
| **上下文与记忆** | 自动压缩、跨会话记忆提取、按需召回与定期整理 |
| **技能与钩子** | 可复用的 `SKILL.md` 技能包与生命周期钩子 |
| **子代理与团队** | 任务委派、团队协同、共享任务列表与信箱通信 |
| **Git Worktree** | 独立 worktree 中的并行隔离开发 |
| **实时 Web 控制台** | 对话 / 轨迹 / 原始事件流三视图；过程时间线、文件变更卡片与 diff 侧栏 |
| **多 API 与模型切换** | 多 provider 管理、测试连接、自动获取可用模型、按 provider 分组切换模型 |
| **设置中心** | 模型与 API、权限与安全（规则 / 沙箱）、MCP 服务器、数据管理、技能管理 |
| **技能系统** | 项目级 / 用户级 `SKILL.md`、GitHub / skills.sh 链接安装、`/<skill>` 命令、启用 / 禁用 |
| **过程与回答分离** | 思考 / 过程说明 / 最终回答分类清洗，实时流与历史回放一致 |

## 架构

CraftCode 分为七层：两种入口共享同一个 Agent 主循环；主循环协调协议适配、上下文记忆与能力模块；所有工具调用经过权限与沙箱；全过程以事件流输出，终端与浏览器双端可视化。

```mermaid
flowchart TB
    %% ===== 入口层 =====
    subgraph ENTRY["① 入口层 · 两种界面共享同一内核"]
        direction LR
        CLI["终端界面<br/>app.py · Textual"]
        WEB["浏览器控制台<br/>remote.py · WebSocket"]
    end

    %% ===== 核心循环 =====
    subgraph CORE["② 核心编排 · agent.py"]
        direction LR
        LOOP["Agent 主循环<br/>流式输出 → 工具解析 → 执行 → 重试/回退"]
        EVENTS["事件归一<br/>StreamText · ToolUse · Usage · TurnComplete"]
    end

    %% ===== 协议层 =====
    subgraph PROTO["③ 协议适配 · client.py"]
        direction LR
        PA["Anthropic<br/>Messages"]
        PB["OpenAI<br/>Responses"]
        PC["OpenAI<br/>Completions"]
    end

    %% ===== 上下文与记忆 =====
    subgraph CTX["④ 上下文与记忆 · 让长任务跑得动"]
        direction LR
        CONV["对话管理<br/>conversation.py"]
        COMPACT["上下文压缩<br/>context/manager.py"]
        MEM["分层记忆<br/>memory/ · 提取/召回/整理"]
        REWIND["回退检查点<br/>rewind.py · filehistory/"]
    end

    %% ===== 能力层 =====
    subgraph CAP["⑤ 能力模块 · 统一工具注册"]
        direction LR
        TOOLS["工具系统<br/>tools/ · 统一注册表"]
        PERM["五层权限<br/>permissions/"]
        MCP["MCP 接入<br/>mcp/ · stdio/HTTP/WS"]
        SKILLS["技能与钩子<br/>skills/ · hooks/"]
        TEAMS["多代理协同<br/>teams/ · agents/ · worktree/"]
    end

    %% ===== 执行隔离 =====
    subgraph SAFE["⑥ 执行隔离 · 默认不越界"]
        SANDBOX["路径沙箱 sandbox/<br/>工作区外读写拦截 + 危险命令检测"]
    end

    %% ===== 可观测 =====
    subgraph OBS["⑦ 可观测输出 · 每一步都是事件"]
        STREAM["结构化事件流<br/>tool_use · permission_request · thinking · token"]
        VIEW["终端 / 浏览器 双端实时可视化"]
    end

    %% ===== 数据流 =====
    CLI --> LOOP
    WEB --> LOOP
    LOOP <--> PROTO
    LOOP <--> CTX
    LOOP --> CAP
    CAP --> SANDBOX
    LOOP --> EVENTS
    EVENTS --> STREAM
    STREAM --> VIEW
    VIEW -.实时回传.-> WEB

    classDef entry fill:#e8f0fe,stroke:#4285f4,color:#1a1a1a
    classDef core fill:#fce8e6,stroke:#ea4335,color:#1a1a1a
    classDef ctx fill:#e6f4ea,stroke:#34a853,color:#1a1a1a
    classDef safe fill:#fef7e0,stroke:#fbbc04,color:#1a1a1a
    class CLI,WEB entry
    class LOOP,EVENTS core
    class CONV,COMPACT,MEM,REWIND ctx
    class SANDBOX safe
```

## 运行效果

```text
$ python -m craftcode
> 读一下 config.py，改成从环境变量取 key

✦ thinking  解析 config.py 结构
├─ tool_use      ReadFile  craftcode/config.py
├─ permission    WriteFile craftcode/config.py  [allow]
└─ tool_result   Successfully wrote to craftcode/config.py

▸ 已改好：base_url 与 api_key 现在都走环境变量，缺失时给出明确报错。
  12 turns · 3 tools · 4.2s
```

每一次工具调用、权限确认和 token 计数都是可见事件——终端界面和浏览器控制台展示的是同一条事件流。

## 界面预览

<table>
<tr>
<td width="50%"><img src="docs/screenshots/web-home.png" alt="新对话：工作区选择与空状态引导"></td>
<td width="50%"><img src="docs/screenshots/web-chat-bugfix.png" alt="对话：过程折叠、回答与已编辑文件卡片"></td>
</tr>
<tr>
<td align="center"><sub>新对话：工作目录选择、空状态引导</sub></td>
<td align="center"><sub>对话：思考与执行过程折叠、回答正文、已编辑文件卡片</sub></td>
</tr>
<tr>
<td width="50%"><img src="docs/screenshots/web-trajectory.png" alt="轨迹视图：时间线、结构化行与工具详情"></td>
<td width="50%"><img src="docs/screenshots/web-raw-events.png" alt="原始事件流：按轮分组与事件筛选"></td>
</tr>
<tr>
<td align="center"><sub>轨迹：时长时间线、用户 / 上下文 / 助手 / 工具结构化行、详情面板</sub></td>
<td align="center"><sub>原始事件流：按轮分组、类型筛选、JSON 展开</sub></td>
</tr>
</table>

## 快速开始

### 环境要求

- Python **3.11+**
- 一个 Anthropic 或 OpenAI 协议的 LLM 服务（或任意 OpenAI 兼容网关）

### 安装

```bash
git clone https://github.com/cxingyue/craftcode.git
cd craftcode
python -m pip install -e .
```

### 配置

```bash
cp .craftcode/config.yaml.example .craftcode/config.yaml
```

```yaml
providers:
  - name: my-provider
    protocol: openai          # anthropic | openai | openai-compat
    base_url: https://your-provider.example.com/v1
    api_key: "your-api-key"
    model: your-model-name
    thinking: false

permission_mode: default
mcp_servers: []
```

> `.craftcode/config.yaml` 已被 git 忽略，切勿提交真实密钥。

### 运行

```bash
# 终端界面
python -m craftcode

# 浏览器控制台（实时事件可视化）
python -m craftcode --remote --workdir /path/to/your/workspace
# 打开 http://localhost:18888
```

`--workdir` 指定 Agent 的工作区（允许读写文件的范围），默认是当前目录。Agent 被沙箱限制在该目录内——Windows 上的启动器使用独立的 `craftcode-workspace` 目录，避免碰到你的项目代码和个人文件。

Web 控制台把每个内部事件渲染成可展开的卡片——工具参数与结果、可批准或拒绝的权限对话框、思考块，以及可筛选的原始事件日志（含耗时和 token 指标）。此外还提供：

- **对话 / 轨迹 / 原始事件流** —— 对话页按轮展示「已完成，用时 X 秒」状态头、可折叠的思考与执行过程（工具步骤按类型分组）和最终回答；轨迹页以时长时间线 + 结构化行（用户 / 上下文 / 助手 / 工具 / 系统）呈现全过程，点击任意行查看详情（参数、结果、请求计时、Token 等）；原始事件流保留逐条事件与 JSON 供调试。
- **过程与回答分离** —— 后端统一把模型输出拆分为思考、过程说明与最终回答，避免内部独白混入回答；切换会话回放时过程块与回答保持一致。
- **文件变更卡片与 diff 侧栏** —— 一轮结束时汇总已编辑文件，点击文件在可调宽的侧栏查看逐行 diff。
- **多 API 与模型切换** —— 在设置中管理多个 provider（名称 / 协议 / Base URL / Key），测试连接并自动获取可用模型；输入框右下角按 provider 分组切换模型。
- **设置中心** —— 模型与 API、权限与安全（默认模式、规则增删、沙箱）、MCP 服务器（增删改 / 测试连接 / 热重载）、数据管理（清理空会话与旧会话、清空文件历史、导出 Markdown）、技能管理。
- **技能管理** —— 支持项目级 / 用户级 `SKILL.md`，可在设置页新建、从 GitHub / skills.sh 链接安装、启用禁用，也可以在对话里直接把技能链接发给 Agent 安装；注册为 `/<skill>` 斜杠命令。
- **工作区与会话** —— 工作目录分组、可拖动侧栏、相对时间、会话重命名 / 分支 / 删除、工作目录选择与新建。
- **访问模式与权限确认** —— 默认（写文件和执行命令前询问）、接受编辑、计划模式、完全访问；权限确认条固定在输入框上方，支持允许 / 始终允许 / 拒绝。
- **会话持久化与停止按钮** —— 对话保存在 `.craftcode/sessions/`，随时中断正在运行的任务。

助手回复中的 Markdown（标题、加粗、列表、代码块、表格）会被原生渲染。

## 目录结构

```
craftcode/
├── tools/          # 工具实现与注册表
├── commands/       # 斜杠命令框架与处理器
├── teams/          # 多代理协同与信箱
├── agents/         # 子代理加载与任务管理
├── worktree/       # Git worktree 隔离
├── skills/         # 技能加载与执行
├── permissions/    # 五层权限检查
├── memory/         # 跨会话记忆
├── mcp/            # MCP 客户端与工具适配
├── hooks/          # 生命周期钩子
├── sandbox/        # bubblewrap / seatbelt 沙箱
├── context/        # 上下文压缩
├── filehistory/    # 回退检查点
├── agent.py        # Agent 主循环与事件类型
├── answer_split.py # 思考 / 过程说明 / 最终回答分类
├── client.py       # LLM 客户端（Anthropic / OpenAI / 兼容）
├── remote.py       # Web 控制台的 WebSocket 桥接
└── app.py          # Textual 终端界面
docs/screenshots/   # Web 控制台界面截图
tests/              # pytest 测试套件
.craftcode/         # 配置模板与内置技能
```

## 测试

```bash
python -m pytest -q
```

## 边界

这是一个用于学习和展示的个人工程项目，不是生产服务。它聚焦于 Agent 主循环、工具编排、上下文与记忆管理，以及可观测性；不包含 Web 后端、用户账户、计费或托管 API。

## 安全

- API 密钥保存在 `.craftcode/config.yaml`，该文件已被 git 忽略——切勿提交真实凭据。
- 文件与 Shell 工具运行在路径沙箱之后；工作区外的写入会被拦截或需要确认。
- 危险命令（递归强制删除、磁盘格式化、把远程脚本管道给 Shell）在执行前会被拒绝。
- 提供四种权限模式，从每次写入都询问到完全访问；完全访问请只在一次性工作区中使用。

## 许可证

MIT —— 见 [LICENSE](LICENSE)。

<div align="center">

由 **陈星月 (cxingyue)** 从零构建

</div>
