# nxus

**Open economic intelligence for the value behind every product.**

nxus is a Nairobi-based venture building open economic intelligence infrastructure for East African producers and the value behind their products — starting with Kenyan coffee and the East African Community. It connects the ecological and productive foundations of goods to how they are measured, assessed, valued and exchanged, and to the rights of the people who create that value.

**Stage:** early-stage Kenyan venture with a working demonstrator. The current demonstrator covers the evidence and comparison layer for three illustrative product profiles using sourced public indicators. Product-level measurement, assessment scoring, valuation, producer rights and QR-linked identity are in development or proposed. No customers, pilots, cooperatives or partners yet, no Kenyan legal entity, data-controller registration or data-protection impact assessment. An independent review (17 Dec 2026) is being acted on, and the East Africa instruction (17 Dec 2026) is applied throughout — see `docs/east-africa-context.md` and `docs/decisions.md`.

**Live demonstrator:** https://nxus-pi.vercel.app · **Repository:** https://github.com/KiruthuR/nxus

---

## The proposition

A product has a price, but that price rarely tells us what it actually takes to produce it, what ecological conditions make it possible, or who receives the value created along the way. nxus is building the infrastructure to make those relationships visible and economically consequential.

The platform has four connected capabilities:

| Layer | Capability | What it does | Status |
|---|---|---|---|
| **nxus Data** | Measure | Water, soil, land, energy, practices, origin and supply-chain information — direct measurement, remote sensing, models, producer reports, public statistics | Public regional indicators and evidence records in the demonstrator; product and producer records in development |
| **nxus Assessment** | Evaluate | Product and producer profiles, dimension-specific scoring, benchmarking, confidence, transparent assessment records | Designed and in development; no published score yet |
| **nxus Valuation** | Value | Environmental cost estimation, scarcity signals, shadow prices, resource-adjusted valuation, scenario analysis | Synthetic shadow-price simulator and open value model exist; product-level valuation in development |
| **nxus Exchange** | Participate | How measurement and valuation inform exchange, allocation, producer participation, ownership and governance | Draft producer entitlement, contestability route and governance principles; no entitlement offered and no live currency, token or payment rail |

Governance, assurance, attribution and uncertainty run across all four layers; the platform is not a one-way ladder. A draft producer entitlement and a contestability route are published at `/governance`.

## East Africa first

