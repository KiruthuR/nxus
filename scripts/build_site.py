"""Build the hand-written nxus site pages around the unified business positioning.

Writes: web/index.html, platform.html, for-business.html, methodology.html,
about.html, valuation.html, contact.html, deck.html

Run from the repository root:
    python scripts/build_site.py

The brand is always lowercase `nxus`. The current demonstrator is described
precisely, and the capabilities nxus is developing are marked as such.
"""
from __future__ import annotations

import html
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
WEB = ROOT / "web"

NAV_ITEMS = [
    ("platform.html", "Platform", "platform"),
    ("explore.html", "Explore", "explore"),
    ("for-business.html", "For business", "business"),
    ("methodology.html", "Methodology", "methodology"),
    ("valuation.html", "Valuation", "valuation"),
    ("about.html", "About", "about"),
]

SOURCES = {
    "eudr": ("European Commission, Access2Markets, “Delay until December 2026 and other developments in the implementation of the EUDR Regulation”, 28 Jan 2026", "https://trade.ec.europa.eu/access-to-markets/en/news/delay-until-december-2026-and-other-developments-implementation-eudr-regulation"),
    "espr": ("European Commission, “Textile apparel and the Digital Product Passport”, accessed 16 Dec 2026", "https://single-market-economy.ec.europa.eu/single-market/digital-product-passport/textile-apparel_en"),
    "csddd": ("Covington & Burling, “EU CSDDD/CSRD Omnibus Published in Official Journal”, 27 Feb 2026 (on Directive (EU) 2026/470)", "https://www.cov.com/en/news-and-insights/insights/2026/02/eu-csddd-csrd-omnibus-published-in-official-journal-transposition-delegated-acts-and-guidelines-are-next"),
    "dpp": ("Policy2050, “Digital Product Passport (DPP) Platforms Market — $1.8B by 2030”, via Research and Markets, March 2026", "https://www.researchandmarkets.com/reports/6233902/digital-product-passport-dpp-platforms"),
    "ethiopia": ("Ethiopian News Agency, “Ethiopia's Coffee Export Earnings Reach Historic U.S.$3 Billion Milestone”, 3 Jul 2026, via AllAfrica", "https://allafrica.com/stories/202607030377.html"),
    "uganda": ("Uganda Coffee Development Authority, “Monthly Coffee Report — December 2025”", "https://ugandacoffee.go.ug/sites/default/files/2026-02/03-December%202025%20Report%20pptx.pdf_final.pdf"),
    "ecovadis": ("EcoVadis, “Plans and Pricing”, accessed 16 Dec 2026 (annual fees vary by company size; quote-based)", "https://ecovadis.com/plans-pricing/"),
}


def head(title: str, description: str, active: str = "") -> str:
    links = []
    for href, label, key in NAV_ITEMS:
        cur = ' aria-current="page"' if key == active else ""
        links.append(f'<a href="{href}"{cur}>{label}</a>')
    nav = "\n      ".join(links)
    return f"""<!doctype html>
<html lang="en-GB">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{html.escape(title)}</title>
  <meta name="description" content="{html.escape(description)}">
  <meta name="theme-color" content="#f7f5f0">
  <meta property="og:type" content="website">
  <meta property="og:title" content="{html.escape(title)}">
  <meta property="og:description" content="{html.escape(description)}">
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
      {nav}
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
        <li><a href="valuation.html">Valuation</a></li>
        <li><a href="methodology.html">Methodology</a></li>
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
        <li>Nairobi, Kenya · UTC+3</li>
      </ul>
    </div>
  </div>
  <div class="wrap footer__bottom">
    <p>© 2026 nxus. Code MIT; documentation and data CC BY 4.0. No external fonts, trackers or third-party scripts.</p>
    <p>Current demonstrator: illustrative product profiles and sourced public indicators. Assessment, valuation and exchange capabilities are in development or proposed unless stated otherwise.</p>
  </div>
</footer>
</body>
</html>
"""


def page(title: str, desc: str, active: str, body: str) -> str:
    return head(title, desc, active) + body + foot()


def pill(status: str) -> str:
    labels = {
        "now": "Working today",
        "build": "In development",
        "design": "Designed / proposed",
        "research": "Research prototype",
    }
    return f'<span class="pill pill--{status}">{labels[status]}</span>'


def src(key: str) -> str:
    text, url = SOURCES[key]
    return f'<a href="{url}" rel="noopener noreferrer">{html.escape(text)}</a>'


