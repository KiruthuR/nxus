# What the record supports

### Rebuilding nxus from Locsafe through one coffee decision

**Founder-to-founder handoff**  
**29 December 2026**  
**Product:** https://nxus-pi.vercel.app/assessment.html  
**Repository:** https://github.com/KiruthuR/nxus

## 1. Executive summary

I rebuilt the first expression of nxus around one concrete question: **should a European specialty buyer include one Kenyan coffee cooperative in its 2027 EU-bound washed Arabica programme?**

The product is live. It is called the **Evidence Room**. It takes a single illustrative case — a cooperative, a buyer, a lot, a decision — and shows what is sourced, what is reported, what is illustrative, what is not known and what the buyer's decision still requires. It contains 16 evidence items across six criteria, four real World Bank indicators, one SAFIC sector estimate and a synthetic lot-level record. A user can add evidence, inspect sources and limitations, change the assessment position, read a decision memo, export the case and print the memo.

I did not merge Locsafe into nxus. I adapted the ideas that are genuinely useful — the product record and the event/custody trail — and left the application code, identity model, studio brand, blockchain sketches and payment work out of this product. Locsafe remains its own venture and its own codebase.

This is a working demonstrator, not a validated business. There is no customer, paid pilot, revenue, partnership or proof that a buyer will use the record. The first commercial test is a paid 90-day design partnership with an exporting seller, a named buyer or lender, one coffee product line and one decision.

I am asking you for a six-week joint exploration, not for a commitment to merge the two ventures. In that time we would talk to real customers, check what Locsafe actually has today, and decide together whether this is worth building. Any continuation should be gated by a customer and a written agreement, not by more building.

## 2. Why I revisited Locsafe

I went back to Locsafe because it contains a real insight: economic value depends on events, provenance and records that are often missing from the price. Locsafe tried to make supply-chain events visible, portable and usable. That instinct is close to what nxus is trying to do.

But I also went back with a harder question. What has actually been built, what works, and what is a product versus a presentation? I wanted to know whether Locsafe could be the technical foundation for nxus, a component of it, or a separate venture.

The answer was: **a separate venture that may become a component later**. The codebase, product shape and immediate customer are different enough that a merge would slow both. The conceptual overlap is real and worth preserving.

## 3. The original Locsafe problem and approach

Locsafe set out to make supply-chain records more trustworthy. Its digital-passport model treats a product as a record with a lifecycle: origin, manufacturer, batch, stage, certifications and a trail of shipment or custody events. It explored product identity, event capture, supply-chain visibility and, in some branches, trade-finance or smart-contract ideas.

That is a good description of the problem:

- supply-chain data is fragmented across firms and systems;
- events are often recorded in forms that cannot be checked later;
- buyers and financiers need a reliable account of what happened;
- producers and other contributors are usually outside the record and outside its value.

Locsafe's answer was a platform for making those events legible. It is a credible exploration of a real problem. The Evidence Room is another attempt at part of the same problem, but from the buyer's decision rather than from a ledger or a platform.

## 4. What Locsafe revealed or left unresolved

**It revealed the value of a product record and an event trail.** The product-record fields — product, batch, manufacturer, origin, stage, lifecycle and authentication — give a useful spine for an evidence product. The event trail gives a way to show how a product moved and who recorded what. I adapted both ideas.

**It left a trust gap.** A recorded event is not the same as a verified claim. A digital passport can make information portable; it cannot, by itself, make it true, complete or comparable. The Evidence Room therefore makes the source and the limitation explicit and keeps context separate from direct evidence.

**It left a product-market question.** A platform can ingest events, but a buyer pays for a decision. I could not find a customer inside Locsafe's logic who had an immediate, budgeted decision that the current product served. The Evidence Room starts with that decision and works backwards.

**It left an identity and security question.** The public Locsafe audit found a profile/login split with JWT and Firebase, sample data in core workflows, no automated tests and a product-studio focus on the current branch. Those are signs of an exploration project, not a production foundation. This is not a criticism of the idea. It is a reason not to merge code casually.

