"""打印本机 Git / Node.js / ffmpeg 版本，用于验证环境是否可用。"""

import shutil
import subprocess
import sys


def run(cmd: list[str]) -> str:
    try:
        done = subprocess.run(cmd, capture_output=True, text=True, timeout=20)
        out = (done.stdout or done.stderr).strip().splitlines()
        return out[0] if out else "(无输出)"
    except FileNotFoundError:
        return "(未找到)"
    except subprocess.TimeoutExpired:
        return "(超时)"


def main() -> int:
    tools = {
        "git": ["git", "--version"],
        "node": ["node", "--version"],
        "npm": ["npm", "--version"],
        "ffmpeg": ["ffmpeg", "-version"],
    }
    missing = []
    for name, cmd in tools.items():
        path = shutil.which(name)
        version = run(cmd) if path else "(未安装)"
        if not path:
            missing.append(name)
        print(f"{name:8} {version}")
        if path:
            print(f"{'':8} -> {path}")

    print()
    if missing:
        print(f"缺失: {', '.join(missing)}")
        return 1
    print("全部就绪。")
    return 0


if __name__ == "__main__":
    sys.exit(main())
