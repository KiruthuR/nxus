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
    ("governance.html", "Rights & governance", "governance"),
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
    "eudr_ec": ("European Commission, “EU Deforestation Regulation (EUDR)”, accessed 17 Dec 2026", "https://environment.ec.europa.eu/topics/forests/eu-deforestation-regulation-eudr_en"),
    "clifford": ("Clifford Chance, “Omnibus I — the European Union concludes CSDDD and CSRD reforms”, Feb 2026", "https://www.cliffordchance.com/insights/resources/blogs/business-and-human-rights-insights/2026/02/omnibus-i-the-european-union-concludes-csddd-and-csrd-reforms.html"),
    "eac_quick": ("East African Community, “EAC Quick Facts”, accessed 17 Dec 2026", "https://www.eac.int/eac-quick-facts"),
    "eac_customs": ("East African Community, “Customs Union”, accessed 17 Dec 2026", "https://www.eac.int/customs-union"),
    "eac_common": ("East African Community, “Common Market”, accessed 17 Dec 2026", "https://www.eac.int/common-market"),
    "eac_data": ("East African Community (EARDIP), “Data Governance in East Africa”, accessed 17 Dec 2026", "https://www.eac.int/eardip-data-market/eardip-data-gov"),
    "eac_mpi": ("East African Community, “Six in Ten People in the EAC Live in Multidimensional Poverty”, 10 Dec 2026", "https://www.eac.int/press-releases/3643-six-in-ten-people-in-the-eac-live-in-multidimensional-poverty,-new-eac-report-finds"),
    "eac_digital": ("East African Community, “East Africa Moves to Deliver an Integrated Digital Future…”, 8 Dec 2026", "https://www.eac.int/eadrip-news-updates/eardip-press-releases/3642-east-africa-moves-to-deliver-an-integrated-digital-future-through-innovation,-investment-and-partnerships"),
    "afcfta": ("AfCFTA Secretariat, “AfCFTA Factsheet 2026”", "https://au-afcfta.org/wp-content/uploads/2026/08/AfCFTA-FACTSHEET-2026.pdf"),
    "safic": ("Kenya Agri Atlas (SAFIC, Strathmore University), “Coffee value chain”, data as of 16 Dec 2026", "https://saficagriatlas.strathmore.edu/agristatistics/value-chains/coffee"),
    "odpc": ("Office of the Data Protection Commissioner (Kenya), “Data Without Borders”, Jan 2026", "https://www.odpc.go.ke/wp-content/uploads/2026/01/Data-without-Borders.pdf"),
    "odpc_x": ("Office of the Data Protection Commissioner (Kenya), “Guidance Notes for Cross-border Data Transfers”, 2026", "https://www.odpc.go.ke/wp-content/uploads/2026/09/ODPC-%E2%80%93-Guidance-Notes-for-Cross-border-Data-Transfers.pdf"),
    "au_data": ("African Union, “AU Data Policy Framework”, Feb 2022", "https://au.int/sites/default/files/documents/42078-doc-DATA-POLICY-FRAMEWORKS-2024-ENG-V2.pdf"),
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
      <p class="footer__status">Current demonstrator: evidence and comparison. Product-level assessment, valuation, producer rights and QR-linked identity are in development or proposed.</p>
    </div>
    <div class="footer__col">
      <h2>Platform</h2>
      <ul>
        <li><a href="platform.html">Platform overview</a></li>
        <li><a href="explore.html">Explore the demonstrator</a></li>
        <li><a href="compare.html">Compare evidence</a></li>
        <li><a href="valuation.html">Navigate (valuation research)</a></li>
        <li><a href="methodology.html">Methodology</a></li>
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
        <li>Nairobi, Kenya · UTC+3</li>
      </ul>
    </div>
  </div>
  <div class="wrap footer__bottom">
    <p>© 2026 nxus. Code MIT; documentation and data CC BY 4.0. No external fonts, trackers or third-party scripts.</p>
    <p>Current demonstrator: illustrative product profiles and sourced public indicators. Assessment, valuation, rights and exchange capabilities are in development or proposed unless stated otherwise.</p>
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
        <p class="eyebrow">nxus · Nairobi · East Africa · open economic intelligence infrastructure</p>
        <h1>What if the price of a product reflected what it actually takes to produce it?</h1>
        <p class="lede">A product has a price, but that price rarely tells us what production actually takes, what ecological conditions make it possible, or who receives the value created along the way. nxus, a Nairobi-based venture, is building the infrastructure to make those relationships visible and economically consequential — starting with East African producers and the systems they trade in.</p>
        <div class="hero__actions">
          <a class="btn" href="explore.html">Explore the working demonstrator</a>
          <a class="btn btn--ghost" href="for-business.html">For business</a>
        </div>
        <p class="hero__note">Current demonstrator: three illustrative product profiles with sourced regional indicators. Our planned first paid product is narrower: a 90-day Kenyan coffee pilot with a cooperative or exporter, starting with the evidence producers and their buyers already need. Product-level assessment, valuation and producer rights are in development.</p>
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
      <p class="small" style="margin-top:1.2rem">Traders, exporters and cooperatives sit between the two sides. In Kenya, about 700,000 smallholders grow coffee; cooperatives and unions handle roughly 80% of that volume; smallholders are estimated to receive about 35% of the free-on-board price. The EAC's 2026 poverty index finds 60.7% of the region's people in multidimensional poverty. These are the conditions nxus is built for. {src('safic')} {src('eac_mpi')}</p>
      <p><strong>Information alone is not enough.</strong> The people who generate the evidence — producers, cooperatives and the communities behind them — need recognised rights over their data and a real voice in the rules that assess it. That is the missing link nxus is designing for, not an afterthought. <a href="governance.html">Read the stakeholder-rights proposition →</a></p>
    </div>
  </section>

  <section class="section" aria-labelledby="why-now">
    <div class="wrap">
      <p class="eyebrow">Why East Africa, why now</p>
      <h2 class="section-title" id="why-now">East Africa is integrating. The evidence systems have not caught up.</h2>
      <div class="stat-grid">
        <div class="stat">
          <p class="stat__num">8 states · 331m people</p>
          <p>The East African Community has eight Partner States and a combined GDP of about US$356bn (2024). Its Customs Union has been in force since 2005 and its Common Market since 2010 — but implementation is uneven.</p>
          <p class="stat__src">Source: {src('eac_quick')} · {src('eac_customs')} · {src('eac_common')}</p>
        </div>
        <div class="stat">
          <p class="stat__num">54 · 50</p>
          <p>AfCFTA: 54 African Union member states have signed and 50 ratified; a market of more than 1.4bn people and over US$3.4tn of combined GDP once fully implemented. The Digital Trade Protocol was adopted in 2024.</p>
          <p class="stat__src">Source: {src('afcfta')}</p>
        </div>
        <div class="stat">
          <p class="stat__num">~700,000 smallholders</p>
          <p>Kenya's coffee sector: cooperatives and unions aggregate about 80% of smallholder volume; smallholders are estimated to receive around 35% of the free-on-board price. The value and the data are separated.</p>
          <p class="stat__src">Source: {src('safic')}</p>
        </div>
      </div>
      <p class="small" style="margin-top:1.2rem"><strong>The regional digital layer is being built now.</strong> The EAC launched its Digital Transformation and AI Strategies with all eight Partner States in December 2026, and its digital programme identifies fragmented data laws, some localisation requirements, weak enforcement and uneven infrastructure as obstacles to cross-border data exchange. {src('eac_digital')} {src('eac_data')}</p>
      <p class="small"><strong>Data protection is national, not regional.</strong> Kenya's Data Protection Act 2019 and the ODPC's 2026 guidance govern transfers out of Kenya; other EAC states have different rules and some require localisation. We will use country-specific data agreements and transfer mechanisms, not one EU-derived template. {src('odpc')} {src('odpc_x')}</p>
      <p class="small"><strong>Where an East African exporter sells to the EU, EU rules may apply.</strong> From 30 December 2026, EU due diligence for coffee requires plot-level geolocation, a deforestation-free determination and legal production; we treat that as a market-access requirement for the EU-bound segment, not as the starting point for nxus. It does not define the platform, and it does not apply to domestic or regional sales. {src('eudr')} {src('eudr_ec')}</p>
      <p class="small">The CSRD and CSDDD obligations fall on very large companies and mostly later; they are not the near-term wedge for East African producers. {src('csddd')}</p>
      <p style="margin-top:1rem"><a class="btn btn--ghost" href="https://github.com/KiruthuR/nxus/blob/main/docs/east-africa-context.md" rel="noopener noreferrer">Read the East Africa context and legal analysis</a></p>
    </div>
  </section>

  <section class="section section--tint" aria-labelledby="architecture">
    <div class="wrap">
      <p class="eyebrow">The platform</p>
      <h2 class="section-title" id="architecture">One connected system: measure, assess, value, exchange.</h2>
      <p class="section-intro">nxus is building four connected capabilities — and four commitments that run across all of them: governance, assurance, attribution and uncertainty. This is not a ladder; each layer depends on the others and can be contested at every stage.</p>
      <div class="grid-4" style="margin-top:1.8rem">
        <div class="panel layer">
          <p class="layer__num">01</p>
          <h3>Source</h3>
          <p class="layer__verb">Measure</p>
          <p>Environmental, geographical and productive information — water, soil, land, energy, practices, origin and supply chain — from direct measurement, remote sensing, models, producer reports and public statistics.</p>
          <p>{pill('now')} Public regional indicators and evidence records. {pill('build')} Product and producer records.</p>
        </div>
        <div class="panel layer">
          <p class="layer__num">02</p>
          <h3>Weigh</h3>
          <p class="layer__verb">Evaluate</p>
          <p>Product environmental profiles, producer-level assessments, dimension-specific scoring, benchmarking and performance over time — with evidence confidence and transparent methodology.</p>
          <p>{pill('build')} Assessment design and pilot. {pill('design')} Scoring and benchmarking.</p>
        </div>
        <div class="panel layer">
          <p class="layer__num">03</p>
          <h3>Navigate</h3>
          <p class="layer__verb">Value</p>
          <p>Environmental cost estimates, scarcity signals, shadow prices and resource-adjusted valuation — with assumptions and uncertainty made explicit.</p>
          <p>{pill('research')} Synthetic shadow-price simulator. {pill('build')} Product-level valuation methods.</p>
        </div>
        <div class="panel layer">
          <p class="layer__num">04</p>
          <h3>Exchange</h3>
          <p class="layer__verb">Participate</p>
          <p>How measurement and valuation inform commercial exchange, allocation of benefits, producer participation, ownership and governance of methods and data.</p>
          <p>{pill('design')} Draft producer entitlement and contestability route. No live currency, token or payment rail.</p>
        </div>
      </div>
      <div class="panel" style="margin-top:1.4rem">
        <p style="margin:0"><strong>Cross-cutting commitments:</strong> governance and contestability; assurance by someone other than nxus; attribution rules that do not blame the current farmer for historical degradation; country-specific data protection; and explicit uncertainty, gaps and time limits. <a href="governance.html">Read the stakeholder-rights proposition →</a></p>
      </div>
      <p style="margin-top:1.4rem"><a class="btn btn--ghost" href="platform.html">Explore the platform architecture</a></p>
    </div>
  </section>

  <section class="section" aria-labelledby="different">
    <div class="wrap">
      <p class="eyebrow">Why nxus is different</p>
      <h2 class="section-title" id="different">A traceability platform can tell you where a lot came from. nxus also asks what the land and people behind it are owed.</h2>
      <div class="grid-3" style="margin-top:1.8rem">
        <div class="panel"><h3>Evidence, not assertion</h3><p>Every claim carries a status — verified source, reported claim, modelled estimate or not known — with its method and limitations. A gap is never treated as good or bad performance.</p></div>
        <div class="panel"><h3>Assessment and valuation, not only compliance</h3><p>Water, soil, land and resilience sit alongside due-diligence evidence; valuation research asks what a resource limit is worth — and what that does not mean.</p></div>
        <div class="panel"><h3>Rights and voice</h3><p>A draft producer entitlement and a published route to contest an assessment. This is a design commitment, not an existing feature; no entitlement is offered yet.</p></div>
      </div>
      <p class="small" style="margin-top:1.2rem">We are not a replacement for traceability, certification or due diligence. The first pilot is a Kenyan coffee cooperative or exporter, with Kenyan/EAC partners; where the buyer sells into the EU, we add the fields that buyer's due-diligence process needs and work with a verifier. The differences above are where we add value; the rights design is still a draft for consultation.</p>
      <p class="small">Unlike a service designed around European reporting rules, nxus starts with East African producers and their legal, data and payment conditions. EU rules are added where a buyer's market requires them, not as the default.</p>
    </div>
  </section>

  <section class="section" aria-labelledby="journey">
    <div class="wrap">
      <p class="eyebrow">The product experience</p>
      <h2 class="section-title" id="journey">A product-linked nxus identity: scan the label, see the evidence.</h2>
      <p class="section-intro">Imagine a coffee bag, a cotton shirt or a chocolate bar carrying a QR code. Scanning it opens a live record of the product: where it came from, the conditions behind it, how it is assessed, and what remains unknown. The label is not a certification. It is an access point to evidence. For most East African producers the first access point will be a feature phone, a cooperative office or a field agent — not a QR scanner. USSD, SMS and mobile web come first; QR is one channel for export packaging and later.</p>
      <div class="journey">
        <div class="journey__step"><span class="journey__n">01</span><h3>Scan or dial</h3><p>A QR code on the product, or USSD/SMS and cooperative-assisted access.</p></div>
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
            <li>Weigh: dimension-specific scoring, benchmarking and evidence confidence.</li>
            <li>Environmental cost estimation and resource-adjusted valuation.</li>
            <li>QR-linked product identity and a product journey from consumer to supply-chain user.</li>
            <li>First paid pilot in Kenya: a coffee cooperative or exporter, with a Kenyan buyer or lender; EAC expansion follows.</li>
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
        <div class="panel"><h3>Kenyan and East African producers</h3><p>Smallholders, cooperatives and unions: a verifiable record of production and ecological conditions, a stronger position in negotiations, and a route to participate in how value is assessed and shared.</p></div>
        <div class="panel"><h3>Processors, brands and manufacturers</h3><p>Kenyan and EAC processors and brands, and larger buyers: product-level evidence for sourcing, claims and communication — without inventing what they do not know.</p></div>
        <div class="panel"><h3>Buyers, retailers and importers</h3><p>Kenyan and EAC buyers, and international importers where relevant: comparable supplier intelligence, due-diligence evidence and a product experience for customers.</p></div>
        <div class="panel"><h3>Kenyan and EAC lenders and insurers</h3><p>SACCOs, banks, agricultural lenders and insurers: ecological exposure, resource dependencies and evidence in a form that can inform credit and risk decisions.</p></div>
        <div class="panel"><h3>Kenyan, EAC and African institutions</h3><p>County and national agencies, Coffee Board/AFA and coffee institutions, the EAC, AfCFTA and development programmes: open methods and evidence infrastructure for policy, standards and integration.</p></div>
        <div class="panel"><h3>Researchers and technologists</h3><p>An open repository, documented methods and a data model to challenge, reproduce and extend.</p></div>
      </div>
    </div>
  </section>

  <section class="section section--tint">
    <div class="wrap narrow">
      <p class="eyebrow">Business model</p>
      <h2 class="section-title">The consumer access point is free. Commercial users pay for the intelligence.</h2>
      <p>In East Africa, the first likely payers are Kenyan exporters, processors and buyers, and lenders or insurers using the evidence. Cooperatives are not charged for their own data and may need a buyer or lender to co-fund a pilot. Revenue would come from product and supplier assessment, data integration, benchmarking, reporting and platform access. EU buyers are one segment, not the base case. Producers are not charged to access their own underlying data, and participation is not conditional on surrendering data rights.</p>
      <p>nxus also intends to test a producer-side entitlement: a non-transferable, contract-based right attached to verified data contribution, with a voice over the methods that assess it. No such entitlement exists yet; the draft is published for consultation and will be tested with Kenyan cooperatives before any consumer version is considered. <a href="governance.html">Read the draft →</a></p>
      <p class="small">This is the commercial model nxus is developing. No paid customer, partnership or pilot exists yet. See <a href="for-business.html">For business</a> for the pilot process.</p>
    </div>
  </section>

  <section class="cta-band" aria-labelledby="cta">
    <div class="wrap">
      <p class="eyebrow" style="color:#a79d8c">Work with nxus</p>
      <h2 id="cta">Bring a product, a region or a question we can test.</h2>
      <p>We are looking for a Kenyan coffee cooperative or exporter for the first 90-day pilot, a Kenyan buyer or lender to use the evidence, and cooperatives willing to contribute to the design of the stakeholder-right framework. We also seek data and verification partners across the EAC.</p>
      <p><a class="btn" href="contact.html">Start a conversation</a> <a class="btn btn--ghost" href="for-business.html">How a pilot works</a></p>
    </div>
  </section>