def build_index() -> str:
    body = f"""
  <section class="hero">
    <div class="wrap hero__grid">
      <div>
        <p class="eyebrow">nxus · open economic intelligence infrastructure</p>
        <h1>What if the price of a product reflected what it actually takes to produce it?</h1>
        <p class="lede">A product has a price, but that price rarely tells us what production actually takes, what ecological conditions make it possible, or who receives the value created along the way. nxus is building the infrastructure to make those relationships visible and economically consequential.</p>
        <div class="hero__actions">
          <a class="btn" href="explore.html">Explore the working demonstrator</a>
          <a class="btn btn--ghost" href="for-business.html">For business</a>
        </div>
        <p class="hero__note">Current demonstrator: three illustrative product profiles with sourced regional indicators. Product-level assessment, valuation and QR-linked identity are in development.</p>
      </div>
      <div class="hero__art" aria-hidden="true">
        <svg viewBox="0 0 560 440" role="presentation" focusable="false">
          <rect width="560" height="440" fill="#efe9dd"/>
          <path d="M0 300 C 120 250 200 330 300 300 C 400 270 470 320 560 290 L560 440 L0 440Z" fill="#d9d2c5"/>
          <path d="M0 340 C 130 300 230 370 340 338 C 440 310 500 350 560 330 L560 440 L0 440Z" fill="#c9b79c"/>
          <path d="M0 385 C 120 350 240 410 360 378 C 450 356 510 390 560 372 L560 440 L0 440Z" fill="#8a4a32" opacity="0.85"/>
          <circle cx="330" cy="150" r="118" fill="none" stroke="#14110f" stroke-width="2"/>
          <circle cx="330" cy="150" r="82" fill="#1b5e4f" opacity="0.14"/>
          <circle cx="330" cy="150" r="46" fill="#1b5e4f" opacity="0.86"/>
          <circle cx="230" cy="92" r="10" fill="#b4552d"/>
          <circle cx="432" cy="232" r="14" fill="#d9d2c5"/>
          <path d="M212 150 H 200 M448 150 H 460 M330 32 V 20" stroke="#14110f" stroke-width="2"/>
        </svg>
      </div>
    </div>
  </section>

  <section class="section section--tint" aria-labelledby="gap">
    <div class="wrap">
      <p class="eyebrow">The gap</p>
      <h2 class="section-title" id="gap">Prices move value. They leave the conditions of production outside the price.</h2>
      <div class="grid-3" style="margin-top:1.8rem">
        <div class="panel">
          <h3>Producers</h3>
          <p>The ecological care, land condition and stewardship behind a harvest rarely earn a recognisable place in the price or in the buyer's assessment.</p>
        </div>
        <div class="panel">
          <h3>Brands, manufacturers and retailers</h3>
          <p>Supply-chain information is fragmented across suppliers, regions and formats. Claims about origin, resources and practices are hard to verify and harder to compare.</p>
        </div>
        <div class="panel">
          <h3>Importers, lenders and insurers</h3>
          <p>Buyers and financiers can see price and delivery. They struggle to see the resource dependencies, ecological exposure and evidence behind the product.</p>
        </div>
      </div>
      <p class="small" style="margin-top:1.2rem">Traders, exporters and cooperatives sit between the two sides. They carry the evidence burden without the tools to make it count.</p>
    </div>
  </section>

  <section class="section" aria-labelledby="why-now">
    <div class="wrap">
      <p class="eyebrow">Why now</p>
      <h2 class="section-title" id="why-now">The demand for product-level environmental evidence is arriving on a schedule.</h2>
      <div class="stat-grid">
        <div class="stat">
          <p class="stat__num">30 Dec 2026</p>
          <p>EU deforestation rules apply to medium and large operators placing coffee and other listed commodities on the EU market. Micro and small operators follow on 30 June 2027.</p>
          <p class="stat__src">Source: {src('eudr')}</p>
        </div>
        <div class="stat">
          <p class="stat__num">Q4 2027</p>
          <p>Planned adoption of the ESPR delegated act for textiles, bringing textile-specific Digital Product Passport requirements. Other product groups follow through delegated acts.</p>
          <p class="stat__src">Source: {src('espr')}</p>
        </div>
        <div class="stat">
          <p class="stat__num">$0.27bn → $1.8bn</p>
          <p>Projected growth of Digital Product Passport platforms, 2025 to 2030 (about 46% CAGR), while policy-driven due diligence expands. Scenario estimate, not a forecast of nxus revenue.</p>
          <p class="stat__src">Source: {src('dpp')}</p>
        </div>
      </div>
      <p class="small" style="margin-top:1.2rem">Coffee is already in scope for EU deforestation due diligence. Ethiopia alone exported a record $3bn of coffee in FY2025/26, sourced from more than four million smallholder farmers. {src('ethiopia')}</p>
    </div>
  </section>

  <section class="section section--tint" aria-labelledby="architecture">
    <div class="wrap">
      <p class="eyebrow">The platform</p>
      <h2 class="section-title" id="architecture">One connected system: measure, assess, value, exchange.</h2>
      <p class="section-intro">nxus is building four connected capabilities. They are not four products; each layer makes the next one possible.</p>
      <div class="grid-4" style="margin-top:1.8rem">
        <div class="panel layer">
          <p class="layer__num">01</p>
          <h3>nxus Data</h3>
          <p class="layer__verb">Measure</p>
          <p>Environmental, geographical and productive information — water, soil, land, energy, practices, origin and supply chain — from direct measurement, remote sensing, models, producer reports and public statistics.</p>
          <p>{pill('now')} Public regional indicators and evidence records. {pill('build')} Product and producer records.</p>
        </div>
        <div class="panel layer">
          <p class="layer__num">02</p>
          <h3>nxus Assessment</h3>
          <p class="layer__verb">Evaluate</p>
          <p>Product environmental profiles, producer-level assessments, dimension-specific scoring, benchmarking and performance over time — with evidence confidence and transparent methodology.</p>
          <p>{pill('build')} Assessment design and pilot. {pill('design')} Scoring and benchmarking.</p>
        </div>
        <div class="panel layer">
          <p class="layer__num">03</p>
          <h3>nxus Valuation</h3>
          <p class="layer__verb">Value</p>
          <p>Environmental cost estimates, scarcity signals, shadow prices and resource-adjusted valuation — with assumptions and uncertainty made explicit.</p>
          <p>{pill('research')} Synthetic shadow-price simulator. {pill('build')} Product-level valuation methods.</p>
        </div>
        <div class="panel layer">
          <p class="layer__num">04</p>
          <h3>nxus Exchange</h3>
          <p class="layer__verb">Participate</p>
          <p>How measurement and valuation inform commercial exchange, allocation of benefits, producer participation, ownership and governance of methods and data.</p>
          <p>{pill('design')} Allocation and governance model. No live currency, token or settlement.</p>
        </div>
      </div>
      <p style="margin-top:1.6rem"><a class="btn btn--ghost" href="platform.html">Explore the platform architecture</a></p>
    </div>
  </section>

  <section class="section" aria-labelledby="journey">
    <div class="wrap">
      <p class="eyebrow">The product experience</p>
      <h2 class="section-title" id="journey">A product-linked nxus identity: scan the label, see the evidence.</h2>
      <p class="section-intro">Imagine a coffee bag, a cotton shirt or a chocolate bar carrying a QR code. Scanning it opens a live record of the product: where it came from, the conditions behind it, how it is assessed, and what remains unknown. The label is not a certification. It is an access point to evidence.</p>
      <div class="journey">
        <div class="journey__step"><span class="journey__n">01</span><h3>Scan</h3><p>A QR code on the product or its label.</p></div>
        <div class="journey__step"><span class="journey__n">02</span><h3>Product record</h3><p>Origin, producer (where disclosure is permitted), product type and evidence.</p></div>
        <div class="journey__step"><span class="journey__n">03</span><h3>Measure</h3><p>Water, soil, land and resilience — measured, modelled, reported or unknown.</p></div>
        <div class="journey__step"><span class="journey__n">04</span><h3>Assess</h3><p>Dimension-specific comparison and benchmarking against relevant alternatives.</p></div>
        <div class="journey__step"><span class="journey__n">05</span><h3>Value</h3><p>Environmental cost or resource-valuation estimates, where evidence supports them.</p></div>
        <div class="journey__step"><span class="journey__n">06</span><h3>Participate</h3><p>Producers and affected people help shape the metrics and the rules.</p></div>
      </div>
      <p class="small" style="margin-top:1.2rem">Steps 1–3 are represented in the working demonstrator and concept preview; assessment and valuation are in development; governance and exchange are designed and proposed. <a href="passport-coffee.html">See the concept product identity page</a> (clearly labelled concept; illustrative product).</p>
    </div>
  </section>

  <section class="section section--tint" aria-labelledby="today">
    <div class="wrap">
      <p class="eyebrow">What exists today</p>
      <h2 class="section-title" id="today">A working demonstrator of the evidence and comparison layer.</h2>
      <div class="split">
        <div>
          <h3>{pill('now')} Working now</h3>
          <ul class="tick-list">
            <li>Three illustrative product profiles (coffee, cotton apparel, cocoa) with four resource dimensions.</li>
            <li>16 observations: 13 verified indicators from the World Bank and ISRIC SoilGrids, one reported producer claim and two explicit gaps.</li>
            <li>Comparisons that refuse to compare what is not comparable.</li>
            <li>A synthetic shadow-price simulator and an open-source linear value model.</li>
            <li>An open repository with data, generator and tests.</li>
          </ul>
        </div>
        <div>
          <h3>{pill('build')} In development</h3>
          <ul class="tick-list">
            <li>Product-level and producer-level measurements, including remote sensing and on-farm data with consent.</li>
            <li>nxus Assessment: dimension-specific scoring, benchmarking and evidence confidence.</li>
            <li>Environmental cost estimation and resource-adjusted valuation.</li>
            <li>QR-linked product identity and a product journey from consumer to supply-chain user.</li>
            <li>First paid pilots in coffee with East African exporters and EU buyers.</li>
          </ul>
        </div>
      </div>
      <p style="margin-top:1.4rem"><a class="btn" href="explore.html">Open the demonstrator</a> <a class="btn btn--ghost" href="methodology.html">Read the methodology</a></p>
    </div>
  </section>

  <section class="section" aria-labelledby="who">
    <div class="wrap">
      <p class="eyebrow">Who it serves</p>
      <h2 class="section-title" id="who">Built for the people who carry the evidence and make the decisions.</h2>
      <div class="grid-3" style="margin-top:1.6rem">
        <div class="panel"><h3>Producers and cooperatives</h3><p>A verifiable record of their production and ecological conditions; a stronger position in negotiations; a route to participate in how value is assessed and shared.</p></div>
        <div class="panel"><h3>Brands and manufacturers</h3><p>Product-level evidence and assessment for sourcing, claims and product communication — without inventing what they do not know.</p></div>
        <div class="panel"><h3>Retailers and importers</h3><p>Comparable supplier and product intelligence; due-diligence evidence; a QR-linked product experience for customers.</p></div>
        <div class="panel"><h3>Financial institutions and insurers</h3><p>Ecological exposure and resource dependencies in a form that can inform assessment and pricing.</p></div>
        <div class="panel"><h3>Public institutions and programmes</h3><p>Open methods and evidence infrastructure that can support public policy, standards and development programmes.</p></div>
        <div class="panel"><h3>Researchers and technologists</h3><p>An open repository, documented methods and a data model to challenge, reproduce and extend.</p></div>
      </div>
    </div>
  </section>

  <section class="section section--tint">
    <div class="wrap narrow">
      <p class="eyebrow">Business model</p>
      <h2 class="section-title">The consumer access point is free. Commercial users pay for the intelligence.</h2>
      <p>We intend to earn revenue from commercial customers — exporters, brands, manufacturers, retailers, importers, lenders and insurers — for product and supplier assessment, data integration, benchmarking, reporting and access to the platform. Consumers would scan a product label at no charge. Producers would not be charged to access their own underlying data, and participation would not be conditional on surrendering data rights.</p>
      <p class="small">This is the commercial model nxus is developing. No paid customer, partnership or pilot exists yet. See <a href="for-business.html">For business</a> for the pilot process.</p>
    </div>
  </section>

  <section class="cta-band" aria-labelledby="cta">
    <div class="wrap">
      <p class="eyebrow" style="color:#a79d8c">Work with nxus</p>
      <h2 id="cta">Bring a product, a region or a question we can test.</h2>
      <p>We are looking for a first coffee pilot: an exporter, cooperative, roaster or importer willing to test a 90-day assessment on one product line and one region. We are also open to data partnerships and research collaboration.</p>
      <p><a class="btn" href="contact.html">Start a conversation</a> <a class="btn btn--ghost" href="for-business.html">How a pilot works</a></p>
    </div>
  </section>
"""
    return page("nxus — open economic intelligence for the value behind every product", "nxus is building open economic intelligence infrastructure that connects the ecological and productive foundations of goods to how they are measured, assessed, valued and exchanged.", "", body)


