# nxus

**An open engine that turns ecological limits into transparent shadow prices — so the value producers create, and the resources they depend on, can be seen, priced and eventually exchanged.**

Concept stage · working reference implementation · synthetic data · no pilot yet

---

## 1. Project overview

nxus asks a narrow question with wide consequences: *what would economic decisions look like if the ecological conditions behind production were visible in the same decision as cash?*

Today they are not. A cotton cooperative can harvest a hundred tonnes while quietly spending the soil carbon and water that produced it. The market prices the harvest and stays silent about the field. A buyer cannot see the water a supplier used; a lender cannot see the soil a borrower is spending; the cooperative cannot prove that it has been maintaining the asset the whole chain depends on.

nxus is an attempt to make that condition legible, contestable and economically usable, in four moves:

1. **Account** for production and the resources behind it, in native units.
2. **Price the limits** with shadow prices — the marginal value of one more unit of a constrained resource — and show the arithmetic.
3. **Issue claims** on verified improvements, with provenance and a conversion limit.
4. **Clear obligations** between participants before anything settles.

The first application is agricultural, beginning with a cotton farmer. The first output is an open reference implementation, not a product.

**This repository is the evidence, not the pitch.** Everything numerical in it is either (a) computed from a synthetic scenario, labelled as such, or (b) arithmetic on invented plot records, also labelled. There is no field data, no pilot, no partner and no customer. Where the project is not yet real, this README says so.

## 2. The problem being addressed

The problem has two dimensions, and solutions usually address only the first.

**Information.** The information used in commercial and financial decisions does not adequately represent the ecological conditions and resources underpinning productive activity. Yield is recorded. Water withdrawal, soil condition, fertiliser intensity and the direction of soil carbon usually are not — or are recorded in forms that cannot travel between the institutions that need them.

**Value distribution.** Even when ecological and productive value is recognised, producers may not participate proportionately in the additional economic value generated. A sustainability premium can be captured downstream. A better risk assessment can accrue to the lender. A remote-sensing provider can sell the same evidence to three parties while the cooperative that generated it receives nothing.

Adding data solves neither problem on its own. Data without a price changes no decision; a price without a claim changes no distribution. The two have to be connected, and the connection has to be inspectable by the people it is used against.

## 3. Why existing systems leave gaps

Three gaps matter for this project, and they are institutional rather than technical.

**Environmental accounting is not decision accounting.** Frameworks such as the UN System of Environmental-Economic Accounting (SEEA) establish that environmental information can be organised alongside economic accounts, and explicitly allow physical measurement without monetary valuation. That is a statistical achievement. It is not a mechanism that a cooperative, a buyer or a lender can put into a decision on a Tuesday.

**Sustainability disclosure is not verifiable arithmetic.** Much ESG and carbon reporting produces a rating or a certificate whose derivation the reader cannot check. The value of the certificate then rests on the credibility of the intermediary rather than on a reproducible calculation. That is a market for trust, not a market for evidence.

**Interoperability is treated as a plumbing problem.** Moving information between agricultural, financial and certification systems is usually solved with bilateral integrations and data-sharing agreements. That makes the producer's economic identity a by-product of whichever institution happens to hold it, and it is expensive for everyone except the largest participants.

nxus does not claim these gaps are unaddressed. It claims that the *connection* between ecological measurement, marginal pricing and producer-level claims is under-built, and that it can be built in a way a third party can audit.

## 4. The initial use case: cotton

The scenario is a 1,000-hectare cotton cooperative choosing what to do with its land for one season. Four activities are available: conventional cotton, regenerative cotton, leasing land to solar, and revegetation. Four limits apply: land, water, a net-emissions budget and working capital.

The cooperative's real decision is not "which crop". It is a mix, under limits, with different margins and different resource consequences — and the regenerative option that protects the soil earns less this season. The model's job is to make that trade-off explicit rather than to resolve it.

**All figures in this scenario are invented and internally consistent.** They are chosen so the model has something interesting to say: two limits bind, two have headroom. They are not agronomic recommendations and must not be read as benchmarks.