"""
    return page("nxus — open economic intelligence for East African value chains", "nxus is a Nairobi-based venture building open economic intelligence infrastructure for East African producers and the value behind their products, starting with Kenyan coffee and the East African Community.", "", body)


def build_platform() -> str:
    body = f"""
  <header class="page-head">
    <div class="wrap">
      <p class="eyebrow">Platform</p>
      <h1>One platform: measure, assess, value, exchange.</h1>
      <p class="lede">nxus is a Nairobi-based venture building open economic intelligence infrastructure for East African production systems. Four connected capabilities turn the ecological and productive conditions behind goods into evidence that can be measured, compared, valued and acted on. Governance, assurance, attribution and uncertainty run across all four; the platform is not a one-way ladder. We start in Kenya and the EAC. EU rules are added only where a specific buyer or data subject creates that connection.</p>
    </div>
  </header>

  <section class="section">
    <div class="wrap">
      <div class="layers">
        <article class="layer-block">
          <div class="layer-block__head">
            <p class="eyebrow">Layer 1 · Source</p>
            <h2>Measure.</h2>
            <p>{pill('now')} <span class="small">Current demonstrator: sourced public regional indicators and explicit evidence records. Product and producer-level measurement: {pill('build')}</span></p>
          </div>
          <div class="layer-block__body">
            <p>Source brings together the environmental, geographical, agricultural and supply-chain information behind a product: water use and water stress, soil health and soil organic carbon, land use and land footprint, biodiversity and habitat context, energy and material inputs, production methods, resource efficiency, climate and production resilience, origin and supply chain.</p>
            <p>It distinguishes sources explicitly: direct measurement, remote-sensing estimate, modelled estimate, producer-reported information, and regional contextual indicator. A national indicator is never presented as a product measurement.</p>
            <p>For the first Kenyan coffee pilot, the evidence scope starts with what the producer and their buyer or lender need: origin and production context, the ecological conditions behind the crop, and the terms on which data is shared. Where the buyer sells into the EU, the pilot adds the fields that buyer's due-diligence process requires — plot or plot-group geolocation where the producer's records allow it, land-use change against the 31 December 2020 cut-off, legality and chain of custody — checked by an independent verifier. Those are compliance requirements for that buyer, not our four dimensions. <a href="for-business.html">How the pilot works →</a></p>
            <p><a href="explore.html">See the current evidence records →</a> · <a href="methodology.html">Read the measurement and evidence model →</a></p>
          </div>
        </article>

        <article class="layer-block">
          <div class="layer-block__head">
            <p class="eyebrow">Layer 2 · Weigh</p>
            <h2>Evaluate.</h2>
            <p>{pill('build')} In development · {pill('design')} scoring, benchmarking and assessment records</p>
          </div>
          <div class="layer-block__body">
            <p>Weigh develops methods for assessing and comparing products, producers and production systems: product environmental profiles, producer-level performance, dimension-specific scoring, benchmarking, comparison across production methods, performance over time, and evidence confidence.</p>
            <p>Scoring and ranking are not excluded. They must be defensible: underlying metrics, assumptions and uncertainty exposed; no oversimplified composite that conceals material differences between products.</p>
            <p>nxus intends to provide the evidence and assessment infrastructure that supports independent certification, assurance or compliance. nxus does not currently certify products or issue recognised certification; that requires accreditation and institutional arrangements we do not yet have.</p>
          </div>
        </article>

        <article class="layer-block">
          <div class="layer-block__head">
            <p class="eyebrow">Layer 3 · Navigate</p>
            <h2>Value.</h2>
            <p>{pill('research')} Synthetic shadow-price simulator · {pill('build')} product-level environmental cost and resource-adjusted valuation</p>
          </div>
          <div class="layer-block__body">
            <p>Navigate connects measurement to economic analysis: environmental cost estimation, resource scarcity signals, shadow pricing, marginal resource values, resource-adjusted valuation, scenario modelling and distributional analysis.</p>
            <p>We keep four things distinct: a <strong>market price</strong>; an <strong>estimated environmental cost</strong>; a <strong>modelled economic value</strong>; and a <strong>shadow price</strong> (the marginal value of relaxing a constraint in a model). None is automatically the intrinsic value of nature.</p>
            <p><a href="valuation.html">How valuation works, and what it is not →</a> · <a href="app/">Open the synthetic simulator →</a></p>
          </div>
        </article>

        <article class="layer-block">
          <div class="layer-block__head">
            <p class="eyebrow">Layer 4 · Exchange</p>
            <h2>Participate.</h2>
            <p>{pill('design')} Designed and proposed · no live currency, token or settlement</p>
          </div>
          <div class="layer-block__body">
            <p>Exchange explores how measurements and valuations can inform commercial exchange, the allocation of economic benefits, producer participation, ownership, collective decision-making and the governance of valuation methods and data.</p>
            <p>The people represented by an economic model should have meaningful opportunities to shape it. That is a design ambition, not an existing capability. The pathway starts with scoped consent, transparent methods, contestability and producer-visible records — and only later considers allocation rules, instruments or exchange mechanisms.</p>
            <p><a href="governance.html">Read the stakeholder-rights proposition →</a></p>
          </div>
        </article>
      </div>
    </div>
  </section>

  <section class="section">
    <div class="wrap">
      <p class="eyebrow">Across every layer</p>
      <h2 class="section-title">Four commitments that are not a stage at the end.</h2>
      <div class="grid-4" style="margin-top:1.6rem">
        <div class="panel"><h3>Governance</h3><p>Scoped consent, producer-visible records, a draft entitlement, a published contestability route and a dispute process. <a href="governance.html">The draft →</a></p></div>
        <div class="panel"><h3>Assurance</h3><p>Someone other than nxus must check what matters. Where a buyer is EU-bound, EUDR-related facts in the first pilot will be checked by an independent party; nxus does not certify.</p></div>
        <div class="panel"><h3>Attribution</h3><p>A field's condition comes from history, tenure, climate and inputs, not only the current farmer. The default is not to attribute historical degradation to the current farmer; the rule is stated before a claim.</p></div>
        <div class="panel"><h3>Uncertainty</h3><p>Gaps and confidence are shown, not smoothed away. Missing data is never good or poor performance. Time and discounting remain unresolved and unused.</p></div>
      </div>
    </div>
  </section>

  <section class="section" aria-labelledby="east-africa">
    <div class="wrap">
      <p class="eyebrow">Built in and for East Africa</p>
      <h2 class="section-title" id="east-africa">Kenya first. The EAC next. AfCFTA as the horizon.</h2>
      <div class="grid-4" style="margin-top:1.6rem">
        <div class="panel"><h3>Kenya first</h3><p>The first pilot is a Kenyan coffee cooperative or exporter with a Kenyan buyer or lender. The Data Protection Act 2019, the ODPC's cross-border guidance, county government, the Coffee Board/AFA, KCCE and county unions, the Nairobi Coffee Exchange and the Coffee Research Institute are the starting institutions. We will register as a data controller and complete a data-protection impact assessment before collecting producer data.</p></div>
        <div class="panel"><h3>Across the EAC</h3><p>Eight Partner States, a Customs Union since 2005 and a Common Market since 2010. Data laws differ, some states impose localisation, and enforcement is uneven. We use country-specific data agreements and transfer mechanisms, with local counsel; there is no automatic EAC-wide adequacy.</p></div>
        <div class="panel"><h3>AfCFTA horizon</h3><p>54 signatories and 50 ratifications, over 1.4bn people and more than US$3.4tn of combined GDP once fully implemented; the Digital Trade Protocol and its Annexes were adopted in 2024–2025. It is a long-run market and policy direction, not the first customer.</p></div>
        <div class="panel"><h3>Mobile-first channels</h3><p>USSD, SMS, mobile web and cooperative or field-agent assistance come first; QR is one later channel for export packaging. English and Kiswahili, with local languages where possible. No assumption of a smartphone, cheap data or a single digital ID.</p></div>
      </div>
      <p class="small" style="margin-top:1.2rem">The whole analysis, with sources and the legal gaps, is in the <a href="https://github.com/KiruthuR/nxus/blob/main/docs/east-africa-context.md" rel="noopener noreferrer">East Africa context document</a>. {src('eac_quick')} · {src('afcfta')} · {src('eac_data')} · {src('odpc_x')}</p>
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
            <tr><td>Rights and entitlement</td><td>{pill('design')}</td><td><a href="governance.html">Draft for consultation</a>: producer-first, non-transferable, contract-based. No entitlement is offered.</td><td>Test with five Kenyan cooperatives; Kenyan legal review; one-page data agreement.</td></tr>
            <tr><td>Kenya/EAC legal and data map</td><td>{pill('research')}</td><td><a href="https://github.com/KiruthuR/nxus/blob/main/docs/east-africa-context.md" rel="noopener noreferrer">East Africa context and legal analysis</a> published; no data agreement, registration or impact assessment completed.</td><td>Kenyan counsel; ODPC controller registration; data-protection impact assessment; country-by-country map; county and coffee-sector engagement.</td></tr>
            <tr><td>Contestability</td><td>{pill('build')}</td><td>Published challenge route; no assessment has been issued yet.</td><td>Operate the route from the first assessment; independent technical review where needed.</td></tr>
            <tr><td>EU-bound evidence fields (conditional)</td><td>{pill('build')}</td><td>Not yet: the demonstrator uses public regional indicators. Used only where a buyer is EU-bound and the buyer's process requires them.</td><td>Plot or plot-group geolocation, land-use change, legality and chain of custody where a partner can supply them; independent verification.</td></tr>
            <tr><td>Exchange and participation</td><td>{pill('design')}</td><td>Draft entitlement, contestability route and governance principles; no entitlement offered.</td><td>Participatory review of metrics, allocation testing in the simulator, pilot governance.</td></tr>
          </tbody>
        </table>
      </div>
    </div>
  </section>

  <section class="section" aria-labelledby="product">
    <div class="wrap narrow">
      <p class="eyebrow">Product experience</p>
      <h2 class="section-title" id="product">From a producer's record to a buyer's decision.</h2>
      <p>A producer or cooperative holds the same record that a buyer, lender or consumer sees. In East Africa, access starts with USSD/SMS, a cooperative office or a field agent; a QR code on the pack is one later channel for export or premium products. The producer can see and contest what is recorded. The commercial user sees the evidence, confidence and provenance they need for sourcing, finance or communication.</p>
      <p>The label is an access point to evidence and assessment — not a certification, and not a single score without its working.</p>
      <p><a class="btn" href="passport-coffee.html">Open the concept product identity</a> <a class="btn btn--ghost" href="for-business.html">See the commercial use</a></p>
    </div>
  </section>
