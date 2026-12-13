# nxus dashboard (`web/app/`)

The interactive reference dashboard for the nxus value model. It solves a small
linear program in the browser every time a control moves, shows the optimal mix,
and prices each limit by finite-difference re-solve. Every number is computed
from the embedded scenario; nothing is fetched, built, bundled or hardcoded.

> **Illustrative data. Model outputs, not measurements.** The cotton
> cooperative, its activities, its margins and its obligations are synthetic.
> There is no pilot, no field data and no customer. Shadow prices are marginal
> values under the model's assumptions, not market prices.

## Run it

- **Double-click `index.html`.** No server, no build step, no install. The page
  uses classic `<script src>` tags only — no ES modules and no `fetch` — so it
  works from `file://` in Chrome. It also works unchanged on any static host.
- Or serve the site root locally if you prefer: from `nxus/web/`,
  `python -m http.server 8000`, then open `http://localhost:8000/app/`.
- On a static host the dashboard lives at `/app/`; all links are relative.

## Files

| File | Purpose |
|---|---|
| `index.html` | The page: persistent synthetic-data banner, three panels, assumptions, footer. |
| `app.css` | Layout and components. Imports `../assets/tokens.css`; does not edit it. |
| `lp.js` | Dense simplex solver and finite-difference shadow prices (UMD: browser global or `require`). |
| `scenario.js` | The synthetic cotton scenario from brief §9, embedded as data (UMD). |
| `app.js` | Builds the LP from the scenario, solves it, paints the panels; pure helpers exported for tests. |
| `tests/lp.test.js` | Node test script, no dependencies. |
| `README.md` | This file. |

## The model

Maximise `c · x` subject to `A_ub x <= b` (with `b >= 0`) and
`0 <= x_i <= u_i`. Finite upper bounds become extra rows. The solver starts from
the all-slack basis and pivots with **Bland's rule** — lowest-index entering
column with a negative reduced cost, ratio-test ties leaving the lowest-index
basic variable — so degenerate cases cannot cycle. It reports optimal,
unbounded, infeasible or iteration-limit status.

For each constraint `r`, the shadow price is a right-hand finite difference:

```
price_r = ( V(b + e_r·ε) − V(b) ) / ε        ε = 1e-4 × |b_r|  (1e-4 if b_r = 0)
```

`V` is the optimal objective from a fresh solve. This is a marginal value under
the model's assumptions, not a market price, and a degenerate model may have
more than one optimal basis — so the reported value is one valid marginal value,
not the unique truth. The dashboard shows `V(b)`, `V(b+ε)`, `ΔV`, `ε` and
`ΔV/ε` for every constraint, including the zero-price ones.

## Panels

1. **What the limits are worth.** Sliders for water (3,500,000–7,000,000 m³),
   net-emission (150–900 tCO2e) and working-capital (400,000–1,200,000 USD)
   limits, plus a **regenerative premium** (−200 to +300 USD/ha) added to the
   regenerative cotton benefit. Every input event re-solves the model. Shows
   total value, the activity mix (all four activities, zeros included), and a
   constraint table with limit, used, slack, binding/headroom state (text plus
   colour) and shadow price with units.
2. **How the price is calculated.** Per-constraint arithmetic from the live
   solve, the activities in the optimal basis, and the caveat that this is a
   marginal value, not a market price.
3. **From a contribution to a claim, and from obligations to settlement.** The
   40 ha conventional→regenerative switch: gross 140 tCO2e, then additionality
   (0.8), permanence (0.8) and leakage (0.1) give 80.64 tCO2e; priced at the
   **live** carbon shadow price and converted at the 20% limit. Then the four
   bilateral obligations between cooperative, buyer, input supplier and lender,
   their net positions, gross, settlement value, settlement efficiency and
   exposure reduction.

## Baseline numbers (computed, not hardcoded)

At the brief's limits — land 1,000 ha, water 6,500,000 m³, carbon 500 tCO2e,
capital 900,000 USD, no premium:

| Quantity | Value |
|---|---|
| Maximum value | **834,857.14 USD** |
| Conventional cotton | 457.1 ha |
| Regenerative cotton | 542.9 ha |
| Solar lease / revegetation | 0.0 ha / 0.0 ha |
| Land shadow price | **817.7143 USD/ha** (binding) |
| Carbon shadow price | **34.2857 USD/tCO2e** (binding) |
| Water shadow price | 0.0000 USD/m³ (headroom 477,142.9 m³) |
| Capital shadow price | 0.0000 USD/USD (headroom 236,571.4 USD) |
| Claim | 80.64 tCO2e → 2,764.80 USD; convertible 16.128 tCO2e → 552.96 USD |
| Clearing | gross 2,400 USD → settled 400 USD; absolute net exposure 800 USD; efficiency 83.33%, exposure reduction 66.67% |

