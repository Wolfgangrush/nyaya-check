"""Command-line demo. Usage:

    python -m nyaya_check.cli examples/example_late_notice.json
    python -m nyaya_check.cli examples/example_good.json --json
"""
from __future__ import annotations

import argparse
import json
import sys

from .ni_act import Section138Facts, check_section_138
from .types import SectionResult, Status

_MARK = {Status.PASS: "[ PASS ]", Status.FAIL: "[ FAIL ]", Status.UNKNOWN: "[ ???? ]"}


def format_result(result: SectionResult) -> str:
    out = ["=" * 74, result.summary(), "=" * 74, ""]
    for i in result.ingredients:
        out.append(f"{_MARK[i.status]}  {i.title}")
        out.append(f"           {i.statute}   |   burden: {i.burden.value}")
        out.append(f"           {i.reason}")
        if i.authority:
            out.append(f"           authority: {i.authority}")
        if i.cure:
            out.append(f"           CURE: {i.cure}")
        out.append("")
    if result.notes:
        out.append("NOTES")
        for n in result.notes:
            out.append(f"  - {n}")
    return "\n".join(out)


def main(argv=None) -> int:
    p = argparse.ArgumentParser(
        prog="nyaya-check",
        description="Deterministic Section 138 NI Act element-check. Decision-support, not legal advice.",
    )
    p.add_argument("facts_json", help="path to a JSON file of facts (see examples/)")
    p.add_argument("--json", action="store_true", help="emit machine-readable JSON instead of a report")
    args = p.parse_args(argv)

    try:
        with open(args.facts_json, "r", encoding="utf-8") as fh:
            data = json.load(fh)
        facts = Section138Facts.from_dict(data)
    except (OSError, json.JSONDecodeError, TypeError, ValueError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2

    result = check_section_138(facts)
    print(json.dumps(result.to_dict(), indent=2, ensure_ascii=False) if args.json
          else format_result(result))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
