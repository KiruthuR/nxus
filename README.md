# nxus — Product Lens

**An evidence-first explorer for the water, soil and land behind everyday goods — and for what is still unknown.**

Concept-stage MVP · illustrative product profiles · sourced regional indicators · no scores, no rankings · no users, partners or pilots yet

Live: **https://nxus-pi.vercel.app** · Repository: **https://github.com/KiruthuR/nxus**

---

## What Product Lens is

Most product information helps someone choose: brand, type, origin, price, certification. It rarely says anything about the ecological conditions on which production rests.

Product Lens starts with a small set of everyday goods — one drink, one garment, one food — and asks four questions about each:

| Dimension | What it examines | What it cannot tell you |
|---|---|---|
| **Water** | Freshwater pressure in the country of production (national water-stress indicator) | The water this product used |
| **Soil** | Soil organic carbon, where a measured or modelled estimate exists | Whether this product's farming changed the soil |
| **Land and ecosystems** | National forest and agricultural land shares | The land footprint of this product |
| **Production resilience** | Share of agricultural land reported as irrigated | Whether this product or farm is resilient to shocks |

Each observation carries an **evidence status**, a source, geographic scope, reporting period, method and stated limitations. Where there is no reviewed observation, the page shows an explicit gap. There is no score, no ranking and no valuation.

## The problem in one paragraph

A price tells you what you pay. It does not tell you what production depends on. Water, soil and land conditions are rarely visible in a product decision; where data exists it is scattered across statistical agencies and models with different scopes, units and years; and the usual fix — compressing everything into a sustainability rating — hides both the evidence and its gaps. Product Lens tries the opposite: make a small amount of evidence legible, cited, comparable only where comparison is valid, and honest about what is missing.

## What exists in this release

- **Three illustrative product profiles** across three categories: coffee (`web/product-coffee.html`), cotton apparel (`web/product-cotton.html`) and cocoa/chocolate (`web/product-cocoa.html`). The framework is general; these are the first demonstrations.
- **Four resource dimensions** per profile, shown as components: observation, evidence badge, plain-language meaning, source drawer, and “what this does not tell you”.
- **16 observations** in `data/lens/observations.json`: **13 verified** (World Bank World Development Indicators and one ISRIC SoilGrids estimate), **1 reported** (an illustrative producer claim), **2 explicit gaps** (soil for Ethiopia and Ghana), all retrieved and accessed on **16 December 2026**.
- **A working comparison** (`web/compare.html`) that places numeric indicators side by side only when unit, source, geographic scope and reporting year agree, and explains why when they do not.
- **Local research capture**: feedback and session events stay in the browser; nothing is sent to a server. See `docs/evidence-model.md`.
- **A public resource simulator** (`web/app/`), retained as the **Valuation Lab** research track — synthetic, separate from Product Lens and not used to score or value products.
- **Open repository**: data, generator, tests, licence.

## What is real, and what is fictional

| | Status |
|---|---|
| Three product profiles (brands, product names, formats) | **Fictional / illustrative** — deliberately not real brands, farms, producers or certifications |
| Regions (Yirgacheffe, Gujarat, Ashanti) | Real places, used as approximate positioning for the illustrative profiles |
| Water stress, forest area, agricultural land, irrigated land | **Real**: World Bank WDI national indicators, values and years stated per observation, accessed 16 Dec 2026 |
| Soil organic carbon (cotton profile only) | **Real modelled estimate**: ISRIC SoilGrids 2.0, 0–5 cm mean at 22.30°N 71.50°E, 76 dg/kg → 7.6 g/kg; not a farm sample |
| Soil for Ethiopia and Ghana | **Gap** — no reviewed observation included |
| Shade-grown claim (cocoa profile) | **Fictional producer claim**, shown as REPORTED, not verified |
| Farm-level measurements, users, partners, pilots, customers | **Do not exist** |
| Scores, rankings, prices, valuations | **Not produced by Product Lens** |

## Try it locally

```bash
python -m http.server 8080 --directory web
# open http://localhost:8080/          (Product Lens home)
#      http://localhost:8080/explore.html
#      http://localhost:8080/compare.html
#      http://localhost:8080/app/       (Valuation Lab simulator)
```