The farmer is the primary user whose economic position the project exists to improve. The farmer is not expected to understand the linear program, the shadow prices or the claim mechanics. If the interface requires that, it has failed.

## 5. The proposed solution

Four components, in order. Each is useful only because the next one exists.

| Component | What it does | Where it lives |
|---|---|---|
| **Resource accounting** | Connects production records to the resources and conditions behind them, in native units (tonnes, m³, t C, kWh, USD) | `models/resource_accounting.py` |
| **Value model and shadow prices** | Finds the most valuable activity mix inside the limits, then prices each limit by the marginal value of relaxing it | `engine/shadow_price.py` |
| **Claims** | Turns a verified improvement into a claim with a quantity, a provenance hash and a conversion limit | `engine/claim.py` |
| **Clearing** | Nets obligations between participants before settlement, and reports how much never has to move | `engine/claim.py` |

The sequence matters. A shadow price is only meaningful if the quantities behind it are accounted; a claim is only meaningful if it has a price; clearing is only meaningful if claims exist. This is why the proof of concept is a chain rather than a dashboard.

What nxus explicitly does **not** build in this stage: a token, a stablecoin, a wallet, an exchange, or a marketplace. There is no justified requirement for any of them yet (see `docs/decisions.md`, D-06). The original nxus thesis — a multi-tiered unit reflecting currencies, commodities and ecological constraints — remains the long-term research direction, and it is a research direction, not a claim about this code.

## 6. Technical architecture

```
                     REAL WORLD (not yet connected)
        fields · water · soil · practices · contracts · prices
                              │
                    ┌─────────▼──────────┐
                    │  Resource accounts │  models/resource_accounting.py
                    │  native units only │  plot records → ledger
                    └─────────┬──────────┘
                              │  quantities (t C, m³, kWh, USD)
                    ┌─────────▼──────────┐
                    │    Value model     │  engine/lp.py  (simplex, stdlib)
                    │  activities × limits│  engine/shadow_price.py
                    └─────────┬──────────┘
                              │  optimal mix + shadow prices
                    ┌─────────▼──────────┐
                    │      Claims        │  engine/claim.py
                    │ quantity · hash ·  │  additionality, permanence,
                    │ conversion limit   │  leakage, provenance
                    └─────────┬──────────┘
                              │  claims + obligations
                    ┌─────────▼──────────┐
                    │     Clearing       │  engine/claim.py
                    │  netting before    │  two efficiency metrics
                    │  settlement        │
                    └─────────┬──────────┘
                              │
                   ┌──────────▼───────────┐
                   │     Interfaces       │  web/app/  (browser, no build)
                   │  dashboard · site    │  reads the same model, independently
                   └──────────────────────┘
```

**Two independent implementations, one model.** The Python engine is the reference. The browser dashboard reimplements the optimiser in JavaScript so that a reviewer can move a slider and watch the price recompute without installing anything. `data/fixtures.json` is the contract between them: generated by Python, cross-checked by the dashboard's test suite to 1e-6. If they disagree, the test fails.

**No dependencies on the Python side.** Standard library only — no NumPy, no SciPy, no solver package. The simplex is ~150 readable lines. This is a deliberate choice: a model that decides what a limit is worth should be inspectable by someone who is not a Python developer, and a reviewer should be able to run it on any machine with Python 3.10+.

**No build step on the web side.** Classic scripts, local assets, no CDN, no framework, no `fetch`. The dashboard works when opened from `file://` and on a static host.

## 7. The first proof of concept

The proof of concept answers one question: *can the chain from a production record to a priced claim be made visible and checkable end to end?*

**Baseline result** (synthetic scenario, `data/scenario.json`):

| | |
|---|---|
| Optimal mix | 457.1 ha conventional · 542.9 ha regenerative · 0 solar · 0 revegetation |
| Maximum value | **834,857.14 USD** |
| Land | binds; shadow price **817.71 USD/ha** |
| Net emissions | binds; shadow price **34.29 USD/tCO₂e** |
| Water | 477,143 m³ headroom; shadow price **0** |
| Working capital | 236,571 USD headroom; shadow price **0** |

