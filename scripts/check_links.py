"""Check that every local link in the site and docs resolves.

Run from the repository root:
    python scripts/check_links.py
Exits non-zero if any local link or source path is missing.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
HTML = re.compile(r'(?:href|src)="([^"]+)"')
MD = re.compile(r"\]\(([^)\s]+)\)")
SKIP = re.compile(r"^(https?:|#|mailto:|data:|javascript:|//)")


def main() -> int:
    missing: list[str] = []
    checked = 0
    for path in sorted(list(ROOT.rglob("*.html")) + list(ROOT.rglob("*.md"))):
        if ".git" in path.parts or "templates" in path.parts or "archive" in path.parts:
            continue
        text = path.read_text(encoding="utf-8", errors="ignore")
        pattern = HTML if path.suffix == ".html" else MD
        for match in pattern.finditer(text):
            url = match.group(1)
            if SKIP.match(url):
                continue
            target = url.split("#")[0].split("?")[0]
            if not target:
                continue
            if target.endswith("/"):
                target += "index.html"
            checked += 1
            if not (path.parent / target).exists():
                missing.append(f"{path.relative_to(ROOT)} -> {url}")
    print(f"checked {checked} local links in {len(list(ROOT.rglob('*.html'))) + len(list(ROOT.rglob('*.md')))} files")
    if missing:
        print("MISSING:")
        for item in sorted(set(missing)):
            print("  " + item)
        return 1
    print("all local links resolve")
    return 0


if __name__ == "__main__":
    sys.exit(main())