- **The problem is East African.** Kenya has about 700,000 coffee smallholders; cooperatives and unions aggregate roughly 80% of smallholder volume; smallholders are estimated to receive around 35% of the free-on-board price ([Kenya Agri Atlas, SAFIC, 16 Dec 2026](https://saficagriatlas.strathmore.edu/agristatistics/value-chains/coffee)). Producers carry repeated data requests and rarely see or control the record.
- **The region is integrating.** The EAC has 8 Partner States, 331.1m people and US$356bn GDP (2024); Customs Union since 2005, Common Market since 2010 ([EAC](https://www.eac.int/eac-quick-facts)). AfCFTA has 54 signatories/50 ratifications, over 1.4bn people and more than US$3.4tn of combined GDP once fully implemented ([AfCFTA Factsheet 2026](https://au-afcfta.org/wp-content/uploads/2026/08/AfCFTA-FACTSHEET-2026.pdf)).
- **Data protection is national.** Kenya's Data Protection Act 2019 and ODPC guidance set the first legal basis; EAC states differ, some impose localisation and enforcement is uneven ([EAC EARDIP](https://www.eac.int/eardip-data-market/eardip-data-gov)). We use country-specific agreements, transfer mechanisms and local counsel; the AU Data Policy Framework and Malabo Convention offer principles, not directly enforceable rules.
- **Kenya first, the EAC next, AfCFTA as the horizon.** Ethiopia is a separate East African market (not an EAC member) and later. EU rules apply only where a specific buyer or data connection exists.
- **Full analysis:** [docs/east-africa-context.md](docs/east-africa-context.md) — institutions, legal environment, data and payment infrastructure, evidence gaps.

## External market access (EU rules, where they connect)

- **EU deforestation rules apply to coffee.** From 30 December 2026, medium and large operators placing coffee and other listed commodities on the EU market must meet due-diligence obligations; micro and small operators follow on 30 June 2027. The due-diligence statement must show the product is deforestation-free against a 31 December 2020 cut-off, legally produced, and include plot geolocation ([European Commission Access2Markets, 28 Jan 2026](https://trade.ec.europa.eu/access-to-markets/en/news/delay-until-december-2026-and-other-developments-implementation-eudr-regulation); [European Commission EUDR page, accessed 17 Dec 2026](https://environment.ec.europa.eu/topics/forests/eu-deforestation-regulation-eudr_en)).
- **Digital Product Passports are coming product by product.** The ESPR delegated act for textiles, carrying textile-specific DPP requirements, is planned for adoption in Q4 2027 ([European Commission DG GROW, accessed 16 Dec 2026](https://single-market-economy.ec.europa.eu/single-market/digital-product-passport/textile-apparel_en)).
- **Corporate reporting is being phased in.** CSRD reporting starts for FY2027 for EU companies with 1,000+ employees and €450m+ turnover; the simplified CSDDD applies from 26 July 2029 to very large companies ([Covington & Burling on Directive (EU) 2026/470, 27 Feb 2026](https://www.cov.com/en/news-and-insights/insights/2026/02/eu-csddd-csrd-omnibus-published-in-official-journal-transposition-delegated-acts-and-guidelines-are-next)). These obligations are later and narrower than the first EUDR deadline and are not the near-term wedge.
- **The market is forming.** Digital Product Passport platforms are estimated at $0.27bn in 2025, projected to $1.8bn by 2030 (about 46% CAGR), while few companies have begun preparation ([Policy2050 via Research and Markets, Mar 2026](https://www.researchandmarkets.com/reports/6233902/digital-product-passport-dpp-platforms)).
- **The origin is here.** Ethiopia exported a record $3bn of coffee in FY2025/26, produced by more than four million smallholder farmers ([Ethiopian News Agency via AllAfrica, 3 Jul 2026](https://allafrica.com/stories/202607030377.html)).
- **Where an EU-bound buyer requires it, the compliance job is narrower than the platform.** EU due-diligence fields — plot or plot-group geolocation, land-use change, legality and chain of custody — come first for that transaction. Water, soil and resilience are the differentiators nxus adds, not a substitute for those fields. EUDR traceability platforms already serve the compliance job; nxus should start from those data fields or partner, not claim to replace them.

## What works today

The public demonstrator at `/explore` contains:

- **Three illustrative product profiles** — coffee (Highland Roast), cotton apparel (Field Cotton Tee), cocoa (Dark Chocolate 70%). Brands and products are fictional; they are placed in real producing regions: Yirgacheffe (Ethiopia), Gujarat (India), Ashanti (Ghana).
- **Four resource dimensions** per profile: water, soil, land and ecosystems, production resilience.
- **16 observations** in `data/lens/observations.json`: **13 verified** sourced indicators (World Bank World Development Indicators; one ISRIC SoilGrids 2.0 modelled estimate), **1 reported** producer claim (illustrative) and **2 explicit gaps** (soil for Ethiopia and Ghana), all accessed 16 December 2026.
- **Evidence badges, provenance, limitations and plain-language meaning** beside every observation; a "what we do not know" section on every profile.
- **Comparison** (`/compare`) that places numeric indicators side by side only when indicator, unit, observation type, source, scope and reporting year match — and explains refusals.
- **Local research capture**: feedback and session events remain in the browser; nothing is sent to a server automatically.
- **A synthetic shadow-price simulator** (`/app/`) and open linear value model (`engine/`, `models/`, `docs/02-model.md`).
- **A draft producer entitlement and a published contestability route** (`/governance`): producer-first, non-transferable and contract-based; not yet offered. The route to challenge any published record is live now.
- **An independent external review** received on 17 December 2026, recorded in `docs/decisions.md` and being acted on.
- **This repository**: data, generator, tests, licence.

**Not in the demonstrator:** product-level measurements, supplier data, independent verification, assessment scores, product valuation, QR-linked identity, an offered entitlement, users, customers or pilots. EUDR evidence fields are added only where an EU-bound buyer requires them. See the status table on the [platform page](https://nxus-pi.vercel.app/platform).

## What is real, illustrative or in development

| | Status |
|---|---|
| World Bank indicators (water stress, forest area, agricultural land, irrigated land) | **Verified source**: national statistics, years stated per observation, accessed 16 Dec 2026 |
| Soil organic carbon (cotton profile) | **Verified source**: ISRIC SoilGrids 2.0 modelled point, 22.30°N 71.50°E, 76 dg/kg → 7.6 g/kg; not a farm sample |
| Soil (coffee, cocoa profiles) | **Explicit gap** — no reviewed observation included |
| Cascades: products, brands, shade-grown claim | **Illustrative** (fictional) — no real brand, farm or certification is represented |
| Product-level measurement, assessment scoring, QR identity, valuation | **In development / designed** — described, not claimed as implemented |
| EUDR evidence fields and independent verification | **In development / not engaged** — plot or plot-group geolocation, land-use change, legality and chain of custody are not in the demonstrator; an independent verifier is required for the first pilot |
| Producer entitlement and governance | **Draft / proposed** — producer-first, non-transferable, contract-based; not offered; contestability route published |
| Users, customers, partners, revenue | **None yet** |

## Business model and first go-to-market

Consumers would use the QR-linked product identity free. Commercial customers — exporters, brands, manufacturers, retailers, importers, lenders and insurers — would pay for product and supplier assessment, data integration, benchmarking, reporting and access to the platform. Producers are not charged for access to their own data, and participation is not conditional on surrendering data rights. nxus also intends to test a producer-side entitlement — non-transferable, contract-based, tied to verified data contribution, with a voice in the methods that assess it. The draft is published for consultation; no entitlement exists yet.

The first market is **Kenyan coffee**: a Kenyan cooperative or exporter, working with a Kenyan buyer or lender. EU buyers are one segment, where the transaction is EU-bound. The first pilot is a fixed-fee, 90-day engagement on one product line and one region. It starts with origin, production context and data-sharing terms; where the buyer is EU-bound, it adds the EUDR evidence fields (plot or plot-group geolocation, land-use change, legality, chain of custody) and an independent verifier. It is not a due-diligence statement or a certification. Channels are mobile-first (USSD/SMS, cooperative/field agent, mobile web), with QR later. Pricing hypotheses are being tested with early partners and are not published as a rate card; cooperatives may need buyer or lender co-funding.

## Repository map

```
nxus/
├── README.md · LICENSE · CONTRIBUTING.md · vercel.json
├── web/                       static site, no build step
│   ├── index.html             home: problem, why now, platform, rights, journey, stage
│   ├── platform.html          Measure → Assess → Value → Exchange, with cross-cutting governance, assurance, attribution and uncertainty
│   ├── explore.html           demonstrator catalogue (generated)
│   ├── product-*.html         three evidence profiles (generated)
│   ├── passport-coffee.html   concept QR-linked product identity
│   ├── compare.html           evidence comparison and feedback
│   ├── governance.html        draft producer entitlement, contestability route, governance commitments
│   ├── for-business.html      Kenyan coffee pilot, buyer/lender use, day-90 deliverables
│   ├── methodology.html       evidence, assessment, valuation, data protection and attribution
│   ├── valuation.html         research-prototype valuation layer and synthetic simulator
│   ├── about.html · contact.html · deck.html · lab.html (redirect)
│   ├── assets/                tokens.css · lens.css · lens.js · compare-logic.js · lens-data.js (generated) · img/ (deck screenshots)
│   └── app/                   synthetic valuation simulator
├── data/lens/                 products, regions, dimensions, observations, relationships, sources
├── data/                      synthetic fixtures for the simulator and value model
├── scripts/                   build_site.py · build_lens.py · check_links.py
├── docs/                      east-africa-context · evidence-model · data-model · market-and-competition · roadmap · limitations · decisions · data-governance · 02-model · research-foundations
├── engine/ · models/ · tests/  value model and tests
└── web/assets/tests/          comparability tests
```

## Run, build and test

```bash
# view the site
python -m http.server 8080 --directory web

# regenerate the hand-written pages and the data-driven pages
python scripts/build_site.py
python scripts/build_lens.py

# tests
python tests/test_lens_data.py                 # 8 tests: data, evidence rules, pages, brand lower-case
node web/assets/tests/compare-logic.test.js    # 13 checks: comparability rules
python tests/test_models.py                    # 13 tests
python engine/tests/test_lp.py                 # 5 tests
python engine/tests/test_engine.py             # 7 tests
node web/app/tests/lp.test.js                  # 11 tests
node web/app/tests/public-simulator.test.js
python scripts/check_links.py                  # all local links resolve
```

Python uses the standard library only. The site uses no frameworks, build step, CDN or third-party trackers.

## Documentation

- [docs/east-africa-context.md](docs/east-africa-context.md) — the primary reference: East African problem, EAC/AfCFTA/AU institutions, Kenya's legal and data-protection environment, trade/logistics/payments, design implications and gaps.
- [docs/market-and-competition.md](docs/market-and-competition.md) — external market access, bottom-up sizing assumptions (TAM gap stated), competitor landscape, moat.
- [docs/roadmap.md](docs/roadmap.md) — the 12-month plan and near-term priorities.
- [docs/evidence-model.md](docs/evidence-model.md) — evidence classes, comparability rules, sources and retrieved values.
- [docs/data-model.md](docs/data-model.md) — entities, fields and update workflow.
- [docs/limitations.md](docs/limitations.md) — what the current release cannot support and open questions.
- [docs/decisions.md](docs/decisions.md) — decision log, including the December 2026 repositioning.
- [docs/02-model.md](docs/02-model.md) — the value model behind the valuation layer.

## Licence and contact

Code MIT; documentation and data CC BY 4.0. Source statistics retain their originating terms and attribution.
nxus, Nairobi · mrkiruthu@gmail.com · https://www.linkedin.com/in/ryan-kiruthu/