def build_platform() -> str:
    body = f"""
  <header class="page-head">
    <div class="wrap">
      <p class="eyebrow">Platform</p>
      <h1>One platform: measure, assess, value, exchange.</h1>
      <p class="lede">nxus is building open economic intelligence infrastructure. Four connected capabilities turn the ecological and productive conditions behind goods into evidence that can be measured, compared, valued and acted on.</p>
    </div>
  </header>

  <section class="section">
    <div class="wrap">
      <div class="layers">
        <article class="layer-block">
          <div class="layer-block__head">
            <p class="eyebrow">Layer 1 · nxus Data</p>
            <h2>Measure.</h2>
            <p>{pill('now')} <span class="small">Current demonstrator: sourced public regional indicators and explicit evidence records. Product and producer-level measurement: {pill('build')}</span></p>
          </div>
          <div class="layer-block__body">
            <p>nxus Data brings together the environmental, geographical, agricultural and supply-chain information behind a product: water use and water stress, soil health and soil organic carbon, land use and land footprint, biodiversity and habitat context, energy and material inputs, production methods, resource efficiency, climate and production resilience, origin and supply chain.</p>
            <p>It distinguishes sources explicitly: direct measurement, remote-sensing estimate, modelled estimate, producer-reported information, and regional contextual indicator. A national indicator is never presented as a product measurement.</p>
            <p><a href="explore.html">See the current evidence records →</a> · <a href="methodology.html">Read the measurement and evidence model →</a></p>
          </div>
        </article>

        <article class="layer-block">
          <div class="layer-block__head">
            <p class="eyebrow">Layer 2 · nxus Assessment</p>
            <h2>Evaluate.</h2>
            <p>{pill('build')} In development · {pill('design')} scoring, benchmarking and assessment records</p>
          </div>
          <div class="layer-block__body">
            <p>nxus Assessment develops methods for assessing and comparing products, producers and production systems: product environmental profiles, producer-level performance, dimension-specific scoring, benchmarking, comparison across production methods, performance over time, and evidence confidence.</p>
            <p>Scoring and ranking are not excluded. They must be defensible: underlying metrics, assumptions and uncertainty exposed; no oversimplified composite that conceals material differences between products.</p>
            <p>nxus intends to provide the evidence and assessment infrastructure that supports independent certification, assurance or compliance. nxus does not currently certify products or issue recognised certification; that requires accreditation and institutional arrangements we do not yet have.</p>
          </div>
        </article>

        <article class="layer-block">
          <div class="layer-block__head">
            <p class="eyebrow">Layer 3 · nxus Valuation</p>
            <h2>Value.</h2>
            <p>{pill('research')} Synthetic shadow-price simulator · {pill('build')} product-level environmental cost and resource-adjusted valuation</p>
          </div>
          <div class="layer-block__body">
            <p>nxus Valuation connects measurement to economic analysis: environmental cost estimation, resource scarcity signals, shadow pricing, marginal resource values, resource-adjusted valuation, scenario modelling and distributional analysis.</p>
            <p>We keep four things distinct: a <strong>market price</strong>; an <strong>estimated environmental cost</strong>; a <strong>modelled economic value</strong>; and a <strong>shadow price</strong> (the marginal value of relaxing a constraint in a model). None is automatically the intrinsic value of nature.</p>
            <p><a href="valuation.html">How valuation works, and what it is not →</a> · <a href="app/">Open the synthetic simulator →</a></p>
          </div>
        </article>

        <article class="layer-block">
          <div class="layer-block__head">
            <p class="eyebrow">Layer 4 · nxus Exchange</p>
            <h2>Participate.</h2>
            <p>{pill('design')} Designed and proposed · no live currency, token or settlement</p>
          </div>
          <div class="layer-block__body">
            <p>nxus Exchange explores how measurements and valuations can inform commercial exchange, the allocation of economic benefits, producer participation, ownership, collective decision-making and the governance of valuation methods and data.</p>
            <p>The people represented by an economic model should have meaningful opportunities to shape it. That is a design ambition, not an existing capability. The pathway starts with scoped consent, transparent methods, contestability and producer-visible records — and only later considers allocation rules, instruments or exchange mechanisms.</p>
          </div>
        </article>
      </div>
    </div>
  </section>

  <section class="section section--tint" aria-labelledby="status">
    <div class="wrap">
      <p class="eyebrow">Current and planned</p>
      <h2 class="section-title" id="status">What is implemented, demonstrated, designed or proposed.</h2>
      <div class="table-wrap">
        <table class="table">
          <thead><tr><th scope="col">Capability</th><th scope="col">Status</th><th scope="col">What exists today</th><th scope="col">What comes next</th></tr></thead>
          <tbody>
            <tr><td>Evidence explorer</td><td>{pill('now')}</td><td>Three illustrative profiles, four dimensions, 16 observations (13 sourced), evidence badges, provenance drawers, gaps, comparison.</td><td>Real partner profiles; more categories and regions; product-level data.</td></tr>
            <tr><td>Product-level measurement</td><td>{pill('build')}</td><td>Not yet: only public regional indicators.</td><td>Farm/cooperative data with consent, soil sampling, remote sensing and traceable supply-chain records.</td></tr>
            <tr><td>Assessment and scoring</td><td>{pill('build')}</td><td>Design and methodology work; no published score.</td><td>Dimension-specific indicators, benchmarking, confidence and transparent assessment records.</td></tr>
            <tr><td>Valuation</td><td>{pill('research')}</td><td>Synthetic shadow-price simulator and open linear value model (MVU unit, not money).</td><td>Environmental cost estimation, resource-adjusted valuation and sensitivity testing with pilot data.</td></tr>
            <tr><td>QR-linked identity</td><td>{pill('design')}</td><td><a href="passport-coffee.html">Concept preview</a> using illustrative data.</td><td>Product passport prototype with partner products.</td></tr>
            <tr><td>Exchange and participation</td><td>{pill('design')}</td><td>Governance principles and data model.</td><td>Participatory review of metrics, allocation testing in the simulator, pilot governance.</td></tr>
          </tbody>
        </table>
      </div>
    </div>
  </section>

  <section class="section" aria-labelledby="product">
    <div class="wrap narrow">
      <p class="eyebrow">Product experience</p>
      <h2 class="section-title" id="product">From a consumer scan to a commercial decision.</h2>
      <p>A product-linked nxus identity would connect two audiences through one record. A consumer scans a QR code and sees where the product came from, what resources were involved, how it is assessed and what is unknown. A commercial user sees the same record with the evidence, confidence and provenance they need for sourcing, due diligence or product communication.</p>
      <p>The label is an access point to evidence and assessment — not a certification, and not a single score without its working.</p>
      <p><a class="btn" href="passport-coffee.html">Open the concept product identity</a> <a class="btn btn--ghost" href="for-business.html">See the commercial use</a></p>
    </div>
  </section>
"""
    return page("Platform — nxus", "The nxus platform: nxus Data (measure), nxus Assessment (evaluate), nxus Valuation (value) and nxus Exchange (participate) — with current and planned capabilities clearly distinguished.", "platform", body)


