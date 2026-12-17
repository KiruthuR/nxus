# nxus

**Open economic intelligence for the value behind every product.**

nxus is a Nairobi-based public-benefit business building economic intelligence infrastructure for East African production systems. It makes the ecological and productive conditions behind products visible, assessed and economically legible — beginning with coffee in Kenya and the East African Community. Stakeholder rights are a core component of its business model and a distinguishing part of its proposition.

**Canonical source:** this GitHub repository, branch `main`. The authoritative-sources register is [AUTHORITATIVE-SOURCES.md](AUTHORITATIVE-SOURCES.md). Preview branches are not canonical until merged.

**Stage:** early-stage Kenyan venture with a working demonstrator. The current demonstrator covers evidence and comparison for three illustrative product profiles using sourced public indicators. The economic system explorer and the coffee record are working prototypes. Assessment, product-level valuation and the stakeholder-right framework are in development or proposed. No customers, pilots, cooperatives or partners yet; no Kenyan legal entity, data-controller registration or data-protection impact assessment. See [docs/east-africa-context.md](docs/east-africa-context.md) and [docs/decisions.md](docs/decisions.md).

**Live demonstrator:** https://nxus-pi.vercel.app · **Repository:** https://github.com/KiruthuR/nxus

---

## The proposition

A price records a transaction. It does not record the soil, water, labour, infrastructure and institutions that make a product possible. nxus is building the infrastructure to make those conditions visible, assessable and economically consequential.

The **Compass** is the analytical architecture:

| Bearing | Function | What it covers |
|---|---|---|
| **Source** | South · origins and evidence | Water, soil, land, ecosystems, labour, practices, origin, supply-chain information and their provenance |
| **Weigh** | West · assessment | Criteria, comparability, confidence, benchmarking and transparent assessment; not monetary valuation |
| **Navigate** | North · economic significance | Resource constraints, shadow prices, scenarios and models under stated assumptions; not a price or an entitlement |
| **Exchange** | East · circulation | Trade, finance, rights, governance, participation and the distribution of value |

The bearings are connected and iterative, not a ladder. Governance, assurance, attribution and uncertainty run across all four. The stakeholder-right proposition sits in Exchange and draws on the other three.

## Stakeholder rights

Stakeholder rights are a core component of the business model and a distinguishing part of the proposition. nxus is designing a defined basis through which qualifying producers, supply-chain participants, commercial customers, consumers and research or institutional contributors can participate in the value created by the platform. The earlier producer-only draft is narrower; the current framework broadens the possible classes and leaves fungibility and transferability open. See [web/stakeholder-rights.html](web/stakeholder-rights.html) and [AUTHORITATIVE-SOURCES.md](AUTHORITATIVE-SOURCES.md).

No right is currently issued or offered. The framework is at research and development stage; its economic foundation, legal character, eligibility, governance and technical representation remain unresolved.

## East Africa first

- **Kenya first, the EAC next, AfCFTA as the horizon.** Ethiopia is a separate East African market (not an EAC member) and later.
- **EU rules apply only where a specific buyer or data connection exists.** Where an EU-bound coffee buyer requires it, the relevant due-diligence fields are plot or plot-group geolocation, land-use change against the 31 December 2020 cut-off, legality and chain of custody.
- **Data protection is national.** Kenya's Data Protection Act 2019 and ODPC guidance set the first legal basis; EAC states differ. The AU Data Policy Framework and Malabo Convention offer principles, not directly enforceable rules.
- **Full analysis:** [docs/east-africa-context.md](docs/east-africa-context.md).

## What works today

The public demonstrator at `/explore` contains:

- **Three illustrative product profiles:** coffee (Highland Roast), cotton apparel (Field Cotton Tee) and cocoa (Dark Chocolate 70%). Brands and products are fictional; they are placed in real producing regions: Yirgacheffe (Ethiopia), Gujarat (India) and Ashanti (Ghana).
- **Four resource dimensions:** water, soil, land and ecosystems, production resilience.
- **16 observations** in `data/lens/observations.json`: **13 verified** sourced indicators (World Bank WDI; one ISRIC SoilGrids 2.0 modelled estimate), **1 reported** producer claim and **2 explicit gaps**, all accessed 16 December 2026.
- **Evidence labels, provenance, limitations and plain-language meaning** beside every observation, with a "what we do not know" section on every profile.
- **Comparison** at `/compare`: numeric indicators are placed side by side only where indicator, unit, observation type, source, scope and reporting year match; refusals are explained.
- **Economic system explorer** at `/experience`: a six-stage, interactive map of coffee, cotton and cocoa, preserved from the merged upstream product-system explorer and restyled into the Field/Instrument system. Its profiles are illustrative and its evidence limits are explicit.
- **Interactive coffee record** at `/coffee-record`: stage and condition dependencies, evidence inspection, assessment questions, a clearly labelled teaching model and a participant view.
- **Local research capture:** feedback and session events remain in the browser; nothing is sent to a server automatically.
- **A synthetic shadow-price simulator** at `/app/` and an open linear value model in `engine/`, `models/` and `docs/02-model.md`.
- **Research:** the [research framework](web/research.html), [Reconsidering Value](web/reconsidering-value.html) (Draft 1, 2,876 words) and the [stakeholder-rights proposition](web/stakeholder-rights.html).
- **Contestability:** the route to challenge a published evidence record or assessment is live and is being carried into the new model.

