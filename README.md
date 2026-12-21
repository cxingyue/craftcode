<div align="center">

# CraftCode

**A terminal AI coding assistant — built from scratch, observable by design.**

[![Python](https://img.shields.io/badge/Python-3.11%2B-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![License](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)
[![Stars](https://img.shields.io/github/stars/cxingyue/craftcode?style=social)](https://github.com/cxingyue/craftcode)

</div>

---

## Why CraftCode

Most coding agents are black boxes. CraftCode is built the other way around: every decision the agent makes — a tool call, a permission check, a reasoning step, a token count — is emitted as a structured event and streamed to a browser console in real time. You don't just talk to the agent, you **watch it think and work**.

It is a clean-room implementation of the core machinery behind modern terminal coding agents, written to be read, modified, and understood.

## Highlights

| Capability | What it does |
| :--- | :--- |
| **Agent Loop** | Streaming LLM output, tool-call parsing, parallel tool execution, retry & recovery, session persistence |
| **Tool System** | File read/write/edit, Bash, Grep/Glob, diff, task & team tools — all behind one registry |
| **Layered Permissions** | Rule matching → dangerous-command detection → mode policy → interactive approval → sandbox execution |
| **MCP Ecosystem** | stdio / HTTP / WebSocket transport, on-demand tool loading to keep context lean |
| **Context & Memory** | Automatic compaction, cross-session memory extraction, recall and consolidation |
| **Skills & Hooks** | Reusable `SKILL.md` packages and lifecycle hooks for automation |
| **Subagents & Teams** | Task delegation, team coordination, shared task lists and mailbox messaging |
| **Git Worktree** | Isolated parallel development across independent worktrees |
| **Live Web Console** | Browser UI that visualizes every internal event as it happens |

## Architecture

```mermaid
flowchart TB
    User["User<br/>(Terminal / Web)"]

    subgraph Core["CraftCode Core"]
        Loop["Agent Loop<br/>stream → parse → execute → repeat"]
        Client["LLM Client<br/>Anthropic / OpenAI / Compatible"]
        Conv["Conversation & Context<br/>compaction · persistence"]
    end

    subgraph Cap["Capabilities"]
        Tools["Tools<br/>registry · 13 modules"]
        Perm["Permissions<br/>5-layer defense"]
        Mem["Memory<br/>extract · recall"]
        MCP["MCP<br/>stdio / HTTP / WS"]
        Teams["Subagents · Teams · Worktree"]
        Skills["Skills · Hooks"]
    end

    Events["Event Stream<br/>tool_use · permission_request · usage"]
    UI["Browser Console<br/>live visualization"]

    User --> Loop
    Loop <--> Client
    Loop <--> Conv
    Loop --> Tools
    Loop --> Perm
    Loop --> Mem
    Loop --> MCP
    Loop --> Teams
    Loop --> Skills
    Loop --> Events
    Events --> UI
```

## What it looks like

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

Every tool call, permission prompt, and token count is a visible event — the terminal UI and the browser console show the same stream.

## Quick Start

### Requirements

- Python **3.11+**
- An LLM provider using the Anthropic or OpenAI protocol (or any OpenAI-compatible gateway)

### Install

```bash
git clone https://github.com/cxingyue/craftcode.git
cd craftcode
python -m pip install -e .
```

### Configure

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

> `.craftcode/config.yaml` is git-ignored. Never commit real credentials.

### Run

```bash
# Terminal UI
python -m craftcode

# Browser console with live event visualization
python -m craftcode --remote --workdir /path/to/your/workspace
# open http://localhost:18888
```

`--workdir` sets the agent's workspace (where it may read/write files). It defaults to the current directory. The agent is sandboxed to this directory — on Windows the launcher uses a dedicated `craftcode-workspace` folder so your project code and personal files stay untouched.

The web console renders each internal event as an expandable card — tool arguments and results, permission dialogs you can approve or deny, thinking blocks, and a filterable raw event log with latency and token metrics. It also provides:

- **Workspace switcher** — click the working-directory label to change where the agent operates; the path sandbox moves with it.
- **Access modes** — default (ask before writes/commands), accept edits (auto-approve file writes), plan (read-only), and full access (all allowed, use with care).
- **Persistent sessions** — conversations are saved to `.craftcode/sessions/`; the sidebar lists past sessions and lets you resume or delete them.
- **Stop button** — interrupt a running task at any time.

Markdown in assistant replies (headings, bold, lists, code blocks, tables) is rendered natively.

## Project Layout

```
craftcode/
├── tools/          tool implementations & registry
├── commands/       slash command framework & handlers
├── teams/          multi-agent coordination & mailbox
├── agents/         subagent loader & task management
├── worktree/       git worktree isolation
├── skills/         skill loading & execution
├── permissions/    layered permission checks
├── memory/         cross-session memory
├── mcp/            MCP client & tool adapters
├── hooks/          lifecycle hooks
├── sandbox/        bubblewrap / seatbelt sandboxes
├── agent.py        agent loop & event types
├── client.py       LLM clients (Anthropic / OpenAI / compatible)
├── remote.py       WebSocket bridge for the web console
└── app.py          Textual terminal UI
tests/              pytest suite
.craftcode/         config template & built-in skills
```

## Tests

```bash
python -m pytest -q
```

## Boundaries

This is a personal engineering project for learning and demonstration, not a production service. It focuses on the agent loop, tool orchestration, context/memory management, and observability. It does not ship a web backend, user accounts, billing, or a hosted API.

## Security

- API keys stay in `.craftcode/config.yaml`, which is git-ignored — never commit real credentials.
- File and shell tools run behind a path sandbox; writes outside the workspace are blocked or require approval.
- Dangerous commands (recursive force-delete, disk formatting, piping remote scripts to a shell) are rejected before execution.
- Four permission modes are available, from asking on every write to full access. Use full access only in a disposable workspace.

## License

MIT — see [LICENSE](LICENSE).

<div align="center">

Built from scratch by **陈星月 (cxingyue)**

</div>