Two binding limits and two slack ones is the honest result, and it is the most instructive part of the demo: a headroom constraint having a price of zero is a fact about the model, not a failure of it.

**From a contribution to a claim.** A 40-hectare switch from conventional to regenerative cotton is a gross change of 140 tCO₂e (avoided emissions plus sequestration). After additionality 0.8, permanence 0.8 and leakage 0.1, the claim is **80.64 tCO₂e**. Priced at the carbon shadow price, it is worth **2,764.80 USD**, of which a 20% conversion limit makes **16.128 tCO₂e (552.96 USD)** convertible now.

**From obligations to settlement.** Four mutual obligations totalling 2,400 USD net to 400 USD actually settled: settlement efficiency 83.33%, exposure reduction 66.67%. Those are two different metrics on purpose, and the page reports both.

**From two plans to one decision.** A plausible plan of 700 ha conventional and 300 ha regenerative earns 864,000 USD arithmetically — and breaches the emissions limit by 850 tCO₂e, which makes it not a plan at all. The alternative, 400/600, is feasible at 828,000 USD: 4.17% less value, but 540,000 m³ less water and 1,050 tCO₂e less emissions. Neither is "the optimum"; the optimiser's 834,857.14 answers a different question. Showing a plan that ignores the limits is deliberate: it is the most common way a spreadsheet lies about a farm.

Open `web/app/index.html` to see all three steps with the arithmetic exposed, including the re-solve behind every price.

## 8. Intended users and beneficiaries

**Primary: the producer.** A cooperative or producer organisation deciding what to plant, what to invest in, and what evidence to bring to a negotiation. The test of the project is whether this improves their economic position, not whether the model is elegant.

**Secondary: the institutions that transact with producers.** Buyers and processors who need credible ecological evidence; lenders and insurers who could price ecological risk instead of ignoring it; supply-chain organisations that need traceable records. These are the likely paying users, not the farmer.

**Tertiary: the field.** Researchers who need a reproducible baseline; standards bodies who need a worked example to critique; developers who would rather fork a method than rent a black box.

**Who this is not for, yet:** anyone who needs a deployed, legally operative settlement system. Nothing here is enforceable, and no money moves.

## 9. Potential commercial model (hypotheses, not commitments)

None of this is validated. It is written down so it can be tested and, if necessary, discarded.

| Hypothesis | Who pays | What they pay for | Status |
|---|---|---|---|
| Verification and integration | Buyers, processors, lenders | Structured, auditable ecological and production records attached to a transaction | Untested |
| Portfolio monitoring | Lenders, insurers, DFIs | A view of ecological exposure across many producers, with the assumptions visible | Untested |
| Value-linked coordination | Buyers, project developers | Administration of sustainability-linked payments or premiums, with the arithmetic on the record | Untested |
| Hosted deployment | Cooperatives, NGOs, programmes | A hosted instance of the open engine, with support | Untested |

Two commitments that come before revenue: **the farmer should not pay to see their own data**, and the core engine stays open. Charging the producer for access to their own record would reproduce exactly the dependency the project is trying to reduce.

The commercial honest position: a buyer does not pay for a dashboard. A buyer pays for a claim they can defend to an auditor, a regulator or their board. If nxus cannot produce that, there is no business here.

## 10. Data governance and ownership

Data governance is not a compliance annex in this project; it is a design constraint. The fields are in the schema, not only in a policy.

- **The producer owns the record.** A claim is held by the actor that generated the contribution, and the schema carries issuer, validator, provenance hash and validity period for every claim.
- **Consent is scoped, not blanket.** Information is shared for a stated purpose, with a stated counterparty and a stated period. Portability is the point: a producer should not have to start from zero with every new buyer or lender.
- **Every constraint has a named authority.** Limits are not natural facts. The model requires an authority, a review cycle and a contest route for each objective, constraint and conversion rule, so that a valuation can be challenged by the people it affects.
- **Model outputs are labelled as model outputs.** The dashboard carries a permanent banner to that effect. A shadow price is not a market price and not a measurement.
- **Non-commodifiable contributions stay non-commodifiable.** The model can issue a claim with a conversion limit of zero — care work, for example — so that recognition does not require monetisation.
- **No surveillance by default.** Verification should use the least intrusive evidence that works: records, sampling, attestation, remote sensing. A measurement regime that turns a farm into a monitored site is a failure mode, not a feature.
- **Open licences on the artefacts.** MIT for code; CC BY 4.0 for documentation and data. See `LICENSE`.

