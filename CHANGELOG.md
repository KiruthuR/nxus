# Changelog

## 2026-12-29 — Evidence Room 0.1.0

### Added

- **Evidence Room** at `/assessment`: one illustrative Kenyan coffee case with 16 evidence items, six criteria, real public context indicators, a working ledger, a transparent assessment, a decision memo, local persistence, JSON export and print.
- Evidence data at `data/assessment/kenya-coffee.json`; generation at `scripts/build_assessment.py`; browser data, logic, UI and styles under `web/assets/assessment-*`.
- Assessment logic tests at `web/assets/tests/assessment-logic.test.js` and content/page checks in `tests/test_lens_data.py`.
- Reconstruction documentation at `docs/reconstruction/`, including the co-founder handoff, executive summary, strategy and validation record, technical specification, Word and PDF versions, screenshots and this deployment record.
- A visible Evidence Room route from the home page, For business, Platform, the site footer and the business workflow.

### Changed

- The home primary action now opens the Evidence Room.
- The product-record and event vocabulary is adapted from Locsafe; Locsafe remains a separate venture and codebase.
- The README, limitations, roadmap, decision log and source register now reflect the working product and the still-unvalidated commercial position.

### Deployed

- Vercel branch preview built and marked ready; it is login-protected.
- Pull request #3 merged to `main` at `a24ee4e`; live product at https://nxus-pi.vercel.app/assessment (the `.html` route redirects there).
- Production browser check confirmed the live page, fonts, mobile layout and no runtime errors.

### Not included

- No Locsafe code merge, customer data, authentication, server, database, verification workflow, certification, price, valuation, token, claim, payment rail or exchange.
- No customer, paid pilot, revenue or validated willingness to pay.
