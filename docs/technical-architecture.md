# Technical architecture

> **Scope note:** this document's original resource-accounting, claim and clearing layers describe
> the retained synthetic agricultural reference, which is reserved for a focused demonstration
> video. The current public website and `/app/` use a separate synthetic digital-service
> resource-and-allocation simulator. No commercial product or payer has been selected.

## Current public simulator

The public page loads `web/app/public-scenario.js`, `web/app/lp.js` and
`web/app/simulator.js`. It does not load the retained `app.js` / `scenario.js` agricultural
implementation. The canonical public input is `data/public-scenario.json`; the static copy is
`web/app/scenario-data.json`. `web/app/tests/public-simulator.test.js` checks that both copies
match the embedded browser data and verifies the 1,360 MVU baseline, marginal values, two
allocation rules and a changed-limit result.

The simulator solves one synthetic, single-period linear program in the browser. It then applies
two scenario-authored allocation rules to the same objective value. Inputs, units, rule
authority, assumptions and limitations appear on the page and in the downloaded run record.
Nothing is fetched, stored or sent to a server.

The remaining sections below document the retained agricultural reference and its Python models.
Do not treat those files as the public simulator's data pipeline or as the general Nxus user story.

## Principles

1. **The arithmetic must be inspectable.** Every price displayed can be traced to a displayed
   calculation.
2. **No dependency you cannot read.** Python standard library only; no frameworks, build step,
   CDN or third-party scripts on the web side.
3. **Two implementations, one model.** Python is the reference; the browser recomputes
   independently; a fixture file is the contract between them.
4. **Synthetic data is labelled at the point of display**, not in a distant policy page.
5. **Open in licences and open in mechanism** — MIT for code, CC BY 4.0 for documentation and data.

## Layers

```
inputs            resource accounts            value model               claims          clearing
──────            ────────────────            ───────────               ──────          ────────
plot records  →   ledger (native units)   →   optimal mix           →   claim        →  net
activity      →   per-ha coefficients     →   shadow prices         →   quantity         positions
coefficients      (from scenario.json)        binding / slack           hash             settlement
                                                                        conversion       efficiency
```

### 1. Resource accounts — `models/resource_accounting.py`

Reads plot-level records (`data/synthetic/cotton_farm_data.csv`) and aggregates them into a
ledger: area, tonnes, yield, water, fertiliser, energy, soil-organic-carbon change, cost, and
margin where an explicit price is supplied.

**Native units only.** No CO₂e conversion, no carbon price, no ecosystem-service coefficient
(decision D-11). This layer answers "what was recorded", not "what is it worth".

### 2. Value model — `engine/shadow_price.py`, `engine/lp.py`

Given activities with per-hectare margins and resource coefficients, and constraints with limits:

```
maximise    Σ vᵢ xᵢ
subject to  Σ aᵣᵢ xᵢ ≤ bᵣ      for each constraint r
            0 ≤ xᵢ ≤ uᵢ         for each activity i
```

Solved by a dense simplex tableau (~150 lines) with Bland's rule, no third-party solver.
The shadow price of constraint *r* is `(V(b + ε·eᵣ) − V(b)) / ε`, floored at zero, with ε
relative to the limit. This is one-sided and model-dependent; the dashboard displays V(b),
V(b+ε), ΔV and ε for every binding limit.

**Why a linear program and not a formula:** with four activities and four constraints, the value
of relaxing a limit depends on which combination of activities is optimal, which changes as limits
change. A closed form would be possible for each regime but would hide the regime change — the
exact thing the dashboard exists to show.

### 3. Claims — `engine/claim.py`

```
quantity = delta × additionality × permanence × (1 − leakage)
value    = quantity × shadow price of the backing constraint
convertible now = quantity × conversion limit
```

Confidence is deliberately **not** multiplied in: a low-confidence claim should be visibly
uncertain, not quietly discounted. A claim carries a SHA-256 provenance hash over the
contribution, the shadow price and the conversion limit. A contribution with no defensible price
(for example, care work) gets a claim with `conversion_limit = 0`: recognition without
monetisation.

### 4. Clearing — `engine/claim.py`

