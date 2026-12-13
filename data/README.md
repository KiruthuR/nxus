# nxus data

**Illustrative data. Model outputs, not measurements.**

Everything in this folder is synthetic. There is no real provider, user,
community, field data, pilot or customer. The public browser simulator uses
`public-scenario.json`, a synthetic digital-service example. The older
agricultural files below are separate and reserved for a focused demonstration
video; they are not loaded by the public simulator or used as Nxus's general
user story.

## What is here

| Path | What it is | How it is produced |
|---|---|---|
| [`data/public-scenario.json`](public-scenario.json) | canonical inputs, assumptions and baseline expectations for the public resource-and-allocation simulator | hand-authored, synthetic fixture; mirrored by `web/app/scenario-data.json` and `web/app/public-scenario.js` |
| [`data/scenario.json`](scenario.json) | stylised per-hectare coefficients and limits for the value model (the cotton scenario) | hand-authored input |
| [`data/fixtures.json`](fixtures.json) | the solved value model, claim and clearing fixtures the dashboard cross-checks | `python engine/run_demo.py` |
| [`data/synthetic/cotton_farm_data.csv`](synthetic/cotton_farm_data.csv) | 10 plots x 100 ha, one season, plot-level bookkeeping | `python data/synthetic/build_cotton_farm_data.py` |
| [`data/synthetic/build_cotton_farm_data.py`](synthetic/build_cotton_farm_data.py) | the deterministic generator for the CSV (no randomness) | hand-authored script |

Totals for the CSV: 10 plots, 1,000 ha, season 2026, five conventional plots
and five regenerative plots.

## Separate illustrations

`public-scenario.json` is the current website and dashboard example. It is a
one-period digital-service scenario, with modeled value units (MVU), energy
and water limits, and two allocation rules. The browser tests check its
baseline and exact parity with the hosted and embedded copies. MVU is not
currency, revenue, social value or a market price.

`data/scenario.json` and `data/synthetic/cotton_farm_data.csv` are **two
different synthetic constructions** for the separate demonstration-video
example, not one dataset in two shapes:

- `scenario.json` holds the stylised per-hectare coefficients the optimiser
  uses: benefit per hectare and resource use per hectare for each activity.
  The engine reads this file. It is the input to `engine/run_demo.py` and to
  the dashboard.
- `cotton_farm_data.csv` holds plot-level bookkeeping for the resource
  account: area, harvested tonnes, water, fertiliser, energy, soil organic
  carbon at the start and end of the season, cost and an assumed price. The
  optimiser does **not** read it, and the resource account does **not** read
  `scenario.json`.

The two were drafted to be plausible side by side, not to be reconcilable
arithmetic. For example, the scenario's net emissions coefficient is stated in
tCO2e per hectare; the CSV records soil carbon in tonnes of carbon per hectare
and deliberately applies no conversion between them. Reconciling the plot
records and the optimisation coefficients into one pipeline would be real work
and is Q1 roadmap, not Day 1 code. Until then, treat them as two illustrations
of the same idea.

## Column dictionary

| Column | Type | Unit | Meaning |
|---|---|---|---|
| `plot_id` | string | - | plot identifier; `C01`-`C05` conventional, `R01`-`R05` regenerative |
| `area_ha` | number | ha | plot area |
| `season` | string | - | one growing season (`2026`) |
| `practice` | string | - | `conventional` or `regenerative` |
| `cotton_tonnes` | number | t | cotton harvested from the plot |
| `water_m3` | number | m3 | irrigation water recorded for the plot |
| `fertiliser_n_kg` | number | kg N | nitrogen fertiliser applied to the plot |
| `energy_kwh` | number | kWh | energy recorded for field operations |
| `soc_start_t_per_ha` | number | t C/ha | soil organic carbon at the start of the season |
| `soc_end_t_per_ha` | number | t C/ha | soil organic carbon at the end of the season |
| `cost_usd` | number | USD | recorded growing cost for the plot |
| `price_usd_per_tonne` | number | USD/t | assumed farm-gate price used to compute margin |

The soil carbon columns are **tonnes of carbon**, not tonnes of CO2e. No
conversion is applied anywhere in this repository's data or models. If a
future version converts, the conversion factor must be stated explicitly
rather than hidden.

The `price_usd_per_tonne` column is an assumption, not a measurement. It is
recorded explicitly so that margin can be computed without inventing a price
in code, and `models/resource_accounting.py` will accept an explicit override
for scenario analysis.

## How to regenerate

From the repository root (`nxus/`):

```bash
python data/synthetic/build_cotton_farm_data.py   # rewrites the CSV, deterministically
python engine/run_demo.py                         # rewrites data/fixtures.json
```

The CSV generator contains the ten plot records as data and writes them with
the standard library `csv` module. Because there is no randomness, re-running
it reproduces the committed file byte for byte. `data/scenario.json` is a
hand-authored input and is not generated by a script.

## Licence and provenance

Provenance: written for the nxus Day 1 reference implementation, 13 December
2026, Nairobi. No external dataset was used, and no corpus material (including
the CS50 notes referenced elsewhere in the project history) is included here
or published by this repository.

Licence: data and documentation are released under CC BY 4.0; code is released
under MIT. See the repository `LICENSE`.

If you reuse any of these files, label the inputs synthetic. They are worked
illustrations, not evidence about any real system or outcome.
