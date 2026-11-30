"""打印本机 Git / Node.js / ffmpeg 版本，用于验证环境是否可用。"""

from __future__ import annotations

import shutil
import subprocess
import sys


def _utf8_stdout() -> None:
    """Windows 控制台默认并非 UTF-8，强制切换以免中文乱码。"""
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    except (AttributeError, ValueError):
        pass


def run(cmd: list[str]) -> str:
    """执行命令并返回第一行输出；Windows 下 .cmd/.bat 需经 shell 包装。"""
    program = shutil.which(cmd[0])
    if not program:
        return "(未安装)"

    argv: list[str] | str = [program, *cmd[1:]]
    shell = False
    if sys.platform == "win32" and program.lower().endswith((".cmd", ".bat")):
        # npm / npx 均为批处理脚本，subprocess 无法直接 CreateProcess 执行
        argv = subprocess.list2cmdline(argv)
        shell = True

    try:
        done = subprocess.run(argv, capture_output=True, text=True, timeout=20, shell=shell)
        text = (done.stdout or done.stderr).strip()
        return text.splitlines()[0] if text else "(无输出)"
    except FileNotFoundError:
        return "(未找到)"
    except subprocess.TimeoutExpired:
        return "(超时)"


def main() -> int:
    _utf8_stdout()

    tools = {
        "git": ["git", "--version"],
        "node": ["node", "--version"],
        "npm": ["npm", "--version"],
        "ffmpeg": ["ffmpeg", "-version"],
    }

    missing: list[str] = []
    for name, cmd in tools.items():
        path = shutil.which(name)
        if not path:
            missing.append(name)
        print(f"{name:8} {run(cmd)}")
        print(f"{'':8} -> {path or '(未安装)'}")

    print()
    if missing:
        print(f"缺失: {', '.join(missing)}")
        return 1

    print("全部就绪。")
    return 0


if __name__ == "__main__":
    sys.exit(main())