No build step is needed to view the site; the Python standard library is the only requirement. The pages also open directly from `file://`.

## Evidence model in brief

- **Verified source** — a documented dataset or statistic reviewed and cited by us, with scope, period and limitation.
- **Reported claim** — supplied by a producer or brand, not independently verified.
- **Illustrative** — a fictional profile used to demonstrate the method.
- **Not known** — no reviewed observation included; shown as a gap, never as good or poor performance.

**Comparability rules:** same indicator, unit, observation type, source/method family, geographic scope level and reporting year. Otherwise the comparison says why — for example irrigated land is 2020 for Ethiopia and 2024 for India and Ghana, so Ethiopia is not compared directly on that row; and soil is reviewed only for cotton, so it is not compared across products.

Full details: `docs/evidence-model.md` and the read-only `web/methodology.html`.

## Repository map

```
nxus/
├── README.md · LICENSE · CONTRIBUTING.md · vercel.json
├── web/                      Product Lens site (static, no build step)
│   ├── index.html            home
│   ├── explore.html          catalogue (generated)
│   ├── product-*.html        three profiles (generated)
│   ├── compare.html          comparison + feedback
│   ├── for-business.html     commercial use and pilot enquiry
│   ├── methodology.html      evidence, comparability, sources, limitations
│   ├── about.html · lab.html · deck.html
│   ├── assets/               tokens.css · lens.css · lens.js · compare-logic.js · lens-data.js (generated)
│   └── app/                  public resource simulator (Valuation Lab)
├── data/
│   ├── lens/                 products · regions · dimensions · observations · relationships · sources
│   └── …                     synthetic fixtures for the simulator and value model
├── scripts/build_lens.py     generates explore.html, product-*.html, lens-data.js, relationships.json
├── docs/                     evidence-model · data-model · 02-model (Lab) · limitations · decisions · data-governance · research-foundations
├── engine/ · models/ · tests/  the Valuation Lab value model and its tests
└── web/assets/tests/         Node tests for the comparability rules
```

## How the data works

`data/lens/*.json` is the single source of truth for Product Lens. Run the generator after editing data:

```bash
python scripts/build_lens.py
```

It writes `data/lens/relationships.json` (explicit product–observation links), `web/explore.html`, the three `web/product-*.html` pages, and `web/assets/lens-data.js` used by the comparison and feedback UI. `docs/data-model.md` documents every field and the update workflow.

## Tests

```bash
python tests/test_lens_data.py        # 6 tests: data integrity, evidence rules, retrieved values, pages
node web/assets/tests/compare-logic.test.js   # 13 checks: comparability rules
python tests/test_models.py           # 13 tests: Valuation Lab models layer
python engine/tests/test_lp.py        # 5 tests: simplex optimiser
python engine/tests/test_engine.py    # 7 tests: model, claims, clearing
node web/app/tests/lp.test.js         # 11 tests: simulator optimiser
node web/app/tests/public-simulator.test.js
```

## Valuation Lab (separate research track)

The Lab is a synthetic, one-period model of how a resource limit can become a marginal value: two digital-service activities, energy and water limits, an optimum of 1,360 MVU, a binding energy limit worth 3.6 MVU/kWh, and two explicit allocation rules (80/20 and 50/50). MVU is a modelled comparison unit, not money. It is **not** used to score, rank or value products in Product Lens.

- Open the simulator: `web/app/`
- Read the model: `docs/02-model.md`

## What this is not

Not a sustainability score, ranking, certification, audit, valuation or financial advice. Not a measurement of any particular farm. Not a real product catalogue: the brands are fictional. Not a claim that user research has happened — there are no users, partners or pilots yet.

## Next

1. User research: can a reader distinguish a verified source from a reported claim and explain one thing they learned? Do the four dimensions feel relevant?
2. Deepen the evidence: better soil coverage, more regional sources and (later, with consent and governance) farm-level data.
3. Test a commercial use case with one category and one region, and only then consider valuation or exchange work in the Lab.

## Licence and contact

Code: MIT. Documentation and data: CC BY 4.0. No external fonts, trackers or third-party scripts.
Nxus, Nairobi · mrkiruthu@gmail.com · https://www.linkedin.com/in/ryan-kiruthu/
