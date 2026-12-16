# Product Lens — data governance

Product Lens uses public regional statistics for illustrative product profiles. It does not yet hold any personal, farm-level or supplier data. This document sets out the principles that govern what is shown now and what would be required before real producer data is added.

## Data used in this release

- **Public statistics.** World Bank World Development Indicators (national water stress, forest area, agricultural land, irrigated land) and one ISRIC SoilGrids 2.0 modelled estimate. Each is cited with organisation, title, URL, method, period, scope and access date. Attribution is given in `data/lens/sources.json` and on the product pages.
- **Illustrative profiles.** Brand names, product names, formats and the producer-reported shade-grown claim are fictional. They are labelled "illustrative" wherever shown.
- **No personal data.** No name, email, location or account is collected. The feedback form explicitly asks visitors not to enter personal information.

## Research data (events and feedback)

- Interaction events are stored in `sessionStorage` only for the current browser session. No cookies, no third-party scripts, no network requests, no server database.
- Feedback is assembled in the browser and offered as a JSON download. Nothing is sent automatically. The visitor decides whether to share the file with the research team.
- No claim is made that these events constitute representative analytics. They support a first round of qualitative research.

## Principles for any future farm, supplier or producer data

1. **The producer owns the record.** Observations taken on a producer's land are theirs; the project holds and verifies them only under their instruction.
2. **Consent is scoped, not blanket.** Purpose, counterparty, geographic scope and period are stated. A producer can withdraw future sharing.
3. **Least intrusive verification.** Use existing records, sampling, attestation and aggregate remote sensing before surveillance. No continuous individual tracking by default.
4. **Missing data stays missing.** Absence of an observation is not a pass or a warning, and it is not imputed to flatter a product.
5. **Evidence status is explicit.** Any future reported, verified, illustrative or modelled value must carry its status and provenance in the same way as the public statistics do now.
6. **No sale of raw producer data.** Aggregate or de-identified findings may support research; individual records are not a product.
7. **Attribution and open formats.** Published sources keep their attribution and terms; exported records use documented open fields.
8. **Disclose limits.** Any pilot would document what was and was not verified, and who validated it.

## Unresolved

- Which data-protection regime applies to a future Kenyan pilot, and who is the controller.
- How a claim would be independently verified, and who would be liable for an error.
- What aggregation threshold prevents re-identification in a small cooperative.
- How a producer contests an observation or valuation made about their land.

The current release makes none of these decisions; it only tries not to do harm while showing what public evidence already exists.