**Not in the demonstrator:** product-level measurements, supplier data, independent verification, assessment scores, product valuation, QR-linked live identity, an offered right, users, customers or pilots. See the status table on [the platform page](web/platform.html).

## Design and identity

The site uses **The Field** as its base identity: warm paper, editorial serif typography, original illustration plates, field notes and measurement marks. **The Instrument** is the dark mode, with basalt and bone surfaces, a restrained instrument palette and the same information architecture. The compass appears as the logo and as a purpose-specific navigation device; it is not used decoratively throughout. The interface uses local open-licence typefaces (Newsreader, Archivo and IBM Plex Mono) and has no external font, CDN or tracker requests. No paid photography is used.

## Business model and first go-to-market

Commercial customers — exporters, brands, manufacturers, retailers, importers, lenders and insurers — would pay for product and supplier assessment, data integration, benchmarking, reporting and platform access. Producers are not charged for access to their own data, and participation is not conditional on surrendering data rights. The business model also intends to test a stakeholder-right framework; no right is issued yet.

The first market is **Kenyan coffee**: a Kenyan cooperative or exporter, working with a Kenyan buyer or lender. The first pilot is a fixed-fee, 90-day engagement on one product line and one region. It starts with origin, production context and data-sharing terms; where the buyer is EU-bound it adds the EUDR evidence fields and an independent verifier. It is not a due-diligence statement or a certification. Channels are mobile-first (USSD/SMS, cooperative or field agent, mobile web), with QR later. Pricing hypotheses are being tested and are not published as a rate card.

## Repository map

```
nxus/
├── AUTHORITATIVE-SOURCES.md   canonical source and conflict register
├── README.md · LICENSE · CONTRIBUTING.md · vercel.json
├── web/                       static site, no runtime build step
│   ├── index.html             Field home: proposition, Compass, stakeholder rights, business, research
│   ├── platform.html          the Compass architecture and current position
│   ├── explore.html           demonstrator catalogue (generated)
│   ├── product-*.html         three evidence profiles (generated)
│   ├── experience.html        economic system explorer (Field-styled; preserved from PR #1)
│   ├── coffee-record.html     interactive coffee record
│   ├── compare.html           evidence comparison and feedback
│   ├── for-business.html      commercial proposition and first pilot
│   ├── research.html          research framework and programme
│   ├── reconsidering-value.html  full public treatise
│   ├── stakeholder-rights.html   research and business proposition
│   ├── governance.html        redirect to stakeholder-rights.html
│   ├── methodology.html       evidence, assessment, valuation, data protection and attribution
│   ├── valuation.html         valuation research prototype and synthetic simulator
│   ├── about.html · contact.html · deck.html · lab.html (redirect)
│   ├── assets/                tokens.css · lens.css · field.css · coffee.css · experience.css · theme.js · field.js · coffee.js · experience.js · fonts/
│   └── app/                   synthetic valuation simulator
├── data/lens/                 products, regions, dimensions, observations, relationships, sources
├── data/                      synthetic fixtures for the simulator and value model
├── docs/sources/              authoritative source copies, including the treatise
├── scripts/                   build_lens.py · build_site.py · fieldify.py · build_field_pages.py · build_treatise.py · build_experience.py · build_system_explorer.py · templates/ · check_links.py
├── docs/                      east-africa-context · evidence-model · data-model · market-and-competition · roadmap · limitations · decisions · data-governance · 02-model · research-foundations
├── engine/ · models/ · tests/  value model and tests
└── web/assets/tests/          comparability tests
```

## Run, build and test

```bash
# view the site
python -m http.server 8080 --directory web

# regenerate the site (or run the wrapper below)
python scripts/build_all.py

# individual steps, in order
python scripts/build_lens.py
python scripts/build_site.py
python scripts/fieldify.py
python scripts/build_field_pages.py
python scripts/build_treatise.py
python scripts/build_experience.py
python scripts/build_system_explorer.py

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

Python uses the standard library only. The site uses no frameworks, remote fonts, CDN, runtime network request or third-party tracker.

## Documentation

- [AUTHORITATIVE-SOURCES.md](AUTHORITATIVE-SOURCES.md) — source-of-truth order and conflict register.
- [docs/east-africa-context.md](docs/east-africa-context.md) — East African problem, EAC/AfCFTA/AU institutions, Kenya's legal and data-protection environment, trade/logistics/payments and gaps.
- [docs/market-and-competition.md](docs/market-and-competition.md) — external market access, sizing assumptions, competitor landscape and moat.
- [docs/roadmap.md](docs/roadmap.md) — the 12-month plan and near-term priorities.
- [docs/evidence-model.md](docs/evidence-model.md) — evidence classes, comparability rules, sources and retrieved values.
- [docs/data-model.md](docs/data-model.md) — entities, fields and update workflow.
- [docs/limitations.md](docs/limitations.md) — what the current release cannot support and open questions.
- [docs/decisions.md](docs/decisions.md) — decision log, including the December 2026 repositioning and the Field/Compass/Instrument decisions.
- [docs/02-model.md](docs/02-model.md) — the value model behind the valuation layer.

## Licence and contact

Code MIT; documentation and data CC BY 4.0. Source statistics retain their originating terms and attribution.
nxus, Nairobi · mrkiruthu@gmail.com · https://www.linkedin.com/in/ryan-kiruthu/