`docs/data-governance.md` sets out the full position and the unresolved questions, including the hardest one: a claim's legal character is jurisdiction-specific and currently undecided.

## 11. Limitations and unresolved questions

**What this code is not.** It is not a valuation of nature, a carbon accounting standard, a credit-rating system, legal advice, or a production financial system. It is a reference implementation of a chain of reasoning, built to be read and argued with.

1. **All data is synthetic.** No field data has been used. The numbers demonstrate mechanism, not reality.
2. **Linear optimisation is a choice, not a truth.** The model assumes constant returns and fixed coefficients. Real farms have thresholds, rotation effects and risk. The linearity is a simplification that keeps the arithmetic auditable.
3. **Shadow prices are model-dependent.** They are right-hand finite differences, floored at zero. A degenerate model can have more than one optimal basis, so a reported marginal value is one valid answer under stated assumptions. Change the objective weights and the prices change.
4. **The objective is a governance choice.** Whose weights? Decided by whom, reviewed how often? The schema records an authority, but that is a placeholder for an institution that does not yet exist.
5. **No causal identification.** Additionality, permanence and leakage are *inputs* to the claim arithmetic. The model can represent a baseline; it cannot prove one. That requires experimental or quasi-experimental design and field work.
6. **Two synthetic datasets, deliberately unreconciled.** `data/synthetic/cotton_farm_data.csv` holds plot records for the resource account; `data/scenario.json` holds stylised coefficients for the optimiser. Reconciling them into a single pipeline is roadmap Q1 work.
7. **No legal opinion.** The character of a claim — security, e-money, commodity, carbon credit, contractual right — decides whether any of this can operate. It is unresolved, and it is jurisdictional.
8. **No pilot, no partner, no users.** Every commercial statement in §9 is a hypothesis.
9. **The browser and Python implementations could drift.** They are kept in step by a fixture cross-check, not by sharing code. A test enforces it; discipline is still required.
10. **The interface is a demonstration, not a product.** It has been verified by tests and a DOM harness, but not yet by a real user in a real negotiation.

## 12. Development roadmap

Twelve months, in quarters. Each quarter ends with a public release note.

**Q1 — Freeze and ground.**
Freeze the value model and publish the method, data dictionary and limitations. Reconcile the two synthetic datasets into one pipeline. Select the pilot domain and define what a verified claim requires. Decide the legal question with counsel: what *is* a claim here?

**Q2 — Make it real.**
Release v1 of the engine and dashboard to a small set of reviewers. Obtain one season of real (or de-identified historical) data. Publish a verification report and an audit trail, including what failed.

**Q3 — Pilot.**
One cooperative, one buyer or lender, one claim type, one season. Measure what it actually costs to verify a claim and whether anyone acts on it. If the answer is no, publish that too.

**Q4 — Open release.**
Engine, dataset, API documentation, methodology and a public workshop. Submit the method to one standards body for comment. Decide, on evidence, whether the next step is a company, a cooperative, a public institution or a standard.

**Beyond the roadmap.** The original nxus ambition — a multi-tiered unit of account reflecting currencies, commodities and ecological constraints — is a multi-year research question. It is deliberately not in this roadmap. The first job is to prove that one claim, for one producer, can be made credible and useful.

## 13. How to contribute

The most useful contribution right now is not code; it is a question the model cannot answer or a reason a cooperative would not use it. See [`CONTRIBUTING.md`](CONTRIBUTING.md) for the specifics, and `docs/decisions.md` for the decisions already made and why.

If you are a researcher: the open questions in §11 and `docs/research-foundations.md` are the ones that would change the design, not just improve it.

