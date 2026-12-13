# nxus

**Nxus explores a resource-aware economic architecture that makes ecological conditions behind production visible in economic decisions—and makes explicit how resulting value and benefits are shared.**

**Concept stage · working public reference simulator · synthetic data · no pilot or customer**

---

## What Nxus is testing

Production decisions may account for saleable output while leaving ecological conditions behind it outside the decision. Nxus asks what changes when resource limits and assumptions are made visible, and when the rules for sharing modeled benefits can be inspected and challenged.

This is a research and product direction, not a validated market finding, proven differentiator or claim of user demand. The current project contains an open public simulator; it does not contain a selected commercial product or payer.

### Two distinct tests

| Track | Intended audience | Candidate work | Evidence still needed |
|---|---|---|---|
| **Commercial direction** | Not selected. Producers, producer organisations, communities, buyers, lenders, insurers, public programmes or resource-intensive operators may be research participants—not validated users or customers. | First identify a resource-aware decision, affected participants, payer and evidence needs. Loyalty conversion remains a separate candidate from earlier exploration, not the current Nxus wedge. | A specific problem and payer, permitted evidence, rule authority and credible next-step signal. None exists yet. |
| **Public-interest demonstrator** | Researchers, developers, educators, public-interest technologists, community organisations and people affected by allocation rules | An open, interactive simulator showing how resource limits and two declared allocation rules affect a synthetic modeled outcome | Independent reproduction and critical review, including affected-user feedback where feasible. External review has not happened yet. |

The public demonstrator tests whether a small resource-constrained model and its allocation rules can be inspected and reproduced. Its users and synthetic data do not validate a commercial direction.

## What exists today

- A static project site and an interactive browser simulator at `web/app/`.
- One synthetic, one-period digital-service scenario with two activity options, energy and water constraints, and two allocation rules.
- A dependency-free browser optimizer that recalculates the activity mix and right-hand finite-difference marginal values when a limit changes.
- A downloadable run record containing the selected inputs, model outputs, allocation rules and marginal-value arithmetic.
- A test that compares the public JSON data, its static-host copy and the embedded browser scenario.
- Open repository documentation, source, fixtures and tests.

Nothing here represents a real service provider, participant, community, resource use, payment, ownership right or fair outcome. There is no selected payer, customer, partner, pilot, production account, token or settlement.

The repository also retains an earlier synthetic agricultural reference implementation, kept separate from the general project narrative and reserved for a focused demonstration video. It is not the website's example and is not used by the public simulator. See [`docs/farmer-video-use-case.md`](docs/farmer-video-use-case.md) for its presentation boundary.

## Public simulator: data and worked result

The canonical scenario is [`data/public-scenario.json`](data/public-scenario.json). Its hosted copy is [`web/app/scenario-data.json`](web/app/scenario-data.json); the public simulator test checks that both match the embedded browser inputs exactly.

All values below are **synthetic assumptions and conditional model outputs**, not measurements:

| Input or output | Published baseline |
|---|---:|
| Basic service | 10 MVU benefit; 2 kWh and 1 L per unit; maximum 100 units |
| High-compute service | 18 MVU benefit; 5 kWh and 3 L per unit; maximum 100 units |
| Energy limit | 300 kWh |
| Water limit | 180 L |
| Optimized mix | 100 basic-service units and 20 high-compute units |
| Modeled objective | 1,360 MVU |
| Energy | 300 / 300 kWh, binding; marginal value 3.6 MVU/kWh |
| Water | 160 / 180 L, 20 L headroom; marginal value 0 MVU/L |

**MVU means “modeled value unit”; it is not currency, revenue, social value or a market price.** The objective maximizes the stated coefficients inside the stated constraints; it does not identify a real-world optimum.

After optimization, two declared allocation rules are applied to the same 1,360 MVU:

| Allocation rule | Operator | Contributors |
|---|---:|---:|
| 80% / 20% | 1,088 MVU | 272 MVU |
| 50% / 50% | 680 MVU | 680 MVU |

The shares are scenario-author assumptions, not a fairness finding, ownership record, entitlement or payment. The scenario names its authority as “Scenario author”, version 1, and states that affected users have not reviewed it.

### Calculation

Let `x_b` be basic-service units and `x_h` high-compute units. The simulator maximizes:

```text
10 x_b + 18 x_h

subject to:
  2 x_b + 5 x_h <= energy limit
  x_b + 3 x_h <= water limit
  0 <= x_b, x_h <= 100
```

