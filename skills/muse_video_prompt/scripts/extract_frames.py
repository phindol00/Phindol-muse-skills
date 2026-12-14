#!/usr/bin/env python3
"""영상에서 균등 간격으로 프레임을 뽑아 검증용 PNG로 저장한다.

원본 masonmosen/muse-video-prompt-skill(MIT)의 bin/extract_frames.py 개념을
argparse와 출력 폴더 지정이 되도록 다시 쓴 것이다.
로컬 ffprobe와 ffmpeg만 호출하고 네트워크와 자격증명은 쓰지 않는다.
"""
import argparse
import subprocess
import sys
from pathlib import Path


def probe_duration(video: Path) -> float:
    result = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration",
         "-of", "default=noprint_wrappers=1:nokey=1", str(video)],
        capture_output=True, text=True, check=True,
    )
    return float(result.stdout.strip())


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("video", help="프레임을 뽑을 영상 파일")
    parser.add_argument("--frames", type=int, default=4, help="뽑을 프레임 수 (기본 4)")
    parser.add_argument("--out-dir", default=".", help="PNG 출력 폴더 (기본 현재 폴더)")
    args = parser.parse_args()

    video = Path(args.video)
    if not video.is_file():
        print(f"파일 없음: {video}", file=sys.stderr)
        return 1
    if args.frames < 1:
        print("--frames는 1 이상이어야 한다", file=sys.stderr)
        return 1
    out_dir = Path(args.out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)

    duration = probe_duration(video)
    for i in range(args.frames):
        t = duration * (i + 0.5) / args.frames
        out = out_dir / f"{video.stem}-f{i + 1}.png"
        subprocess.run(
            ["ffmpeg", "-y", "-loglevel", "error", "-ss", str(t),
             "-i", str(video), "-vframes", "1", str(out)],
            check=True,
        )
        print(out)
    return 0


if __name__ == "__main__":
    sys.exit(main())