**It left the customer and contributor proposition open.** A platform can be configured to collect data, but who pays, who consents, who corrects the record and who benefits are not settled by an event API. The Evidence Room's governance criterion exists to force those questions into the first case.

I could not verify a live Locsafe service at the time of the audit: the public Locsafe domains did not resolve from my environment. I treated that as a verification limit, not as proof that Locsafe is dead. I also found no automated tests at the audited head. Both facts matter to the choice about merging code.

## 5. The reconstructed nxus thesis

The long-term thesis is still that value is created in the field, not only in the transaction. The current price and the current data do not reflect all the conditions, contributions and dependencies that make a product possible. Making those conditions visible, assessable and economically legible is the work.

The first version of that thesis should be much narrower:

> **Start with a buyer's decision about one coffee lot.** Make the evidence and its gaps clear enough to support a conditional decision. Charge for the assessment; do not charge producers for their own data. Use the first paid cases to test whether recognition changes a real decision.

This is deliberately smaller than the long-term vision. It keeps the long-term questions alive without asking a customer to buy them all at once. It also protects the public-benefit intent: the first product should make conditions visible, not create a financial instrument.

The four bearings remain useful:

- **Source** — what is the product, where did it come from, what is the evidence?
- **Weigh** — how do the sources compare, what do they support and what are the limitations?
- **Navigate** — what does the record imply for a decision, under stated assumptions?
- **Exchange** — how does value move, who is included, what rights and governance apply?

The Evidence Room is mostly Source and Weigh, with a limited Navigate output. Exchange is present only as a data-governance question. That is intentional.

## 6. The economic problem

A price tells you what a product costs. It does not tell you what made it possible. The soil, water, labour, infrastructure, institutions and risk-bearing behind a product are not reliably visible in the transaction, and they are not shared in the same way.

There are at least four layers:

1. **Value formation** — what conditions create value, and which are unpriced or under-recognised?
2. **Value recognition** — what can be measured, verified, compared and trusted?
3. **Value realisation** — how is recognised value priced, financed, exchanged or settled?
4. **Value distribution and agency** — who owns, controls and benefits?

The layers overlap. But they are not the same business. A record could be useful without a price; a price could exist without a record; a new payment rail is unnecessary if existing rails suffice.

The market evidence supports a demand for better provenance and risk data, especially for EU-bound coffee. It does not prove that nxus's specific assessment will be bought. That is why the first product tests recognition and decision use, not exchange design. The EUDR data requirements are a real, near-term demand; they are also crowded. nxus should include essential data fields where a buyer needs them, but its claim should be the production-condition assessment and participation layer, not a replacement for compliance vendors.

## 7. The commercial opportunity

The first market is Kenyan coffee. It has smallholders, cooperatives, exporters, buyers and lenders; it has an immediate EU-bound data requirement; and it has enough existing relationship to run a first case. The Kenya Agri Atlas reports around 51.9 kilotonnes of clean coffee production, about 700,000 smallholders, roughly 35% of FOB reaching smallholders and cooperative unions aggregating about 80% of smallholder volume. Those figures are context, not a lot-level fact.

The first opportunity is a **paid 90-day design partnership**. The exporting seller commissions the assessment. A buyer or lender defines the decision. The cooperative and producers contribute data under terms. The output is one evidence record, one assessment and one decision memo, at a price that covers the work.

The internal price hypothesis is US$8,000–15,000 for a first pilot and US$6,000–12,000 a year for a supplier programme. These are not validated. They are included so that the business can be tested, not because a customer has agreed to them. The first pilot must track time, verification, legal and data costs. If the fee does not cover delivery, the model needs to change.

The later revenue could be repeat assessments, a supplier programme, lender or insurer use, or a data participation model. Those are later questions. The first question is simpler: will one seller pay for one useful decision, and will one buyer or lender use it?

