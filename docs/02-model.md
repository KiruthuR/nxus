# Retained agricultural reference model

Synthetic video example · reference implementation notes · version 0.2 · 13 December 2026

> **Scope:** this is a synthetic agricultural example retained for the Valuation Lab. It is not
> the Product Lens evidence base, the public simulator's scenario, or evidence about a real
> producer, field or outcome. The public simulator is at `web/app/`; the Product Lens data model
> is described in [`evidence-model.md`](evidence-model.md) and [`data-model.md`](data-model.md).

This document describes the model in [`engine/`](../engine/shadow_price.py): a linear program,
a finite-difference shadow-price routine, a claim function and a netting
function, using the Python standard library only. No numpy, no scipy, no
external solver. The model has five objects: activity, constraint, shadow
price, claim and clearing cycle. The sections below take them in that order.

**The cotton scenario is synthetic.** Every number in it is invented to
exercise the engine. It is not field data, and the prices it produces are model
outputs under stated assumptions, not measurements of the world.

## 1. The value model

There are `n` activities. Activity `i` earns `v_i` per unit and uses `a_ri`
units of resource `r` per unit. Constraint `r` has a limit `b_r`:

```
maximise    sum_i  v_i x_i
subject to  sum_i  a_ri x_i  <=  b_r     for every constraint r
            0 <= x_i <= u_i              (u_i finite where given)
```

`x_i` is the number of units of activity `i` (hectares, in the cotton
scenario). Coefficients `a_ri` may be negative: a regenerative practice that
builds soil carbon has a negative net emissions coefficient, because it
removes carbon rather than emitting it.

The value model asks a narrow question: given what each activity earns and what
it uses, what mix earns the most without breaching a limit? Everything else in
this document depends on that answer.

Every constraint is hard in this implementation. The `Constraint` object
carries a `hard` flag so that the interface does not change when soft
constraints are added, but the solver does not yet trade a soft constraint off
against the objective. That is a deliberate gap, not a hidden feature.

## 2. Shadow prices

The shadow price (dual variable, marginal value) of constraint `r` is the
change in the optimal objective when the limit is relaxed slightly:

```
shadow_price_r = ( V(b + e_r * step) - V(b) ) / step
```

where `V(b)` is the optimal objective at limits `b`, `e_r` is the unit vector
for constraint `r`, and `step = 1e-4 * |b_r|` (or `1e-4` itself when `b_r` is
zero). Each price is produced by *re-solving* the model, not by reading a dual
array out of a solver. Anyone can reproduce the number: change one limit, solve
again, divide.

Three properties follow, and the engine enforces them:

- `shadow_price_r >= 0`: relaxing a limit cannot lower a maximisation, so a
  negative price would be a bug. The engine floors at zero.
- `shadow_price_r = 0` when the constraint has slack: if the limit is not
  reached, one more unit of it is worth nothing.
- A shadow price is not the price of a thing. It is the marginal value of
  relaxing a limit *inside this model*, under this objective and these
  coefficients. The same cubic metre of water can price at zero or at fifteen
  cents depending on which other limits bind.

Because the step is a finite difference, the reported number is one valid
marginal value. A model with several equivalent optimal solutions, or with
limits meeting at one point, can have more than one valid dual: the engine
reports the one obtained by moving the limit that step. These are model
outputs, not unique truths.

## 3. The optimiser

[`engine/lp.py`](../engine/lp.py) is a dense simplex tableau for

```
maximise c.x    subject to A_ub x <= b,   0 <= x <= u
```

with the precondition that every entry of `b` is non-negative. That
precondition lets the solver start from the all-slack basis and skip a phase 1.
Finite upper bounds are written as extra inequality rows (`x_j + s_j = u_j`),
so the only bound the tableau itself knows about is the natural `x >= 0`. The
tableau therefore carries one row per model constraint plus one row per finite
bound.

Pivoting uses Bland's rule: among columns with a negative reduced cost, the
lowest-indexed one enters; among ratio-test ties, the row with the
lowest-indexed basic variable leaves. Bland's rule rules out cycling, which
matters because degenerate models are common here. The solver returns a status
of `optimal`, `unbounded` or `infeasible`, the activity vector, the objective
and the basis.

The optimiser's correctness is tested, not asserted. The suite enumerates every
vertex of 200 random small linear programs (2 to 4 variables, 2 to 4
constraints, finite bounds, fixed seed) and checks that the simplex objective
equals the best feasible vertex objective to 1e-7.

## 4. Claims

A contribution is a change against a counterfactual baseline, discounted for
additionality, permanence and leakage:

```
quantity = delta * additionality * permanence * (1 - leakage)
```

Confidence is deliberately **not** multiplied in. It is an uncertainty
statement, carried alongside the quantity, not a quiet discount to zero.

A claim issued from a contribution carries the quantity (rounded to six decimal
places); a provenance hash (SHA-256 of a canonical JSON encoding of the
contribution, the shadow price and the conversion limit, so the same inputs
always give the same hash); a conversion limit `kappa` in `[0, 1]`, the maximum
share convertible in a period, giving convertible quantity `kappa * quantity`;
a validity horizon; an issuer; and a validator.

The claim's value at issue is `quantity * shadow_price`, using the price of the
constraint it is backed by. A claim with no backing constraint has no price:
that is how the model represents a non-commodifiable contribution, as a
missing conversion rule rather than a price of zero.

## 5. Clearing

Obligations between participants are netted before anything settles. For each
participant `p`:

```
net_p       = sum owed to p  -  sum owed by p
settlement  = sum of |net_p| over participants with net_p < 0
```

Two efficiency metrics are reported because they answer different questions:

- **Settlement efficiency** `= 1 - settlement / gross`: the share of gross
  obligations that never needs to settle. This is the cash saving.
- **Exposure reduction** `= 1 - sum(|net_p|) / gross`: the reduction in gross
  exposure counting both sides of the book. It is stricter, and the one a risk
  officer would use.

For the scenario's four obligations, gross is 2,400 USD and settlement is 400
USD: settlement efficiency 0.8333 (83.3% of the book never settles), exposure
reduction 0.6667 (two thirds of gross exposure removed). Both are true and
measure different things.

## 6. The cotton scenario

A cooperative with 1,000 hectares for one season. Currency is illustrative USD.
Activities are per hectare per season:

| id | benefit USD/ha | water m3/ha | soil C tCO2e/ha | land ha/ha | capital USD/ha | bound ha |
|---|---|---|---|---|---|---|
| conventional_cotton | 900 | 7,000 | +2.4 | 1 | 620 | 700 |
| regenerative_cotton | 780 | 5,200 | -1.1 | 1 | 700 | 800 |
| solar_lease | 540 | 120 | 0 | 1 | 40 | 250 |
| restoration | 90 | 300 | -3.2 | 1 | 260 | 200 |

Constraints: land 1,000 ha; water 6,500,000 m3; net emissions 500 tCO2e;
working capital 900,000 USD. These numbers were chosen, not measured. They are
shaped so that land and carbon bind at baseline while water and capital have
headroom, so the dashboard has one positive price and one zero price to show
side by side.

## 7. What the solver actually returns

At baseline (reproduce with `python engine/run_demo.py`):

| quantity | value |
|---|---|
| objective | 834,857.14 USD |
| conventional cotton | 457.142857 ha |
| regenerative cotton | 542.857143 ha |
| solar lease, restoration | 0 ha |
| land | slack 0, **binding**, price 817.7143 USD/ha |
| water | slack 477,142.86 m3, not binding, price 0 |
| carbon | slack 0, **binding**, price 34.2857 USD/tCO2e |
| capital | slack 236,571.43 USD, not binding, price 0 |

The brief's hand estimate for the objective was about 834,857 USD; the solver
returns 834,857.14 USD, so the estimate was sound. The carbon price is exactly
`120 / 3.5 = 34.285714...` USD/tCO2e, and the land price is
`900 - 2.4 * 34.285714 = 817.714285...` USD/ha.

The claim panel uses the carbon price. 40 hectares switched from conventional to
regenerative cotton changes net emissions by `40 * (2.4 + 1.1) = 140` tCO2e
against a conventional baseline. With additionality 0.8, permanence 0.8 and
leakage 0.1, the quantity is `140 * 0.8 * 0.8 * 0.9 = 80.64` tCO2e, worth
`80.64 * 34.285714 = 2,764.80` USD. A 20% conversion limit makes 16.128 tCO2e
convertible now, about 552.96 USD.

The water interaction is worth stating honestly. Water first binds when its
limit falls to 6,022,857.14 m3, the baseline water use. Immediately below that
threshold three constraints bind at once (land, water and carbon): at 6,000,000
m3 water prices at 0.0492 USD/m3 and carbon at 8.99 USD/tCO2e. Carbon reaches
zero only once water falls below about 4,611,429 m3, where solar reaches its
250 ha bound and the mix becomes land- and water-limited. Water then prices at
about 0.0667 USD/m3 until about 3,930,000 m3, where restoration enters and the
water price rises again. At very low water limits solar stays at its bound and
not all the land is used. The brief sketched this transition more simply; the
solver is the authority.

## 8. What this model is not

- **It does not measure anything.** Scenario numbers are inputs; outputs are
  model results under them. Shadow prices are not facts about soil or water.
- **It does not identify causal effects.** The baseline and the additionality,
  permanence and leakage factors are inputs. The model can represent a
  contribution; it cannot prove one.
- **It is linear by choice.** No economies of scale, no thresholds. Another
  production function would give other prices.
- **The finite difference is one-sided.** It reports the marginal value of
  relaxing a limit, not of tightening it, and not an average over a large
  change. Degenerate models have several valid bases, so the reported dual is
  one valid marginal value, not the unique truth.
- **It does not price everything.** Deliberately non-commodifiable
  contributions carry conversion limit 0 and no backing constraint, not a
  price of zero.
- **It does not make a claim legally enforceable.** Whether a claim is a
  security, electronic money, a commodity, a carbon credit or a contractual
  right is jurisdiction-specific and unresolved. No legal opinion is given.
- **It does not create demand, and it is not a production system.** A claim can
  be issued and never traded; clearing reduces the need for cash, not the need
  for a buyer. This is a reference implementation to read, test and replace,
  not a settlement engine to run money through.
- **The objective is a governance choice.** Weights and limits are set by
  someone; the model makes that visible, not correct.
- **Limits must be non-negative.** The solver starts from the all-slack basis;
  a model whose limits can be negative needs reparametrising first.

## 9. How to run it

From the repository root (`nxus/`), with Python 3.10 or later:

```bash
python engine/tests/test_engine.py   # value model, claims, clearing, scenario
python engine/tests/test_lp.py       # solver, including brute-force vertex check
python engine/run_demo.py            # solves the scenario, writes data/fixtures.json
```

All three exit zero on success and print plain `ok` lines; no test framework is
required.
