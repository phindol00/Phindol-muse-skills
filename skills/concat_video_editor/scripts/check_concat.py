#!/usr/bin/env python3
"""현재 환경에서 Concat과 대체 편집 도구 사용 가능 여부를 확인한다.

Concat 바이너리를 찾으면 --version 대신 존재와 경로만 보고한다.
GUI 앱이라 버전 확인으로 창이 뜰 수 있어 실행하지 않는다.
"""
import argparse
import os
import shutil
import sys
from pathlib import Path

CANDIDATES = [
    "/Applications/Concat.app/Contents/MacOS/concat",
    "/usr/bin/concat",
    "/usr/local/bin/concat",
]


def find_concat() -> str | None:
    env = os.environ.get("CONCAT_BIN")
    if env and Path(env).is_file():
        return env
    found = shutil.which("concat")
    if found:
        return found
    for candidate in CANDIDATES:
        if Path(candidate).is_file():
            return candidate
    return None


def main() -> int:
    argparse.ArgumentParser(description=__doc__).parse_args()
    concat = find_concat()
    print(f"concat: {concat if concat else '없음 (MCP 연동 불가, ffmpeg 대체 편집 사용)'}")
    for tool in ("ffmpeg", "ffprobe"):
        path = shutil.which(tool)
        print(f"{tool}: {path if path else '없음'}")
    return 0 if shutil.which("ffmpeg") else 1


if __name__ == "__main__":
    sys.exit(main())