## 8. The initial customer and use case

The product in the repository is a buyer's tool. The decision question is:

> Should the buyer include this cooperative in its 2027 EU-bound washed Arabica programme?

The buyer's sourcing or sustainability lead is the user. The exporting cooperative is the initial payer hypothesis. The cooperative and its producers are the data contributors and the people whose rights need to be defined. The buyer or lender defines the decision.

This is a deliberate distinction. The person who pays need not be the person who uses the record. It also means the first pilot has three relationships to manage:

- the seller who commissions the work;
- the buyer or lender whose decision defines it;
- the cooperative and producers whose data and rights are involved.

If the seller will not pay, the buyer or lender may be the better payer. If nobody will pay, the product needs a different wedge. If the data contributors will not consent, the product has no future. The first six weeks should test all three.

## 9. The product and its actual functionality

The Evidence Room is live. It is a browser-side product with no login and no server. The case is illustrative and is labelled as such throughout.

The page has five working sections:

- **Overview** — the case, the decision question, the current position and criterion summary.
- **Evidence ledger** — 16 evidence items with status, level, source, method, limitation and filters. Users can add evidence.
- **Assessment** — six criteria assessed from direct records, with context shown separately.
- **Decision memo** — the position, direct evidence, conditions, participation issues and caveats.
- **Method** — the status vocabulary, the direct/context split, the decision rule and the non-goals.

The product record and illustrative record trail are visible in the rail. The user can export the current case as JSON, print the decision memo and reset the demonstration.

![Evidence Room case overview](assets/evidence-room-overview.png)

*The Evidence Room case overview. The cooperative, buyer, lot and direct records are illustrative; the public indicators are real and cited.*

The evidence statuses are **verified**, **reported**, **illustrative** and **not known**. The levels are **direct record** and **context only**. A criterion is Supported if it has a direct verified item; Conditional if it has a direct reported item but no direct verified item; Not yet supported otherwise. A country indicator never supports a lot-level claim. There is no composite score and no price or valuation.

![Evidence Room decision memo](assets/evidence-room-decision.png)

*The generated decision memo. It lists the six criteria, their position, the next evidence and the conditions that remain.*

The product is a real workflow, not a mockup. It validates the form, stores changes in the browser, recalculates the reasons and decision positions, and produces the memo. It is also clearly a demonstrator: the case is synthetic, the identity is illustrative and the "verified" label is a user classification, not independent verification.

## 10. Relationship between Locsafe and nxus

Locsafe and nxus should remain separate ventures for now. That does not erase the connection. The Evidence Room borrows the product-record and event-trail vocabulary; it does not import Locsafe's code or brand.

The reasons are practical:

- **Different product job.** Locsafe is a supply-chain record and event platform. The Evidence Room is an assessment product for a buyer decision.
- **Different architecture.** Locsafe's current codebase includes a Go/Gin API, a React front end, Firebase/JWT identity and broader infrastructure. The Evidence Room is a static page. A merge would add complexity without proving customer value.
- **Different readiness.** Locsafe's current branch is a product-studio presentation with sample data, no automated tests and unresolved identity/security issues. It is a useful exploration, not a production base.
- **Different commercial test.** Each venture should prove its own customer before they share infrastructure, data or obligations.
- **Different legal/data terms.** A shared venture would need common data-processing, IP and ownership terms. Those should follow a real need and real customers.

The relationship can change. If both ventures have real operating customers and a shipment/custody need appears, an API integration or shared event format could be tested under a written agreement. That is a later decision. I am not asking you to abandon Locsafe or fold it into nxus today.

## 11. What was reused, adapted, rebuilt and abandoned

