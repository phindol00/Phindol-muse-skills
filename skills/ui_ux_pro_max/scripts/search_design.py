#!/usr/bin/env python3
"""Search the bundled local design rule set. Standard library only, no network."""
import argparse, json, pathlib, sys

DATA = pathlib.Path(__file__).resolve().parent.parent / "data" / "design_rules.json"

def main() -> int:
    ap = argparse.ArgumentParser(description="Search local UI/UX design rules by keyword.")
    ap.add_argument("query", nargs="*", help="Keywords, for example: minimal dashboard white")
    ap.add_argument("--domain", help="Limit to one domain: style, color, typography, layout, motion, chart, ux, landing, app-interface")
    ap.add_argument("--limit", type=int, default=8)
    ap.add_argument("--json", action="store_true", help="Output JSON instead of Markdown")
    args = ap.parse_args()
    rules = json.loads(DATA.read_text(encoding="utf-8"))
    terms = [t.lower() for t in args.query]
    scored = []
    for rule in rules:
        if args.domain and rule["domain"] != args.domain:
            continue
        hay = " ".join([rule["name"], rule["domain"], " ".join(rule["tags"]), rule["recommendation"]]).lower()
        score = sum(3 if t in [x.lower() for x in rule["tags"]] else 1 for t in terms if t in hay)
        if score or not terms:
            scored.append((score, rule))
    scored.sort(key=lambda item: -item[0])
    results = [rule for _, rule in scored[: args.limit]]
    if args.json:
        print(json.dumps(results, ensure_ascii=False, indent=2))
    else:
        if not results:
            print("No matching design rule. Try broader keywords.")
            return 0
        for rule in results:
            print(f"## [{rule['domain']}] {rule['name']}\n- {rule['recommendation']}\n- Avoid: {rule['avoid']}\n")
    return 0

if __name__ == "__main__":
    sys.exit(main())
