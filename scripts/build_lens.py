"""Build the nxus pages, data bundle and relationship records.

Single source of truth: data/lens/*.json. This script regenerates:
  data/lens/relationships.json   explicit product <-> observation links
  web/explore.html               catalogue of the illustrative products
  web/product-<slug>.html        one detail page per product
  web/assets/lens-data.js        the same data, for the comparison and feedback UI

Run from the repository root:
    python scripts/build_lens.py

The hand-written pages (index, compare, for-business, methodology, about, lab,
deck) are not generated here, but they read the same data through lens-data.js
where they need it.
"""

from __future__ import annotations

import html
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "lens"
WEB = ROOT / "web"
ASSETS = WEB / "assets"

DIM_ORDER = ["water", "soil", "land_ecosystems", "resilience"]
STATUS_LABEL = {
    "verified": "Verified source",
    "reported": "Reported claim",
    "illustrative": "Illustrative",
    "unknown": "Not known",
}
SOURCE_TYPE_LABEL = {
    "official_statistics": "Official statistics",
    "modelled_dataset": "Modelled dataset",
    "producer_claim": "Producer claim",
    "no_source": "No reviewed source",
}


def stype(value: str) -> str:
    return SOURCE_TYPE_LABEL.get(value, value)


def load(name: str):
    return json.loads((DATA / name).read_text(encoding="utf-8"))


def esc(value) -> str:
    return html.escape(str(value), quote=True)


def badge(status: str) -> str:
    label = STATUS_LABEL.get(status, status)
    return f'<span class="badge badge--{esc(status)}">{esc(label)}</span>'


def period(o: dict) -> str:
    start, end = str(o.get("period_start", "") or ""), str(o.get("period_end", "") or "")
    if not start and not end:
        return "Not stated"
    if start == end or not end:
        return start
    return f"{start}â€“{end}"


def art(slug: str) -> str:
    if slug == "coffee":
        return (
            '<svg class="art" viewBox="0 0 400 260" aria-hidden="true" focusable="false">'
            '<rect width="400" height="260" fill="#e7ece6"/>'
            '<circle cx="150" cy="132" r="88" fill="#b4552d" opacity="0.9"/>'
            '<ellipse cx="150" cy="132" rx="30" ry="74" fill="#f7f5f0" transform="rotate(26 150 132)"/>'
            '<path d="M150 62 C 172 100 128 168 150 202" fill="none" stroke="#14110f" stroke-width="3" transform="rotate(26 150 132)"/>'
            '<circle cx="292" cy="86" r="42" fill="#1b5e4f" opacity="0.92"/>'
            '<circle cx="304" cy="190" r="26" fill="#c9b79c"/>'
            '<path d="M0 232 C 90 212 170 244 260 228 C 320 218 360 230 400 220 L400 260 L0 260 Z" fill="#d9d2c5"/>'
            "</svg>"
        )
    if slug == "cotton":
        lines = []
        for x in range(-200, 420, 28):
            lines.append(
                f'<path d="M{x} 0 L{x + 200} 260" stroke="#1b5e4f" stroke-width="2" opacity="0.35"/>'
            )
        for y in range(0, 280, 28):
            lines.append(
                f'<path d="M0 {y} L400 {y}" stroke="#8a4a32" stroke-width="1.4" opacity="0.25"/>'
            )
        return (
            '<svg class="art" viewBox="0 0 400 260" aria-hidden="true" focusable="false">'
            '<rect width="400" height="260" fill="#efe9dc"/>'
            + "".join(lines)
            + '<rect x="128" y="52" width="144" height="156" rx="10" fill="#f7f5f0"/>'
            '<circle cx="200" cy="130" r="46" fill="#1b5e4f" opacity="0.88"/>'
            '<path d="M200 84 C 226 116 174 146 200 176" fill="none" stroke="#f7f5f0" stroke-width="5"/>'
            "</svg>"
        )
    if slug == "cocoa":
        return (
            '<svg class="art" viewBox="0 0 400 260" aria-hidden="true" focusable="false">'
            '<rect width="400" height="260" fill="#efe3d6"/>'
            '<ellipse cx="160" cy="130" rx="52" ry="86" fill="#8a4a32"/>'
            '<path d="M160 44 C 186 100 134 160 160 216" fill="none" stroke="#f7f5f0" stroke-width="5"/>'
            '<path d="M126 74 C 100 110 100 150 126 186" fill="none" stroke="#c9b79c" stroke-width="3"/>'
            '<ellipse cx="272" cy="96" rx="40" ry="58" fill="#1b5e4f" opacity="0.86"/>'
            '<circle cx="302" cy="196" r="24" fill="#c9b79c"/>'
            "</svg>"
        )
    return ""


