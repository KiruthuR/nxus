"""Build the preserved economic-system explorer in the Field/Instrument chrome.

The upstream explorer arrived through PR #1. Its interactive logic and content
are preserved; the separate dark-green visual system is replaced by a Field
stylesheet and the shared site chrome.
"""
from __future__ import annotations

from pathlib import Path

from site_chrome import page

ROOT = Path(__file__).resolve().parents[1]
WEB = ROOT / "web"
TEMPLATE = ROOT / "scripts" / "templates" / "economic-system-explorer-body.html"


def main() -> int:
    body = TEMPLATE.read_text(encoding="utf-8").strip()
    html = page(
        "Economic system explorer — nxus",
        "Explore how a product connects land, production, processing, trade, markets and information. An interactive product-system view with illustrative profiles and explicit evidence limits.",
        "experience",
        '<div class="system-explorer">\n' + body + "\n</div>\n",
        extra_css='<link rel="stylesheet" href="assets/experience.css">',
        extra_scripts='<script src="assets/experience.js" defer></script>',
    )
    (WEB / "experience.html").write_text(html, encoding="utf-8")
    print("wrote web/experience.html")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
