#!/usr/bin/env python3
"""증류한 관점 스킬 폴더의 구조를 검사한다.

사용법: check_perspective_skill.py <스킬폴더>
검사 항목: skill.yaml 필수 필드, SKILL.md 존재와 길이, 출처 표기,
정직한 경계 문구, references/casebook.md와 voice.md 존재.
네트워크와 자격증명은 쓰지 않는다.
"""
import argparse
import re
import sys
from pathlib import Path


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("skill_dir", help="검사할 관점 스킬 폴더")
    args = parser.parse_args()
    root = Path(args.skill_dir)
    problems = []
    warnings = []

    yaml_path = root / "skill.yaml"
    if not yaml_path.is_file():
        problems.append("skill.yaml 없음")
    else:
        text = yaml_path.read_text(encoding="utf-8")
        for field in ("name", "title", "description", "category"):
            if not re.search(rf"^{field}\s*:", text, re.MULTILINE):
                problems.append(f"skill.yaml에 {field} 필드 없음")

    skill_md = root / "SKILL.md"
    if not skill_md.is_file():
        problems.append("SKILL.md 없음")
    else:
        body = skill_md.read_text(encoding="utf-8")
        lines = body.count("\n") + 1
        if lines > 350:
            warnings.append(f"SKILL.md {lines}행, 350행 이하 권장 (사례는 references로)")
        if "https://" not in body and "출처" not in body:
            problems.append("출처 표기 없음 (인용과 추론 구분 불가)")
        if "경계" not in body:
            problems.append("정직한 경계 문구 없음")
        if re.search(r"(/Users/|/home/)[^\s/`)]+/", body):
            warnings.append("개인 절대경로가 본문에 있음")

    for rel in ("references/casebook.md", "references/voice.md"):
        if not (root / rel).is_file():
            warnings.append(f"{rel} 없음 (사례와 원문 분리 권장)")

    for item in warnings:
        print(f"! {item}")
    for item in problems:
        print(f"x {item}")
    if problems:
        print(f"실패 {len(problems)}건, 경고 {len(warnings)}건")
        return 1
    print(f"통과, 경고 {len(warnings)}건")
    return 0


if __name__ == "__main__":
    sys.exit(main())