def head(title: str, description: str, active: str = "") -> str:
    return f"""<!doctype html>
<html lang="en-GB">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{esc(title)}</title>
  <meta name="description" content="{esc(description)}">
  <meta name="theme-color" content="#f7f5f0">
  <meta property="og:type" content="website">
  <meta property="og:title" content="{esc(title)}">
  <meta property="og:description" content="{esc(description)}">
  <link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E%3Crect width='32' height='32' rx='6' fill='%231b5e4f'/%3E%3Ctext x='16' y='23' font-family='Georgia,serif' font-size='21' font-weight='600' fill='%23f7f5f0' text-anchor='middle'%3En%3C/text%3E%3C/svg%3E">
  <link rel="stylesheet" href="assets/tokens.css">
  <link rel="stylesheet" href="assets/lens.css">
  <script src="assets/lens-data.js" defer></script>
  <script src="assets/compare-logic.js" defer></script>
  <script src="assets/lens.js" defer></script>
</head>
<body>
<a class="skip-link" href="#main">Skip to content</a>
<header class="topbar">
  <div class="wrap topbar__inner">
    <a class="brand" href="index.html"><span class="brand__mark" aria-hidden="true"></span>nxus <span class="brand__sub">open economic intelligence</span></a>
    <nav class="nav" aria-label="Primary">
      <a href="platform.html"{' aria-current="page"' if active == 'platform' else ''}>Platform</a>
      <a href="explore.html"{' aria-current="page"' if active == 'explore' else ''}>Explore</a>
      <a href="for-business.html"{' aria-current="page"' if active == 'business' else ''}>For business</a>
      <a href="methodology.html"{' aria-current="page"' if active == 'methodology' else ''}>Methodology</a>
      <a href="governance.html"{' aria-current="page"' if active == 'governance' else ''}>Rights &amp; governance</a>
      <a href="about.html"{' aria-current="page"' if active == 'about' else ''}>About</a>
    </nav>
    <a class="navcta" href="contact.html">Start a pilot</a>
  </div>
</header>
<main id="main">
"""


def foot() -> str:
    return """</main>
<footer class="footer">
  <div class="wrap footer__grid">
    <div class="footer__brand">
      <a class="brand" href="index.html"><span class="brand__mark" aria-hidden="true"></span>nxus <span class="brand__sub">open economic intelligence</span></a>
      <p>Open economic intelligence for the value behind every product.</p>
      <p class="footer__status">Current demonstrator: evidence and comparison. Product-level assessment, valuation and QR-linked identity are in development.</p>
    </div>
    <div class="footer__col">
      <h2>Platform</h2>
      <ul>
        <li><a href="platform.html">Platform overview</a></li>
        <li><a href="explore.html">Explore the demonstrator</a></li>
        <li><a href="compare.html">Compare evidence</a></li>
        <li><a href="valuation.html">Valuation (research prototype)</a></li>
        <li><a href="methodology.html">Methodology</a></li>
        <li><a href="governance.html">Rights &amp; governance</a></li>
        <li><a href="governance.html">Rights &amp; governance</a></li>
      </ul>
    </div>
    <div class="footer__col">
      <h2>Company</h2>
      <ul>
        <li><a href="for-business.html">For business</a></li>
        <li><a href="contact.html">Contact and pilots</a></li>
        <li><a href="about.html">About nxus</a></li>
        <li><a href="deck.html">Pitch deck</a></li>
        <li><a href="https://github.com/KiruthuR/nxus" rel="noopener noreferrer">Repository</a></li>
      </ul>
    </div>
    <div class="footer__col">
      <h2>Contact</h2>
      <ul>
        <li><a href="mailto:mrkiruthu@gmail.com">mrkiruthu@gmail.com</a></li>
        <li><a href="https://www.linkedin.com/in/ryan-kiruthu/" rel="noopener noreferrer">LinkedIn</a></li>
        <li>Nairobi, Kenya Â· UTC+3</li>
      </ul>
    </div>
  </div>
  <div class="wrap footer__bottom">
    <p>Â© 2026 nxus. Code MIT; documentation and data CC BY 4.0. No external fonts, trackers or third-party scripts.</p>
    <p>Current demonstrator: illustrative product profiles and sourced public indicators. Assessment, valuation and exchange capabilities are in development or proposed unless stated otherwise.</p>
  </div>
</footer>
</body>
</html>
"""