If you are a developer: `web/app/tests/lp.test.js` and `engine/tests/test_lp.py` show how the two implementations are validated. Breaking them is a contribution.

If you are a producer, buyer, lender or standards body: the most valuable thing you can tell us is what claim you need to make that you currently cannot verify.

---

## Repository map

```
nxus/
├── README.md                     ← this file
├── LICENSE                       ← MIT (code) + CC BY 4.0 (docs, data)
├── CONTRIBUTING.md
├── vercel.json                   ← static deploy config (no build)
├── docs/
│   ├── audit-existing-material.md ← what existed before, what was reused
│   ├── project-overview.md
│   ├── problem-definition.md
│   ├── technical-architecture.md
│   ├── research-foundations.md
│   ├── data-governance.md
│   ├── roadmap.md
│   ├── limitations.md
│   ├── decisions.md              ← decision log
│   └── 02-model.md               ← the model, in full
├── engine/                       ← Python reference implementation (stdlib only)
│   ├── lp.py                     ← dense simplex, Bland's rule
│   ├── shadow_price.py           ← Activity/Constraint/ValueResult, solve()
│   ├── claim.py                  ← claim arithmetic, clearing
│   ├── run_demo.py               ← writes data/fixtures.json
│   └── tests/
├── models/                       ← the public model API
│   ├── resource_accounting.py    ← plot records → resource ledger
│   ├── shadow_price_model.py     ← scenario, baseline solve, plan comparison
│   └── README.md
├── data/
│   ├── scenario.json             ← stylised optimiser scenario (synthetic)
│   ├── fixtures.json             ← Python output, cross-checked by the browser
│   ├── synthetic/
│   │   ├── cotton_farm_data.csv  ← plot-level resource records (synthetic)
│   │   └── build_cotton_farm_data.py ← deterministic generator for the CSV
│   └── README.md
├── tests/
│   └── test_models.py            ← resource accounting and plan comparison
├── prototype/
│   └── README.md                 ← what the interactive prototype is, and is not
└── web/                          ← static site and dashboard, no build step
    ├── index.html · method.html · application.html · about.html
    ├── assets/                   ← tokens.css, site.css, site.js
    └── app/                      ← the interactive dashboard
```

## Run it locally

Requires Python 3.10+ (no packages). Node is only needed for the dashboard tests.

```bash
cd nxus

# 1. The model, end to end. Writes data/fixtures.json.
python engine/run_demo.py

# 2. The tests for the optimiser and the claim arithmetic.
python engine/tests/test_lp.py
python engine/tests/test_engine.py

# 3. Resource accounting and the plan comparison.
python models/resource_accounting.py
python models/shadow_price_model.py
python tests/test_models.py

# 4. The browser dashboard's independent implementation.
node web/app/tests/lp.test.js

# 5. Open the site and the dashboard (no server needed).
#    Open web/index.html in a browser; the dashboard is web/app/index.html.
```

A short local server is optional and only for convenience:

```bash
python -m http.server 8000 --directory web
# then http://localhost:8000/  and  http://localhost:8000/app/
```

## Project status

| Deliverable | State |
|---|---|
| Audit of existing material | Complete — `docs/audit-existing-material.md` |
| Master README | Complete — this file |
| Structured repository | Complete |
| Synthetic cotton dataset | Complete — `data/synthetic/cotton_farm_data.csv` |
| Resource accounting model | Complete — `models/resource_accounting.py` |
| Shadow-price model | Complete — `engine/shadow_price.py`, `models/shadow_price_model.py` |
| Scenario comparison | Complete — `models/shadow_price_model.py` |
| Technical documentation and tests | Complete — `docs/`, `engine/tests/`, `tests/`, `web/app/tests/` |
| Website structure and copy | Complete — `web/` |
| Outstanding decisions and limitations | Complete — `docs/decisions.md`, `docs/limitations.md` |
| Real data, pilot, partner | Not started — deliberately out of scope for this stage |

**Status in one sentence:** the model runs, the tests pass, the working is open, and none of the data is real yet.
