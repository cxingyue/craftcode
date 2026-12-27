
from __future__ import annotations

from dataclasses import dataclass

_CONTEXT_LINES = 3
# 防止超大文件产出天量 diff 文本拖垮 TUI 渲染和上下文占用
_MAX_DIFF_LINES = 200


@dataclass
class DiffResult:
    text: str
    additions: int
    removals: int


def build_diff(old_content: str, new_content: str) -> DiffResult:
    """对比编辑前后的文件内容，生成一段带行号的 diff。

    利用"编辑只改动中间一小段"的特点，从两端找公共前缀/后缀行，
    避免跑通用的 LCS/Myers diff 算法（对大文件更快，实现也更简单）。
    输出格式固定，便于终端渲染和测试断言。
    """
    old_lines = old_content.split("\n")
    new_lines = new_content.split("\n")

    prefix_len = 0
    max_prefix = min(len(old_lines), len(new_lines))
    while prefix_len < max_prefix and old_lines[prefix_len] == new_lines[prefix_len]:
        prefix_len += 1

    suffix_len = 0
    max_suffix = max_prefix - prefix_len
    while (
        suffix_len < max_suffix
        and old_lines[len(old_lines) - 1 - suffix_len] == new_lines[len(new_lines) - 1 - suffix_len]
    ):
        suffix_len += 1

    removed_lines = old_lines[prefix_len : len(old_lines) - suffix_len]
    added_lines = new_lines[prefix_len : len(new_lines) - suffix_len]

    context_start = max(0, prefix_len - _CONTEXT_LINES)
    context_before = old_lines[context_start:prefix_len]
    context_end = min(len(old_lines), len(old_lines) - suffix_len + _CONTEXT_LINES)
    context_after = old_lines[len(old_lines) - suffix_len : context_end]

    out: list[str] = []
    old_line_no = context_start + 1
    new_line_no = context_start + 1
    truncated = False

    def push(prefix: str, line_no: int, content: str) -> None:
        nonlocal truncated
        if len(out) >= _MAX_DIFF_LINES:
            truncated = True
            return
        out.append(f"{prefix} {line_no:>4}  {content}")

    for line in context_before:
        push(" ", old_line_no, line)
        old_line_no += 1
        new_line_no += 1
    for line in removed_lines:
        push("-", old_line_no, line)
        old_line_no += 1
    for line in added_lines:
        push("+", new_line_no, line)
        new_line_no += 1
    for line in context_after:
        push(" ", old_line_no, line)
        old_line_no += 1
        new_line_no += 1

    if truncated:
        out.append(f"  … (diff truncated at {_MAX_DIFF_LINES} lines)")

    return DiffResult(text="\n".join(out), additions=len(added_lines), removals=len(removed_lines))

# ---------------------------------------------------------------------------
# 结构化 diff（远程 Web 控制台的「已编辑文件」卡片与变更侧栏使用）
# ---------------------------------------------------------------------------

# 超过这个行数的文件不再跑 SequenceMatcher（最坏 O(n*m)），退回前缀/后缀近似
_MAX_LCS_LINES = 4000
# 单个文件最多下发的 diff 行数，防止一次大改把事件流撑爆
_MAX_CHANGE_LINES = 1200


def build_change_diff(
    old_content: str,
    new_content: str,
    context: int = _CONTEXT_LINES,
    max_lines: int = _MAX_CHANGE_LINES,
) -> dict:
    """对比编辑前后的内容，生成结构化的 hunks 供前端渲染行号 diff。

    返回 {"additions", "removals", "oldLines", "newLines", "hunks", "truncated"}，
    hunks 里每条行是 [tag, old_no, new_no, text]，tag 取 " " / "-" / "+"。
    additions / removals 始终按全文统计，truncated 只表示 hunks 被截断。
    """
    old_lines = (old_content or "").splitlines()
    new_lines = (new_content or "").splitlines()
    old_n, new_n = len(old_lines), len(new_lines)
    if max(old_n, new_n) > _MAX_LCS_LINES:
        return _build_change_diff_fallback(old_lines, new_lines, context, max_lines)

    import difflib

    sm = difflib.SequenceMatcher(None, old_lines, new_lines, autojunk=False)
    additions = removals = 0
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag in ("replace", "delete"):
            removals += i2 - i1
        if tag in ("replace", "insert"):
            additions += j2 - j1

    hunks: list[dict] = []
    total = 0
    truncated = False
    for group in sm.get_grouped_opcodes(context):
        if not group:
            continue
        first = group[0]
        hunk: dict = {"oldStart": first[1] + 1, "newStart": first[3] + 1, "lines": []}
        for tag, i1, i2, j1, j2 in group:
            if tag == "equal":
                for k in range(i2 - i1):
                    hunk["lines"].append([" ", i1 + k + 1, j1 + k + 1, old_lines[i1 + k]])
            else:
                if tag in ("replace", "delete"):
                    for k in range(i1, i2):
                        hunk["lines"].append(["-", k + 1, None, old_lines[k]])
                if tag in ("replace", "insert"):
                    for k in range(j1, j2):
                        hunk["lines"].append(["+", None, k + 1, new_lines[k]])
        room = max_lines - total
        if len(hunk["lines"]) > room:
            hunk["lines"] = hunk["lines"][: max(room, 0)]
            if hunk["lines"]:
                hunks.append(hunk)
            truncated = True
            break
        hunks.append(hunk)
        total += len(hunk["lines"])

    return {
        "additions": additions,
        "removals": removals,
        "oldLines": old_n,
        "newLines": new_n,
        "hunks": hunks,
        "truncated": truncated,
    }


def _build_change_diff_fallback(
    old_lines: list[str], new_lines: list[str], context: int, max_lines: int
) -> dict:
    """超大文件的退化路径：只找公共前缀/后缀，把中间改动当作一个 hunk。"""
    old_n, new_n = len(old_lines), len(new_lines)
    max_prefix = min(old_n, new_n)
    prefix = 0
    while prefix < max_prefix and old_lines[prefix] == new_lines[prefix]:
        prefix += 1
    suffix = 0
    while (
        suffix < max_prefix - prefix
        and old_lines[old_n - 1 - suffix] == new_lines[new_n - 1 - suffix]
    ):
        suffix += 1

    removed = old_n - suffix - prefix
    added = new_n - suffix - prefix
    lines: list[list] = []
    ctx_start = max(0, prefix - context)
    for k in range(ctx_start, prefix):
        lines.append([" ", k + 1, k + 1, old_lines[k]])
    for k in range(prefix, old_n - suffix):
        lines.append(["-", k + 1, None, old_lines[k]])
    for k in range(prefix, new_n - suffix):
        lines.append(["+", None, k + 1, new_lines[k]])
    ctx_end = min(old_n, old_n - suffix + context)
    for k in range(old_n - suffix, ctx_end):
        lines.append([" ", k + 1, k + (new_n - old_n) + 1, old_lines[k]])

    truncated = False
    if len(lines) > max_lines:
        lines = lines[:max_lines]
        truncated = True
    return {
        "additions": added,
        "removals": removed,
        "oldLines": old_n,
        "newLines": new_n,
        "hunks": [{"oldStart": ctx_start + 1, "newStart": ctx_start + 1, "lines": lines}],
        "truncated": truncated,
    }
