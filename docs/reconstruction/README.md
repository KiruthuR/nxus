# nxus Evidence Room reconstruction

**Date:** 29 December 2026  
**Version:** Evidence Room 0.1.0  
**Live product:** https://nxus-pi.vercel.app/assessment.html  
**Canonical source:** https://github.com/KiruthuR/nxus

This directory records the reconstruction of nxus through the lens of the existing Locsafe project and the implementation of the first working product expression: a browser-side Evidence Room for one Kenyan coffee decision. It is a decision record for the founder and the Locsafe co-founder, not marketing copy.

## What was built

The Evidence Room is a working product demonstration at [`/assessment.html`](https://nxus-pi.vercel.app/assessment.html). It takes one illustrative Kenyan coffee case and shows how a buyer can move from sources and claims to an assessment and a decision memo.

The case contains:

- an illustrative exporting cooperative and European specialty buyer;
- one product line, lot and sourcing decision;
- 16 evidence items across 6 criteria;
- 4 real World Bank indicators and 1 SAFIC sector estimate;
- synthetic lot-level records and a synthetic custody trail, clearly labelled;
- a working ledger that lets a user add a claim, an illustrative item or a verified item;
- a transparent assessment rule that separates direct records from country-level context;
- a decision memo, a print route and JSON export;
- local browser persistence only; no account, server or database.

The case is a demonstrator. No real customer, buyer, cooperative, lot, price, transaction or validation is represented.

## Documents

| Document | Purpose |
|---|---|
| [Executive summary](executive-summary.md) | The one-page decision brief. |
| [Co-founder handoff](cofounder-handoff.md) | The personalised explanation of what changed, what was built and where the co-founder can contribute. |
| [Product strategy and validation](product-strategy-and-validation.md) | Reconstructed thesis, hypothesis tests, market and competitor evidence, commercial model, assumption register, decision matrix and validation plan. |
| [Product and technical specification](product-and-technical-specification.md) | Requirements, architecture, data model, assessment rules, Locsafe reuse matrix, implementation and test record. |
| [Deployment record](deployment-record.md) | Hosting, repository, branch, commit, checks and verification evidence. |
| [Executive summary PDF](executive-summary.pdf) · [Word](executive-summary.docx) / [Co-founder handoff PDF](cofounder-handoff.pdf) · [Word](cofounder-handoff.docx) | Shareable renderings of the principal documents; the Markdown files above are the editable source. |
| [Case overview screenshot](assets/evidence-room-overview.png) · [Decision memo screenshot](assets/evidence-room-decision.png) | Current Evidence Room screenshots. |

## The decision in brief

1. **The first product is an evidence and assessment room for one coffee decision.** The user is a buyer's sourcing reviewer. The exporting seller is the initial payer hypothesis. The buyer or lender defines the decision. Producer-level cooperatives and individual producers are not charged for access to their own records.
2. **The first market is Kenyan coffee.** The case uses one coffee product line and a 2027 EU-bound programme decision. Public context and the EUDR data requirements are real; the specific cooperative, buyer and lot are synthetic.
3. **Locsafe is not merged.** The Evidence Room adapts the idea of a product record and event/custody trail from Locsafe. It does not reuse Locsafe's application code, identity model, Firebase/JWT split, dashboard, blockchain claims, payments or studio brand.
4. **The product is a working demonstrator, not a validated business.** It proves the workflow and the method can be made tangible. It does not prove willingness to pay, customer demand or better commercial outcomes.
5. **The next action is a six-week customer exploration and a paid 90-day design partnership.** No new platform, currency, claim or token should be built before a real customer commits to a scoped decision.

## What remains unproven

- That a buyer, lender or exporting seller will pay for this assessment.
- That the assessment changes a live sourcing, financing or risk decision.
- That the underlying evidence can be obtained with acceptable cost and producer burden.
- That the legal, data-protection and verification requirements can be met at a viable cost.
- That a paid pilot can support the co-founder's commitment and the wider team.

The product is intentionally marked as illustrative. The next step is to replace the synthetic case with a real customer relationship and data agreement, not to add more technology.

## Reading order

For the founder-to-founder conversation, read the [executive summary](executive-summary.md), then the [co-founder handoff](cofounder-handoff.md). Use the [technical specification](product-and-technical-specification.md) and [deployment record](deployment-record.md) to answer implementation questions. Use the [strategy and validation](product-strategy-and-validation.md) document for the commercial argument and the co-founder decisions.
