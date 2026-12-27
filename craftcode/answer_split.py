"""把模型输出拆成「思考 / 过程说明 / 最终回答」三类。

有些模型（尤其是非推理通道的模型）会把内部独白直接写进正文，甚至和回答粘在
同一段里，例如::

    The user said "你好" which is a simple Chinese greeting. I should respond
    in Chinese since they greeted me in Chinese. Keep it brief and friendly.你好！有什么我可以帮你的吗？

这里只保留后面的中文正文作为回答，前面的元叙述归入思考；工具调用前后的说明
文字，以及「The Bash tool ran successfully...」这类工具结果复述，也归入过程
说明，不当成给用户的回答。

全部是纯函数，方便单测，也方便 remote 层在实时流结束 / 历史回放时复用。
"""

from __future__ import annotations

import re
from dataclasses import dataclass, field


@dataclass
class SplitResult:
    thinking: str = ""
    process: list[str] = field(default_factory=list)
    answer: str = ""


_CJK_RE = re.compile(r"[\u4e00-\u9fff]")
_THINK_RE = re.compile(r"<think>([\s\S]*?)</think>", re.I)
_OPEN_THINK_RE = re.compile(r"^\s*<think>([\s\S]*)$", re.I)
# 句末标点后紧跟空白 / 中文 / 结尾 → 切句（保留标点）
_SENT_SPLIT = re.compile(r"(?<=[.!?。！？])(?=\s|[\u4e00-\u9fff]|$)")
# 英文句子结束符后直接粘着中文正文（无空格）：如 "friendly.你好"
_GLUED_BOUNDARY = re.compile(r"[.!?](?=[\u4e00-\u9fff])")

# 强元叙述：出现在句首时几乎可以确定是模型的内部独白
_STRONG_META_EN = re.compile(
    r"""^\s*(?:
        the\ user | the\ assistant | the\ model | the\ system |
        the\ \w+\ tool | the\ command | the\ output | the\ result |
        let\ me | let's | let\ us | i\ need | i\ should | i\ will | i'll |
        i\ have\ to | i\ think | i\ want | i'm\ going\ to | i'm\ trying |
        wait | actually | hmm+ | okay | ok\b | so\ i | but\ i | now\ i |
        first\ i | next\ i | we\ need | we\ should | we\ have\ to
    )\b""",
    re.I | re.X,
)
# 弱元叙述：只在已经确认进入「思考段落」后，用于继续吸收同段后续句
_WEAK_META_EN = re.compile(
    r"""^\s*(?:
        this\ is | that's | there's | there\ is | it\ looks | it\ seems |
        i\ see | i\ can\ see | i\ got | i've | i\ can | the\ task |
        the\ request | the\ question | keep\ it | make\ sure | also\b
    )\b""",
    re.I | re.X,
)
_META_ZH = re.compile(
    r"""^\s*(?:
        用户(?:想|希望|要求|说|问|需要|要|的|让|给我|似乎|可能|应该) |
        让我(?:先|看|想|检查|确认|再|试|来) |
        我需要(?:先|确认|看|检查|了解) |
        我应该 | 我先(?:看|确认|检查|了解) | 我来(?:看|确认|检查|了解) |
        我想想 | 好的[，,]?\s*用户 | 嗯[，,]?\s*用户 | 看起来用户
    )""",
    re.X,
)
# 工具结果复述：不是给用户的回答
_NARRATION_EN = re.compile(
    r"""^\s*(?:
        the\ \w+\ tool\ (?:ran|returned|succeeded|failed|completed|output|showed|listed|reported|executed) |
        the\ command\ (?:ran|returned|succeeded|failed|output|showed) |
        i\ (?:ran|executed|called|used|invoked)\ the\ \w+
    )\b""",
    re.I | re.X,
)


def _strip_think(text: str) -> tuple[str, str]:
    """抽出 <think>…</think> 块（含流式未闭合的情况），返回 (thinking, rest)。"""
    raw = text or ""
    thinks: list[str] = []

    def _repl(m: re.Match[str]) -> str:
        t = (m.group(1) or "").strip()
        if t:
            thinks.append(t)
        return ""

    rest = _THINK_RE.sub(_repl, raw)
    m = _OPEN_THINK_RE.match(rest)
    if m:
        t = (m.group(1) or "").strip()
        if t:
            thinks.append(t)
        rest = ""
    return "\n\n".join(thinks), rest.strip()