| Element | Decision |
|---|---|
| Product-record fields: product name, batch, manufacturer, origin, stage, lifecycle, certifications, authentication method | **Adapted** from Locsafe's product/passport vocabulary into the Evidence Room's product record. |
| Event/custody trail concept | **Adapted** into an illustrative record trail in the case rail. It is not an audited chain of custody. |
| Product-centred display | **Reused as a design idea**; the room is built around a product record and its evidence. |
| Go/Gin API, data model and server architecture | **Abandoned** for this product. The evidence room has no server. |
| React/Vite product-studio front end | **Abandoned**; nxus uses its own static Field/Instrument site. |
| Firebase/JWT auth split and login work | **Abandoned**; a production product would need its own identity and role design. |
| Blockchain, chain anchors, smart-contract and payment sketches | **Abandoned** for the first product; no token, claim or currency. |
| IoT, webhooks and operational dashboards | **Abandoned** for the first product; the case is one lot, not a stream. |
| Locsafe code and tests | **Not reused.** No Locsafe source code was copied. Its absence of tests is part of the reason. |
| Assessment, evidence ledger, decision memo, UI, data and rules | **Rebuilt new** inside nxus. |

The important continuity is conceptual, not technical. I would rather preserve that honestly than pretend the two products are the same.

## 12. Product and technical architecture

The Evidence Room is a static, dependency-free browser application. Data and logic are separate:

- `data/assessment/kenya-coffee.json` holds the case, product record, sources, six criteria and 16 evidence items.
- `web/assets/assessment-data.js` is generated from that file for the browser.
- `web/assets/assessment-logic.js` contains the criteria rules and validation. It runs in the browser and in Node tests.
- `web/assets/assessment.js` renders the five panels, manages tabs, filters, forms, localStorage, export and print.
- `web/assets/assessment.css` handles the Field/Instrument styling, responsive layouts, dark mode and print styles.
- `scripts/build_assessment.py` generates the page and data, and `scripts/build_all.py` runs it after the rest of the site.

The page is hosted on Vercel as part of the existing static site. It uses the same navigation and footer. The product's changes are stored under `nxus-evidence-room-v1` in localStorage. If the saved version does not match the current case version, the demo resets to the seed data. There is no API, database, analytics or login.

A production version would need an authenticated workspace, roles, durable storage, review and sign-off, source retention, an audit log, data-protection terms, security testing and a support process. Those are implementation decisions for a pilot with a real customer; they are not hidden gaps in the demo. The demo deliberately makes the workflow inspectable before those costs are incurred.

## 13. Data and assessment methodology

The case has six criteria: origin and provenance, production conditions, ecological dependency, compliance readiness, participation and data governance, and commercial context.

The seed includes four verified World Bank indicators for Kenya: water stress, forest area, agricultural land and irrigated land. It also includes one SAFIC sector estimate for the producer share of FOB. Those are real, public, cited indicators. They are **context only**. The product also includes 16 evidence items: some reported, some illustrative, some not known and some verified context. None of the seed items is direct verified evidence. The seed position is therefore six Conditional criteria and a Conditional next step.

The rules are deliberately falsifiable:

- a national indicator cannot support a lot-level claim;
- a seller's reported claim does not become verified by repetition;
- an illustrative item never supports a criterion;
- a gap shows as a gap, not as zero;
- a buyer can see the condition required before an unconditional inclusion decision.

The product records method and limitation for each item. The method tab explains the limits. The product does not verify a user's added source; it records the classification the user chooses. That is why a production deployment would need a separate verification workflow and named reviewers.

The method is intentionally conservative: it would rather show "Conditional" than overstate a claim. The first pilot should test whether that conservatism is useful to a buyer or merely slows a transaction.

## 14. Initial MVP and limitations

The MVP is a working browser demonstration. It does not have:

- a real customer, cooperative, buyer, lot or transaction;
- accounts, roles, invitations or access control;
- a server, database, backups or audit retention;
- independent verification of any added source;
- legal review, a data-protection impact assessment or production security review;
- a live connection to Locsafe or to a buyer's system;
- a price, valuation, certification, claim, token or payment rail.

What it does have is a complete, inspectable workflow on a realistic-shaped case. That is enough to put in front of a seller, buyer or co-founder and ask: *would you use this for a real decision?* It is not enough to run a live engagement.

