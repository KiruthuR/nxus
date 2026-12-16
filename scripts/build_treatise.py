"""Generate the full public reading page from the supplied treatise DOCX.

Uses only the Python standard library. The DOCX remains the authoritative
source copy at docs/sources/nxus-reconsidering-value.docx.
"""
from __future__ import annotations

import html
import re
import zipfile
import xml.etree.ElementTree as ET
from pathlib import Path

from site_chrome import page

ROOT = Path(__file__).resolve().parents[1]
WEB = ROOT / "web"
DOCX = ROOT / "docs" / "sources" / "nxus-reconsidering-value.docx"
NS = {"w": "http://schemas.openxmlformats.org/wordprocessingml/2006/main"}


def paragraphs() -> list[str]:
    with zipfile.ZipFile(DOCX) as z:
        root = ET.fromstring(z.read("word/document.xml"))
    out: list[str] = []
    for p in root.findall(".//w:body/w:p", NS):
        chunks: list[str] = []
        for child in p.iter():
            tag = child.tag.rsplit("}", 1)[-1]
            if tag == "t" and child.text:
                chunks.append(child.text)
            elif tag == "tab":
                chunks.append("\t")
            elif tag in {"br", "cr"}:
                chunks.append("\n")
        text = "".join(chunks).strip()
        if text:
            out.append(text)
    return out


def slug(text: str) -> str:
    s = text.lower()
    s = re.sub(r"[^a-z0-9]+", "-", s).strip("-")
    return s


def main() -> int:
    paras = paragraphs()
    title, subtitle, status = paras[0], paras[1], paras[2]
    intro: list[str] = []
    sections: list[dict] = []
    current: dict | None = None
    for text in paras[3:]:
        if re.match(r"^\d+\.\s", text) or text.startswith("Conclusion:") or text == "Research foundations for the treatise":
            current = {"title": text, "paras": []}
            sections.append(current)
        elif current is None:
            intro.append(text)
        else:
            current["paras"].append(text)

    toc = "\n".join(
        f'<li><a href="#{slug(sec["title"])}">{html.escape(sec["title"])}</a></li>' for sec in sections
    )
    sec_html: list[str] = []
    for sec in sections:
        anchor = slug(sec["title"])
        sec_html.append(f'<section id="{anchor}"><h2>{html.escape(sec["title"])}</h2>')
        for para in sec["paras"]:
            sec_html.append(f"<p>{html.escape(para)}</p>")
        sec_html.append("</section>")
    intro_html = "".join(f"<p>{html.escape(p)}</p>" for p in intro)

    body = f"""
<div class="wrap field-reading-grid">
  <nav class="field-toc" aria-label="Contents">
    <h2>Contents</h2>
    <ol>
      {toc}
    </ol>
  </nav>
  <article class="field-article">
    <p class="field-kicker">Research · Public treatise</p>
    <h1>{html.escape(title)}</h1>
    <p class="lede">{html.escape(subtitle)}</p>
    <div class="field-meta"><span>{html.escape(status)}</span><span>2,876 words</span><span>8 numbered sections</span><span>nxus</span></div>
    <p class="field-note">The treatise uses the earlier names Data, Assessment, Valuation and Exchange. On this site those functions are presented as Source, Weigh, Navigate and Exchange. The text below is reproduced in full and unchanged; the name mapping is an editorial layer.</p>
    {intro_html}
    {''.join(sec_html)}
    <p class="field-callout"><strong>Research foundations.</strong> The sources named in the draft are reproduced above. Citation details and links are being verified before final publication; no references have been invented.</p>
    <p><a class="btn btn--ghost" href="research.html">Back to the research programme</a></p>
  </article>
  <aside class="field-margin-note">
    <p><strong>Published as</strong><br>Draft 1 · Public Treatise<br>17 December 2026</p>
    <p>A research argument, not a product claim. Established literature, documented evidence and nxus propositions are kept distinct.</p>
    <p>The full text is preserved. This reading surface is part of the public research programme.</p>
  </aside>
</div>
"""
    output = page(
        "Reconsidering Value — nxus",
        "nxus: Reconsidering Value — From economic information to participation in exchange. Draft 1 public treatise, reproduced in full.",
        "research",
        body,
    )
    (WEB / "reconsidering-value.html").write_text(output, encoding="utf-8")
    print(f"wrote web/reconsidering-value.html ({len(' '.join(paras).split())} words)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
