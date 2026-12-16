# Product Lens — data model and update guide

## Design

One validated JSON dataset in `data/lens/` powers every Product Lens page and the comparison UI. The pages are generated from it; nothing product-specific is hard-coded into more than one place. The model follows the entities requested for the MVP.

| Entity | File | Purpose |
|---|---|---|
| Product | `products.json` | An illustrative product profile: slug, name, (fictional) brand, type, category, description, origin region, summary, data status. |
| ProductionRegion | `regions.json` | A real producing area used as approximate positioning: name, country, region, latitude, longitude, description, geographic precision. |
| ResourceDimension | `dimensions.json` | The four dimensions (water, soil, land and ecosystems, production resilience): description, interpretation guidance, what it does not tell you. |
| ResourceObservation | `observations.json` | A specific measurement, modelled estimate, claim or gap: value, unit, type, period, scope, method, evidence status, source, limitations, plain-language meaning, `metric_id`. |
| ProductResourceRelationship | `relationships.json` (generated) | Explicit link between a product and an observation, with relationship description, scope (`country_context`, `regional_point_context`, `producer_claim`, `gap`) and confidence note. |
| Source | `sources.json` | Organisation, title, URL, publication date, access date, type, method description, notes. |
| UserFeedback | generated in the browser | Voluntary feedback built locally from the form on `compare.html`; no server persists it. |
| InteractionEvent | generated in the browser | Research events stored in `sessionStorage`; exportable as JSON. |

## Key fields

### Observation

`id`, `region_id`, `dimension_id`, `metric_id`, `label`, `value`, `display_value`, `unit`, `observation_type` (`quantitative` | `qualitative` | `contextual`), `period_start`, `period_end`, `geographic_scope`, `methodology`, `evidence_status` (`verified` | `reported` | `illustrative` | `unknown`), `source_id`, `limitations`, `what_it_means`.

`metric_id` is the key used for like-for-like comparison: `water_stress`, `soil_organic_carbon_0_5`, `forest_area_share`, `agricultural_land_share`, `irrigated_land_share`, `shade_grown_claim`.

### Relationship scope

- `country_context` — a national statistic informing the country where the product is positioned.
- `regional_point_context` — a modelled value at one coordinate (the only current case is Gujarat soil).
- `producer_claim` — a claim from the illustrative producer, shown as `reported`.
- `gap` — no observation available; shown as an explicit gap.

A regional or national observation is never presented as a product-level measurement.

## Build and update workflow

1. Edit `data/lens/products.json`, `regions.json`, `dimensions.json`, `observations.json` or `sources.json`. Keep evidence-rule discipline: `unknown` values are `null` with source `src-none`; `verified` values cite a source with URL and access date; `reported` claims are qualitative.
2. Run:

   ```bash
   python scripts/build_lens.py
   ```

   This regenerates `data/lens/relationships.json`, `web/explore.html`, `web/product-*.html` and `web/assets/lens-data.js`. It is deterministic from the JSON.
3. Run the tests:

   ```bash
   python tests/test_lens_data.py
   node web/assets/tests/compare-logic.test.js
   ```

4. If a new indicator is added, add a `metric_id` and a label in `web/assets/compare-logic.js`, then add an expected case in `web/assets/tests/compare-logic.test.js`.

The hand-written pages (`index.html`, `compare.html`, `for-business.html`, `methodology.html`, `about.html`, `lab.html`, `deck.html`) share navigation and footer markup with the generated pages. Their product names and counts are checked by the data tests; edit them by hand when the catalogue changes.

## Evidence rules enforced by tests

- Three products (coffee, cotton, cocoa), each with all four dimensions represented.
- Every observation resolves to a region, dimension and source; every relationship resolves to a product and an observation.
- `unknown` observations have `null` value and `src-none`; `verified` observations have a value, a source, a scope, a period and a limitation; `reported` observations are qualitative.
- The 13 retrieved regional values are unchanged from the access date (16 December 2026).
- Generated pages exist and contain their key values.
- No grant-application or external-funder labels appear in the public site (removed in this release).