At the baseline, the basic-service upper bound is 100. This uses 200 kWh and 100 L. The remaining 100 kWh permits 20 high-compute units, using another 100 kWh and 60 L. The modeled total is `100 × 10 + 20 × 18 = 1,360 MVU`.

For each resource constraint `r`, the simulator raises only that limit by `ε` and resolves:

```text
shadow_price_r = ( V(b + ε e_r) − V(b) ) / ε
ε = 0.0001 × limit
```

One additional kWh permits `18 / 5 = 3.6` MVU in the baseline regime. Water has headroom, so its small relaxation does not change the objective and its marginal value is zero. Both results depend on the current coefficients, limits and solver; neither is a market price.

The full record contract is in [`docs/initial-data-model.md`](docs/initial-data-model.md). The worked baseline and its caveats are in [`docs/worked-calculation.md`](docs/worked-calculation.md).

## Assumptions and limitations

1. **Synthetic inputs only.** No real service, user, community, operator or resource use is represented.
2. **One period, linear and static.** Benefits and resource use are fixed per unit; modeled activity levels can be fractional. The simulator omits uncertainty, time, quality and interactions between periods.
3. **The objective is a choice.** The benefit coefficients are invented. MVU is not money, a market price or a measure of public value.
4. **Marginal values are local model outputs.** A finite difference can change when the active constraints change. Degeneracy can permit multiple valid marginal values.
5. **Allocation shares are assumptions.** The simulator compares consequences of authored rules; it cannot establish fairness, legitimacy, consent, ownership or entitlement.
6. **Authority metadata is not governance.** The fixture records a named author and version, but no affected-user review or legitimate governing institution exists.
7. **No live transactions.** The simulator does not connect to accounts, convert loyalty points, issue claims, move funds or settle obligations.
8. **No independent review yet.** Tests demonstrate reproducibility of the implementation, not truth of assumptions or usefulness to real users.

See [`docs/limitations.md`](docs/limitations.md) and [`docs/data-governance.md`](docs/data-governance.md) for the wider project boundaries.

## Run and test

The static site and public simulator have no build step, external fonts, CDN assets, analytics or network data requests.

```bash
# Open the site and simulator directly, or serve the static web directory:
python3 -m http.server 8000 --directory web
# Visit http://localhost:8000/ and http://localhost:8000/app/

# Public simulator scenario, baseline and sensitivity tests:
node web/app/tests/public-simulator.test.js

# Retained earlier reference-engine and browser parity tests:
python3 engine/tests/test_lp.py
python3 engine/tests/test_engine.py
python3 models/resource_accounting.py
python3 models/shadow_price_model.py
python3 tests/test_models.py
node web/app/tests/lp.test.js

# Regenerate the presentation deck:
npm install
npm run build:deck
```

The public simulator uses `web/app/lp.js` and `web/app/simulator.js`; it runs locally in the browser. Its test covers JSON parity, the 1,360 MVU baseline, activity levels, feasibility, energy and water marginal values, both allocation calculations and a changed-limit result.

The retained earlier engine uses the synthetic agricultural scenario in `data/scenario.json`. Its plot-level data and optimizer coefficients are separate illustrations, not a reconciled dataset. They are not loaded by the public simulator. Keep that example confined to the demonstration video and its supporting repository notes.

## Website hosting and release boundary

[`vercel.json`](vercel.json) configures a static deployment: `web/` is the output directory, there is no build command, clean URLs are enabled, and response headers set `X-Content-Type-Options` and `Referrer-Policy`. Internal site links and assets are relative. The published routes include `/`, `/method`, `/application`, `/about` and `/app/`.

The Vercel configuration and local routes have been checked for this task. **No deployment has been made or approved.** Before a future release, review the checklist in [`docs/deployment-checklist.md`](docs/deployment-checklist.md), confirm the intended production domain and account, and approve the release separately.

## Pitch deck

The PowerPoint is `decks/nxus_Deck_2026-12-13.pptx`. Its source is [`scripts/build-deck.js`](scripts/build-deck.js); it follows the site's paper, ink, green and rust palette and uses the same project status labels and public simulator baseline.

## Licences

- Source code: MIT.
- Documentation and data: CC BY 4.0.
- All simulator figures: synthetic assumptions and model outputs; label them as such if reused.
