"""Remote Web UI 状态管理测试：工作区 / 权限模式 / 会话切换。

这些测试不启动真实 WebSocket 服务，只验证 RemoteServer 的状态方法与
消息 handler 的逻辑，避免依赖 LLM 客户端和网络。
"""

from __future__ import annotations

import asyncio
from typing import Any

import pytest

from craftcode.config import ProviderConfig
from craftcode.permissions import PermissionMode
from craftcode.remote import RemoteServer


def _make_server() -> RemoteServer:
    provider = ProviderConfig(
        name="test", protocol="openai", base_url="http://localhost", model="test-model"
    )
    return RemoteServer(providers=[provider], port=0)


class TestMessagesToHistory:
    def test_filters_and_normalizes(self) -> None:
        from craftcode.conversation import Message

        msgs = [
            Message(role="user", content="hello"),
            Message(role="assistant", content="world"),
            Message(role="system", content="ignored"),
            Message(role="assistant", content=""),
            Message(role="assistant", content=[{"text": "part1 "}, {"text": "part2"}]),
            Message(role="user", content="<system-reminder>\nauto memory\n</system-reminder>"),
            Message(role="user", content="Current working directory: E:\\test\nOS: Windows"),
        ]
        history = RemoteServer._messages_to_history(msgs)
        # 同一轮里连续多条 assistant 消息时，只保留最后一条作为回答（中间轮次是
        # 模型的思考/工具轮次文字，回放时由事件流还原进「思考与执行过程」）
        assert history == [
            {"role": "user", "content": "hello"},
            {"role": "assistant", "content": "part1 part2"},
        ]


class TestStateSnapshot:
    def test_snapshot_without_session_manager(self) -> None:
        srv = _make_server()
        snap = srv._state_snapshot()
        assert snap["session"] == ""
        assert snap["mode"] == PermissionMode.DEFAULT.value
        assert snap["sessions"] == []
        assert "cwd" in snap

    def test_snapshot_reflects_mode_and_workdir(self) -> None:
        srv = _make_server()
        srv.work_dir = "E:/workspace"
        srv.permission_mode = PermissionMode.PLAN
        snap = srv._state_snapshot()
        assert snap["cwd"] == "E:/workspace"
        assert snap["mode"] == "plan"


class TestSetMode:
    @pytest.mark.asyncio
    async def test_set_mode_updates_state(self) -> None:
        srv = _make_server()
        sent: list[dict[str, Any]] = []

        async def capture(msg: dict[str, Any]) -> None:
            sent.append(msg)

        srv._broadcast = capture  # type: ignore[method-assign]
        await srv._handle_set_mode({"mode": "acceptEdits"})
        assert srv.permission_mode == PermissionMode.ACCEPT_EDITS
        assert any(m["type"] == "state_changed" for m in sent)

    @pytest.mark.asyncio
    async def test_set_mode_invalid_reports_error(self) -> None:
        srv = _make_server()
        sent: list[dict[str, Any]] = []

        async def capture(msg: dict[str, Any]) -> None:
            sent.append(msg)

        srv._broadcast = capture  # type: ignore[method-assign]
        await srv._handle_set_mode({"mode": "nonsense"})
        assert srv.permission_mode == PermissionMode.DEFAULT
        assert any(m["type"] == "error" for m in sent)


class TestSessionGuards:
    @pytest.mark.asyncio
    async def test_delete_active_session_rejected(self) -> None:
        srv = _make_server()
        srv.session_id = "active-session"
        sent: list[dict[str, Any]] = []

        async def capture(msg: dict[str, Any]) -> None:
            sent.append(msg)

        srv._broadcast = capture  # type: ignore[method-assign]
        await srv._handle_delete_session({"id": "active-session"})
        assert any(m["type"] == "error" for m in sent)

    @pytest.mark.asyncio
    async def test_resume_missing_session_reports_error(self) -> None:
        srv = _make_server()
        sent: list[dict[str, Any]] = []

        async def capture(msg: dict[str, Any]) -> None:
            sent.append(msg)

        srv._broadcast = capture  # type: ignore[method-assign]
        await srv._handle_resume_session({"id": "does-not-exist"})
        assert any(m["type"] == "error" for m in sent)


class TestCancelRunning:
    def test_cancel_sets_event_and_denies_pending(self) -> None:
        srv = _make_server()
        loop = asyncio.new_event_loop()
        try:
            ev = loop.create_future()
            srv._cancel_event = None
            srv._pending_perms["p1"] = ev
            srv._cancel_running()
            assert ev.done() is True
            assert srv._pending_perms == {}
        finally:
            loop.close()
