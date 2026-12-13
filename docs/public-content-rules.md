# Nxus public content and visual rules

These rules keep the website, simulator, repository and presentation aligned with Nxus's current resource-aware concept and the public simulator.

## Product framing

Use the current concept: Nxus explores a resource-aware economic architecture that makes ecological conditions behind production visible in economic decisions—and makes explicit how resulting value and benefits are shared.

Keep current work and open questions separate:

- **Public-interest demonstrator:** an open resource-and-allocation simulator for researchers, developers, educators, public-interest technologists, community organisations and people affected by allocation rules.
- **Commercial direction:** not selected. Do not present loyalty conversion as the chosen Nxus wedge. Treat it as a separate candidate from earlier exploration unless user and payer evidence supports a specific test.

The digital-service scenario is a synthetic teaching example for the public simulator. The agricultural example is reserved for a focused demonstration video and its separate supporting notes. Do not use the farmer as Nxus’s default user or repeat the cotton example across the general website or dashboard.

## Status vocabulary

Use these distinctions at the point where a claim or number appears:

| Label | Meaning |
|---|---|
| **Working reference simulator** | The browser implementation runs locally and produces model outputs. It is not a deployed or validated product. |
| **Synthetic scenario / synthetic inputs** | Values are invented for reproducible illustration and do not represent a real provider, person, community or resource use. |
| **Model output, not measurement** | A calculation follows from stated inputs; it is not observed evidence. |
| **Commercial direction / not selected** | No user, payer, product, willingness to pay or business outcome has been validated. |
| **Allocation rule / assumption** | A declared share or authority in the fixture, not fairness, ownership, consent, entitlement or legitimacy. |
| **No pilot / no customer / no partner** | Current project status; update only when supported by evidence and reviewed by the project owner. |

Do not describe shadow prices as market prices or intrinsic values. Do not call the public simulator AI, predictive, live, a governance system, or a real-world impact measurement.

## Public simulator consistency

The canonical public input is `data/public-scenario.json`. The static copy is `web/app/scenario-data.json`; the browser copy is `web/app/public-scenario.js`. `web/app/tests/public-simulator.test.js` must pass whenever one copy changes.

The published baseline is:

- Basic service: 100 units; high-compute service: 20 units.
- Modeled objective: 1,360 MVU.
- Energy: 300/300 kWh; marginal value 3.6 MVU/kWh.
- Water: 160/180 L; 20 L headroom; marginal value zero.
- Allocation at 80/20: operator 1,088 MVU; contributors 272 MVU.
- Allocation at 50/50: operator 680 MVU; contributors 680 MVU.

MVU is a modeled value unit, not money. Allocation is applied after the optimizer and does not change the activity mix.

## Visual system

The static site and simulator import `web/assets/tokens.css`. Keep the existing warm paper and ink foundation, deep green primary accent, rust model signal, serif display typography, system sans body type and monospace numeric labels. Avoid third-party fonts or assets so the site remains offline-capable and privacy-preserving.

Use semantic headings, visible keyboard focus, text labels alongside color, responsive tables or equivalent layouts, and reduced-motion support. Do not convey binding state, synthetic status or action availability through color alone.

The pitch deck is generated from `scripts/build-deck.js`. Keep its palette, status labels, terms, baseline values and caveats consistent with the site and simulator.