"""
    return page("Platform — nxus", "The nxus platform: Source, Assessment, Valuation and Exchange for East African production systems, starting in Kenya; current and planned capabilities clearly distinguished, with data-protection and legal boundaries.", "platform", body)


def build_business() -> str:
    body = f"""
  <header class="page-head">
    <div class="wrap">
      <p class="eyebrow">For business</p>
      <h1>Product intelligence for the teams that source, describe and defend products.</h1>
      <p class="lede">East African producers and the buyers, processors and lenders they work with are asked to prove more about products than their information can support. nxus is building the evidence and assessment layer that makes those claims checkable. We start in Kenya and the EAC, and do not assume EU law. We do not certify, audit or issue legal due-diligence statements.</p>
    </div>
  </header>

  <section class="section">
    <div class="wrap">
      <p class="eyebrow">Where it starts</p>
      <h2 class="section-title">A Kenyan first use: coffee, evidence and voice.</h2>
      <p>Kenya has about 700,000 coffee smallholders; cooperatives and unions aggregate roughly 80% of smallholder volume, and smallholders are estimated to receive around 35% of the free-on-board price ({src('safic')}). Buyers, lenders and cooperatives repeat the same data requests, while producers rarely see or control the record. That is the problem nxus starts with.</p>
      <p>The first pilot is being recruited with one Kenyan coffee cooperative or exporter, on one product line and one region, alongside a Kenyan buyer or lender. The evidence scope begins with what that producer and counterparty need to decide: origin and production context, the ecological conditions behind the crop, and the terms on which data is shared. If the buyer sells into the EU, the pilot adds the EU due-diligence fields that buyer's process requires — plot or plot-group geolocation where the producer's records allow it, land-use change against the 31 December 2020 cut-off, legality and chain of custody — and an independent verifier. If the buyer is domestic or regional, those EU-specific fields are not imposed. nxus does not perform due diligence, verify or certify.</p>
      <p>The pilot runs for 90 days and produces a product dossier, an evidence record and a concept product page. It is built to work through USSD/SMS, a cooperative office or a field agent first; QR is one later channel.</p>
    </div>
  </section>

  <section class="section section--tint">
    <div class="wrap">
      <p class="eyebrow">Problems we work on</p>
      <h2 class="section-title">Four jobs a commercial team recognises.</h2>
      <div class="grid-2" style="margin-top:1.6rem">
        <div class="panel">
          <h3>Due-diligence evidence without starting from zero</h3>
          <p>For Kenyan/EAC producers, cooperatives, exporters and their buyers: a structured record of origin, production context, resource indicators, evidence status and gaps — for the buyer, lender or due-diligence conversation, not a substitute for your own due-diligence statement. EU-specific fields are added only when the buyer requires them.</p>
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
        <li><strong>Scope (week 1).</strong> Choose one product line, one region and one decision; fix the evidence fields in scope and the source for each, and identify whether an EU-bound buyer requires the EUDR layer.</li>
        <li><strong>Evidence (weeks 2–5).</strong> Assemble national and county data, partner records and, where available and consented, cooperative data. Each item carries its evidence status and source. Where the buyer is EU-bound, EUDR-related facts are checked by an independent partner.</li>
        <li><strong>Assessment (weeks 5–8).</strong> Produce a product dossier and a dimension-specific assessment using the nxus methodology. Show the gaps.</li>
        <li><strong>Experience (weeks 7–10).</strong> Publish a prototype evidence page and QR-linked concept identity for the product; test comprehension with a small group.</li>
        <li><strong>Review (weeks 10–13).</strong> Evaluate what the evidence changed: a supplier question, a due-diligence file, a claim or a sourcing decision. Decide whether to continue.</li>
      </ol>
      <p style="margin-top:1.4rem">A paid pilot is fixed-fee and scoped before work starts. Pricing hypotheses are being tested with early partners; they are not published as a rate card while the product is still being validated. Producers are not charged for access to their own data.</p>
      <div class="panel" style="margin-top:1.4rem">
        <h3>What you hold on day 90</h3>
        <ul class="tick-list">
          <li>A scoped evidence file for one product line and region, with source, status and gaps.</li>
          <li>The EU-bound fields, if in scope — and those the file cannot cover without more data.</li>
          <li>A production-context assessment (water, soil, land and resilience) where the data supports it.</li>
          <li>A QR-linked evidence page for the product, labelled as a prototype.</li>
          <li>A written statement of what nxus has not verified and does not certify.</li>
          <li>A published route to challenge the record, and a review of what changed in your decision.</li>
        </ul>
        <p class="small">The route and the stakeholder-right framework are on the <a href="governance.html">rights and governance page</a>.</p>
      </div>
    </div>
  </section>

  <section class="section section--tint">
    <div class="wrap narrow">
      <p class="eyebrow">Honest boundaries</p>
      <h2 class="section-title">What nxus is not — yet.</h2>
      <ul class="clean-list">
        <li><strong>Not a certification, audit or verification body.</strong> nxus builds evidence and assessment infrastructure; independent certification, verification and assurance require accredited partners we do not yet have.</li>
        <li><strong>Not a due-diligence statement or legal opinion.</strong> We structure evidence for your process; you and your verifier remain responsible for the legal determination.</li>
        <li><strong>Not a European compliance product by default.</strong> We start with Kenyan/EAC requirements and producers' own needs; EU rules are added only where a specific buyer or data subject requires them.</li>
        <li><strong>Not a substitute for Kenyan data-protection or legal advice.</strong> The design must be tested against the Data Protection Act 2019, ODPC guidance and each EAC state's rules.</li>
        <li><strong>Not a source of plot data without consent.</strong> Producer and cooperative records are used only under a data agreement and scoped consent.</li>
        <li><strong>Not an enterprise dashboard today.</strong> The commercial product is in development; the current demonstrator is a small evidence explorer.</li>
        <li><strong>Not a guarantee of a sustainability claim.</strong> We show evidence, method and uncertainty; a buyer or regulator may still reach a different conclusion.</li>
        <li><strong>No customers, pilots or partnerships yet.</strong> We are looking for a Kenyan coffee cooperative or exporter for the first pilot, a Kenyan buyer or lender to use the evidence, and five Kenyan cooperatives for the entitlement consultation.</li>
      </ul>
      <p style="margin-top:1.2rem"><a class="btn" href="contact.html">Discuss a pilot</a> <a class="btn btn--ghost" href="platform.html">See the platform</a></p>
    </div>
  </section>