def build_business() -> str:
    body = f"""
  <header class="page-head">
    <div class="wrap">
      <p class="eyebrow">For business</p>
      <h1>Product intelligence for the teams that source, describe and defend products.</h1>
      <p class="lede">Exporters, brands, manufacturers, retailers and importers face the same problem: they are asked to prove more about products than their information can support. nxus is building the evidence and assessment layer that makes those claims checkable.</p>
    </div>
  </header>

  <section class="section">
    <div class="wrap">
      <p class="eyebrow">Where it starts</p>
      <h2 class="section-title">A narrow, urgent first use: coffee entering the EU.</h2>
      <p>The EU deforestation regulation applies to coffee. From 30 December 2026, medium and large operators placing coffee on the EU market must meet due-diligence obligations; micro and small operators follow on 30 June 2027 (<a href="{SOURCES['eudr'][1]}" rel="noopener noreferrer">European Commission, 28 Jan 2026</a>). Ethiopia exported a record $3bn of coffee in FY2025/26 (<a href="{SOURCES['ethiopia'][1]}" rel="noopener noreferrer">Ethiopian News Agency, 3 Jul 2026</a>). Buyers need traceable evidence; exporters need to supply it without losing their position in the chain.</p>
      <p>nxus starts with one product line and one region: a 90-day paid pilot that produces a product dossier, an evidence record and a QR-linked concept product page. From there it expands to assessment across a supplier base.</p>
    </div>
  </section>

  <section class="section section--tint">
    <div class="wrap">
      <p class="eyebrow">Problems we work on</p>
      <h2 class="section-title">Four jobs a commercial team recognises.</h2>
      <div class="grid-2" style="margin-top:1.6rem">
        <div class="panel">
          <h3>Due-diligence evidence without starting from zero</h3>
          <p>For exporters, cooperatives and their EU buyers: a structured record of origin, production context, resource indicators, evidence status and gaps — ready for the due-diligence conversation.</p>
        </div>
        <div class="panel">
          <h3>Product-level environmental assessment</h3>
          <p>Dimension-specific measurement and benchmarking — water, soil, land, resilience — with confidence and methodology exposed, rather than a single unexplained sustainability score.</p>
        </div>
        <div class="panel">
          <h3>Comparable supplier intelligence</h3>
          <p>The same fields, the same evidence classes and the same comparability rules across suppliers and regions, so procurement can ask better questions and compare responsibly.</p>
        </div>
        <div class="panel">
          <h3>Product communication and QR-linked identity</h3>
          <p>A consumer-facing evidence page connected to the same record: what is known, what is verified, what is reported, what is unknown. No invented claims; no hidden gaps.</p>
        </div>
      </div>
    </div>
  </section>

  <section class="section">
    <div class="wrap narrow">
      <p class="eyebrow">How a pilot works</p>
      <h2 class="section-title">Ninety days. One product line. One region.</h2>
      <ol class="tick-list">
        <li><strong>Scope (week 1).</strong> Choose one product line, one region and one decision (due diligence, supplier assessment, product communication).</li>
        <li><strong>Evidence (weeks 2–5).</strong> Assemble public indicators, partner records and, where available and consented, farm or cooperative data. Each item carries its evidence status and source.</li>
        <li><strong>Assessment (weeks 5–8).</strong> Produce a product dossier and a dimension-specific assessment using the nxus methodology. Show the gaps.</li>
        <li><strong>Experience (weeks 7–10).</strong> Publish a prototype evidence page and QR-linked concept identity for the product; test comprehension with a small group.</li>
        <li><strong>Review (weeks 10–13).</strong> Evaluate what the evidence changed: a supplier question, a due-diligence file, a claim or a sourcing decision. Decide whether to continue.</li>
      </ol>
      <p style="margin-top:1.4rem">A paid pilot is fixed-fee and scoped before work starts. Pricing hypotheses are being tested with early partners; they are not published as a rate card while the product is still being validated. Producers are not charged for access to their own data.</p>
    </div>
  </section>

  <section class="section section--tint">
    <div class="wrap narrow">
      <p class="eyebrow">Honest boundaries</p>
      <h2 class="section-title">What nxus is not — yet.</h2>
      <ul class="clean-list">
        <li><strong>Not a certification or audit body.</strong> nxus builds evidence and assessment infrastructure; independent certification and assurance require accreditation and institutional partners we do not yet have.</li>
        <li><strong>Not an enterprise dashboard today.</strong> The commercial product is in development; the current demonstrator is a small evidence explorer.</li>
        <li><strong>Not a guarantee of a sustainability claim.</strong> We show evidence, method and uncertainty; a buyer or regulator may still reach a different conclusion.</li>
        <li><strong>No customers, pilots or partnerships yet.</strong> We are looking for our first coffee pilot and are open about that.</li>
      </ul>
      <p style="margin-top:1.2rem"><a class="btn" href="contact.html">Discuss a pilot</a> <a class="btn btn--ghost" href="platform.html">See the platform</a></p>
    </div>
  </section>
"""
    return page("For business — nxus", "Product intelligence for exporters, brands, retailers and importers: due-diligence evidence, product-level assessment, comparable supplier intelligence and QR-linked product identity. First coffee pilots open.", "business", body)


def build_methodology() -> str:
    body = f"""
  <header class="page-head">
    <div class="wrap">
      <p class="eyebrow">Methodology</p>
      <h1>Evidence, assessment, valuation — and what is still being built.</h1>
      <p class="lede">nxus is developing an evidence and assessment system for products. This page explains how the current demonstrator classifies evidence, compares indicators and uses a valuation model — and how the assessment and valuation layers being developed will work.</p>
    </div>
  </header>

  <section class="section">
    <div class="wrap narrow">
      <p class="eyebrow">Current stage</p>
      <h2 class="section-title">What the demonstrator does, and what is in development.</h2>
      <div class="grid-2">
        <div class="panel">
          <h3>{pill('now')} In the demonstrator</h3>
          <ul class="clean-list">
            <li>Three illustrative product profiles across coffee, cotton and cocoa.</li>
            <li>Four resource dimensions: water, soil, land and ecosystems, production resilience.</li>
            <li>16 observations with evidence status, provenance, scope, period, method and limitations.</li>
            <li>Comparison only where indicators are genuinely like-for-like.</li>
            <li>A synthetic shadow-price simulator and open linear value model.</li>
          </ul>
        </div>
        <div class="panel">
          <h3>{pill('build')} In development / {pill('design')} proposed</h3>
          <ul class="clean-list">
            <li>Product-level and producer-level measurement with consent.</li>
            <li>Dimension-specific assessment scores, benchmarking and assessment records.</li>
            <li>Environmental cost estimation and resource-adjusted valuation.</li>
            <li>QR-linked product identity and the commercial assessment workflow.</li>
            <li>Participatory review of metrics and valuation authority.</li>
          </ul>
        </div>
      </div>
      <p class="callout" style="margin-top:1.2rem"><strong>Current data boundary.</strong> The current demonstrator uses sourced regional indicators for illustrative (fictional) product profiles. It does not yet contain product-level measurements, supplier data or assessed scores. We state this on every relevant page.</p>
    </div>
  </section>

  <section class="section section--tint">
    <div class="wrap narrow">
      <p class="eyebrow">Evidence classification</p>
      <h2 class="section-title">Evidence status describes the evidence, not the product's performance.</h2>
      <div class="table-wrap">
        <table class="table">
          <thead><tr><th scope="col">Label</th><th scope="col">Meaning</th><th scope="col">Example in the demonstrator</th></tr></thead>
          <tbody>
            <tr><td><span class="badge badge--verified">Verified source</span></td><td>A documented dataset or source reviewed and cited by nxus, with scope, period and limitations.</td><td>World Bank water-stress indicator for Ethiopia, 2022; SoilGrids modelled soil organic carbon point, Gujarat.</td></tr>
            <tr><td><span class="badge badge--reported">Reported claim</span></td><td>Supplied by a producer, supplier or brand; not independently verified.</td><td>The illustrative cocoa brand's shade-grown claim; no method, audit or certificate supplied.</td></tr>
            <tr><td><span class="badge badge--illustrative">Illustrative</span></td><td>Synthetic or fictional information used to demonstrate the method.</td><td>The three product profiles themselves — brands and products are fictional.</td></tr>
            <tr><td><span class="badge badge--unknown">Not known</span></td><td>No reviewed observation included. Shown as an explicit gap.</td><td>Soil organic carbon for Ethiopia and Ghana.</td></tr>
          </tbody>
        </table>
      </div>
      <p class="small" style="margin-top:0.8rem">For product-level data being developed, we will add explicit classes for direct measurement, remote-sensing estimate and modelled estimate. The same discipline applies: the status describes the evidence, not a verdict.</p>
    </div>
  </section>

  <section class="section">
    <div class="wrap narrow">
      <p class="eyebrow">Measurement and provenance</p>
      <h2 class="section-title">What every observation carries.</h2>
      <p>Each observation in <code>data/lens/observations.json</code> carries: the indicator and value, unit, geographic scope, reporting period, evidence status, a source record (organisation, title, URL, access date, method) and a stated limitation. On every product page, the method, scope and limitations open from the observation itself.</p>
      <p><strong>Current measurements are regional, not farm-level.</strong> The World Bank indicators are national statistics; the SoilGrids value is a modelled point estimate at one coordinate. They are context for production, not measurements of a product's footprint. Product-level measurement — soil sampling, remote sensing, cooperative records and traceable supply-chain data — is being designed with data partners and consent.</p>
    </div>
  </section>

  <section class="section section--tint">
    <div class="wrap narrow">
      <p class="eyebrow">Comparability</p>
      <h2 class="section-title">When two numbers can be placed side by side.</h2>
      <p>Two observations are shown as directly comparable only when all of these hold:</p>
      <ol class="tick-list">
        <li><strong>The same indicator</strong> (metric), not merely the same dimension.</li>
        <li><strong>The same unit</strong> and observation type (quantitative).</li>
        <li><strong>The same source and method</strong>, and both are verified sources.</li>
        <li><strong>The same geographic scope</strong> (e.g. both country-level, not a country against a point estimate).</li>
        <li><strong>The same reporting year.</strong></li>
      </ol>
      <p style="margin-top:1rem">For example, irrigated agricultural land is reported for 2020 for Ethiopia and 2024 for India and Ghana, so Ethiopia is not compared directly on that row. Soil has a reviewed estimate only for cotton, so it is not compared across products at all.</p>
      <p class="small">These rules are implemented in <code>web/assets/compare-logic.js</code> and tested by 13 automated checks. Refusing an invalid comparison is a feature.</p>
    </div>
  </section>

  <section class="section">
    <div class="wrap narrow">
      <p class="eyebrow">Assessment</p>
      <h2 class="section-title">Scoring, done carefully, is part of the plan.</h2>
      <p>nxus Assessment is being designed to produce product environmental profiles and producer-level assessments with:</p>
      <ul class="clean-list">
        <li><strong>Dimension-specific indicators</strong> — water, soil, land and ecosystems, resilience — rather than one opaque composite.</li>
        <li><strong>Evidence confidence and uncertainty</strong> displayed with the result.</li>
        <li><strong>Benchmarking and comparison</strong> only against relevant alternatives (same category, comparable data basis).</li>
        <li><strong>Assessment records</strong> that show the inputs, methods, assumptions and version.</li>
      </ul>
      <p>Where an aggregate is needed, the underlying metrics, weights and evidence must remain visible and contestable. nxus does not currently publish a score or rank; that capability is in development and will be tested with partners before release. Certification and assurance are expected to be delivered with independent accredited bodies, not by nxus alone.</p>
    </div>
  </section>

  <section class="section section--tint">
    <div class="wrap narrow">
      <p class="eyebrow">Valuation</p>
      <h2 class="section-title">What a shadow price is — and what it is not.</h2>
      <p>nxus Valuation uses constrained optimisation to estimate the marginal value of relaxing a limit. The current synthetic simulator shows the calculation: an optimal mix of two activities, the energy limit binding at 3.6 MVU per kWh, and two explicit allocation rules. MVU is a modelled comparison unit, not money.</p>
      <p>Four concepts stay distinct: <strong>market price</strong>, <strong>estimated environmental cost</strong>, <strong>modelled economic value</strong> and <strong>shadow price</strong>. A modelled value is not automatically a market price or the intrinsic monetary value of nature. Environmental cost estimation and resource-adjusted product valuation are in development; valuations will be published with assumptions, evidence and uncertainty.</p>
      <p><a href="valuation.html">Read the valuation page →</a></p>
    </div>
  </section>

  <section class="section">
    <div class="wrap narrow">
      <p class="eyebrow">Governance and participation</p>
      <h2 class="section-title">The people a model represents should have a role in shaping it.</h2>
      <p>nxus's design principles: producer data is held under scoped consent; observations carry provenance; evidence status is explicit; gaps are shown; methods and weights are public and contestable; missing data is never treated as good or poor performance; participants can challenge a valuation through a stated route. These are commitments for the system being built, not a claim that all governance exists today.</p>
    </div>
  </section>

  <section class="section section--tint">
    <div class="wrap">
      <p class="eyebrow">Sources</p>
      <h2 class="section-title">Where the current regional indicators come from.</h2>
      <div class="table-wrap">
        <table class="table">
          <thead><tr><th scope="col">Source</th><th scope="col">What we took</th><th scope="col">Accessed</th></tr></thead>
          <tbody>
            <tr><td><a href="https://data.worldbank.org/indicator/ER.H2O.FWST.ZS" rel="noopener noreferrer">World Bank WDI — Level of water stress (ER.H2O.FWST.ZS)</a></td><td>National water stress, 2022 (Ethiopia, India, Ghana).</td><td>16 Dec 2026</td></tr>
            <tr><td><a href="https://data.worldbank.org/indicator/AG.LND.FRST.ZS" rel="noopener noreferrer">World Bank WDI — Forest area (AG.LND.FRST.ZS)</a></td><td>National forest share, 2024.</td><td>16 Dec 2026</td></tr>
            <tr><td><a href="https://data.worldbank.org/indicator/AG.LND.AGRI.ZS" rel="noopener noreferrer">World Bank WDI — Agricultural land (AG.LND.AGRI.ZS)</a></td><td>National agricultural land share, 2024.</td><td>16 Dec 2026</td></tr>
            <tr><td><a href="https://data.worldbank.org/indicator/AG.LND.IRIG.AG.ZS" rel="noopener noreferrer">World Bank WDI — Agricultural irrigated land (AG.LND.IRIG.AG.ZS)</a></td><td>National irrigated share: Ethiopia 2020; India 2024; Ghana 2024.</td><td>16 Dec 2026</td></tr>
            <tr><td><a href="https://soilgrids.org" rel="noopener noreferrer">ISRIC — World Soil Information, SoilGrids 2.0</a> (Poggio et al., 2021, <a href="https://doi.org/10.5194/soil-7-217-2021" rel="noopener noreferrer">SOIL 7, 217–240</a>)</td><td>Modelled mean soil organic carbon, 0–5 cm, 22.30°N 71.50°E, Gujarat: 76 dg/kg → 7.6 g/kg.</td><td>16 Dec 2026</td></tr>
            <tr><td>No reviewed source / illustrative producer claim</td><td>Explicit gaps (soil: Ethiopia, Ghana); one reported shade-grown claim (fictional brand).</td><td>—</td></tr>
          </tbody>
        </table>
      </div>
      <p class="small" style="margin-top:1rem">World Bank indicators are compiled from national reporting. SoilGrids is a global digital soil model; its documentation reports variation explained of 30–70% for soil layers. Source data remains subject to the originating organisations' terms and attribution.</p>
    </div>
  </section>

  <section class="section">
    <div class="wrap narrow">
      <p class="eyebrow">Limitations</p>
      <h2 class="section-title">What the current release cannot support.</h2>
      <ul class="clean-list">
        <li><strong>Illustrative products.</strong> The three profiles are fictional; no real brand, farm, certification or measurement is represented.</li>
        <li><strong>Regional, not product-level.</strong> Sourced statistics describe countries; the soil value is a modelled point. They are not measurements of a product.</li>
        <li><strong>No assessment score yet.</strong> Scoring and benchmarking are in development; no published ranking exists.</li>
        <li><strong>Valuation is a synthetic research prototype.</strong> No product has been valued; the monetary unit (MVU) is not money.</li>
        <li><strong>No users, pilots or customers yet.</strong> Evidence that the platform changes a decision is what the first pilot is for.</li>
      </ul>
      <p class="small" style="margin-top:1rem">Research events and feedback stay in the browser; nothing is sent to a server automatically. <button type="button" class="btn btn--ghost btn--small" data-export-session>Download session record</button></p>
    </div>
  </section>
"""
    return page("Methodology — nxus", "How nxus classifies evidence, compares indicators, and is developing product assessment and valuation — with sources, limitations and current-stage disclosures.", "methodology", body)


