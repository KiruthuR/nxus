# nxus Evidence Room: executive summary

**29 December 2026 · Evidence Room 0.1.0**

**Live product:** https://nxus-pi.vercel.app/assessment.html  
**Repository:** https://github.com/KiruthuR/nxus

## Recommendation

Rebuild the first expression of nxus around one concrete commercial decision, not the full theory of value. I have implemented that expression as the **Evidence Room**: a working evidence and assessment space for one Kenyan coffee lot. It is live, uses synthetic case data clearly labelled, and is ready to show to a co-founder or prospective buyer.

The commercial hypothesis is:

> An export-oriented coffee seller will pay for a bounded, decision-grade evidence and production-condition assessment for one coffee product line, where a named buyer or lender defines the decision. The buyer or lender uses the assessment; producer-level cooperatives and individual producers are not charged for access to their own records.

The first offering is a paid 90-day design partnership. Internal price hypotheses of US$8,000–15,000 for the first pilot and US$6,000–12,000 a year for a supplier programme are unvalidated. No customer, paid pilot, revenue, partnership or validated willingness to pay exists yet.

## What was implemented

The Evidence Room is a no-dependency browser product at `/assessment.html`. It contains:

- one illustrative Nyeri cooperative, European specialty buyer and sourcing decision;
- a product record and illustrative custody trail adapted from Locsafe's product-record and event vocabulary;
- 16 evidence items across six criteria;
- four real World Bank indicators and one SAFIC sector estimate, each cited;
- synthetic lot-level records, a working evidence ledger and an **Add evidence** form;
- a transparent rule that separates direct records from country context, with no composite score;
- an assessment, a generated decision memo, local persistence, JSON export and a print route.

The product does not claim to be a live assessment, certification, legal due-diligence statement, price-setting tool or valuation. The case is a demonstrator. No real producer, buyer, lot or transaction is represented. See [assets/evidence-room-overview.png](assets/evidence-room-overview.png).

## Why this form

The earlier material established a thesis and a set of research and website assets, but it did not contain a customer decision that could be tested. The Evidence Room makes the thesis concrete enough to put in front of a buyer: here is the lot, the claim, the source, the gap, what the record can support and the condition required before an inclusion decision.

It also keeps the long-term nxus ambition in view: Source captures the lot and production context; Weigh classifies and assesses evidence; Navigate turns it into a decision memo; Exchange is limited to data-sharing and governance terms; governance runs through consent, access, correction and audit. No claim, token, payment rail or exchange is built.

The assessment deliberately distinguishes a national water-stress or forest-cover indicator from a measurement of the cooperative, lot or farm. That distinction is one of the most important integrity rules in the product.

## Locsafe

The public Locsafe repository is a substantial prototype with useful product-record and event concepts, but it is not a production foundation for this product. The current branch is a product-studio presentation, core workflows contain sample data, there are no automated tests, and its identity, security and deployment layers are not production-ready. I did not verify a live service because its public domains did not resolve from the audit environment.

**Decision:** keep Locsafe separate. No Locsafe application code, brand, authentication or customer data is merged. The Evidence Room adapts conceptual vocabulary only: product-record fields and the shipment/event trail idea. The assessment, ledger, UI, decision memo, data and rules are new. A future integration is possible if both sides have real operating customers, but it is not part of this build.

## What remains unfinished

The product is a working demonstrator, not a customer platform. It has no authentication, server, database, independent verification, customer data, legal review or production security review. The case is synthetic. All assessment classifications are manually set by the user; the 16 items show the method, they do not establish the truth of a real lot.

The commercial and institutional claims remain hypotheses: that a buyer, lender or seller will pay; that an assessment changes a decision; that producers gain access and benefit; that data, verification and legal costs fit a viable price; and that the co-founder wants to build this with me.

## The asked-for decision

I am asking the co-founder for a **six-week joint exploration**, not a commitment to merge Locsafe or build the whole vision. The first step is a 90-minute meeting to establish what Locsafe is now, what is live, what the co-founder wants to build, what IP and data constraints exist, and which customers we can interview.

For the next phase: **no platform build, no code merge, no public traction claim and no spending beyond agreed founder time until a customer commits to a scoped, paid engagement.** The full explanation and supporting records are indexed in the [reconstruction README](README.md).

## Sources and evidence

- Kenya coffee sector: [SAFIC Kenya Agri Atlas, coffee value chain](https://saficagriatlas.strathmore.edu/agristatistics/value-chains/coffee), accessed 29 December 2026.
- EUDR obligations and dates: [European Commission Access2Markets](https://trade.ec.europa.eu/access-to-markets/en/news/eudr-regulation-takes-effect-30-december-2026), accessed 29 December 2026.
- Kenya indicators: World Bank World Development Indicators, indicators ER.H2O.FWST.ZS, AG.LND.FRST.ZS, AG.LND.AGRI.ZS and AG.LND.IRIG.AG.ZS, retrieved 29 December 2026.
- Trade finance: [African Development Bank 2025 Trade Finance Report summary](https://www.afdb.org/en/news-and-events/press-releases/am2026-afdb-2025-trade-finance-report-highlights-resilience-african-financial-institutions-after-covid-19-93697).
- Data protection: [Office of the Data Protection Commissioner](https://www.odpc.go.ke/).
- Locsafe: [fork](https://github.com/KiruthuR/Locsafe) and [upstream](https://github.com/tufstraka/Locsafe), branch `wagwan`, head `71763d1`, audited 29 December 2026.