"""
    return page("For business — nxus", "nxus for Kenyan and East African producers, cooperatives, exporters, buyers and lenders: a Kenyan coffee evidence pilot, production-context assessment, comparable records and contestability. EU-bound fields only where the buyer requires them.", "business", body)


def build_methodology() -> str:
    body = f"""
  <header class="page-head">
    <div class="wrap">
      <p class="eyebrow">Methodology</p>
      <h1>Evidence, assessment and governance for East African production.</h1>
      <p class="lede">nxus is a Nairobi-based venture developing an evidence and assessment system for East African producers and the buyers, lenders and institutions they work with. This page explains how the current demonstrator classifies evidence, compares indicators and uses a valuation model, how the assessment, valuation and exchange layers are being developed, and the governance, data-protection, assurance and attribution commitments that run across every layer.</p>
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
            <li>Kenya/EAC data-protection and legal mapping; EU-bound evidence fields where a buyer requires them; the stakeholder-rights framework in development; a published contestability route; and participatory review of metrics and valuation authority.</li>
          </ul>
        </div>
      </div>
      <p class="callout" style="margin-top:1.2rem"><strong>Current data boundary.</strong> The current demonstrator uses sourced regional indicators for illustrative (fictional) product profiles. It does not yet contain product-level measurements, supplier data or assessed scores. We state this on every relevant page.</p>
      <p class="small">The Compass throughout the site and documents: <strong>Source</strong> (origins and evidence), <strong>Weigh</strong> (assessment), <strong>Navigate</strong> (economic significance) and <strong>Exchange</strong> (circulation, rights, allocation and governance), with governance, assurance, attribution and uncertainty running across all four.</p>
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

  <section class="section">
    <div class="wrap narrow">
      <p class="eyebrow">Why these dimensions</p>
      <h2 class="section-title">Four resource conditions, chosen for a reason — and a separate compliance layer.</h2>
      <p>Water, soil, land and ecosystems, and production resilience are the resource conditions least represented in price that a producer or cooperative can observe, contest and improve. They are a starting framework, not a scientific consensus and not a full environmental footprint: carbon, biodiversity loss, energy and water use per unit are not yet covered. The choice reflects the research question and the original cotton work, not a claim that these four are sufficient.</p>
      <p>These dimensions are chosen for East African production systems: they are the conditions a producer, cooperative or county-level institution can observe and contest, and they follow the original cotton question. They are not derived from EU regulation. Where the first Kenyan pilot has an EU-bound buyer, it adds the <strong>EUDR evidence layer</strong> — plot or plot-group geolocation, land-use change against the 31 December 2020 cut-off, legality and chain of custody — for that buyer. Those are compliance requirements and are not one of the four dimensions; our four dimensions do not answer the deforestation due-diligence question. Where the buyer is domestic or regional, those EU-specific fields are not imposed.</p>
    </div>
  </section>

  <section class="section">
    <div class="wrap narrow">
      <p class="eyebrow">Data protection, law and interoperability</p>
      <h2 class="section-title">Kenyan law first; country-by-country rules across the EAC.</h2>
      <p>nxus is a Nairobi-based venture. Processing personal data in Kenya is governed by the Data Protection Act, 2019 and the ODPC's guidance — including the conditions for transfers out of Kenya, the possibility of adequacy decisions, and the requirement that personal data for strategic state interests be domiciled in Kenya. We do not assume that the GDPR or another European regime applies; where EU data subjects or EU-bound sales create a specific connection, that is a separate analysis.</p>
      <p>Across the EAC, data-protection laws differ, some Partner States impose localisation requirements, and enforcement capacity is uneven; the EAC's own digital programme identifies these as barriers to cross-border data exchange. We design for country-specific data agreements and transfer mechanisms, data minimisation, local hosting options and local counsel — not one regional template. The AU Data Policy Framework and the Malabo Convention provide principles, not directly enforceable rules.</p>
      <p>The AU Data Policy Framework (2022) and the EAC's digital-integration programme are useful reference points; national law determines what we must do. Our first data agreement, data-controller registration and data-protection impact assessment will be prepared with Kenyan counsel and a Kenyan cooperative. None is completed yet.</p>
      <p class="small">Sources: {src('odpc')} · {src('odpc_x')} · {src('eac_data')} · {src('au_data')}</p>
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
      <p>Weigh is being designed to produce product environmental profiles and producer-level assessments with:</p>
      <ul class="clean-list">
        <li><strong>Dimension-specific indicators</strong> — water, soil, land and ecosystems, resilience — rather than one opaque composite.</li>
        <li><strong>Evidence confidence and uncertainty</strong> displayed with the result.</li>
        <li><strong>Benchmarking and comparison</strong> only against relevant alternatives (same category, comparable data basis).</li>
        <li><strong>Assessment records</strong> that show the inputs, methods, assumptions and version.</li>
      </ul>
      <p>Where an aggregate is needed, the underlying metrics, weights and evidence must remain visible and contestable. nxus does not currently publish a score or rank; that capability is in development and will be tested with partners before release. No assessment is described as certified. Certification and assurance are expected to be delivered with independent accredited bodies, not by nxus alone; where an independent party has checked a fact, we will name them.</p>
    </div>
  </section>

  <section class="section section--tint">
    <div class="wrap narrow">
      <p class="eyebrow">Valuation</p>
      <h2 class="section-title">What a shadow price is — and what it is not.</h2>
      <p>Navigate uses constrained optimisation to estimate the marginal value of relaxing a limit. The current synthetic simulator shows the calculation: an optimal mix of two activities, the energy limit binding at 3.6 MVU per kWh, and two explicit allocation rules. MVU is a modelled comparison unit, not money.</p>
      <p>Four concepts stay distinct: <strong>market price</strong>, <strong>estimated environmental cost</strong>, <strong>modelled economic value</strong> and <strong>shadow price</strong>. A modelled value is not automatically a market price or the intrinsic monetary value of nature. Environmental cost estimation and resource-adjusted product valuation are in development; valuations will be published with assumptions, evidence and uncertainty.</p>
      <p><a href="valuation.html">Read the valuation page →</a></p>
    </div>
  </section>

  <section class="section">
    <div class="wrap narrow">
      <p class="eyebrow">Attribution, assurance and time</p>
      <h2 class="section-title">Three things the model has not solved — and will not hide.</h2>
      <ul class="clean-list">
        <li><strong>Attribution.</strong> A field's condition comes from history, tenure, climate, inputs and many farmers, not only the current one. nxus has not defined a full attribution rule. Its default is not to attribute historical degradation to the current farmer. A pilot must state its attribution assumption before any product-level claim is made.</li>
        <li><strong>Assurance.</strong> nxus is not a verifier or certifier. Where a buyer is EU-bound, EUDR-related facts in the first pilot must be checked by an independent party. We will name who checked what; a statement without that is a claim, not verified evidence.</li>
        <li><strong>Time and discounting.</strong> The value of a resource now versus later needs a time horizon and a discount rate. Neither is in the current model; any future valuation must state both and show sensitivity.</li>
      </ul>
    </div>
  </section>

  <section class="section">
    <div class="wrap narrow">
      <p class="eyebrow">Governance and participation</p>
      <h2 class="section-title">The people a model represents should have a role in shaping it.</h2>
      <p>nxus's design principles: producer data is held under scoped consent; observations carry provenance; evidence status is explicit; gaps are shown; methods and weights are public and contestable; missing data is never treated as good or poor performance; participants can challenge a valuation through a stated route. These are commitments for the system being built, not a claim that all governance exists today.</p>
      <p>The stakeholder-rights framework is being designed separately: a defined basis for qualifying contributors to participate in the value the platform creates, alongside the published contestability route. No entitlement is offered yet; the design begins with Kenyan law and Kenyan cooperatives. <a href="governance.html">Read the stakeholder-rights proposition →</a> No currency, token, wallet or payment rail is part of the product or the 12-month plan.</p>
    </div>
  </section>

  <section class="section">
    <div class="wrap narrow">
      <p class="eyebrow">Impact in East Africa</p>
      <h2 class="section-title">Success is judged from the producer's side, not only by revenue.</h2>
      <p>Proposed measures, to be refined with a Kenyan cooperative and its partners:</p>
      <ul class="clean-list">
        <li><strong>Voice and data rights:</strong> producers and cooperatives who can see, correct and contest their records; stakeholder-right agreements accepted and retained; challenges resolved.</li>
        <li><strong>Value and terms:</strong> buyer or lender decisions changed by the evidence; access to a buyer, finance or contract; shifts in the producer share of value, only where the evidence can support the attribution claim.</li>
        <li><strong>Burden:</strong> fewer duplicate evidence requests; less cooperative time spent answering them; cost per evidence record.</li>
        <li><strong>Regional interoperability:</strong> EAC cross-border cases where an evidence record is accepted; engagement with EAC/AfCFTA standards and digital-trade processes.</li>
        <li><strong>Inclusion:</strong> participation of women, youth and producers with low digital access; channels used (USSD, agent, mobile web, QR); language coverage.</li>
      </ul>
      <p class="small">None of this is achieved. There is no cooperative pilot, no baseline, and no impact evidence yet. The first pilot is designed to test the assumptions. See the <a href="https://github.com/KiruthuR/nxus/blob/main/docs/east-africa-context.md" rel="noopener noreferrer">East Africa context and legal analysis</a>.</p>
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
      <p class="small">EU-bound rules where relevant: {src('eudr')} and {src('eudr_ec')}; CSRD/CSDDD scope and dates: {src('csddd')}. East African institutional and legal context: {src('eac_quick')} · {src('eac_data')} · {src('afcfta')} · {src('odpc')} · {src('odpc_x')} · {src('au_data')}.</p>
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
        <li><strong>No entitlement is offered.</strong> The stakeholder-right framework is in development; no data agreement, legal review or entitlement exists yet.</li>
        <li><strong>Attribution is unresolved and assurance is not yet engaged.</strong> The default attribution rule is stated, not implemented; no independent verifier is under contract.</li>
        <li><strong>Time and discounting are not modelled.</strong> Any future valuation must state a horizon and discount assumption.</li>
        <li><strong>Kenya/EAC legal and data work is not done.</strong> No Kenyan entity, data-controller registration, data-protection impact assessment, country-by-country legal comparison, cooperative data agreement or counsel opinion exists yet.</li>
        <li><strong>Channels are untested.</strong> We have no baseline on device access, connectivity, language, digital literacy or data costs among target cooperatives; USSD/SMS and agent-assisted access are design assumptions.</li>
        <li><strong>EUDR is not a general requirement.</strong> It applies only to coffee and listed products placed on the EU market by the operators in scope; it is not the design basis for nxus and does not apply to domestic or regional sales.</li>
      </ul>
      <p class="small" style="margin-top:1rem">Research events and feedback stay in the browser; nothing is sent to a server automatically. <button type="button" class="btn btn--ghost btn--small" data-export-session>Download session record</button></p>
    </div>
  </section>
