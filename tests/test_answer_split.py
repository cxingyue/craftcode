"""answer_split 纯函数测试：把模型输出拆成 思考 / 过程说明 / 回答。"""

from __future__ import annotations

from craftcode.answer_split import classify_turn, split_leading_reasoning


class TestSplitLeadingReasoning:
    def test_glued_english_reasoning_and_chinese_answer(self) -> None:
        text = (
            'The user said "你好" which is a simple Chinese greeting. '
            "I should respond in Chinese since they greeted me in Chinese. "
            "Keep it brief and friendly.你好！有什么我可以帮你的吗？"
        )
        reasoning, answer = split_leading_reasoning(text)
        assert reasoning.endswith("Keep it brief and friendly.")
        assert answer == "你好！有什么我可以帮你的吗？"

    def test_blank_line_separated_reasoning(self) -> None:
        text = "The user asked for a summary. Let me read the files.\n\n## 项目简介\n\n这是一个项目。"
        reasoning, answer = split_leading_reasoning(text)
        assert reasoning == "The user asked for a summary. Let me read the files."
        assert answer.startswith("## 项目简介")

    def test_chinese_reasoning(self) -> None:
        reasoning, answer = split_leading_reasoning("用户想了解项目结构，让我先看看目录。\n\n这个项目包含两个目录。")
        assert reasoning == "用户想了解项目结构，让我先看看目录。"
        assert answer == "这个项目包含两个目录。"

    def test_plain_answer_untouched(self) -> None:
        reasoning, answer = split_leading_reasoning("Here is the summary:\n\n- a\n- b")
        assert reasoning == ""
        assert answer == "Here is the summary:\n\n- a\n- b"


class TestClassifyTurn:
    def test_plain_chat_with_inline_monologue(self) -> None:
        r = classify_turn(
            'The user said "你好" which is a simple Chinese greeting. '
            "I should respond in Chinese since they greeted me in Chinese. "
            "Keep it brief and friendly.你好！有什么我可以帮你的吗？",
            user_text="你好",
        )
        assert r.answer == "你好！有什么我可以帮你的吗？"
        assert r.thinking.startswith("The user said")
        assert r.process == []

    def test_think_tag(self) -> None:
        r = classify_turn("<think>需要看目录</think>好的，我来看看。", user_text="看下目录")
        assert r.thinking == "需要看目录"
        assert r.answer == "好的，我来看看。"

    def test_pure_monologue_has_no_answer(self) -> None:
        r = classify_turn(
            "The user wants me to simply call a tool once. "
            "Let me do something lightweight like listing files.",
            user_text="请简单调用一次工具",
        )
        assert r.answer == ""
        assert r.thinking.startswith("The user wants me")

    def test_tool_result_narration_goes_to_process(self) -> None:
        preamble = (
            "The user wants me to simply call a tool once. "
            "Let me do something lightweight like listing files."
        )
        final = (
            "The Bash tool ran successfully. There's a `.craftcode` directory "
            "and a `1.tex` file in the current workspace."
        )
        r = classify_turn(final, preamble=[preamble], user_text="请简单调用一次工具", had_tools=True)
        assert r.answer == ""
        assert r.process == [preamble, final]

    def test_english_user_keeps_answer_after_narration(self) -> None:
        r = classify_turn(
            "The Bash tool ran successfully. Here are the files: a.txt, b.txt.",
            user_text="run ls",
        )
        assert r.answer == "Here are the files: a.txt, b.txt."
        assert r.process == ["The Bash tool ran successfully."]

    def test_chinese_answer_after_tool_is_kept(self) -> None:
        r = classify_turn(
            "已调用 Get-Location，当前工作目录是：\n\nE:\\家教",
            preamble=["Let me check the working directory."],
            user_text="当前目录是什么",
            had_tools=True,
        )
        assert r.answer.startswith("已调用 Get-Location")
        assert r.process == ["Let me check the working directory."]