def build_relationships(products, observations) -> list[dict]:
    rels = []
    for product in products:
        for obs in observations:
            if obs["region_id"] != product["origin_region_id"]:
                continue
            status = obs["evidence_status"]
            if status == "unknown":
                scope = "gap"
                desc = "No observation available; the dimension is recorded as an explicit gap for this product profile."
                note = "A gap is not a performance signal."
            elif status == "reported":
                scope = "producer_claim"
                desc = "A claim supplied by the illustrative producer; not independently verified."
                note = "Treat as a claim, not a measurement."
            elif obs["dimension_id"] == "soil" and "point estimate" in obs["geographic_scope"].lower():
                scope = "regional_point_context"
                desc = "Modelled soil context at one coordinate within the production region; not a farm measurement."
                note = "Point estimate from a global soil model; use with its limitation."
            else:
                scope = "country_context"
                desc = "Country-level context for the country where this product is positioned; not a product-level measurement."
                note = "National statistic; illustrative of the production environment, not the product."
            rels.append(
                {
                    "id": f"rel-{product['slug']}-{obs['id']}",
                    "product_id": product["id"],
                    "observation_id": obs["id"],
                    "relationship_description": desc,
                    "relationship_scope": scope,
                    "confidence_note": note,
                }
            )
    return rels


def availability_text(product_obs) -> tuple[str, str]:
    dims = {o["dimension_id"] for o in product_obs if o["evidence_status"] != "unknown"}
    known = len([d for d in DIM_ORDER if d in dims])
    reported = len([o for o in product_obs if o["evidence_status"] == "reported"])
    text = f"{known} of 4 dimensions have a reviewed observation"
    if reported:
        text += f" Â· {reported} producer-reported claim"
    return text, ("complete" if known == 4 else "partial")


def render_explore(products, regions, observations, relationships) -> str:
    region_by_id = {r["id"]: r for r in regions}
    rel_by_product: dict[str, list[str]] = {}
    for rel in relationships:
        rel_by_product.setdefault(rel["product_id"], []).append(rel["observation_id"])
    obs_by_id = {o["id"]: o for o in observations}

    cards = []
    for product in sorted(products, key=lambda p: p["order"]):
        region = region_by_id[product["origin_region_id"]]
        product_obs = [obs_by_id[i] for i in rel_by_product.get(product["id"], []) if i in obs_by_id]
        text, _ = availability_text(product_obs)
        cards.append(
            f"""      <article class="card product-card">
        <a class="product-card__art" href="product-{esc(product['slug'])}.html" aria-hidden="true" tabindex="-1">{art(product['slug'])}</a>
        <div class="card__body">
          <p class="eyebrow">{esc(product['category'])}</p>
          <h2 class="product-card__name"><a href="product-{esc(product['slug'])}.html">{esc(product['name'])}</a></h2>
          <p class="product-card__brand">{esc(product['brand_name'])}</p>
          <p>{esc(product['summary'])}</p>
          <dl class="product-card__facts">
            <dt>Type</dt><dd>{esc(product['product_type'])}</dd>
            <dt>Origin</dt><dd>{esc(region['name'])}, {esc(region['country'])}</dd>
            <dt>Evidence</dt><dd>{esc(text)}</dd>
          </dl>
          <p class="product-card__status">{badge('illustrative')} <span>Brand and product are fictional.</span></p>
          <a class="btn btn--small" href="product-{esc(product['slug'])}.html">Explore the profile</a>
        </div>
      </article>"""
        )

    legend = " ".join(badge(s) for s in ["verified", "reported", "illustrative", "unknown"])
    body = f"""  <header class="page-head">
    <div class="wrap">
      <p class="eyebrow">nxus Â· Explore</p>
      <h1>Three everyday goods, read through the same lens.</h1>
      <p class="lede">Each profile below is a fictional brand and product placed in a real producing region. The resource observations beside them are published indicators where we could source and cite them. Where we could not, the page says so. The first real pilot is planned in Kenya with a coffee cooperative or exporter; these profiles remain a general demonstrator and include an Ethiopian coffee example.</p>
    </div>
  </header>
  <section class="section">
    <div class="wrap">
      <div class="explore-note">
        <p><strong>How to read the cards.</strong> Every profile shows what is known and what is not. A missing observation is shown as missing; it is never counted as good or bad. {legend}</p>
        <p class="small">Evidence labels describe the source, not the product's environmental performance. Illustrative = fictional product profile; Verified source = documented dataset reviewed by us; Reported = supplied by the producer; Not known = no observation included.</p>
      </div>
      <div class="grid-3">
{chr(10).join(cards)}
      </div>
    </div>
  </section>
  <section class="section section--tint">
    <div class="wrap narrow">
      <h2 class="section-title">Why these three?</h2>
      <p>Coffee, cotton and cocoa are different kinds of goods â€” a drink, a garment and a food â€” that all depend on land, water and soil. Showing one method across them is the point: nxus is a general way to read the resource conditions behind a product, not a coffee-only idea.</p>
      <p class="small">The same five fields â€” product, region, resource dimension, observation, source â€” can hold any product that depends on land and water. The first three are illustrative examples chosen to show different evidence situations: a complete profile, one with a clear gap, and one with a producer claim beside sourced data.</p>
      <p><a class="btn btn--ghost btn--small" href="methodology.html">Read the methodology</a></p>
    </div>
  </section>
"""
    return head("Explore the demonstrator â€” nxus", "Three illustrative everyday products â€” coffee, cotton and cocoa â€” with sourced regional resource observations and explicit gaps.", "explore") + body + foot()