Obligations are netted before settlement. Two metrics are reported because they answer different
questions: *settlement efficiency* (share of gross that never needs to move) and *exposure
reduction* (reduction in gross exposure counting both sides of the book). The second is stricter
and is the one a risk officer would use.

## Interfaces

### Dashboard — `web/app/`

Static files: `index.html`, `app.css`, `app.js`, `lp.js`, `scenario.js`. Classic scripts only
(no ES modules, no `fetch`), so the page works from `file://` and on any static host. The scenario
is embedded in `scenario.js` and must match `data/scenario.json`; a test fails if it drifts.

Three panels:

1. **What the limits are worth** — live re-solve as limits and the regenerative premium move;
   activity mix, total value, and each constraint's use, headroom, binding state and shadow price.
2. **How the price is calculated** — for each limit, V(b), V(b+ε), ΔV, ε and the division, plus
   the activities in the optimal basis.
3. **From contribution to claim, and obligations to settlement** — the 40-hectare switch through
   the discounts to a priced claim; four obligations netted to a settlement figure.

A permanent banner reads "Illustrative data. Model outputs, not measurements."

### Site — `web/`

`index.html` (the argument), `method.html` (the model and its limitations), `about.html` (who and
why). Relative links throughout; deployable to GitHub Pages or Vercel with no build step.

## Data contracts

| File | Role | Produced by | Consumed by |
|---|---|---|---|
| `data/scenario.json` | Activities, coefficients, bounds, claim contribution, obligations | hand-authored (synthetic) | `engine/run_demo.py`, `models/shadow_price_model.py`, `web/app/scenario.js` (mirror) |
| `data/fixtures.json` | Reference output of the model | `engine/run_demo.py` | `web/app/tests/lp.test.js`, `tests/test_models.py` |
| `data/synthetic/cotton_farm_data.csv` | Plot records for the resource account | hand-authored (synthetic) | `models/resource_accounting.py` |

`scenario.json` and the CSV are separate illustrations and are not derived from each other
(decision D-08). Unifying the pipeline is Q1 work.

## Testing strategy

| Suite | Command | What it proves |
|---|---|---|
| Optimiser | `python engine/tests/test_lp.py` | Analytic case (3x+2y → 28, duals 2 and 1); 200 random LPs match brute-force vertex enumeration to 1e-7; unbounded/infeasible detected; bounds respected |
| Model and claims | `python engine/tests/test_engine.py` | Shadow prices as duals; zero when slack; claim arithmetic; clearing; baseline scenario numbers; water-threshold behaviour |
| Models | `python tests/test_models.py` | CSV loads, ledger ratios, comparison deltas, plan evaluation and feasibility |
| Dashboard | `node web/app/tests/lp.test.js` | Independent JS optimiser against the same analytic cases and random problems; cross-check against `data/fixtures.json` to 1e-6; scenario.js against scenario.json field by field |

## Extension points

- **More activities or constraints:** add coefficients to `scenario.json` and mirror in
  `scenario.js`; the optimiser is general.
- **Time:** the model is single-period. Multi-season dynamics (rotation, depletion, regeneration
  lag) require a different formulation and are out of scope.
- **Real data:** replace the CSV and the scenario coefficients; the layers do not assume
  synthetic inputs. The verification workflow around real data does not exist yet.
- **Claims with validation:** the current claim takes discounts as inputs. A validation layer
  (who attests, with what accreditation) is designed in the prior Arch specification and is not
  implemented.
- **Settlement:** clearing is arithmetic. A settlement system requires legal instruments,
  counterparty identity and regulatory treatment.

## Deployment

- **Static hosting:** `vercel.json` sets `outputDirectory: web` and disables the build step; the
  same files work on GitHub Pages. No server, no database, no secrets.
- **Local:** open `web/index.html` directly, or `python -m http.server 8000 --directory web`.
- **Security:** no user input leaves the page; no network calls; no storage; no analytics. The
  attack surface of the demonstration is the static file.

## What would force a different architecture

A real pilot with multiple producers, roles and audit trails would need a database, authentication
and an append-only log. That is a different system, deliberately not built yet: the current
architecture optimises for a reader being able to verify the reasoning, not for an operator running
a service.