Net positions: cooperative −400 USD, buyer +50 USD, input supplier +300 USD,
lender +50 USD.

### The water slider, verified

The build brief's section 9 summary of the water regime was approximate. The
verified transitions (confirmed against the Python engine and re-checked by the
test suite) are:

- Water first binds at exactly ≈6,022,857 m³ — the baseline water use. Just
  below that, **land, water and carbon all bind**, with water at
  ≈0.0492 USD/m³ and carbon at ≈8.99 USD/tCO2e. The carbon price does **not**
  drop to zero just below 6.02m m³.
- Carbon reaches zero only below ≈4,611,429 m³, where the solar lease hits its
  250 ha cap. Water then prices at ≈0.0667 USD/m³ until ≈3,930,000 m³.
- Below ≈3,930,000 m³ revegetation enters and the water price rises
  (≈0.1408 USD/m³ at 3.92m m³).
- At the bottom of the slider the mix is solar-heavy: solar stays at its 250 ha
  cap.

The dashboard reports the actual computed price at every limit rather than the
brief's approximation, so the number moves as the water slider moves — that is
the interaction the slider exists to show, not a fixed constant.

## Data consistency

`scenario.js` carries the same numbers as `nxus/data/scenario.json` (activities,
benefits, resource use, upper bounds, limits, claim discounts, conversion limit
and the four clearing obligations). The only representation difference is the
water unit: the data files say `m3`, the page renders `m³`. If either file
changes, change both. `tests/lp.test.js` fails if they drift apart.

When `nxus/data/fixtures.json` exists (generated by `python engine/run_demo.py`),
the tests also cross-check the JavaScript solve against the Python engine's
output to 1e-6 — objective, hectares, constraint use/slack/shadow prices, claim
arithmetic, net positions and clearing totals. The two rounding exceptions are
documented in the test: the engine stores the two clearing ratios at four
decimal places, so those are compared at 5e-5.

## Tests

```bash
# from nxus/
"C:\Program Files\nodejs\node.exe" web/app/tests/lp.test.js
# or simply: node web/app/tests/lp.test.js
```

The script exits 0 when all checks pass. It covers the analytic `max 3x+2y`
case (value 28, duals 2 and 1), a slack constraint priced at zero, finite upper
bounds (including bounds that bind and missing bounds that make the problem
unbounded), infeasibility, 200 seeded random small LPs checked against
brute-force vertex enumeration to 1e-7, the brief's baseline, the water regime,
the claim and clearing arithmetic, and the two data-file cross-checks above.

The brief guarantees `b >= 0`, so `x = 0` is always feasible and infeasibility
cannot arise from valid scenario input; the solver reports `infeasible` for a
negative right-hand side (outside the stated problem class) or a negative upper
bound against `x >= 0`. It reports `unbounded` when no finite bound limits the
objective.

## Accessibility and robustness

- Real `<label for>` on every slider; each slider has a text description.
- Recomputed results are announced through a visible `role="status"`
  `aria-live="polite"` line; tables carry captions and row/column headers.
- Binding state is written as text (`Binding` / `Headroom`) as well as coloured,
  so colour is never the only signal.
- Keyboard operable with visible `:focus-visible` outlines; AA contrast on the
  paper palette; `prefers-reduced-motion` respected.
- Responsive to 360px: data tables become stacked cards, nothing scrolls
  horizontally.
- No console errors from `file://`: no modules, no `fetch`, no CDN, no
  storage, no analytics, no favicon request (inline SVG data URI).

## Decisions the brief did not settle

- **Regenerative premium slider** (−200 to +300 USD/ha, step 5, default 0) adds
  to the regenerative cotton benefit only. It is a hypothetical support
  payment, labelled as such, chosen to make the regime change visible around
  +40 USD/ha.
- **Clearing metrics** follow the Python engine so the dashboard and fixtures
  agree: `settlement efficiency = 1 − settled/gross` (share of gross obligations
  discharged without money moving) and `exposure reduction = 1 − abs_net/gross`
  where `abs_net` is the sum of absolute net positions. They answer different
  questions and are explained on the page.
- **Claim pricing** uses the live carbon shadow price of the constraint named
  by `claim.backingConstraint` (`carbon`). When that limit has headroom the
  price, and therefore the claim's marginal value, is zero; the page says so
  rather than inventing a price.
- **Display precision:** hectares 1 dp, money 0–2 dp, shadow prices 4 dp,
  intermediate `V` and `ΔV` values 8 dp so the subtraction is visible, ε
  trimmed. Negative money uses a true minus sign.
- **Land** is fixed at the brief's 1,000 ha and treated as continuous. Only
  water, carbon and capital are on sliders, as the brief asked.