def _is_meta_sentence(s: str, weak: bool = False) -> bool:
    t = (s or "").strip()
    if not t:
        return False
    if _META_ZH.match(t) or _STRONG_META_EN.match(t):
        return True
    return bool(weak and _WEAK_META_EN.match(t))


def _cjk_ratio(s: str) -> float:
    t = re.sub(r"\s+", "", s or "")
    if not t:
        return 0.0
    return len(_CJK_RE.findall(t)) / len(t)


def split_leading_reasoning(text: str) -> tuple[str, str]:
    """把正文开头的元思考与真正的回答拆开，返回 (reasoning, rest)。"""
    raw = (text or "").strip()
    if not raw:
        return "", ""

    # 1) 英文独白与中文正文粘连：在「英文句末标点 + 中文」处切开
    m = _GLUED_BOUNDARY.search(raw)
    if m:
        prefix = raw[: m.end()].strip()
        rest = raw[m.end():].strip()
        if prefix and rest and _is_meta_sentence(prefix) and _cjk_ratio(prefix) < 0.25:
            return prefix, rest

    # 2) 空行分段：开头连续的元叙述段落归入思考
    paras = [p.strip() for p in re.split(r"\n\s*\n", raw) if p.strip()]
    if len(paras) > 1 and _is_meta_sentence(paras[0]):
        k = 0
        while k < len(paras) - 1 and _is_meta_sentence(paras[k], weak=(k > 0)):
            k += 1
        if k > 0:
            return "\n\n".join(paras[:k]), "\n\n".join(paras[k:])

    # 3) 逐句：开头连续的元叙述句子归入思考（整段都是元叙述时回答为空）
    sents = [s for s in _SENT_SPLIT.split(raw) if s.strip()]
    if not sents:
        return "", raw
    k = 0
    while k < len(sents) and _is_meta_sentence(sents[k], weak=(k > 0)):
        k += 1
    if k == 0:
        return "", raw
    if k >= len(sents):
        return "".join(sents).strip(), ""
    return "".join(sents[:k]).strip(), "".join(sents[k:]).strip()


def looks_like_tool_narration(text: str, user_text: str = "") -> bool:
    """判断整段文字是不是在复述工具执行结果（而不是给用户的回答）。

    只在「用户用中文提问，而整段是英文复述」时返回 True：这种情况下整段都应归入
    过程说明，回答留空，避免把模型独白当成回答展示。
    """
    t = (text or "").strip()
    if not t or not _NARRATION_EN.match(t):
        return False
    return bool(_CJK_RE.search(user_text or "")) and not _CJK_RE.search(t)


def classify_turn(
    final_text: str,
    *,
    preamble: list[str] | tuple[str, ...] = (),
    user_text: str = "",
    had_tools: bool = False,
) -> SplitResult:
    """把一轮最终输出拆成 thinking / process / answer。

    - final_text: 最后一轮 LLM 迭代输出的全文（可能含 <think> 与元独白）
    - preamble: 之前各轮工具迭代输出的说明文字（都属于过程）
    - user_text: 用户本轮输入（用于判断语言是否一致）
    - had_tools: 本轮是否调用过工具
    """
    res = SplitResult()
    thinking_parts: list[str] = []

    think, rest = _strip_think(final_text or "")
    if think:
        thinking_parts.append(think)

    notes: list[str] = []
    for p in preamble or ():
        pt, pr = _strip_think(str(p or ""))
        if pt:
            thinking_parts.append(pt)
        if pr.strip():
            notes.append(pr.strip())

    rest = rest.strip()
    if rest and looks_like_tool_narration(rest, user_text):
        # 工具结果复述：整段归入过程说明（模型只是复述「The Bash tool ran…」）
        notes.append(rest)
        rest = ""
    elif rest and _NARRATION_EN.match(rest):
        # 只有开头一句在复述工具结果：把它挪进过程，剩余部分继续按回答拆
        parts = [s for s in _SENT_SPLIT.split(rest) if s.strip()]
        if len(parts) > 1 and _NARRATION_EN.match(parts[0]):
            notes.append(parts[0].strip())
            rest = "".join(parts[1:]).strip()

    reasoning, rest = split_leading_reasoning(rest)
    if reasoning:
        thinking_parts.append(reasoning)
    answer = rest.strip()

    res.thinking = "\n\n".join(x for x in thinking_parts if x.strip())
    res.process = notes
    res.answer = answer
    return res