def build_about() -> str:
    body = f"""
  <header class="page-head">
    <div class="wrap">
      <p class="eyebrow">About</p>
      <h1>Making the ecological foundations of value economically consequential.</h1>
      <p class="lede">nxus is building open economic intelligence infrastructure. Its purpose is to connect what production actually takes — ecological conditions, resources, labour and place — to how products are measured, assessed, valued and exchanged, and to give the people who contribute to that value a meaningful role in shaping the systems that recognise it.</p>
    </div>
  </header>

  <section class="section">
    <div class="wrap narrow">
      <p class="eyebrow">Why nxus exists</p>
      <h2 class="section-title">A price records an exchange. It does not describe everything production depends on.</h2>
      <p>Markets are good at coordinating exchange and poor at representing what is not priced: the condition of soil, the availability of water where a crop is grown, the ecological work of maintaining land, and the way value created along a supply chain is distributed. Those omissions shape who gets paid, who gets financed and who bears risk.</p>
      <p>nxus is an attempt to build the missing infrastructure: measurement and evidence, transparent assessment, economic valuation, and eventually the governance and exchange arrangements that let those signals count. It is a commercial venture with a public-interest core: open methods, open data where appropriate, and participation by the people represented in the models.</p>
    </div>
  </section>

  <section class="section section--tint">
    <div class="wrap narrow">
      <p class="eyebrow">The larger proposition</p>
      <h2 class="section-title">What would change if a price reflected more of what it costs to produce?</h2>
      <p>If ecological and productive conditions were visible, comparable and valued in the systems that govern trade, finance and public policy:</p>
      <ul class="clean-list">
        <li>Producers who maintain land and water could be recognised, and paid, for doing so.</li>
        <li>Buyers could understand the basis of a product claim and the uncertainty behind it.</li>
        <li>Lenders and insurers could see ecological exposure rather than discovering it after the fact.</li>
        <li>Communities represented in a model could contest the metrics and the rules used to value them.</li>
      </ul>
      <p>That is a long-term proposition. The current work is the first step: a working evidence and comparison demonstrator, an open value model, and a clear method for what comes next.</p>
    </div>
  </section>

  <section class="section">
    <div class="wrap narrow">
      <p class="eyebrow">How the project has developed</p>
      <h2 class="section-title">From a cotton field to a product intelligence platform.</h2>
      <p>nxus began with a concrete question: why does the price of cotton ignore the condition of the soil and water that produce it? That question produced a resource-accounting and shadow-price model (still available in the Valuation layer), then an exploration of resource-aware exchange, then the nxus evidence explorer. The current demonstrator keeps that evidence discipline — sourced indicators, explicit status, visible gaps, refusal to compare what is not comparable — while the platform architecture now connects it to product-level assessment, valuation, QR-linked identity and, eventually, participation and exchange.</p>
      <p>Earlier prototypes remain accessible as the valuation simulator and in the repository history. Nothing useful has been discarded; the public narrative has been brought into line with the business nxus is building.</p>
    </div>
  </section>

  <section class="section section--tint">
    <div class="wrap narrow">
      <p class="eyebrow">Founder</p>
      <h2 class="section-title">Ryan Kiruthu</h2>
      <p>Ryan Kiruthu is a Kenyan lawyer and builder based in Nairobi. He holds an LLB (First Class) from the University of Essex, studied public international law at Stockholm University, and is Project Lead of ATLAS, a continental symposium on AI governance and agentic law. He previously worked with UNCTAD in Geneva on trade logistics. He is currently selected for the ALX Ventures Founder Academy and Accelerator Programme.</p>
      <p><a href="mailto:mrkiruthu@gmail.com">mrkiruthu@gmail.com</a> · <a href="https://www.linkedin.com/in/ryan-kiruthu/" rel="noopener noreferrer">LinkedIn</a> · Nairobi, Kenya</p>
    </div>
  </section>

  <section class="section">
    <div class="wrap narrow">
      <p class="eyebrow">Honest stage</p>
      <h2 class="section-title">What is true today.</h2>
      <p>nxus is an early-stage venture with a working demonstrator. The current demonstrator uses illustrative product profiles and sourced regional indicators. Product-level measurement, assessment scoring, environmental valuation and QR-linked identity are in development or designed, not yet available as products. There are no customers, pilots or partners yet; the first coffee pilot is what the next phase is for.</p>
      <p>Nothing on this site is a certification, an audit, a guarantee of environmental performance, or financial advice.</p>
    </div>
  </section>
"""
    return page("About — nxus", "About nxus: open economic intelligence infrastructure, the larger economic proposition, the founder, and the honest current stage.", "about", body)


