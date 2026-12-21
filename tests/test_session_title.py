"""会话标题测试：注入消息过滤、真实消息取标题、重命名、自动命名触发判断。"""

from __future__ import annotations

from craftcode.conversation import Message
from craftcode.memory.session import (
    SessionManager,
    is_context_message,
)
from craftcode.remote import RemoteServer


class TestIsContextMessage:
    def test_environment_injection(self) -> None:
        assert is_context_message("Current working directory: E:\\test\nOS: Windows")

    def test_system_reminder(self) -> None:
        assert is_context_message("<system-reminder>\nautoMemory\n</system-reminder>")

    def test_empty(self) -> None:
        assert is_context_message("")
        assert is_context_message("   ")

    def test_real_user_message(self) -> None:
        assert not is_context_message("解释这个项目的架构")
        # 类似但不完全等于注入前缀的普通文本不应被误判
        assert not is_context_message("关于 Current working directory 的说明")

    def test_non_string(self) -> None:
        assert not is_context_message(None)
        assert not is_context_message(["text"])


class TestSessionTitleOnAppend:
    def test_title_skips_injected_messages(self, tmp_path) -> None:
        sm = SessionManager(str(tmp_path))
        session = sm.create()
        # 先写入注入消息，再写真实消息
        session.append(Message(role="user", content="Current working directory: E:\\x"))
        session.append(Message(role="user", content="<system-reminder>ctx</system-reminder>"))
        assert session.meta.title in ("", "未命名会话")
        session.append(Message(role="user", content="解释这个项目的架构"))
        assert session.meta.title == "解释这个项目的架构"
        session.close()

    def test_title_truncated(self, tmp_path) -> None:
        sm = SessionManager(str(tmp_path))
        session = sm.create()
        long = "这是一个很长的用户问题" * 10
        session.append(Message(role="user", content=long))
        assert len(session.meta.title) == 50
        session.close()


class TestRename:
    def test_rename_updates_meta(self, tmp_path) -> None:
        sm = SessionManager(str(tmp_path))
        session = sm.create()
        sid = session.session_id
        session.append(Message(role="user", content="原问题"))
        session.close()

        assert sm.rename(sid, "新标题") is True
        metas = {m.id: m for m in sm.list()}
        assert metas[sid].title == "新标题"

    def test_rename_empty_or_missing(self, tmp_path) -> None:
        sm = SessionManager(str(tmp_path))
        assert sm.rename("nope", "标题") is False
        session = sm.create()
        assert sm.rename(session.session_id, "   ") is False
        session.close()


class TestNeedsAutoTitle:
    def test_defaults_need_title(self) -> None:
        assert RemoteServer._needs_auto_title("")
        assert RemoteServer._needs_auto_title("未命名会话")
        assert RemoteServer._needs_auto_title("Current working directory: E:\\x")
        assert RemoteServer._needs_auto_title("session_20261221_abcd")

    def test_real_title_does_not_need(self) -> None:
        assert not RemoteServer._needs_auto_title("解释项目架构")
        assert not RemoteServer._needs_auto_title("二叉树遍历讲解")
