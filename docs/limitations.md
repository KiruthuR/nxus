# nxus — limitations and open questions

This release is honest about what the current demonstrator cannot support and what is still being built. The limits below describe **the current stage**, not the limits of the company.

## 1. Current demonstrator is an evidence and comparison layer

What works today: three illustrative product profiles, four resource dimensions, 16 observations with evidence status and provenance, a comparison with explicit comparability rules, local feedback capture, and a synthetic shadow-price simulator.

What is not yet implemented:
- Product-level and producer-level measurements.
- Assessment scores, benchmarking and assessment records.
- Environmental cost estimation and resource-adjusted valuation for products.
- QR-linked product identity (only a clearly labelled concept page exists).
- Exchange, allocation or governance mechanisms.
- Any account, database or supplier workflow.

## 2. Products are fictional

Highland Roast (Buna Ridge Coffee), Field Cotton Tee (Plain Loom Apparel) and Dark Chocolate 70% (Cacao Meridian) are illustrative. Regions (Yirgacheffe, Gujarat, Ashanti) are real and used as approximate positioning. No real brand, producer, farm, certification or price is represented.

## 3. Indicators are regional, not product-level

The World Bank indicators are national statistics; the SoilGrids value is a modelled point estimate at one coordinate in Gujarat. They are context for production, not measurements of a product's water use, soil condition or land footprint. Product-level measurement is the next build.

## 4. Small and uneven evidence base

- Three products, one access date (16 December 2026).
- Soil reviewed only for cotton; the other two are gaps.
- One producer claim is fictional and included to demonstrate the reported evidence class.
- National statistics mask large within-country variation.
- One indicator per dimension is thin: water stress is not water use; irrigation share is not resilience; forest share is not biodiversity.

## 5. SoilGrids uncertainty

SoilGrids 2.0 is a global model; its documentation reports variation explained of 30–70% for soil layers. The value is stored in dg/kg and converted to g/kg (76 → 7.6). It is a modelled estimate, not a measurement.

## 6. Assessment and valuation are in development

Scoring, ranking, benchmarking and valuation are intended capabilities, not current features. The design commitments: dimension-specific indicators rather than an opaque composite; confidence and uncertainty shown; methods public and contestable; no market price confused with environmental cost or shadow price; certification delivered with independent accredited bodies, not by nxus alone. No product has been scored or valued. The simulator is synthetic; MVU is not money.

## 7. No users, customers, pilots or partners yet

No evidence yet that the platform changes a decision. The customer discovery, pilot and feedback mechanisms are there to test that. No revenue exists.

## 8. Comparability is deliberately strict

Comparison shows numbers side by side only where indicator, unit, type, source, scope and year match. Many rows will say "cannot compare". That is intended: a hidden incomparability is worse than a visible refusal.

## 9. Research data capture is local only

Session events and feedback stay in the browser until a visitor chooses to download and share them; there is no server persistence. This avoids third-party trackers but means aggregate research data is not automatic.

## 10. Market and financial figures are hypotheses

Regulatory dates are sourced and dated; market estimates come from third parties and vary by definition; customer counts, willingness to pay, pricing and TAM/SAM/SOM are assumptions to validate. They are not forecasts or achieved results. Pricing hypotheses are held in the internal business plan and not published as a rate card.

## 11. Legal and regulatory uncertainty

This is not legal advice. The EUDR, ESPR/DPP, CSRD and CSDDD summaries are planning summaries; the legal texts and national implementation must be checked with counsel before commercial commitments. Certification/accreditation requirements depend on independent bodies and jurisdictions.

## 12. Single-founder capacity

nxus currently has one founder. Delivery, sales, data partnerships and technical work compete for that time. Hiring and specialist expertise are part of the 12-month plan but are not yet funded or hired.

## Open questions

1. Which customer will pay first, and for which decision? (Hypothesis: an export-facing coffee exporter or EU buyer needing due-diligence evidence.)
2. What data can be obtained with consent at acceptable cost, and who owns it?
3. Does the assessment method survive external scrutiny and comparison?
4. Which dimension matters most to buyers: water, soil, land or resilience?
5. Does the evidence change a decision, and if so which one?
6. What is the right governance for producer participation and contestability?
7. How do valuation estimates remain honest when evidence is incomplete?
8. When should independent certification/assurance partners be engaged?
