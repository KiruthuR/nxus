# nxus

**Open economic intelligence for the value behind every product.**

nxus is building open economic intelligence infrastructure that connects the ecological and productive foundations of goods to how they are measured, assessed, valued and exchanged.

**Stage:** early-stage venture with a working demonstrator. The current demonstrator covers the evidence and comparison layer for three illustrative product profiles using sourced public indicators. Product-level measurement, assessment scoring, valuation and QR-linked identity are in development or designed. No customers, pilots or partners yet.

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
| **nxus Exchange** | Participate | How measurement and valuation inform exchange, allocation, producer participation, ownership and governance | Designed and proposed; no live currency, token or settlement |

## Why now

- **EU deforestation rules apply to coffee.** From 30 December 2026, medium and large operators placing coffee and other listed commodities on the EU market must meet due-diligence obligations; micro and small operators follow on 30 June 2027 ([European Commission Access2Markets, 28 Jan 2026](https://trade.ec.europa.eu/access-to-markets/en/news/delay-until-december-2026-and-other-developments-implementation-eudr-regulation)).
- **Digital Product Passports are coming product by product.** The ESPR delegated act for textiles, carrying textile-specific DPP requirements, is planned for adoption in Q4 2027 ([European Commission DG GROW, accessed 16 Dec 2026](https://single-market-economy.ec.europa.eu/single-market/digital-product-passport/textile-apparel_en)).
- **Corporate reporting is being phased in.** CSRD reporting starts for FY2027 for EU companies with 1,000+ employees and €450m+ turnover; the simplified CSDDD applies from 26 July 2029 to very large companies ([Covington & Burling on Directive (EU) 2026/470, 27 Feb 2026](https://www.cov.com/en/news-and-insights/insights/2026/02/eu-csddd-csrd-omnibus-published-in-official-journal-transposition-delegated-acts-and-guidelines-are-next)).
- **The market is forming.** Digital Product Passport platforms are estimated at $0.27bn in 2025, projected to $1.8bn by 2030 (about 46% CAGR), while few companies have begun preparation ([Policy2050 via Research and Markets, Mar 2026](https://www.researchandmarkets.com/reports/6233902/digital-product-passport-dpp-platforms)).
- **The origin is here.** Ethiopia exported a record $3bn of coffee in FY2025/26, produced by more than four million smallholder farmers ([Ethiopian News Agency via AllAfrica, 3 Jul 2026](https://allafrica.com/stories/202607030377.html)).

## What works today

The public demonstrator at `/explore` contains:

- **Three illustrative product profiles** — coffee (Highland Roast), cotton apparel (Field Cotton Tee), cocoa (Dark Chocolate 70%). Brands and products are fictional; they are placed in real producing regions: Yirgacheffe (Ethiopia), Gujarat (India), Ashanti (Ghana).
- **Four resource dimensions** per profile: water, soil, land and ecosystems, production resilience.
- **16 observations** in `data/lens/observations.json`: **13 verified** sourced indicators (World Bank World Development Indicators; one ISRIC SoilGrids 2.0 modelled estimate), **1 reported** producer claim (illustrative) and **2 explicit gaps** (soil for Ethiopia and Ghana), all accessed 16 December 2026.
- **Evidence badges, provenance, limitations and plain-language meaning** beside every observation; a "what we do not know" section on every profile.
- **Comparison** (`/compare`) that places numeric indicators side by side only when indicator, unit, observation type, source, scope and reporting year match — and explains refusals.
- **Local research capture**: feedback and session events remain in the browser; nothing is sent to a server automatically.
- **A synthetic shadow-price simulator** (`/app/`) and open linear value model (`engine/`, `models/`, `docs/02-model.md`).
- **This repository**: data, generator, tests, licence.

**Not in the demonstrator:** product-level measurements, supplier data, assessment scores, product valuation, QR-linked identity, users, customers or pilots. See the status table on the [platform page](https://nxus-pi.vercel.app/platform).

## What is real, illustrative or in development

| | Status |
|---|---|
| World Bank indicators (water stress, forest area, agricultural land, irrigated land) | **Verified source**: national statistics, years stated per observation, accessed 16 Dec 2026 |
| Soil organic carbon (cotton profile) | **Verified source**: ISRIC SoilGrids 2.0 modelled point, 22.30°N 71.50°E, 76 dg/kg → 7.6 g/kg; not a farm sample |
| Soil (coffee, cocoa profiles) | **Explicit gap** — no reviewed observation included |
| Cascades: products, brands, shade-grown claim | **Illustrative** (fictional) — no real brand, farm or certification is represented |
| Product-level measurement, assessment scoring, QR identity, valuation | **In development / designed** — described, not claimed as implemented |
| Users, customers, partners, revenue | **None yet** |

## Business model and first go-to-market

Consumers would use the QR-linked product identity free. Commercial customers — exporters, brands, manufacturers, retailers, importers, lenders and insurers — would pay for product and supplier assessment, data integration, benchmarking, reporting and access to the platform. Producers are not charged for access to their own data, and participation is not conditional on surrendering data rights.

The first market is **coffee**: East African exporters, processors and cooperatives selling into the EU, and the EU buyers, roasters and importers who need due-diligence evidence. The first offer is a fixed-fee, 90-day paid pilot on one product line and one region. Pricing hypotheses are being tested with early partners and are not published as a rate card.

## Repository map

```
nxus/
├── README.md · LICENSE · CONTRIBUTING.md · vercel.json
├── web/                       static site, no build step
│   ├── index.html             home: problem, why now, platform, journey, stage
│   ├── platform.html          Measure → Assess → Value → Exchange architecture
│   ├── explore.html           demonstrator catalogue (generated)
│   ├── product-*.html         three evidence profiles (generated)
│   ├── passport-coffee.html   concept QR-linked product identity
│   ├── compare.html           evidence comparison and feedback
│   ├── for-business.html      customer problems, pilot process
│   ├── methodology.html       evidence, assessment and valuation method
│   ├── valuation.html         valuation layer and synthetic simulator
│   ├── about.html · contact.html · deck.html · lab.html (redirect)
│   ├── assets/                tokens.css · lens.css · lens.js · compare-logic.js · lens-data.js (generated) · img/ (deck screenshots)
│   └── app/                   synthetic valuation simulator
├── data/lens/                 products, regions, dimensions, observations, relationships, sources
├── data/                      synthetic fixtures for the simulator and value model
├── scripts/                   build_site.py · build_lens.py · check_links.py
├── docs/                      evidence-model · data-model · market-and-competition · roadmap · limitations · decisions · data-governance · 02-model · research-foundations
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

- [docs/market-and-competition.md](docs/market-and-competition.md) — regulatory context, market sizing (TAM/SAM/SOM with assumptions), competitor landscape, moat.
- [docs/roadmap.md](docs/roadmap.md) — the 12-month plan and near-term priorities.
- [docs/evidence-model.md](docs/evidence-model.md) — evidence classes, comparability rules, sources and retrieved values.
- [docs/data-model.md](docs/data-model.md) — entities, fields and update workflow.
- [docs/limitations.md](docs/limitations.md) — what the current release cannot support and open questions.
- [docs/decisions.md](docs/decisions.md) — decision log, including the December 2026 repositioning.
- [docs/02-model.md](docs/02-model.md) — the value model behind the valuation layer.

## Licence and contact

Code MIT; documentation and data CC BY 4.0. Source statistics retain their originating terms and attribution.
nxus, Nairobi · mrkiruthu@gmail.com · https://www.linkedin.com/in/ryan-kiruthu/
