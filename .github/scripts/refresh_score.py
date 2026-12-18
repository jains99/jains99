#!/usr/bin/env python3
"""Rewrite the score block in README.md from agents-md-pack's SCORECARD.md."""
from __future__ import annotations

import re
import urllib.request
from pathlib import Path

SOURCE = "https://raw.githubusercontent.com/jains99/agents-md-pack/main/SCORECARD.md"
README = Path("README.md")
BEGIN, END = "<!-- sc:begin -->", "<!-- sc:end -->"
ROW = re.compile(r"^\|\s*\[([^\]]+)\]\([^)]+\)\s*\|\s*\d+\s*\|\s*\*\*(\d+)\*\*\s*\|", re.MULTILINE)


def text() -> str:
    body = urllib.request.urlopen(SOURCE, timeout=30).read().decode("utf-8")
    rows = [(repo, int(score)) for repo, score in ROW.findall(body)]
    if not rows:
        raise SystemExit("no rows found in SCORECARD.md; leaving README.md alone")
    best_repo, best = max(rows, key=lambda r: r[1])
    others = ", ".join(str(score) for _, score in sorted(rows, key=lambda r: -r[1]) if score != best)
    return (f"Highest score on the scorecard: **{best}/100** for `{best_repo}`. "
            f"The other signatory repos score {others}.")


def main() -> int:
    readme = README.read_text(encoding="utf-8")
    if BEGIN not in readme or END not in readme:
        raise SystemExit("score markers missing from README.md")
    start = readme.index(BEGIN) + len(BEGIN)
    end = readme.index(END)
    new = readme[:start] + "\n" + text() + "\n" + readme[end:]
    if new != readme:
        README.write_text(new, encoding="utf-8")
        print("updated the score block")
    else:
        print("score block already current")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