def source_cell(s: dict | None) -> str:
    if not s:
        return "â€”"
    title = esc(s["title"])
    if s.get("url"):
        return f'<a href="{esc(s["url"])}" rel="noopener noreferrer">{title}</a>'
    return title


def render_product(product, region, dims, product_obs, sources, relationships) -> str:
    dim_by_id = {d["id"]: d for d in dims}
    source_by_id = {s["id"]: s for s in sources}
    rel_by_obs = {r["observation_id"]: r for r in relationships if r["product_id"] == product["id"]}

    dim_blocks = []
    for dim_id in DIM_ORDER:
        dim = dim_by_id[dim_id]
        obs_list = [o for o in product_obs if o["dimension_id"] == dim_id]
        blocks = []
        for obs in obs_list:
            s = source_by_id.get(obs["source_id"], {})
            src_link = source_cell(s)
            period_text = period(obs)
            if obs["evidence_status"] == "unknown":
                value_html = '<p class="obs__value obs__value--gap">No observation</p>'
            else:
                value_html = f'<p class="obs__value">{esc(obs["display_value"])}</p>'
            rel = rel_by_obs.get(obs["id"], {})
            blocks.append(
                f"""          <article class="obs">
            <div class="obs__top">
              <div class="obs__id">
                <p class="obs__label">{esc(obs['label'])}</p>
                {value_html}
              </div>
              {badge(obs['evidence_status'])}
            </div>
            <p class="obs__means">{esc(obs['what_it_means'])}</p>
            <p class="obs__scope"><span class="meta-key">Scope</span> {esc(obs['geographic_scope'])} <span class="meta-dot" aria-hidden="true">Â·</span> <span class="meta-key">Period</span> {esc(period_text)}</p>
            <details class="prov">
              <summary>Source, method and limitations</summary>
              <div class="prov__body">
                <dl class="prov__list">
                  <dt>Source</dt><dd>{src_link}</dd>
                  <dt>Organisation</dt><dd>{esc(s.get('organisation', 'â€”'))}</dd>
                  <dt>Type</dt><dd>{esc(stype(s.get('source_type', 'â€”')))}</dd>
                  <dt>Method</dt><dd>{esc(obs['methodology'])}</dd>
                  <dt>Limitations</dt><dd>{esc(obs['limitations'])}</dd>
                  <dt>Accessed</dt><dd>{esc(s.get('accessed_at', 'â€”'))}</dd>
                  <dt>Relationship to product</dt><dd>{esc(rel.get('relationship_description', ''))}</dd>
                </dl>
              </div>
            </details>
          </article>"""
            )
        dim_blocks.append(
            f"""        <section class="dim" id="dim-{esc(dim['slug'])}" aria-labelledby="h-{esc(dim['slug'])}">
          <div class="dim__head">
            <p class="eyebrow"><span class="dim__num">{DIM_ORDER.index(dim_id) + 1:02d}</span> Â· {esc(dim['short'])}</p>
            <h3 id="h-{esc(dim['slug'])}">{esc(dim['name'])}</h3>
            <p class="dim__desc">{esc(dim['description'])}</p>
          </div>
          <div class="dim__obs">
{chr(10).join(blocks)}
          </div>
          <p class="dim__does"><span class="meta-key">What this does not tell you.</span> {esc(dim['does_not_tell_you'])}</p>
        </section>"""
        )

    used_sources = []
    seen = set()
    for obs in product_obs:
        sid = obs["source_id"]
        if sid not in seen and sid in source_by_id:
            seen.add(sid)
            used_sources.append(source_by_id[sid])
    source_rows = []
    for s in used_sources:
        source_rows.append(
            f"""            <tr>
              <td>{source_cell(s)}</td>
              <td>{esc(s['organisation'])}</td>
              <td>{esc(stype(s.get('source_type', 'â€”')))}</td>
              <td>{esc(str(s.get('accessed_at', 'â€”')))}</td>
            </tr>"""
        )

    unknowns = [o["label"] for o in product_obs if o["evidence_status"] == "unknown"]
    unknown_items = "".join(f"<li>{esc(u)}</li>" for u in unknowns)
    unknown_block = (
        f"<ul>{unknown_items}</ul>" if unknowns else ""
    )

    report_claims = [o for o in product_obs if o["evidence_status"] == "reported"]
    claim_note = ""
    if report_claims:
        labels = ", ".join(o["label"] for o in report_claims)
        claim_note = f'<p class="callout callout--plain"><strong>One claim is shown as reported, not verified:</strong> {esc(labels)}. It is presented beside the sourced statistics so the difference in evidence is visible.</p>'

    body = f"""  <header class="page-head product-head">
    <div class="wrap product-head__grid">
      <div>
        <p class="eyebrow">{esc(product['category'])} Â· Illustrative profile</p>
        <h1>{esc(product['name'])}</h1>
        <p class="lede">{esc(product['description'])}</p>
        <p class="product-head__cta"><a class="btn" href="compare.html?product={esc(product['slug'])}">Compare this product</a> <a class="btn btn--ghost" href="explore.html">All products</a></p>
      </div>
      <div class="product-head__art">{art(product['slug'])}</div>
    </div>
  </header>

  <section class="section section--tint">
    <div class="wrap">
      <dl class="identity">
        <div><dt>Brand</dt><dd>{esc(product['brand_name'])}</dd></div>
        <div><dt>Type</dt><dd>{esc(product['product_type'])}</dd></div>
        <div><dt>Origin</dt><dd>{esc(region['name'])}, {esc(region['country'])}</dd></div>
        <div><dt>Profile status</dt><dd>{badge('illustrative')} Fictional brand and product</dd></div>
      </dl>
      <p class="small identity-note">{esc(product['data_note'])}</p>
    </div>
  </section>

  <section class="section" id="origin">
    <div class="wrap narrow">
      <p class="eyebrow">01 Â· Origin and production context</p>
      <h2 class="section-title">{esc(region['name'])}, {esc(region['country'])}</h2>
      <p>{esc(region['description'])}</p>
      <p class="small">Position shown as an approximate centre: {esc(region['latitude'])}Â°, {esc(region['longitude'])}Â° ({esc(region['geographic_precision'])}). No farm, supplier or certification is identified anywhere in this profile.</p>
    </div>
  </section>

  <section class="section section--tint" id="resources">
    <div class="wrap">
      <p class="eyebrow">02 Â· Resource profile</p>
      <h2 class="section-title">Four questions about the conditions behind production.</h2>
      <p class="section-intro">Each dimension states what was examined, the observation, its evidence status, its source and its limits. Open â€œSource, method and limitationsâ€ to inspect any number.</p>
      <div class="dims">
{chr(10).join(dim_blocks)}
      </div>
      <p class="small dims-note">Evidence labels describe the evidence, not the product's environmental performance. A missing observation is shown as missing and is not evidence of good or poor performance.</p>
    </div>
  </section>

  <section class="section section--tint" id="evidence">
    <div class="wrap">
      <p class="eyebrow">03 Â· Evidence and provenance</p>
      <h2 class="section-title">Where the information comes from.</h2>
      <div class="table-wrap">
        <table class="table">
          <caption class="visually-hidden">Sources used on this product page</caption>
          <thead><tr><th scope="col">Source</th><th scope="col">Organisation</th><th scope="col">Type</th><th scope="col">Accessed</th></tr></thead>
          <tbody>
{chr(10).join(source_rows)}
          </tbody>
        </table>
      </div>
    </div>
  </section>

  <section class="section" id="meaning">
    <div class="wrap narrow">
      <p class="eyebrow">04 Â· What this information means</p>
      <h2 class="section-title">Context, not a verdict on {esc(product['name'])}.</h2>
      <p>This page brings together what is known about the conditions in the country and region where {esc(product['name'])} is positioned. The sourced statistics describe the national production environment. The modelled soil value, where one is present, describes a single coordinate. A producer claim is labelled as a claim.</p>
      <p><strong>None of it is a measurement of this product's farm, water use, soil change or land footprint.</strong> It is the context a careful reader can check before deciding what else they need to know.</p>
    </div>
  </section>

  <section class="section section--tint" id="unknown">
    <div class="wrap narrow">
      <p class="eyebrow">05 Â· What we do not know</p>
      <h2 class="section-title">The gaps are part of the page.</h2>
      {unknown_block}
      <ul>
        <li>No farm-level measurement of water use, soil change or land footprint is included for this product.</li>
        <li>No assessment of whether this product is sustainable, or better than another product, is offered.</li>
        <li>No price, valuation or score is attached to the resource information here.</li>
      </ul>
      <p class="small">If a value is missing, it must not be read as good or poor performance. See the <a href="methodology.html">methodology</a> for how gaps are treated.</p>
    </div>
  </section>

  <section class="section">
    <div class="wrap narrow">
      <p class="eyebrow">06 Â· Compare</p>
      <h2 class="section-title">See this profile beside another.</h2>
      <p>Comparison shows numeric indicators only where units, scope, method and period are compatible, and explains where they are not. Assessment and valuation layers are in development; this demonstrator covers evidence and comparison only.</p>
      <p><a class="btn" href="compare.html?product={esc(product['slug'])}">Compare {esc(product['name'])}</a> <a class="btn btn--ghost" href="explore.html">Explore all products</a></p>
    </div>
  </section>
"""
    return head(f"{product['name']} â€” nxus", f"Illustrative {product['category'].lower()} profile set in {region['name']}, {region['country']}, with sourced regional resource observations and explicit gaps.", "explore") + body + foot()