def build_valuation() -> str:
    body = f"""
  <header class="page-head">
    <div class="wrap">
      <p class="eyebrow">Valuation · Layer 3 of the platform</p>
      <h1>What a resource limit is worth — and what that does not mean.</h1>
      <p class="lede">nxus Valuation connects environmental and productive measurement to economic analysis. Its current prototype is a synthetic shadow-price simulator; product-level environmental cost and resource-adjusted valuation are in development.</p>
    </div>
  </header>

  <section class="section">
    <div class="wrap narrow">
      <p class="eyebrow">The idea</p>
      <h2 class="section-title">A shadow price is the marginal value of relaxing a constraint.</h2>
      <p>Production takes place inside limits: energy, water, land and more. The nxus value model describes activities, their benefits and their resource use, then maximises value subject to those limits using a linear program. The shadow price of a limit is the change in the modelled optimum if the limit is relaxed by one unit:</p>
      <p class="formula">λ = ( V(b + ε·eᵣ) − V(b) ) / ε</p>
      <p>It is an estimate from a model under stated assumptions, not a market price and not the intrinsic value of a resource. Change the objective, limits or assumptions and the value changes — which is why the simulator shows the inputs and the arithmetic.</p>
    </div>
  </section>

  <section class="section section--tint">
    <div class="wrap narrow">
      <p class="eyebrow">Working prototype</p>
      <h2 class="section-title">The synthetic simulator.</h2>
      <p>The public simulator runs a small one-period scenario with two digital-service activities, an energy limit (300 kWh) and a water limit (180 L). It finds an optimum of 100 basic-service units and 20 high-compute units (1,360 MVU), with energy binding at 3.6 MVU per kWh and water carrying headroom (0 MVU per litre). It then applies two declared allocation rules (80/20 and 50/50) to the same total. MVU is a modelled comparison unit for the example, not money.</p>
      <p><a class="btn" href="app/">Open the synthetic simulator</a> <a class="btn btn--ghost" href="https://github.com/KiruthuR/nxus/blob/main/docs/02-model.md" rel="noopener noreferrer">Read the model documentation</a></p>
      <p class="small">The simulator and its data are synthetic and clearly labelled. The model has been tested against brute-force optimisation on 200 random problems and remains available as open-source code.</p>
    </div>
  </section>

  <section class="section">
    <div class="wrap narrow">
      <p class="eyebrow">In development</p>
      <h2 class="section-title">From a synthetic limit to product-level environmental valuation.</h2>
      <p>Three connected capabilities are being designed:</p>
      <ul class="clean-list">
        <li><strong>Environmental cost estimation</strong> — translating resource use and ecological pressure into an estimated cost range, with the method and uncertainty shown.</li>
        <li><strong>Resource-adjusted valuation</strong> — exploring how a product's assessment could reflect the scarcity or condition of the resources on which it depends.</li>
        <li><strong>Distributional analysis</strong> — showing who benefits and who bears cost under alternative valuation and allocation assumptions.</li>
      </ul>
      <p>These require product-level and producer-level data, partner validation and sensitivity testing. They are not yet applied to any real product. The first tests will feed into the assessment layer and the QR-linked product identity.</p>
      <p><a class="btn btn--ghost" href="platform.html">See the whole architecture</a></p>
    </div>
  </section>

  <section class="section section--tint">
    <div class="wrap narrow">
      <p class="eyebrow">Four things that stay distinct</p>
      <h2 class="section-title">Market price, environmental cost, modelled value, shadow price.</h2>
      <div class="table-wrap">
        <table class="table">
          <thead><tr><th scope="col">Concept</th><th scope="col">What it is</th><th scope="col">What it is not</th></tr></thead>
          <tbody>
            <tr><td>Market price</td><td>What a buyer and seller agree for a product.</td><td>Not a measure of ecological cost or value.</td></tr>
            <tr><td>Estimated environmental cost</td><td>A modelled estimate of ecological cost or impact, with assumptions and uncertainty.</td><td>Not an actual bill, tax or market price.</td></tr>
            <tr><td>Modelled economic value</td><td>A value produced by a defined model, such as the simulator's MVU.</td><td>Not money, revenue or intrinsic worth.</td></tr>
            <tr><td>Shadow price</td><td>The marginal value of relaxing a specific constraint in a model.</td><td>Not the price of the resource in a market.</td></tr>
          </tbody>
        </table>
      </div>
      <p class="small" style="margin-top:1rem">These distinctions will remain visible wherever nxus presents a value: in the assessment, the product identity and any exchange mechanism.</p>
    </div>
  </section>

  <section class="section">
    <div class="wrap narrow">
      <p class="eyebrow">Boundaries</p>
      <h2 class="section-title">What nxus does not do — yet.</h2>
      <ul class="clean-list">
        <li>No live currency, token, wallet, payment or settlement exists.</li>
        <li>No product has been valued; the simulator is synthetic.</li>
        <li>No real users, customers or partners have validated the method.</li>
        <li>No valuation is used to score or rank products in the current demonstrator.</li>
      </ul>
      <p style="margin-top:1.2rem"><a class="btn btn--ghost" href="methodology.html">Read the methodology</a> <a class="btn btn--ghost" href="contact.html">Discuss a pilot</a></p>
    </div>
  </section>
"""
    return page("Valuation — nxus", "nxus Valuation: shadow pricing and resource valuation, with the synthetic simulator, in-development environmental cost estimation, and clear distinctions between market price, environmental cost, modelled value and shadow price.", "valuation", body)


