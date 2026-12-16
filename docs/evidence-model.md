# Product Lens — evidence model

This document explains **what the evidence is, how it is classified, when two values can be compared, and how gaps are handled**. The website page `web/methodology.html` is the public version of this document.

## 1. Evidence classification

Evidence status describes the **evidence**, not the product's environmental performance. No status is converted into a score.

| Status | Label on site | Meaning | Test applied |
|---|---|---|---|
| `verified` | Verified source | Supported by a documented dataset or statistic that we have reviewed and cited, with scope, period and limitations. | We retrieved the value from the named source, checked its unit and period, and recorded the access date. |
| `reported` | Reported claim | Supplied by a producer, supplier or brand but not independently verified. | Presented with the claim's source and labelled as unverified; never compared numerically with sourced values. |
| `illustrative` | Illustrative | Synthetic or fictional information used to demonstrate the method. | The three product profiles themselves (fictional brands, products, formats). |
| `unknown` | Not known | No reviewed observation included. Shown as an explicit gap. | Value is null, source is "no reviewed source", and the UI shows a gap — never a zero, a pass or a warning. |

## 2. Resource dimensions and current indicators

| Dimension | Current indicator | Unit | Source | Scope |
|---|---|---|---|---|
| Water | Level of water stress: freshwater withdrawal as a proportion of available freshwater resources (ER.H2O.FWST.ZS) | % | World Bank WDI | Country |
| Soil | Soil organic carbon, 0–5 cm, modelled mean | g/kg | ISRIC SoilGrids 2.0 | Point estimate at 22.30°N, 71.50°E (Gujarat) — cotton profile only |
| Land and ecosystems | Forest area (% of land area) (AG.LND.FRST.ZS); agricultural land (% of land area) (AG.LND.AGRI.ZS) | % of land area | World Bank WDI | Country |
| Production resilience | Agricultural irrigated land (% of total agricultural land) (AG.LND.IRIG.AG.ZS) | % of agricultural land | World Bank WDI | Country |

**Interpretation rule shown on every page:** a national or modelled indicator is context for where a product is produced. It is **not** a measurement of that product's water use, soil change or land footprint.

## 3. Retrieved values

All values retrieved on **16 December 2026** from the World Bank API and the SoilGrids REST API.

| Observation | Indicator | Value used | Display | Year |
|---|---|---|---|---|
| Ethiopia water stress | WDI ER.H2O.FWST.ZS | 32.25718654 | 32.3% | 2022 |
| Ethiopia forest area | WDI AG.LND.FRST.ZS | 23.8393996870964 | 23.8% | 2024 |
| Ethiopia agricultural land | WDI AG.LND.AGRI.ZS | 34.2712212472156 | 34.3% | 2024 |
| Ethiopia irrigated land | WDI AG.LND.IRIG.AG.ZS | 0.471448509594268 | 0.47% | 2020 |
| India water stress | WDI ER.H2O.FWST.ZS | 66.49209283 | 66.5% | 2022 |
| India soil organic carbon | SoilGrids 2.0 soc, 0–5 cm | 76 dg/kg → 7.6 g/kg | 7.6 g/kg | 2020 |
| India forest area | WDI AG.LND.FRST.ZS | 24.436043441556 | 24.4% | 2024 |
| India agricultural land | WDI AG.LND.AGRI.ZS | 59.9423514810692 | 59.9% | 2024 |
| India irrigated land | WDI AG.LND.IRIG.AG.ZS | 46.2439681292784 | 46.2% | 2024 |
| Ghana water stress | WDI ER.H2O.FWST.ZS | 6.314734089 | 6.3% | 2022 |
| Ghana forest area | WDI AG.LND.FRST.ZS | 30.8554803039559 | 30.9% | 2024 |
| Ghana agricultural land | WDI AG.LND.AGRI.ZS | 55.3897676381008 | 55.4% | 2024 |
| Ghana irrigated land | WDI AG.LND.IRIG.AG.ZS | 1.82474014123621 | 1.82% | 2024 |

Gaps: soil for Ethiopia and Ghana (`unknown`). Reported claim: shade-grown agroforestry for the cocoa profile (`reported`, fictional brand, no method supplied).

### SoilGrids note

SoilGrids 2.0 stores soil organic carbon in **dg/kg**; the conventional unit is g/kg (divide by 10). The query returned 76 dg/kg at 0–5 cm for the Gujarat coordinate. SoilGrids documentation states that the variation explained by its models is between 30% and 70%; the value is labelled as a modelled point estimate and not a farm measurement.

## 4. Comparability rules

Two values are displayed as directly comparable only when **all** of the following hold:

1. same indicator (`metric_id`);
2. same unit and both quantitative;
3. both `verified` and from the same source/method family (`source_id`);
4. same geographic scope level (country vs region vs other) — not a country against a point estimate;
5. same reporting year (`period_start` and `period_end`).

Where a condition fails, the comparison page states why. Rules are implemented in `web/assets/compare-logic.js` and tested in `web/assets/tests/compare-logic.test.js` (13 checks). Tests cover the cases that the current data exercises:

- Water stress: comparable across all three profiles (same indicator, source, scope, 2022).
- Forest area and agricultural land: comparable across all three profiles (2024).
- Irrigated land: comparable for India and Ghana (2024); **not** comparable between Ethiopia (2020) and the other two.
- Soil: not comparable across products (only cotton has a reviewed estimate; the other two are gaps). Coffee vs cocoa is `no_data` because two gaps are not a comparison.
- Producer claim: never compared numerically.

## 5. Provenance fields

Each observation in `data/lens/observations.json` carries: `id`, `region_id`, `dimension_id`, `metric_id`, `label`, `value`, `display_value`, `unit`, `observation_type`, `period_start`, `period_end`, `geographic_scope`, `methodology`, `evidence_status`, `source_id`, `limitations`, `what_it_means`.

Each source in `data/lens/sources.json` carries: `id`, `organisation`, `title`, `url`, `publication_date`, `accessed_at`, `source_type`, `methodology_description`, `notes`.

Every source used is shown on the product page it informs, with organisation, title, URL, type and access date. Full method, scope and limitation appear in the expandable “Source, method and limitations” drawer beside each observation.

## 6. Gaps, and why they are not scored

A missing observation is recorded as an observation with `evidence_status: "unknown"`, `value: null` and `source_id: "src-none"`. The UI displays “No observation” and “Not known”. It is not a zero, not a warning and not a pass. In the comparison it is described as a gap or as not comparable, never treated as equal to another gap or to a value. This is enforced by `tests/test_lens_data.py` and the Node comparability tests.

## 7. Research events and feedback

Product Lens records a small set of research events (product viewed, resource/source opened, comparison started/changed/completed, product opened, outbound link clicked, feedback submitted) in **session storage only**. No cookies, no third-party scripts, no network calls. A visitor may export the session record or their feedback as a JSON download; nothing is sent to a server automatically. Stated preferences are not treated as evidence of purchasing behaviour.

## 8. What would change this model

- Adding a real supplier or farm-level dataset would require a new evidence class and governance (consent, scope, verification). It is not in this release.
- Adding another indicator or dimension means adding a record and its source, not changing the UI by hand.
- For the separate research model of resource valuation, see `docs/02-model.md` and the Valuation Lab page (`web/lab.html`).
