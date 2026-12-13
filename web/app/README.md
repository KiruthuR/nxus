# Public resource-and-allocation simulator

This static browser app is an open reference simulator for researchers, developers, educators, public-interest technologists, community organisations and people affected by allocation rules.

> **Synthetic scenario. Model outputs, not measurements.** The digital-service example, activity coefficients, resource use, limits, authority metadata and allocation shares are invented. MVU means “modeled value unit”, not currency. There is no real provider, user, community, resource use, pilot or customer represented.

## Run it

- Open `index.html` directly. No server, build step, install, external font, CDN or network data request is needed.
- Or serve the static site from the repository root with `python3 -m http.server 8000 --directory web`, then open `/app/`.

## Files

| File | Purpose |
|---|---|
| `index.html` | Public simulator, persistent status banner, audience, controls, results, allocation comparison, assumptions and downloads. |
| `app.css` | Layout and component styles using the shared `../assets/tokens.css` design tokens. |
| `public-scenario.js` | Embedded synthetic scenario used offline in the browser. |
| `scenario-data.json` | Static downloadable copy of the canonical `data/public-scenario.json`. |
| `lp.js` | Dependency-free linear-programming solver and finite-difference marginal values. |
| `simulator.js` | Builds the current model, renders results and creates a local JSON run record. |
| `tests/public-simulator.test.js` | Checks fixture parity, baseline, feasibility, allocation and sensitivity. |

## Baseline

The scenario maximizes `10 × basic + 18 × high-compute` subject to energy, water and activity caps. At baseline, the solution is 100 basic-service units and 20 high-compute units, with a modeled objective of 1,360 MVU. Energy binds at 300 kWh and has a conditional marginal value of 3.6 MVU/kWh. Water use is 160 of 180 L and has a zero marginal value while slack.

The 80/20 rule allocates the same objective as 1,088 MVU to the operator and 272 MVU to contributors. The 50/50 rule produces 680 MVU each. These are scenario arithmetic, not fairness, ownership, payment or entitlement.

## Tests

```bash
node web/app/tests/public-simulator.test.js
```

The test checks exact parity among the repository JSON, the hosted JSON copy and the embedded browser scenario; then it checks the baseline, limits, marginal values, both allocation rules and changed-limit behavior.

## Separate retained reference code

`app.js` and `scenario.js` retain an older synthetic agricultural implementation and are not loaded by this public simulator. The project keeps that example for its separate demonstration-video use; it is not the default user story or input dataset for this page.
