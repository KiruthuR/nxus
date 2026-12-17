"""Shared public-site chrome for the Field/Instrument experience.

Used by scripts/fieldify.py and scripts/build_field_pages.py. No external
dependencies or network requests.
"""
from __future__ import annotations

import html

NAV_ITEMS = [
    ("platform.html", "Platform", "platform"),
    ("explore.html", "Explore", "explore"),
    ("experience.html", "Experience", "experience"),
    ("for-business.html", "For business", "business"),
    ("stakeholder-rights.html", "Stakeholder rights", "rights"),
    ("research.html", "Research", "research"),
    ("methodology.html", "Methodology", "methodology"),
    ("about.html", "About", "about"),
]

COMPASS_MARK = """<svg class="brand__mark" viewBox="0 0 40 40" aria-hidden="true" focusable="false">
  <circle cx="20" cy="20" r="17.4" fill="none" stroke="currentColor" stroke-width="1.2"/>
  <circle cx="20" cy="20" r="11" fill="none" stroke="currentColor" stroke-opacity=".3" stroke-width=".8"/>
  <path d="M20 3.8V9.8M20 30.2V36.2M3.8 20H9.8M30.2 20H36.2" stroke="currentColor" stroke-width="1.2"/>
  <path d="M20 9.5L24 20L20 30.5L16 20Z" fill="currentColor" fill-opacity=".9"/>
  <path d="M20 20L30 16.7L20 23.3L10 26.6Z" fill="none" stroke="currentColor" stroke-width=".8" opacity=".55"/>
</svg>"""


def head(title: str, description: str, active: str = "", extra_css: str = "", extra_scripts: str = "", body_class: str = "") -> str:
    return f"""<!doctype html>
<html lang="en-GB">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{html.escape(title)}</title>
  <meta name="description" content="{html.escape(description)}">
  <meta name="theme-color" content="#f3eddf">
  <meta name="color-scheme" content="light dark">
  <meta property="og:type" content="website">
  <meta property="og:title" content="{html.escape(title)}">
  <meta property="og:description" content="{html.escape(description)}">
  <link rel="icon" href="assets/favicon.svg" type="image/svg+xml">
  <script src="assets/theme.js"></script>
  <link rel="stylesheet" href="assets/tokens.css">
  <link rel="stylesheet" href="assets/lens.css">
  <link rel="stylesheet" href="assets/field.css">
  {extra_css}
  <script src="assets/lens-data.js" defer></script>
  <script src="assets/compare-logic.js" defer></script>
  <script src="assets/lens.js" defer></script>
  <script src="assets/field.js" defer></script>
  {extra_scripts}
</head>
<body class="{html.escape(body_class)}">
"""


def header(active: str = "") -> str:
    links = []
    for href, label, key in NAV_ITEMS:
        current = ' aria-current="page"' if key == active else ""
        links.append(f'<a href="{href}"{current}>{label}</a>')
    nav = "\n      ".join(links)
    return f"""<a class="skip-link" href="#main">Skip to content</a>
<header class="topbar">
  <div class="wrap topbar__inner">
    <a class="brand" href="index.html" aria-label="nxus home">
      {COMPASS_MARK}
      <span>nxus</span>
      <span class="brand__sub">open economic intelligence</span>
    </a>
    <button class="nav-toggle" type="button" aria-controls="primary-nav" aria-expanded="false">Menu</button>
    <nav class="nav" id="primary-nav" aria-label="Primary">
      {nav}
    </nav>
    <div class="topbar__actions">
      <button class="theme-toggle" type="button" data-theme-toggle aria-pressed="false" aria-label="Switch to Instrument dark mode" title="Switch to Instrument dark mode">
        <span class="theme-toggle__icon" aria-hidden="true"></span>
        <span class="theme-toggle__label">Instrument</span>
      </button>
      <a class="navcta" href="contact.html">Discuss a pilot</a>
    </div>
  </div>
</header>
"""


def footer() -> str:
    return f"""<footer class="footer">
  <div class="wrap footer__grid">
    <div class="footer__brand">
      <a class="brand" href="index.html" aria-label="nxus home">{COMPASS_MARK}<span>nxus</span></a>
      <p>Economic intelligence for the conditions behind products, beginning in East Africa. A public-benefit business designed around participation in the value it creates.</p>
      <p class="footer__status">Current demonstrator: evidence and comparison for three illustrative product profiles. Assessment, product-level valuation, the interactive record and the stakeholder-right framework are in development or proposed.</p>
    </div>
    <div class="footer__col">
      <h2>Platform</h2>
      <ul>
        <li><a href="platform.html">Platform overview</a></li>
        <li><a href="explore.html">Explore the evidence</a></li>
        <li><a href="experience.html">Economic system explorer</a></li>
        <li><a href="coffee-record.html">Interactive coffee record</a></li>
        <li><a href="compare.html">Compare evidence</a></li>
        <li><a href="methodology.html">Methodology</a></li>
        <li><a href="valuation.html">Navigate (valuation research)</a></li>
      </ul>
    </div>
    <div class="footer__col">
      <h2>Research</h2>
      <ul>
        <li><a href="research.html">Research programme</a></li>
        <li><a href="reconsidering-value.html">Reconsidering Value</a></li>
        <li><a href="stakeholder-rights.html">Stakeholder rights</a></li>
        <li><a href="https://github.com/KiruthuR/nxus/blob/main/docs/east-africa-context.md" rel="noopener noreferrer">East Africa context</a></li>
      </ul>
    </div>
    <div class="footer__col">
      <h2>Company</h2>
      <ul>
        <li><a href="for-business.html">For business</a></li>
        <li><a href="about.html">About nxus</a></li>
        <li><a href="contact.html">Contact and pilots</a></li>
        <li><a href="deck.html">Pitch deck</a></li>
        <li><a href="https://github.com/KiruthuR/nxus" rel="noopener noreferrer">Repository</a></li>
      </ul>
    </div>
  </div>
  <div class="wrap footer__bottom">
    <p>© 2026 nxus. Code MIT; documentation and data CC BY 4.0. Local fonts and assets; no third-party trackers.</p>
    <p>Current demonstrator: illustrative product profiles and sourced public indicators. Assessment, valuation, interactive records and stakeholder rights are in development or proposed unless stated otherwise.</p>
  </div>
</footer>
</body>
</html>
"""


def page(title: str, description: str, active: str, body: str, extra_css: str = "", extra_scripts: str = "", body_class: str = "") -> str:
    return head(title, description, active, extra_css, extra_scripts, body_class) + header(active) + '<main id="main">' + body + "</main>\n" + footer()