The next build should be driven by a signed pilot: real data terms, roles, secure storage, verification, a real decision and a cost budget. If the customer will not sign, the product should not become more elaborate.

## 15. Commercial model and customer acquisition

The first commercial offer is a paid 90-day design partnership:

- one exporting seller;
- one coffee product line or lot;
- one buyer or lender with a defined decision;
- one evidence record, assessment and decision memo;
- a decision and follow-up conversation.

The seller is the initial payer hypothesis. The buyer or lender defines the decision. Producer-level cooperatives and individual producers are not charged for access to their own records. The later model could be a repeat assessment, a supplier programme, lender or insurer use, or a data participation arrangement.

The internal price hypotheses are US$8,000–15,000 for the first pilot and US$6,000–12,000 a year for a supplier programme. They are not validated. The first pilot should prove that a fee covers delivery and that a customer returns.

I do not have a customer pipeline to claim. The route to the first conversation is through coffee exporters and cooperatives, buyer and lender relationships, sector associations and the founder's network. The six-week discovery will test which of those channels produces a qualified conversation. A letter of intent is not a paid customer; we should not treat it as one.

## 16. Longer-term vision

The longer-term opportunity is to make production conditions and contributor value more legible across East African supply chains, and eventually to support value recognition, financing, claims, rights and exchange. The Compass remains the framework: Source, Weigh, Navigate and Exchange.

The long-term questions are important:

- Can a producer's contribution be recognised beyond a farm-gate price?
- Can data rights and participation be made real, not rhetorical?
- Can a lender or investor use a production-condition record to price risk differently?
- Can a credible claim or contract connect recognised value to an actual transaction?
- What institutions, legal forms and technical standards are needed?

Those questions do not depend on a new currency, token or blockchain. They may use existing financial rails and legal instruments. I would rather discover the need first.

The Evidence Room is a first step. It gives nxus a concrete artifact, a repeatable case format and a way to talk to buyers. It does not answer the long-term questions. The next steps are deliberately sequenced: sell a case, use it, repeat it, then decide what scale requires.

## 17. Risks, unresolved assumptions and validation

The biggest risks are commercial, not technical:

- a buyer or seller may not pay;
- a buyer may not use the record in a decision;
- data collection and verification may cost more than the fee;
- a producer or cooperative may not consent, or may bear a disproportionate burden;
- existing compliance vendors may be preferred;
- the co-founder may not want this venture or this shape of it;
- the legal and ownership terms may be hard to agree;
- the product may become a bespoke consultancy rather than a repeatable business.

The key assumptions are:

| Assumption | Current status | Test |
|---|---|---|
| A live coffee decision needs this evidence. | Unvalidated | 12–15 interviews; one design partner. |
| A seller will pay for the assessment. | Unvalidated | Price discussion; signed paid engagement. |
| A buyer or lender will use the memo. | Unvalidated | Decision baseline and follow-up. |
| The data can be obtained without unacceptable burden. | Unvalidated | Cooperative/producer feedback; data terms. |
| The fee covers delivery. | Unknown | Time and cost recording in the first pilot. |
| Locsafe can contribute more than a concept. | Unresolved | Codebase, customer and IP discussion; no assumed merge. |
| A rights/exchange layer follows later. | Hypothetical | Separate research; no claim issuance. |

The validation plan is to start with 12–15 interviews, show the product, ask about a recent decision and a real workaround, and recruit one paid design partner. The first paid pilot should be bounded by time, decision, data and fee. We should stop or change direction if no one will pay, if the memo is not used, or if the costs do not fit.

## 18. Proposed roadmap

**Weeks 1–2: joint clarity**

- Meet properly to decide whether there is a shared venture to explore.
- Review Locsafe's current code, licence, IP, data and commitments.
- Agree roles, decision rights and what will not be shared.

**Weeks 2–6: customer discovery**