"""
    return page("Methodology — nxus", "How nxus classifies evidence, compares indicators and handles data protection for East African production systems, with sources, limitations and current-stage disclosures. Kenya first; EAC differences; EU rules only where a buyer requires them.", "methodology", body)


def build_about() -> str:
    body = f"""
  <header class="page-head">
    <div class="wrap">
      <p class="eyebrow">About</p>
      <h1>Making the ecological foundations of value economically consequential.</h1>
      <p class="lede">nxus is a Nairobi-based venture building open economic intelligence infrastructure for East African production systems. Its purpose is to connect what production actually takes — ecological conditions, resources, labour and place — to how products are measured, assessed, valued and exchanged, and to give the people who contribute to that value a meaningful role in shaping the systems that recognise it.</p>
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

  <section class="section">
    <div class="wrap narrow">
      <p class="eyebrow">Rooted in East Africa</p>
      <h2 class="section-title">A Kenyan venture, built for the region's institutions and realities.</h2>
      <p>nxus starts with Kenyan coffee producers and the institutions around them: cooperatives and county cooperative unions, the Coffee Board of Kenya and the Agriculture and Food Authority, county governments, the Nairobi Coffee Exchange and the Coffee Research Institute. From Kenya it can expand into the East African Community — eight Partner States working through a Customs Union and Common Market but with different data-protection laws, some localisation rules and uneven enforcement. The African Continental Free Trade Area is the longer horizon.</p>
      <p>The default legal and data environment is Kenya's Data Protection Act, 2019 and the ODPC's guidance, plus the national rules of each country where data or producers are located. EU rules — including the EU deforestation regulation for EU-bound coffee — apply only where a specific buyer, market or data subject creates that connection. They are not the starting point. We use the AU Data Policy Framework, the EAC's digital-integration work and international data and methods comparably.</p>
      <p>Channels are designed for the region: USSD, SMS, cooperative and agent-assisted access and mobile web come before QR; English and Kiswahili, with local languages where possible; no assumption of a smartphone or a single digital ID.</p>
      <p class="small"><a href="https://github.com/KiruthuR/nxus/blob/main/docs/east-africa-context.md" rel="noopener noreferrer">Read the East Africa context and legal analysis</a> · {src('eac_quick')} · {src('eac_data')} · {src('odpc')} · {src('afcfta')}</p>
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
      <p class="eyebrow">Structure and stage</p>
      <h2 class="section-title">A founder-led project, still pre-product.</h2>
      <p>nxus is an early-stage, founder-led venture. No company, fund, foundation or certification body is represented on this site, and no external funding is claimed. Before any paid pilot we will confirm the contracting entity, a mutual NDA and data-processing terms. The public record is this site, the open repository and the published research; the legal form and funding will be stated when they exist.</p>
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
      <p>nxus is an early-stage venture with a working demonstrator. The current demonstrator uses illustrative product profiles and sourced regional indicators. Product-level measurement, assessment scoring, environmental valuation and QR-linked identity are in development or designed, not yet available as products. There are no customers, pilots or partners yet, no Kenyan legal entity, data-controller registration or data-protection impact assessment, and no cooperative data agreement. The first Kenyan coffee pilot is what the next phase is for.</p>
      <p>Nothing on this site is a certification, an audit, a guarantee of environmental performance, or financial advice.</p>
    </div>
  </section>
