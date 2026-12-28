"""Apply the Field/Instrument chrome to the hand-written legacy pages.

Run after scripts/build_lens.py and scripts/build_site.py; then run
scripts/build_field_pages.py to write the new primary pages. The generated
product and catalogue pages are included here.
"""
from __future__ import annotations

import html
import re
from pathlib import Path

from site_chrome import footer, head, header

ROOT = Path(__file__).resolve().parents[1]
WEB = ROOT / "web"

ACTIVE = {
    "index.html": "",
    "platform.html": "platform",
    "explore.html": "explore",
    "for-business.html": "business",
    "stakeholder-rights.html": "rights",
    "research.html": "research",
    "reconsidering-value.html": "research",
    "methodology.html": "methodology",
    "about.html": "about",
    "contact.html": "",
    "valuation.html": "",
    "deck.html": "",
    "compare.html": "explore",
    "passport-coffee.html": "explore",
    "experience.html": "experience",
    "governance.html": "rights",
    "assessment.html": "business",
    "lab.html": "",
}

NEW_PAGES = {
    "index.html", "platform.html", "for-business.html",
    "stakeholder-rights.html", "research.html", "about.html", "methodology.html", "valuation.html", "reconsidering-value.html",
    "experience.html", "coffee-record.html", "governance.html",
    "assessment.html",
}


def active_for(name: str) -> str:
    if name in ACTIVE:
        return ACTIVE[name]
    if name.startswith("product-"):
        return "explore"
    return ""


def fieldify_file(path: Path) -> bool:
    text = path.read_text(encoding="utf-8")
    if '<header class="topbar">' not in text:
        return False
    name = path.name

    title = re.search(r"<title>(.*?)</title>", text, flags=re.S | re.I)
    desc = re.search(r'<meta\s+name="description"\s+content="(.*?)"', text, flags=re.S | re.I)
    if not title:
        return False
    title_text = html.unescape(title.group(1).strip())
    desc_text = html.unescape(desc.group(1).strip()) if desc else ""

    new_start = head(title_text, desc_text, active_for(name))
    text = re.sub(r"^.*?<body[^>]*>", new_start, text, count=1, flags=re.S | re.I)

    # Remove the old skip link and header together, then install the new chrome.
    text = re.sub(r'<a class="skip-link"[^>]*>Skip to content</a>\s*<header class="topbar">.*?</header>', header(active_for(name)), text, count=1, flags=re.S | re.I)
    text = re.sub(r'<footer class="footer">.*?</html>', footer(), text, count=1, flags=re.S | re.I)

    # Remove the brand from uppercase-style eyebrows; the wordmark stays lowercase.
    text = re.sub(r'(<p class="eyebrow">)nxus\s*·\s*', r'\1', text)

    # The old governance page and navigation labels become the stakeholder-rights page.
    text = text.replace('href="governance.html"', 'href="stakeholder-rights.html"')
    text = text.replace("Rights &amp; governance", "Stakeholder rights")
    text = text.replace("Rights & governance", "Stakeholder rights")

    path.write_text(text, encoding="utf-8")
    return True


def main() -> int:
    count = 0
    for path in sorted(WEB.glob("*.html")):
        if path.name == "lab.html" or path.name in NEW_PAGES:
            continue
        if fieldify_file(path):
            count += 1
            print("fieldified web/" + path.name)
    print(f"{count} pages fieldified")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