def build_contact() -> str:
    body = f"""
  <header class="page-head">
    <div class="wrap">
      <p class="eyebrow">Contact and pilots</p>
      <h1>Start a pilot or a conversation.</h1>
      <p class="lede">We are looking for our first coffee pilot — an exporter, cooperative, roaster or importer willing to test a focused 90-day assessment on one product line and one region. We also welcome producers, researchers, data partners and funders who want to help shape the work.</p>
    </div>
  </header>

  <section class="section">
    <div class="wrap">
      <div class="grid-2">
        <div class="panel">
          <h3>Commercial pilots</h3>
          <p>Exporters, processors, cooperatives, brands, manufacturers, retailers, importers, lenders or insurers. Tell us the product line, the region and the decision you need to make.</p>
          <p><a href="mailto:mrkiruthu@gmail.com?subject=nxus%20pilot%20enquiry">Email a pilot enquiry</a></p>
        </div>
        <div class="panel">
          <h3>Data and research partners</h3>
          <p>Remote sensing, soil science, verification bodies, coffee associations, trade or development organisations, and academic researchers. We are particularly interested in East African coffee supply chains.</p>
          <p><a href="mailto:mrkiruthu@gmail.com?subject=nxus%20research%20or%20data%20partnership">Email a research or data enquiry</a></p>
        </div>
        <div class="panel">
          <h3>Producers and cooperatives</h3>
          <p>If you want to understand how your production and ecological conditions could be represented, and what rights you would retain over your data, write to us. Producers are not charged for access to their own data.</p>
          <p><a href="mailto:mrkiruthu@gmail.com?subject=nxus%20producer%20enquiry">Email a producer enquiry</a></p>
        </div>
        <div class="panel">
          <h3>General</h3>
          <p>Questions about the project, the methodology or the valuation prototype. We reply from Nairobi (UTC+3), usually within a few working days.</p>
          <p><a href="mailto:mrkiruthu@gmail.com">mrkiruthu@gmail.com</a> · <a href="https://www.linkedin.com/in/ryan-kiruthu/" rel="noopener noreferrer">LinkedIn</a></p>
        </div>
      </div>
    </div>
  </section>

  <section class="section section--tint" id="enquiry">
    <div class="wrap narrow">
      <p class="eyebrow">Pilot enquiry</p>
      <h2 class="section-title">Tell us what decision you are trying to make.</h2>
      <p>This form does not send data to a server. When you submit, it builds a short message in your email app so you can review and send it yourself. Share as much or as little as you like.</p>
      <form class="feedback js-enquiry" id="enquiry-form" novalidate>
        <fieldset>
          <legend>About you</legend>
          <div class="field"><label for="enq-name">Name</label><input type="text" id="enq-name" name="name" autocomplete="name"></div>
          <div class="field"><label for="enq-org">Organisation</label><input type="text" id="enq-org" name="organisation" autocomplete="organization"></div>
          <div class="field"><label for="enq-role">Role</label>
            <select id="enq-role" name="role">
              <option value="Exporter, processor or cooperative">Exporter, processor or cooperative</option>
              <option value="Brand or manufacturer">Brand or manufacturer</option>
              <option value="Retailer or importer">Retailer or importer</option>
              <option value="Financial institution or insurer">Financial institution or insurer</option>
              <option value="Researcher or data partner">Researcher or data partner</option>
              <option value="Public institution or programme">Public institution or programme</option>
              <option value="Other">Other</option>
            </select>
          </div>
        </fieldset>
        <fieldset>
          <legend>What you are working on</legend>
          <div class="field"><label for="enq-interest">Interest</label>
            <select id="enq-interest" name="interest">
              <option value="Paid coffee pilot">Paid coffee pilot</option>
              <option value="Product-level assessment">Product-level assessment</option>
              <option value="Due-diligence evidence">Due-diligence evidence</option>
              <option value="QR-linked product identity">QR-linked product identity</option>
              <option value="Research or data partnership">Research or data partnership</option>
              <option value="General conversation">General conversation</option>
            </select>
          </div>
          <div class="field"><label for="enq-product">Product line(s)</label><input type="text" id="enq-product" name="product"></div>
          <div class="field"><label for="enq-region">Region / origin</label><input type="text" id="enq-region" name="region"></div>
          <div class="field"><label for="enq-decision">The decision you are trying to make</label><textarea id="enq-decision" name="decision"></textarea></div>
        </fieldset>
        <p class="small">Please do not include personal or commercially confidential information in this form. A pilot engagement would start with a mutual NDA and data agreement.</p>
        <button type="submit" class="btn">Build my message</button>
        <p class="form-status" role="status" aria-live="polite"></p>
        <div class="form-result" hidden>
          <p class="small">If your email app did not open, you can copy the message or send it directly.</p>
          <p><a class="btn btn--ghost js-enquiry-mailto" href="mailto:mrkiruthu@gmail.com">Open the email</a></p>
          <textarea id="enq-preview" class="enq-preview" rows="8" readonly aria-label="Message preview"></textarea>
        </div>
      </form>
    </div>
  </section>
"""
    return page("Contact and pilots — nxus", "Contact nxus for a coffee pilot, product assessment, research or data partnership, or a producer enquiry.", "contact", body)


DECK_SHOTS = {
    4: [
        ("assets/img/product-top.png", "Working demonstrator — a product evidence profile with provenance and gaps."),
        ("assets/img/passport-top.png", "Concept — a QR-linked product identity page."),
    ],
}


def build_deck() -> str:
    slides = [
        ("", "What if the price of a product reflected what it actually takes to produce it?", "nxus is building open economic intelligence infrastructure for the value behind every product.", "Illustrative demonstrator · sourced public indicators · assessment and valuation in development · nxus, Nairobi · nxus-pi.vercel.app"),
        ("01 · The problem", "A price tells you what you pay. It rarely tells you what production depends on.", [
            "Producers carry ecological care and land condition that rarely enter the price or the buyer's assessment.",
            "Brands, manufacturers and retailers face fragmented supplier information, unverifiable claims and rising evidence demands.",
            "Importers, lenders and insurers see price and delivery, not resource dependencies or ecological exposure.",
            "The information that does exist is scattered across statistical agencies, models and supplier records, in different scopes, units and years."
        ], ""),
        ("02 · Why now", "Product-level environmental evidence is arriving on a schedule.", [
            "EU deforestation rules: from 30 Dec 2026 medium and large operators placing coffee and other listed commodities on the EU market must meet due-diligence obligations (micro and small: 30 Jun 2027).",
            "EU Ecodesign for Sustainable Products Regulation: the textile delegated act — carrying textile-specific Digital Product Passport requirements — is planned for adoption in Q4 2027.",
            "CSRD reporting starts for FY2027 (EU companies with 1,000+ employees and €450m+ turnover); the simplified CSDDD applies from 26 July 2029 to very large companies.",
            "Digital Product Passport platforms: $0.27bn (2025) projected to $1.8bn by 2030 — about 46% CAGR — while only 4% of surveyed German companies had begun DPP preparation."
        ], "Sources: European Commission (Access2Markets, 28 Jan 2026; DG GROW, accessed 16 Dec 2026); Covington alert on Directive (EU) 2026/470, 27 Feb 2026; Policy2050 via Research and Markets, Mar 2026."),
        ("03 · The solution", "nxus connects measurement, assessment, valuation and participation.", [
            "nxus Data — measure: water, soil, land, energy, practices, origin and supply-chain information, with evidence classes and provenance.",
            "nxus Assessment — evaluate: product and producer profiles, dimension-specific scoring, benchmarking, confidence and transparent methods.",
            "nxus Valuation — value: environmental cost, scarcity signals, shadow prices and resource-adjusted valuation, with assumptions exposed.",
            "nxus Exchange — participate: allocation, producer participation, ownership and governance of methods and data."
        ], ""),
        ("04 · The product", "From a consumer scan to a commercial decision.", [
            "Today: a working demonstrator with three illustrative product profiles, four resource dimensions, 16 observations (13 sourced from the World Bank and ISRIC SoilGrids), evidence badges, provenance and a comparison that refuses invalid comparisons.",
            "Concept: a QR-linked nxus product identity — scan a label and see origin, evidence, assessment context, valuations where supported, and what is unknown.",
            "Planned: product-level measurement, assessment scoring, environmental cost estimation and QR identity with pilot partners.",
            "The label is an access point to evidence and assessment, not a certification or a score without its working."
        ], "Current demonstrator: nxus-pi.vercel.app/explore"),
        ("05 · Market", "Start where the deadline is: East African coffee entering the EU.", [
            "Ethiopia exported a record $3bn of coffee in FY2025/26, supporting more than four million smallholder farmers; ~one-third of export earnings.",
            "TAM scenario: global DPP-inclusive compliance technology $0.7–1.2bn (2025); agricultural and textile product intelligence scenario $140–360m (assumption-based).",
            "SAM scenario: East African export-facing coffee supply chain and EU buyers, 500–1,050 eligible organisations at $12k–$35k ACV = $6–37m (assumptions to validate).",
            "SOM (base, 3 years): 20–30 paying customers, ~$0.4–0.7m ARR — roughly 2–5% of the SAM scenario. All market figures are planning hypotheses, not achieved revenue."
        ], "Sources: ENA via AllAfrica, 3 Jul 2026; UCDA Dec 2025; Policy2050/Research and Markets, Mar 2026. Full assumptions in the market research report."),
        ("06 · Business model", "Commercial buyers pay for intelligence; consumers and producers do not pay for access.", [
            "Pilot hypothesis: fixed-fee 90-day pilot, $8k–$15k, one product line and region; evidence dossier, product dossier, QR concept, review.",
            "Supplier programme hypothesis: $6k–$12k per year for up to 10 suppliers, or $1.5k–$2.5k per product assessment.",
            "Enterprise hypothesis: $40k–$120k per year plus onboarding, for category/region assessment, integrations and reporting.",
            "Producers are not charged for access to their own data. Consumers use the QR experience free. Prices are hypotheses to test in the first pilots — no rate card is published."
        ], ""),
        ("07 · Go to market", "One category, one region, one decision.", [
            "Initial category: coffee — Ethiopia, Kenya and Uganda export chains plus their EU buyers, roasters and importers.",
            "Initial buyer: export-facing exporters, processors and cooperatives needing due-diligence evidence, and the EU buyers who require it.",
            "Pilot: 90 days; scope, evidence, assessment, prototype page, review of whether the evidence changed a decision.",
            "Channels to test: coffee associations and boards, specialty coffee networks, trade events, the ALX network, direct outreach. No partnerships exist yet; pipeline categories to research are listed in the business plan."
        ], ""),
        ("08 · Competition and moat", "Adjacent tools are strong; few connect origin evidence, assessment, valuation and participation.", [
            "Supplier ratings and ESG platforms (EcoVadis, Watershed) — strong enterprise workflows; less product-level ecological depth or origin valuation.",
            "Supply-chain assessment and traceability (Worldly, TrusTrace) — strong in apparel and consumer goods; limited valuation or producer governance.",
            "LCA and product sustainability (Sphera, HowGood) — strong methodology or food product data; less East African origin infrastructure.",
            "DPP platforms (e.g. Circularise, Kezzler) — strong passport technology; not assessment, valuation or producer participation.",
            "nxus differentiation to test: integrated measure → assess → value → participate, rooted in East African supply chains and open methods. Existing assets are a prototype and model; a moat must be earned through data, relationships, methodology credibility and integrations."
        ], "Competitor assessment from public company materials, accessed 16 Dec 2026; not independently verified. See docs/market-and-competition.md."),
        ("09 · Traction and milestones", "What exists today — and what does not.", [
            "Working public demonstrator: three illustrative product profiles, four dimensions, 16 observations (13 sourced public regional indicators, one reported claim, two explicit gaps), comparison and feedback.",
            "Open repository: data, generator, evidence and comparability tests, and a tested synthetic shadow-price simulator and value model.",
            "Pitch deck, methodology and a documented Valuation layer.",
            "Selected — ALX Ventures Founder Academy and Accelerator Programme.",
            "Not yet: users, customers, pilots, partnerships, revenue, product-level measurements or assessed scores."
        ], ""),
        ("10 · The next twelve months", "June 2027 – May 2028.", [
            "Q1: foundation — architecture, measurement/evidence framework, coffee and customer selection, customer discovery, data partners, public methodology.",
            "Q2: assessment product — product and producer data structures, assessment interface, first QR-linked product experience, pricing and buyer tests.",
            "Q3: valuation — integrate assessment with the value model, environmental cost methods, sensitivity testing, participatory review, secure a paid pilot.",
            "Q4: demonstrate — integrated prototype with real data where consented, open methods and evaluation, commercial plan, post-Fellowship funding strategy."
        ], "Full plan with objectives, deliverables, dependencies, measures, risks and decision gates in the business plan."),
        ("11 · The larger ambition", "Prices that reflect what production depends on — and systems that share the value more fairly.", [
            "Make ecological and productive conditions visible, measurable, comparable and economically consequential.",
            "Give the people who create that value a meaningful role in shaping the metrics, valuation methods and allocation rules.",
            "Build open infrastructure others can use, examine and contest.",
            "nxus is not merely studying the relationship between ecology and economics. It is building the infrastructure to connect them."
        ], "Contact: mrkiruthu@gmail.com · nxus-pi.vercel.app · github.com/KiruthuR/nxus · Nairobi, Kenya"),
    ]
    parts = []
    for i, (num, title, body, meta) in enumerate(slides):
        cls = "slide slide--cover" if i in (0, len(slides) - 1) else "slide"
        if isinstance(body, list):
            body_html = '<ul class="tick-list">' + "".join(f"<li>{html.escape(item)}</li>" for item in body) + "</ul>"
        else:
            body_html = f'<p class="lede">{html.escape(body)}</p>'
        meta_html = f'<p class="slide__meta">{html.escape(meta)}</p>' if meta else ""
        shots = DECK_SHOTS.get(i, [])
        shots_html = ""
        if shots:
            figures = "".join(
                f'<figure><img src="{src_path}" alt="{html.escape(alt)}" loading="lazy"><figcaption>{html.escape(alt)}</figcaption></figure>'
                for src_path, alt in shots
            )
            shots_html = f'<div class="slide-shot-grid">{figures}</div>'
        parts.append(
            f'<section class="{cls}" aria-label="Slide {i+1}">\n  <p class="slide__num">{html.escape(num)}</p>\n  <h2>{html.escape(title)}</h2>\n  {body_html}\n  {meta_html}\n  {shots_html}\n</section>'
        )
    body = "  <div class=\"deck\">\n" + "\n".join(parts) + "\n  </div>\n" + """
  <section class="section">
    <div class="wrap narrow">
      <p class="eyebrow">Appendix</p>
      <h2 class="section-title">Founder, sources and assumptions.</h2>
      <p><strong>Founder.</strong> Ryan Kiruthu, Nairobi. LLB (First Class), University of Essex; public international law, Stockholm University; Project Lead, ATLAS (AI governance and agentic law); formerly UNCTAD Geneva (trade logistics). Selected for the ALX Ventures Founder Academy and Accelerator Programme.</p>
      <p><strong>Sources.</strong> European Commission Access2Markets (EUDR, 28 Jan 2026); European Commission DG GROW (textile DPP, accessed 16 Dec 2026); Covington &amp; Burling on Directive (EU) 2026/470 (27 Feb 2026); Policy2050 via Research and Markets (DPP platforms, Mar 2026); Ethiopian News Agency via AllAfrica (3 Jul 2026); UCDA (Dec 2025); EcoVadis pricing page (accessed 16 Dec 2026). Full register: <code>docs/market-and-competition.md</code>.</p>
      <p><strong>Assumptions.</strong> TAM/SAM/SOM, pricing and the 12-month plan are hypotheses to validate in the first pilot; no revenue, users or partnerships exist. Financial scenarios are held in the internal business plan and are not published on this site.</p>
      <p><a class="btn btn--ghost" href="platform.html">Platform</a> <a class="btn btn--ghost" href="for-business.html">For business</a> <a class="btn btn--ghost" href="contact.html">Contact</a></p>
    </div>
  </section>
"""
    return page("Pitch deck — nxus", "nxus business pitch deck: the problem, why now, the platform, the product, market, business model, go-to-market, competition, traction, 12-month plan and ambition.", "", body)


