# nxus models

The resource-accounting and plan-comparison layer. It sits beside the
optimiser in [`engine/`](../engine/shadow_price.py) and the dashboard in
[`web/`](../web/), and it reuses the engine rather than reimplementing it.

**Everything here is synthetic.** The plot data and the cotton scenario are
illustrations, not measurements. No module in this folder is a second
optimiser, a carbon-accounting standard or a price oracle.

## What is here

| Module | What it does | Input | Output |
|---|---|---|---|
| [`models/resource_accounting.py`](resource_accounting.py) | totals and ratios over recorded plot bookkeeping, and deltas between two ledgers | [`data/synthetic/cotton_farm_data.csv`](../data/synthetic/cotton_farm_data.csv) | a ledger dict; a readable table on the command line |
| [`models/shadow_price_model.py`](shadow_price_model.py) | solves the scenario baseline with `engine.shadow_price`, then scores fixed activity plans | [`data/scenario.json`](../data/scenario.json) | an engine `ValueResult` for the baseline; plan evaluations and a comparison |

## models/resource_accounting.py

Arithmetic on recorded values only: sums, per-hectare and per-tonne ratios,
and differences between two ledgers. It does **not** convert soil carbon to
CO2e, price carbon or water, or apply an ecological coefficient of any kind.

- `PlotRecord` is one plot's row, with derived properties for SOC change,
  revenue, margin and yield.
- `load_plots(path)` reads the CSV and validates the required columns.
- `aggregate(plots, price_usd_per_tonne=None)` returns totals (area, tonnes,
  water, fertiliser, energy, SOC change in t C, cost, revenue, margin) and
  ratios (yield, water per ha and per tonne, fertiliser per ha and per tonne,
  energy per ha and per tonne, SOC change per ha, cost and margin per ha and
  per tonne). If `price_usd_per_tonne` is given, that explicit price is used
  for the margin instead of the recorded column.
- `compare_ledgers(a, b)` returns, for every shared key, both values, the
  difference `b - a` and the percentage change against the magnitude of `a`.

Run it:

```bash
python models/resource_accounting.py            # uses the committed CSV
python models/resource_accounting.py --csv path/to/other.csv
```

It prints a table by practice and overall, the margin price assumption, and
the difference between the two practices.

## models/shadow_price_model.py

The optimiser is reused, not reimplemented. `solve_baseline()` calls
`engine.shadow_price.solve` with the scenario's activities, coefficients and
limits, and returns the engine's `ValueResult` (value, activity mix, slack,
binding constraints and shadow prices).

`evaluate_plan(plan)` then scores a fixed plan: a dict mapping activity ids to
hectares. It is plain arithmetic against the scenario coefficients. It returns
the plan's value, every constraint's limit, use, headroom and breach size, any
activity upper-bound breaches, and a `feasible` flag.

`compare_plans(A, B)` evaluates two plans and reports the value difference and
per-constraint use and headroom differences. The default plans are:

- **A:** 700 ha conventional cotton + 300 ha regenerative cotton.
- **B:** 400 ha conventional cotton + 600 ha regenerative cotton.

Run it:

```bash
python models/shadow_price_model.py
```

The output prints the optimiser baseline, both plans, the difference and why
they differ. The point is the trade-off: B earns less, uses less water and
emits less, and stays inside every limit, while A earns more but breaches the
carbon limit.

## Assumptions and limitations

- **Synthetic inputs.** The CSV and the scenario are illustrations. A ledger
  from this data says nothing about a real farm, and a plan comparison says
  nothing about a real cooperative.
- **The CSV is not the optimiser's source data.** `data/scenario.json` holds
  stylised per-hectare coefficients; the CSV holds plot-level bookkeeping.
  They are separate constructions and are reconciled by nothing. See
  [`data/README.md`](../data/README.md). Joining them into one pipeline is Q1
  roadmap work.
- **No conversion factors.** Soil carbon is reported in tonnes of carbon as
  recorded. There is no CO2e conversion and no ecological price. The only
  money in the resource account is the explicit price column, and that price
  is an assumption, not a measurement.
- **Plan evaluation is not optimisation.** `evaluate_plan` scores a plan you
  give it. It does not search for a better plan, and the plans carry no shadow
  prices of their own. Only the baseline is solved.
- **The baseline is a linear model.** Its output depends on its coefficients
  and on the assumption that every limit is hard. Linear models can have more
  than one optimal basis, and a finite-difference shadow price is one valid
  marginal value. See [`docs/02-model.md`](../docs/02-model.md).
- **Upper bounds are checked, not priced.** The plan evaluator flags a plan
  that exceeds an activity's upper bound, but it does not assign a value to
  the excess.
- **Units are as recorded.** The resource account does not convert hectares,
  cubic metres, kilograms, kilowatt-hours or tonnes. Mixing units across
  columns is a reading error, not something the code repairs.

## Licence

Code is Apache-2.0; data and documentation are CC BY 4.0. See the repository
`LICENSE`. If you reuse these modules, keep the synthetic label with the
numbers they produce.