"""
    return page("About — nxus", "About nxus: a Nairobi-based venture building open economic intelligence infrastructure for East Africa, rooted in Kenyan coffee and EAC/AfCFTA realities; the larger proposition, the founder and the honest stage.", "about", body)


def build_valuation() -> str:
    body = f"""
  <header class="page-head">
    <div class="wrap">
      <p class="eyebrow">Valuation · Layer 3 · research prototype</p>
      <h1>What a resource limit is worth — and what that does not mean.</h1>
      <p class="lede">Navigate connects environmental and productive measurement to economic analysis. Its current prototype is a synthetic shadow-price simulator; product-level environmental cost and resource-adjusted valuation are in development. It is a research prototype: no product has been valued, and it is not used in the first Kenyan coffee pilot until a real product has been valued with partners. We do not assume a European market structure, currency or payment system.</p>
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
      <p class="callout"><strong>Where the 1,360 MVU comes from.</strong> The energy limit accounts for 3.6 MVU/kWh × 300 kWh = 1,080 MVU. The remaining 280 MVU is rent created by the 100-unit cap on basic service that we invented (2.8 MVU per unit × 100). Water contributes 0 because it is not binding. About a fifth of the modelled value is therefore an artefact of a modelling choice. That is exactly the kind of assumption any real environmental valuation must expose.</p>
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
      <p>These require product-level and producer-level data, partner validation and sensitivity testing. They are not yet applied to any real product. The first tests will feed into the assessment layer and the product identity. In East Africa, any valuation would be tested against cooperative governance, local finance, county and public data and local currency — not an assumed European market. No currency, token or payment rail is proposed.</p>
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
        <li>Valuation is not part of the first Kenyan coffee pilot. The pilot is an evidence and assessment pilot; valuation returns when there is real product data, an East African institutional test and an independent review of the method.</li>
        <li>No entitlement is valued, and no model output is a promise of payment.</li>
      </ul>
      <p style="margin-top:1.2rem"><a class="btn btn--ghost" href="methodology.html">Read the methodology</a> <a class="btn btn--ghost" href="contact.html">Discuss a pilot</a></p>
    </div>
  </section>
"""
    return page("Navigate — valuation research — nxus", "Navigate (valuation research prototype): shadow pricing and resource valuation, tested against East African institutional realities; synthetic simulator; environmental cost estimation in development; clear distinctions between price, cost, modelled value and shadow price.", "valuation", body)


def build_contact() -> str:
    body = f"""
  <header class="page-head">
    <div class="wrap">
      <p class="eyebrow">Contact and pilots</p>
      <h1>Start a pilot or a conversation.</h1>
      <p class="lede">We are looking for a Kenyan coffee cooperative or exporter for the first 90-day pilot, a Kenyan buyer or lender to use the evidence, and cooperatives willing to contribute to the design of the stakeholder-right framework. We welcome EAC data, verification, legal and data-protection partners, researchers and funders.</p>
    </div>
  </header>

  <section class="section">
    <div class="wrap">
      <div class="grid-2">
        <div class="panel">
          <h3>Commercial pilots</h3>
          <p>Kenyan and East African exporters, processors, cooperatives, buyers, lenders and insurers. Tell us the product line, the region and the decision you need to make. EU-bound buyers are one segment; we do not assume EU law.</p>
          <p><a href="mailto:mrkiruthu@gmail.com?subject=nxus%20pilot%20enquiry">Email a pilot enquiry</a></p>
        </div>
        <div class="panel">
          <h3>Data and research partners</h3>
          <p>Kenyan/EAC cooperatives and coffee institutions, remote sensing, soil science, independent verification, legal and data-protection advisers, trade and development organisations and academic researchers. We are particularly interested in Kenyan coffee and EAC interoperability.</p>
          <p><a href="mailto:mrkiruthu@gmail.com?subject=nxus%20research%20or%20data%20partnership">Email a research or data enquiry</a></p>
        </div>
        <div class="panel">
          <h3>Producers and cooperatives</h3>
          <p>Kenyan and East African producers and cooperatives: if you want to understand how your production and ecological conditions could be represented, and what rights you would retain over your data, write to us. Producers are not charged for access to their own data.</p>
          <p><a href="mailto:mrkiruthu@gmail.com?subject=nxus%20producer%20enquiry">Email a producer enquiry</a></p>
        </div>
        <div class="panel">
          <h3>Challenge an assessment or a claim</h3>
          <p>If you dispute something nxus has published, use the published contestability route: tell us the record, the statement and why. We acknowledge within five working days.</p>
          <p><a href="mailto:mrkiruthu@gmail.com?subject=Contestability%20request">Email a contestability request</a> · <a href="governance.html">Read the route</a></p>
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
              <option value="Stakeholder-rights consultation">Stakeholder-rights consultation</option>
              <option value="EAC/AfCFTA or public-institution partnership">EAC/AfCFTA or public-institution partnership</option>
              <option value="General conversation">General conversation</option>
            </select>
          </div>
          <div class="field"><label for="enq-product">Product line(s)</label><input type="text" id="enq-product" name="product"></div>
          <div class="field"><label for="enq-region">Region / origin</label><input type="text" id="enq-region" name="region"></div>
          <div class="field"><label for="enq-decision">The decision you are trying to make</label><textarea id="enq-decision" name="decision"></textarea></div>
        </fieldset>
        <p class="small">Please do not include personal or commercially confidential information in this form. Before a paid pilot begins we will confirm the contracting entity, a mutual NDA, Kenyan data-protection terms and a data agreement. No entitlement exists yet; the framework is described on the <a href="governance.html">stakeholder-rights page</a>.</p>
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
    return page("Contact and pilots — nxus", "Contact nxus about a Kenyan coffee pilot, a Kenyan buyer or lender, the stakeholder-rights consultation, or EAC data, verification, legal and research partnerships.", "contact", body)


DECK_SHOTS = {
    4: [
        ("assets/img/product-top.png", "Working demonstrator — a product evidence profile with provenance and gaps."),
        ("assets/img/passport-top.png", "Concept — a QR-linked product identity page."),
    ],
}