- 12–15 interviews: exporters/cooperatives, buyers, lenders, data and verification providers.
- Test the Evidence Room in at least three conversations.
- Test the payer hypothesis and price range.
- Recruit one design partner with a live decision.

**Weeks 6–10: paid pilot design**

- One seller, one product line, one buyer/lender decision.
- Written data terms, roles, scope and fee.
- Baseline decision and success criteria.

**Weeks 10–18: paid 90-day pilot**

- Real evidence record, assessment and decision memo.
- Track cost, use, corrections, producer burden and buyer response.
- Decide whether to repeat, productise or stop.

**After the first pilot**

- If used and paid: build the minimum authenticated workspace and verification workflow.
- If not used: return to customer discovery.
- Only after a repeat customer: consider a second market, a Locsafe integration, a lender product or a rights layer.

No platform build, code merge, token/claim or public traction claim should precede the paid customer gate. I would rather lose a little speed than build something nobody will use.

## 19. Where the co-founder and team could contribute

I need the co-founder's judgment and contribution in five areas:

1. **Locsafe truth and IP.** What is actually live, what has value, what is licensed and what you want to preserve? I do not want to assume either that it should be merged or that it has no value.
2. **Technical architecture.** Help decide what a production Evidence Room would need and whether Locsafe components are the right foundation for any part of it.
3. **Customer access.** Introduce or challenge buyer, lender, exporter and cooperative contacts; help test whether the commercial hypothesis survives real conversations.
4. **Product and data design.** Critique the evidence model, the verification workflow and the rights/participation design.
5. **Commitment and ownership.** Decide whether you want this as a joint venture or as a separate project, and put roles, IP and ownership in writing before we rely on each other's work.

The likely roles in a first pilot are:

- **Founder/commercial:** customer discovery, seller/buyer relationships, commercial terms, project delivery and institutional design.
- **Co-founder/technical and product:** architecture, data model, verification workflow, security and the integration path with Locsafe if justified.
- **Pilot partners:** buyer/lender decision owner, cooperative data contributors, verification and legal advisors.

This is a proposal, not an assumed allocation. The roles and the ownership need to be agreed before the work is committed.

## 20. Concrete decisions and questions

I would like us to decide the following in a 90-minute conversation:

1. Is there a shared venture to explore, and on what terms?
2. Does Locsafe remain a separate venture, become a component, or become something else?
3. Who owns what code, data, brand and customer relationship? What is excluded?
4. Is one Kenyan coffee buyer decision the right first test, or is there a better entry customer?
5. Is the seller still the best payer hypothesis, or should the buyer/lender own the purchase?
6. What would you need to see in six weeks to continue?
7. What would make the public-benefit intent credible rather than decorative?
8. What should we not build, even if the technology is available?

My proposal is:

- One 90-minute conversation in the next week.
- A six-week joint exploration with a clear end and no obligation to merge.
- A customer discovery list, product critique and data/legal path by the end.
- A written decision at the end: continue to a paid pilot, keep the ventures separate, or stop.

I have included the working product, the strategy and validation record, the technical specification and the deployment record in the repository. The product is live at https://nxus-pi.vercel.app/assessment.html. The source is at https://github.com/KiruthuR/nxus. If you would rather use Locsafe as the foundation, I want to hear the case and see the code with you. If you would rather build something different, I want to hear that too. What I do not want is to pretend we have validation we do not have.

### A short note to you

I know this is a big pivot from the first Locsafe conversation, and I do not want to overstate what I have done. I built one case in one product because I needed to know whether the thesis could become a customer conversation. I could only take it that far alone. The next step needs your judgment about the thing I cannot assess from the outside: what Locsafe is now, what it is for and what you want to build.

I would rather have a hard conversation now than a polite one later. If you are in, I want to build the next six weeks with you. If you are not, I want to keep the friendship and the intellectual connection intact. The record we have built — the Locsafe exploration and this evidence product — is already useful. The question is what deserves the next year.