def build_passport() -> str:
    body = """
  <header class="page-head">
    <div class="wrap">
      <p class="eyebrow">Concept preview · product-linked nxus identity</p>
      <h1>What a scan could show.</h1>
      <p class="lede">This is a concept preview of a QR-linked nxus product identity: the access point a shopper would reach by scanning a label. It is not a live product passport, certification or assessment. The product is illustrative and the regional indicators are sourced, dated public statistics.</p>
    </div>
  </header>

  <section class="section section--tint">
    <div class="wrap">
      <div class="passport">
        <div class="passport__qr" aria-hidden="true">
          <div class="qr-box">
            <span class="qr-box__label">QR concept</span>
          </div>
          <p class="small">In production this code would open the product's nxus record. Here it is a visual placeholder.</p>
        </div>
        <div class="passport__main">
          <p class="eyebrow">Illustrative product · coffee</p>
          <h2>Highland Roast</h2>
          <p class="small">Buna Ridge Coffee (illustrative) · Roasted coffee · 250 g · Yirgacheffe, Ethiopia</p>
          <div class="tag-row">
            <span class="tag">Product profile illustrative</span>
            <span class="tag">Regional indicators sourced</span>
            <span class="tag">Assessment in development</span>
            <span class="tag">Valuation in development</span>
          </div>
          <h3>The field behind the cup</h3>
          <p>Country-level context for Ethiopia: around a third of available freshwater resources were reported as withdrawn in 2022; about a quarter of the land area was forest in 2024; roughly a third was agricultural land. Soil organic carbon is not known for this profile.</p>
          <h3>How this product performs</h3>
          <p><strong>Assessment — in development.</strong> No score or ranking is published yet. When nxus Assessment is live, this section would show dimension-specific indicators, the benchmark used and the confidence of the evidence.</p>
          <h3>What it is worth</h3>
          <p><strong>Valuation — in development.</strong> A resource-adjusted or environmental-cost estimate would appear here only where the evidence and method support one, with assumptions and uncertainty shown. No valuation of this product exists.</p>
          <h3>What is unknown</h3>
          <p>Soil condition for this origin; any farm-level water use or footprint; verified production practices. These are shown as gaps, never as good or poor performance.</p>
          <p><a class="btn" href="product-coffee.html">Open the full evidence record</a> <a class="btn btn--ghost" href="compare.html?product=coffee">Compare with another product</a></p>
        </div>
      </div>
    </div>
  </section>

  <section class="section">
    <div class="wrap narrow">
      <p class="eyebrow">What the live product would add</p>
      <h2 class="section-title">One record, two audiences.</h2>
      <p>The consumer sees accessible context, evidence status and what is known. A commercial user — exporter, brand or buyer — sees the same record with the underlying observations, sources, assessment and confidence needed for due diligence or sourcing. Producers would control the scope of their data and be able to see and contest what is recorded about their land.</p>
      <p class="callout"><strong>Status.</strong> This page is a designed concept, not an implemented product passport. The working demonstrator currently offers the evidence and comparison layer. QR identity, assessment scoring, valuation and participation are in development or proposed. <a href="platform.html">See the platform status table</a>.</p>
    </div>
  </section>
"""
    return page("Product identity concept — nxus", "A concept preview of a QR-linked nxus product identity: what a scan could show, what is working today, and what remains in development.", "explore", body)


def main() -> int:
    builders = {
        "index.html": build_index,
        "platform.html": build_platform,
        "passport-coffee.html": build_passport,
        "for-business.html": build_business,
        "methodology.html": build_methodology,
        "about.html": build_about,
        "valuation.html": build_valuation,
        "contact.html": build_contact,
        "deck.html": build_deck,
    }
    for name, fn in builders.items():
        (WEB / name).write_text(fn(), encoding="utf-8")
        print("wrote web/" + name)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