def main() -> int:
    products = load("products.json")
    regions = load("regions.json")
    dims = load("dimensions.json")
    observations = load("observations.json")
    sources = load("sources.json")

    relationships = build_relationships(products, observations)
    (DATA / "relationships.json").write_text(
        json.dumps(relationships, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
    )

    region_by_id = {r["id"]: r for r in regions}
    obs_by_region: dict[str, list[dict]] = {}
    for obs in observations:
        obs_by_region.setdefault(obs["region_id"], []).append(obs)

    (WEB / "explore.html").write_text(
        render_explore(products, regions, observations, relationships), encoding="utf-8"
    )
    for product in products:
        product_obs = obs_by_region.get(product["origin_region_id"], [])
        page = render_product(
            product,
            region_by_id[product["origin_region_id"]],
            dims,
            product_obs,
            sources,
            relationships,
        )
        (WEB / f"product-{product['slug']}.html").write_text(page, encoding="utf-8")

    bundle = {
        "generated_at": "2026-12-16",
        "products": products,
        "regions": regions,
        "dimensions": dims,
        "observations": observations,
        "relationships": relationships,
        "sources": sources,
    }
    (ASSETS / "lens-data.js").write_text(
        "// Generated by scripts/build_lens.py from data/lens/*.json. Do not edit by hand.\n"
        "window.nxus_LENS = " + json.dumps(bundle, indent=2, ensure_ascii=False) + ";\n",
        encoding="utf-8",
    )
    print(f"relationships: {len(relationships)}")
    print(f"products: {len(products)} | observations: {len(observations)} | sources: {len(sources)}")
    print("wrote web/explore.html, web/product-*.html, web/assets/lens-data.js, data/lens/relationships.json")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