def build_deck() -> str:
    slides = [
        ("", "What if the price of a product reflected what it actually takes to produce it?", "nxus is a Nairobi-based venture building open economic intelligence infrastructure for East African producers and the value behind their products.", "Working draft · 17 Dec 2026 · Kenya first · EAC next · AfCFTA horizon · illustrative demonstrator · assessment, valuation and rights in development · nxus-pi.vercel.app"),
        ("01 · The problem", "A price tells you what you pay. It rarely tells you what East African production depends on — or who gets a say.", [
            "Kenya has about 700,000 coffee smallholders; cooperatives and unions aggregate roughly 80% of smallholder volume; smallholders are estimated to receive around 35% of the free-on-board price (SAFIC, 16 Dec 2026).",
            "Producers repeat data requests for buyers, lenders, certifiers and government — and rarely see, control or challenge the record built about their land.",
            "Buyers and lenders see price and delivery, not the ecological conditions, data rights or evidence behind the product.",
            "Data-protection laws, standards and digital systems differ across the EAC; evidence does not travel with the consignment.",
            "EU rules matter where an East African exporter sells into the EU. They are one market-access requirement for that segment, not the starting point for nxus."
        ], "Source: Kenya Agri Atlas (SAFIC, Strathmore University), coffee value chain, data as of 16 Dec 2026."),
        ("02 · Why East Africa, why now", "East Africa is integrating. The evidence systems have not caught up.", [
            "EAC: 8 Partner States, 331.1m people (2023), US$356bn GDP (2024); Customs Union in force since 2005; Common Market since 2010. Its Digital Transformation and AI Strategies were launched with all eight states in December 2026.",
            "AfCFTA: 54 African Union member states signed and 50 ratified; more than 1.4bn people and over US$3.4tn of combined GDP once fully implemented; Digital Trade Protocol adopted 2024, Annexes 2025.",
            "EAC's digital programme identifies fragmented data laws, some localisation requirements, weak enforcement and uneven infrastructure as barriers to cross-border data exchange.",
            "Kenya's Data Protection Act 2019 and the ODPC's 2026 cross-border guidance set the first legal basis; the EAC has no single data-protection regime.",
            "EUDR, CSRD and CSDDD are external market-access requirements for specific buyers and very large companies. They do not define the platform."
        ], "Sources: EAC Quick Facts, Customs Union and Common Market; EAC Digital Transformation and AI Strategies (8 Dec 2026); EAC EARDIP Data Governance; AfCFTA Factsheet 2026; Kenya DPA 2019 and ODPC guidance 2026; European Commission EUDR page (accessed 17 Dec 2026)."),
        ("03 · The solution", "Four bearings, stakeholder rights across all of them — built in Nairobi.", [
            "Source — measure: water, soil, land, energy, practices, origin and supply-chain information, with evidence classes and provenance; national and county data, remote sensing, cooperative records.",
            "Weigh — evaluate: product and producer profiles, dimension-specific scoring, benchmarking, confidence and transparent methods.",
            "Navigate — value: a research prototype; no product has been valued; environmental cost and resource-adjusted valuation remain in development.",
            "Exchange — rights, allocation, producer participation, ownership and governance; the stakeholder-rights framework in development and a published contestability route.",
            "Across all four: governance, assurance, attribution, uncertainty and country-specific data protection. Kenya first; the EAC next; AfCFTA as the horizon."
        ], ""),
        ("04 · The product", "From a producer's record to a buyer's decision.", [
            "Today: a working demonstrator with three illustrative product profiles, four resource dimensions, 16 observations (13 sourced), evidence badges, provenance, gaps and a comparison that refuses invalid comparisons.",
            "First pilot (recruiting): one Kenyan coffee cooperative or exporter, one product line, with a Kenyan buyer or lender; mobile-first through USSD/SMS, cooperative office or field agent; QR later.",
            "Where the buyer is EU-bound: add the buyer's EUDR fields (plot or plot-group geolocation, land-use change, legality, chain of custody) and independent verification. Not imposed for domestic or regional buyers.",
            "Stakeholder rights: a framework in development for qualifying contributors, tested with Kenyan cooperatives; a published route to challenge any record.",
            "Day 90: evidence file, production-context assessment, concept product page, written statement of limits, challenge route and a review of what changed.",
            "The label is an access point to evidence and assessment, not a certification. nxus does not verify, certify or issue due-diligence statements."
        ], "Current demonstrator: nxus-pi.vercel.app/explore · stakeholder-rights framework: nxus-pi.vercel.app/stakeholder-rights · East Africa context: docs/east-africa-context.md"),
        ("05 · Market", "Kenya first. The EAC next. AfCFTA as the long horizon.", [
            "Kenya coffee: about 700,000 smallholders; smallholders estimated at around 35% of the free-on-board price; cooperatives and unions aggregate roughly 80% of volume (SAFIC).",
            "EAC: 8 states, 331.1m people and US$356bn GDP (2024); Customs Union since 2005 and Common Market since 2010. AfCFTA: 54 signatories, 50 ratifications, more than 1.4bn people and over US$3.4tn of combined GDP once fully implemented.",
            "SAM scenario: 500–1,050 East African producer-side organisations and buyers/lenders at $12k–$35k ACV = $6–37m (assumptions to validate).",
            "SOM (base, 3 years): 20–30 paying customers, ~$0.4–0.7m ARR — roughly 2–5% of the SAM scenario. All figures are hypotheses.",
            "TAM: not estimated. No reliable published measure exists for this category in East Africa; we do not import a European market estimate."
        ], "Sources: SAFIC, 16 Dec 2026; EAC Quick Facts, Customs Union, Common Market; AfCFTA Factsheet 2026. TAM gap and bottom-up assumptions are in docs/market-and-competition.md; East Africa context in docs/east-africa-context.md."),
        ("06 · Business model", "Who pays in East Africa.", [
            "Consumers do not pay for the product record. Producers are not charged for access to their own data; participation is not conditional on surrendering data rights.",
            "First likely payers: Kenyan exporters, processors and buyers; lenders and insurers using the evidence. A cooperative may need a buyer or lender to co-fund a pilot.",
            "Pilot hypothesis: fixed-fee 90-day engagement, $8k–$15k, one product line and region; evidence file, production-context assessment, concept product page, review. Prices are hypotheses; no rate card is published.",
            "Supplier programme hypothesis: $6k–$12k per year for up to 10 suppliers/products; enterprise hypothesis: $40k–$120k per year plus onboarding for larger buyers or lenders.",
            "EU buyers are one segment, not the base case. Independent verification of EU-bound facts is a cost of delivery. Payment in local currency through licensed channels; no payment rail built."
        ], ""),
        ("07 · Go to market", "One Kenyan cooperative, one product line, one decision.", [
            "Initial category: Kenyan coffee; expansion within the EAC (Uganda, Rwanda, Tanzania and other Partner States) follows country-specific legal and data agreements. Ethiopia is a separate East African market (not EAC) for later.",
            "Initial buyer: a Kenyan exporter, processor or cooperative — with a Kenyan buyer or lender using the evidence. EU buyers only where they are the buyer.",
            "Pilot: 90 days; evidence, production-context assessment, concept product page, review of whether the evidence changed a decision.",
            "Channels to test: Coffee Board/AFA, county governments, KCCE and county cooperative unions, Nairobi Coffee Exchange, Coffee Research Institute, SACCOs and banks, EAC/AfCFTA institutions, specialty networks, the ALX network.",
            "No partnerships exist yet. Community consent, cooperative agreement and local presence are part of the pilot design."
        ], ""),
        ("08 · Competition and moat", "Adjacent and direct tools are strong; our difference is producer rights and East African evidence.", [
            "Supplier ratings and ESG platforms (EcoVadis, Watershed) — strong enterprise workflows; less product-level ecological depth or origin rights.",
            "Supply-chain assessment and traceability (Worldly, TrusTrace) and EUDR-focused platforms (Satelligence, Meridia, Koltiva, Farmforce) — closer to the compliance job; partner or start from their data fields, do not claim to replace them.",
            "LCA and product sustainability (Sphera, HowGood) — strong methodology or food product data; less East African origin infrastructure.",
            "Data cooperatives and trusts — the closest conceptual neighbour for the stakeholder-right framework; no product-level assessment layer.",
            "nxus differentiation to test: evidence-status discipline, producer rights and contestability, and added resource assessment rooted in Kenyan/EAC institutions and open methods. The rights design, not public data, is the distinctive bet; a moat must still be earned through producer trust, method credibility and integrations."
        ], "Competitor assessment from public company materials accessed 16–17 Dec 2026; not independently verified. Local Kenyan/EAC competitors and partners still to map. See docs/market-and-competition.md."),
        ("09 · Traction and milestones", "What exists today — and what does not.", [
            "Working public demonstrator: three illustrative product profiles, four dimensions, 16 observations (13 sourced, one reported, two gaps), comparison and feedback.",
            "Open repository: data, generator, evidence and comparability tests, and a tested synthetic shadow-price simulator and value model.",
            "Pitch deck, methodology, a research-prototype valuation layer, the stakeholder-rights framework in development and a published contestability route.",
            "East Africa context and legal analysis published (17 Dec 2026); independent external review received (17 Dec 2026).",
            "Selected — ALX Ventures Founder Academy and Accelerator Programme.",
            "Not yet: users, customers, cooperatives, pilots, partnerships, revenue, product-level evidence, verified EUDR evidence, an offered right, a Kenyan entity, data-controller registration, a DPIA, or assessed scores."
        ], ""),
        ("10 · The next twelve months", "June 2027 – May 2028: Kenya first, then the EAC.", [
            "Q1: Kenya customer discovery (20 interviews); Kenyan entity, ODPC registration, DPIA and legal review; stakeholder-right framework tested with Kenyan cooperatives; data and verification partners; EU-bound evidence scope only where a buyer needs it.",
            "Q2: one Kenyan cooperative/exporter pilot; mobile-first (USSD/SMS, cooperative/field agent) and QR concept; production-context assessment; buyer/lender tests; pricing tests.",
            "Q3: independent verification of EU-bound facts; attribution and contestability; valuation research; secure a paid pilot.",
            "Q4: integrated prototype with consented data; open methods and evaluation; EAC expansion plan; commercial model; post-Fellowship funding strategy."
        ], "Full plan with objectives, deliverables, dependencies, measures, risks and gates in the business plan; East Africa context and legal gaps in docs/east-africa-context.md."),
        ("11 · The larger ambition", "A price that reflects what East African production depends on — and systems where producers share in the value.", [
            "Make ecological and productive conditions visible, measurable, comparable, contestable and economically consequential in East Africa.",
            "Give the people who create that value a recognised, non-transferable entitlement and a real voice in the metrics, valuation methods and allocation rules.",
            "Build open infrastructure that interoperates across national systems — EAC, AfCFTA and beyond — without assuming one legal regime or one currency.",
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
    body = "  <h1 class=\"visually-hidden\">nxus pitch deck</h1>\n  <div class=\"wrap narrow\" style=\"padding-top:1.2rem\">\n    <p class=\"callout\"><strong>Pitch material.</strong> This is a working deck for partners and investors. Market figures, prices and revenue-related statements are hypotheses for discussion, not forecasts, offers or a rate card. Current capability is the demonstrator and the first pilot described on the platform page.</p>\n  </div>\n  <div class=\"deck\">\n" + "\n".join(parts) + "\n  </div>\n" + """
  <section class="section">
    <div class="wrap narrow">
      <p class="eyebrow">Appendix</p>
      <h2 class="section-title">Founder, sources and assumptions.</h2>
      <p><strong>Founder.</strong> Ryan Kiruthu, Nairobi. LLB (First Class), University of Essex; public international law, Stockholm University; Project Lead, ATLAS (AI governance and agentic law); formerly UNCTAD Geneva (trade logistics). Selected for the ALX Ventures Founder Academy and Accelerator Programme.</p>
      <p><strong>Sources.</strong> EAC Quick Facts, Customs Union and Common Market; EAC Digital Transformation and AI Strategies (8 Dec 2026); EAC EARDIP, Data Governance in East Africa; EAC Multidimensional Poverty Index (10 Dec 2026); AfCFTA Secretariat Factsheet 2026; Kenya Agri Atlas (SAFIC, Strathmore University), coffee value chain, data as of 16 Dec 2026; Kenya Data Protection Act 2019 and ODPC Data Without Borders (Jan 2026) and Guidance Notes for Cross-border Data Transfers (2026); AU Data Policy Framework (Feb 2022); PAPSS coverage (Nov 2026); European Commission Access2Markets (EUDR, 28 Jan 2026) and EUDR page (accessed 17 Dec 2026); Covington &amp; Burling on Directive (EU) 2026/470 (27 Feb 2026). Full register: <code>docs/east-africa-context.md</code> and <code>docs/market-and-competition.md</code>.</p>
      <p><strong>Review.</strong> An independent review received on 17 December 2026 is being addressed: producer rights, EUDR evidence scope, attribution, assurance and contestability. It is a review, not an endorsement. See <a href="governance.html">rights and governance</a>. The 17 December East Africa instruction is reflected throughout: Kenya first, the EAC next, AfCFTA as the horizon; EU law only where a specific connection exists.</p>
      <p><strong>Assumptions.</strong> TAM is deliberately not estimated: there is no reliable published measure for this category in East Africa, and we do not import a European estimate. SAM/SOM and pricing are planning hypotheses to validate in the first Kenyan pilot; no revenue, users or partnerships exist. Market and pricing statements are included in this deck for discussion only. Financial scenarios are held in the internal business plan and are not published on this site.</p>
      <p><a class="btn btn--ghost" href="platform.html">Platform</a> <a class="btn btn--ghost" href="for-business.html">For business</a> <a class="btn btn--ghost" href="contact.html">Contact</a></p>
    </div>
  </section>
"""
    return page("Pitch deck — nxus", "nxus business pitch deck, East Africa first: the Kenyan/EAC problem, the platform, the product, market, business model, go-to-market, competition, traction, 12-month plan and ambition. EU rules only where a buyer requires them.", "", body)


def build_governance() -> str:
    body = """
  <header class="page-head">
    <div class="wrap">
      <p class="eyebrow">Rights and governance</p>
      <h1>The evidence is not the whole proposition. Who gets a say is the rest of it.</h1>
      <p class="lede">nxus is testing a producer-first entitlement and a published route to contest what we publish. It is designed for Kenyan and East African producers first. This page is a draft for consultation. No entitlement is offered today; nothing here is equity, a security, a token or a promise of payment.</p>
    </div>
  </header>

  <section class="section">
    <div class="wrap narrow">
      <p class="eyebrow">Why this matters</p>
      <h2 class="section-title">Information without rights recreates the imbalance it describes.</h2>
      <p>Producers and cooperatives carry the work of collecting and consenting to data. If the return is a buyer-side report they never see and rules they cannot challenge, nxus would be another intermediary. The bet that makes nxus different from a traceability or sustainability-data vendor is to make evidence and voice part of the same design: data contributed on stated terms, a record producers can see, and a real way to contest what is said about their land.</p>
    </div>
  </section>

  <section class="section section--tint">
    <div class="wrap narrow">
      <p class="eyebrow">The proposal, for consultation</p>
      <h2 class="section-title">A producer-first, non-transferable, contract-based entitlement.</h2>
      <p class="small">Candidate design, December 2026. Not yet offered. It will be tested with Kenyan cooperatives and reviewed under Kenyan law (and the law of any other jurisdiction where data or holders are located) before any version is used.</p>
      <div class="table-wrap">
        <table class="table">
          <thead><tr><th scope="col">Question</th><th scope="col">Candidate answer</th></tr></thead>
          <tbody>
            <tr><td>Who could hold it?</td><td>A producer or cooperative that contributes verified data under a published data agreement. Not a consumer; not a buyer.</td></tr>
            <tr><td>What creates it?</td><td>The acceptance of a data contribution under that agreement. Not a scan, a purchase, or the mere fact of being a supplier.</td></tr>
            <tr><td>What can the holder do?</td><td>See and contest the record; take part in method review; receive a data-contribution credit against fees or benefits. The exact powers are still being specified.</td></tr>
            <tr><td>What would nxus owe?</td><td>To keep the record, operate the dispute route, include holders in method changes, and honour any credit. A right with no funded obligation would be a promise, not an entitlement.</td></tr>
            <tr><td>Who funds it?</td><td>Commercial users, through the revenue from assessment and platform services. Not producers. The funding is not yet secured.</td></tr>
            <tr><td>Is it transferable?</td><td>No. It is tied to the holder and the contribution. No token, security, wallet or market is proposed.</td></tr>
            <tr><td>How is it contested?</td><td>Through the published contestability route below, with a named reviewer and a written outcome.</td></tr>
            <tr><td>What is the legal form?</td><td>To be decided with Kenyan counsel. The candidate design is contract-based and non-transferable; whether it triggers financial, consumer, competition, cooperative or data-protection rules depends on the final terms and jurisdiction. No token, security or wallet is intended.</td></tr>
          </tbody>
        </table>
      </div>
      <p>Two candidate components: a <strong>data-contribution credit</strong> (recognition for verified data supplied, redeemable against fees or benefits) and a <strong>governance voice</strong> (a role in reviewing method changes and a route to challenge an assessment). Both are candidates, not commitments. Consumers are not part of this design; the consumer QR experience remains free and no consumer entitlement is being pursued now.</p>
    </div>
  </section>

  <section class="section">
    <div class="wrap narrow">
      <p class="eyebrow">Contestability</p>
      <h2 class="section-title">How to challenge anything we publish.</h2>
      <p>This route applies to every evidence record or assessment nxus publishes. No assessment has been issued yet; the route is published now so the commitment exists before the first claim.</p>
      <ol class="tick-list">
        <li><strong>Ask.</strong> Email us with the page or record, the statement you dispute and why. Use the subject line “Contestability request”.</li>
        <li><strong>Acknowledge.</strong> We acknowledge within five working days and name the person handling it.</li>
        <li><strong>Review.</strong> Someone not involved in producing the claim reviews the evidence, method and attribution. Where a technical question needs it, we commission an independent review.</li>
        <li><strong>Correct or qualify.</strong> We correct, annotate or publish the disagreement, and say which we did and why.</li>
        <li><strong>Escalate.</strong> If it remains unresolved, we say so and publish the unresolved question. An external dispute route will be named when a partner is in place.</li>
      </ol>
      <p><a href="mailto:mrkiruthu@gmail.com?subject=Contestability%20request">Email a contestability request</a></p>
    </div>
  </section>

  <section class="section">
    <div class="wrap narrow">
      <p class="eyebrow">The legal starting point</p>
      <h2 class="section-title">Kenyan law and the EAC, not the GDPR by default.</h2>
      <p>For a Kenyan producer's personal data, the starting point is the Data Protection Act, 2019 and the ODPC's guidance, including the conditions for transfers out of Kenya and the requirement that personal data for strategic state interests be domiciled in Kenya. Across the EAC, laws differ, some states impose localisation and enforcement capacity is uneven. We will use country-specific data agreements, transfer mechanisms, data minimisation and local counsel. The AU Data Policy Framework and the Malabo Convention offer principles; national law creates the duties. EU rules such as the GDPR apply only where a specific EU connection exists.</p>
      <p>The entitlement is a draft contract-based, non-transferable right under Kenyan law. Any transferable, tradable or monetary instrument would raise separate financial-regulation and consumer-law questions, which is one reason the current design avoids transferability. That is a design choice, not a legal conclusion. A Kenyan entity, counsel opinion, data-controller registration, data-protection impact assessment and cooperative data agreement are all required before any paid pilot; none is completed yet.</p>
      <p class="small">Sources: {src('odpc')} · {src('odpc_x')} · {src('eac_data')} · {src('au_data')} · <a href="https://github.com/KiruthuR/nxus/blob/main/docs/east-africa-context.md" rel="noopener noreferrer">East Africa context and legal analysis</a></p>
    </div>
  </section>

  <section class="section section--tint">
    <div class="wrap">
      <p class="eyebrow">Across the platform</p>
      <h2 class="section-title">Governance, assurance, attribution and uncertainty run across every layer.</h2>
      <div class="grid-4" style="margin-top:1.6rem">
        <div class="panel"><h3>Governance</h3><p>Scoped consent, producer-visible records, a draft entitlement, a published contestability route and a real dispute process apply across evidence, assessment, valuation and exchange.</p></div>
        <div class="panel"><h3>Assurance</h3><p>Someone other than nxus must check what matters. Where a buyer is EU-bound, EUDR-related facts in the first pilot will be checked by an independent party. nxus does not certify.</p></div>
        <div class="panel"><h3>Attribution</h3><p>How much of a field's condition belongs to one batch or producer, rather than history, tenure, climate or inputs? The default is not to attribute historical degradation to the current farmer. The rule must be stated before a claim.</p></div>
        <div class="panel"><h3>Uncertainty</h3><p>Gaps and confidence are shown, not smoothed away. Missing data is never good or poor performance. Time and discounting remain unresolved and are not used in the current model.</p></div>
      </div>
    </div>
  </section>

  <section class="section">
    <div class="wrap narrow">
      <p class="eyebrow">What this is not</p>
      <h2 class="section-title">No token, no security, no loyalty point, no consumer promise.</h2>
      <ul class="clean-list">
        <li>No entitlement is currently issued, sold, transferable or exchangeable.</li>
        <li>It is not intended to be equity in a producer, a security, a token, a stablecoin or a payment rail.</li>
        <li>Consumers do not receive an entitlement. The consumer version is not being pursued now.</li>
        <li>The legal character depends on the final design and jurisdiction; Kenyan counsel will review it. Nothing here is legal advice or a legal conclusion; EU law is not the default.</li>
        <li>No currency, token, wallet or settlement system is part of the product or the 12-month plan.</li>
      </ul>
      <p>We are looking for <strong>five Kenyan cooperatives</strong> to test this draft with: what would make the entitlement worth having, what would make it risky, and what would have to be true for data contribution to be worth it. The design will then be assessed in the wider EAC, whose data-protection and cooperative rules differ.</p>
      <p><a class="btn" href="mailto:mrkiruthu@gmail.com?subject=nxus%20entitlement%20consultation">Discuss the stakeholder-right framework</a> <a class="btn btn--ghost" href="platform.html">See the platform</a></p>
    </div>
  </section>
"""
    return page("Rights and governance — nxus", "nxus's producer stakeholder-right framework and contestability route, designed for Kenyan and East African producers: what we propose, what it is not, and the Kenyan/EAC legal and data-protection starting points.", "governance", body)


def build_passport() -> str:
    body = """
  <header class="page-head">
    <div class="wrap">
      <p class="eyebrow">Concept preview · product-linked nxus identity</p>
      <h1>What a scan could show.</h1>
      <p class="lede">This is a concept preview of a product-linked nxus identity. In East Africa the first access channel is mobile: USSD/SMS, a cooperative office or a field agent. A QR code on a label is one later channel for export packaging. The page is not a live product passport, certification or assessment; the product is illustrative and the regional indicators are sourced, dated public statistics. The first real pilot is planned in Kenya.</p>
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
          <p><strong>Assessment — in development.</strong> No score or ranking is published yet. When Weigh is live, this section would show dimension-specific indicators, the benchmark used and the confidence of the evidence.</p>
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
    return page("Product identity concept — nxus", "A concept preview of a mobile-first product-linked nxus identity, with QR as one channel: what could be shown, what is working today, and what remains in development.", "explore", body)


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
        "governance.html": build_governance,
        "deck.html": build_deck,
    }
    for name, fn in builders.items():
        (WEB / name).write_text(fn(), encoding="utf-8")
        print("wrote web/" + name)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
