
from __future__ import annotations

import re

_DANGEROUS_PATTERNS: list[tuple[re.Pattern[str], str]] = [
    (re.compile(r"rm\s+-[a-z]*r[a-z]*f[a-z]*\s+/\s*$"), "递归强制删除根目录"),
    (re.compile(r"mkfs\."), "格式化磁盘"),
    (re.compile(r"dd\s+if=.*of=/dev/"), "直接写磁盘设备"),
    (re.compile(r"chmod\s+-R\s+777\s+/"), "递归修改根目录权限"),
    (re.compile(r":\(\)\{\s*:\|:&\s*\};:"), "fork bomb"),
    (re.compile(r"curl\s+.*\|\s*(ba)?sh"), "管道执行远程脚本"),
    (re.compile(r"wget\s+.*\|\s*(ba)?sh"), "管道执行远程脚本"),
    (re.compile(r">\s*/dev/sd"), "覆盖磁盘设备"),
    # Windows 破坏性命令
    (re.compile(r"\b(format|formatx)\s+[a-zA-Z]:", re.I), "格式化磁盘"),
    (re.compile(r"\bdel\s+[^|]*?/[sS]\s*/[qQ]\s+[a-zA-Z]:\\?\s*$"), "递归强制删除盘符"),
    (re.compile(r"\b(rd|rmdir)\s+/s\s+/q\s+[a-zA-Z]:\\?\s*$", re.I), "递归强制删除盘符"),
    (re.compile(r"\b(rd|rmdir)\s+/s\s+/q\s+(?:\\|%systemroot%|%windir%)", re.I), "递归强制删除系统目录"),
    (re.compile(r"Remove-Item\b[^\n]*-Recurse[^\n]*-Force[^\n]*[a-zA-Z]:\\?\s*$", re.I), "递归强制删除盘符"),
    (re.compile(r"Remove-Item\b[^\n]*-(Path|LiteralPath)\s+[a-zA-Z]:\\?\s+[^\n]*-Recurse", re.I), "递归强制删除盘符"),
    (re.compile(r"cipher\s+/w\s*:", re.I), "擦除磁盘数据"),
    (re.compile(r"diskpart\b[\s\S]*?\bclean\b", re.I), "磁盘分区清理"),
    (re.compile(r"\b(rd|rmdir)\s+/s\s+/q\s+(\\\\|%userprofile%|%homepath%)", re.I), "递归删除用户根目录"),
    (re.compile(r"\bdel\s+/[fF][sS]?\s+[a-zA-Z]:\\[*]", re.I), "通配符强制删除盘符文件"),
]


_SAFE_COMMANDS = frozenset({
    "ls", "dir", "pwd", "echo", "cat", "head", "tail", "wc",
    "find", "which", "whereis", "whoami", "hostname", "uname",
    "date", "cal", "uptime", "df", "du", "free", "env", "printenv",
    "file", "stat", "readlink", "realpath", "basename", "dirname",
    "sort", "uniq", "tr", "cut", "awk", "sed", "grep", "egrep", "fgrep",
    "diff", "comm", "tee", "xargs", "true", "false", "test",
    "git status", "git log", "git diff", "git show", "git branch",
    "git tag", "git remote", "git rev-parse", "git ls-files",
    "git blame", "git stash list", "go version", "go env",
    "node -v", "npm -v", "npx", "python --version", "pip list",
    "cargo --version", "rustc --version", "java -version", "java --version",
})


def is_safe_command(command: str) -> bool:
    trimmed = command.strip()
    if not trimmed:
        return False
    for ch in ("|", ";", "&&", ">", "$(", "`"):
        if ch in trimmed:
            return False
    for safe in _SAFE_COMMANDS:
        if trimmed == safe or trimmed.startswith(safe + " "):
            return True
    return False


class DangerousCommandDetector:


    def __init__(self, extra_patterns: list[tuple[str, str]] | None = None) -> None:
        self._patterns = list(_DANGEROUS_PATTERNS)
        if extra_patterns:
            for regex_str, reason in extra_patterns:
                self._patterns.append((re.compile(regex_str), reason))


    def detect(self, command: str) -> tuple[bool, str]:
        for pattern, reason in self._patterns:
            if pattern.search(command):
                return True, reason
        return False, ""