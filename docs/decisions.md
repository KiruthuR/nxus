# Decision log

Technical and product decisions for the nxus release, with the reasoning. New decisions are appended; old entries are not rewritten.

**D-01 · nxus is the public front door; the valuation research becomes a separate Lab.** · 16 Dec 2026
The public site now leads with nxus — an evidence-first explorer for the resource conditions behind goods. The earlier resource-value simulator and shadow-price model remain available as the Valuation Lab (`web/lab.html`, `web/app/`, `docs/02-model.md`) but are not positioned as the product and are not used to score or value products.
*Why:* a person can understand and use a product explorer immediately; a currency or valuation thesis requires a long explanation and invites distrust. The resource conditions are the part of nxus that is tangible today.
*Revisitable:* yes — the Lab may return to the foreground if a valuation question is validated with users.

**D-02 · The method is general, not a coffee product.** · 16 Dec 2026
The MVP uses three categories — coffee, cotton apparel and cocoa/chocolate — as illustrative profiles under one framework. Copy, navigation and data are category-agnostic: a product, a region, four dimensions, a sourced observation or gap.
*Why:* the question is how to read the resources behind any good that depends on land and water. A single-category app would make the idea look narrower than it is.

**D-03 · Fictional products, real places, real regional indicators.** · 16 Dec 2026
Brands, product names and formats are fictional and labelled. Regions (Yirgacheffe, Gujarat, Ashanti) are real and used as approximate positioning. The sourced observations are real World Bank WDI national indicators and one ISRIC SoilGrids modelled estimate.
*Why:* "make it as real as you can" without inventing claims about real companies' products. Real public data gives the evidence model something citable to prove; fictional products avoid false attributions to real producers.

**D-04 · Evidence status is neutral and describes the evidence, not the product.** · 16 Dec 2026
Labels: Verified source, Reported claim, Illustrative, Not known. Badges use neutral ink and shape cues, not red/green performance colours. Every page repeats that evidence status is not a verdict.
*Why:* evidence classes are about provenance and verifiability; a green badge would smuggle in a sustainability judgement the evidence cannot support.

**D-05 · No scores, rankings, prices or valuations in nxus.** · 16 Dec 2026
The explorer does not compute an aggregate sustainability score, does not rank products, and does not apply price or value adjustments. Valuation research is confined to the Lab.
*Why:* the MVP tests whether evidence can be made understandable, not whether it can be compressed into a number. This is also a trust position: no black-box score.

**D-06 · Comparability is explicit and refusable.** · 16 Dec 2026
Two values are placed side by side only when indicator, unit, observation type, source/method family, geographic scope level and reporting year agree. Otherwise the comparison says why. Soil is not compared (only cotton has an estimate); irrigated land is not compared for Ethiopia (2020) against India/Ghana (2024); a producer claim is never compared numerically.
*Why:* false equivalence is the characteristic failure of sustainability comparisons. Refusing to compare is a feature, and it is tested (`web/assets/tests/compare-logic.test.js`).

**D-07 · Research data stays local by default.** · 16 Dec 2026
Interaction events are kept in `sessionStorage`; feedback is built in the browser and offered as a JSON download. Nothing is sent to a server automatically; there are no third-party analytics or cookies.
*Why:* the project should not begin by extracting browsing data from people in order to ask whether they find evidence useful. Consent should be an active choice (sharing the downloaded file).
*Trade-off:* aggregate analysis requires participants to share files; this was accepted for the first research round.

**D-08 · Lean public repository; superseded material removed from the public tree.** · 16 Dec 2026
Removed from the public repo: the earlier money-first pages (`method.html`, `application.html`, `pitch.html`), the previous PDF and site CSS/JS, the previous deck file, the duplicate site assets, the grant-application preparation pack and the large planning-document set. Kept: nxus pages, the Lab (engine, models, simulator, `02-model.md`), data, generator, tests, a lean docs set and a new nxus deck page (`web/deck.html`).
*Why:* a reviewer should see one coherent product and its evidence, not three generations of framing. Removed material remains in git history; nothing was destroyed in the working archive.
*Privacy:* removing the application preparation pack from the public tree also avoids publishing internal notes.

**D-09 · The deck is labelled simply “Pitch deck”.** · 16 Dec 2026
Grant-application branding was removed from the website. The deck lives at `web/deck.html` and is linked as “Pitch deck” in the footer.
*Why:* the deck stands on its own; the project should not read as a grant application.

**D-10 · Abstract illustration, not photography.** · 16 Dec 2026
Product and hero art are hand-written inline SVG in earth/green/ink tones, consistent with the editorial tokens. No stock photography, external images or real brand marks.
*Why:* no licensed imagery budget; illustrations avoid implying that an image shows a real product, farm or supplier.

**D-11 · nxus pages are generated from one data source.** · 16 Dec 2026
`scripts/build_lens.py` reads `data/lens/*.json` and regenerates `relationships.json`, `explore.html`, `product-*.html` and `lens-data.js`. Hand-written pages read the same data for compare/feedback.
*Why:* single source of truth avoids drift between the catalogue, detail pages and comparator; deterministic rebuilds make review easy.

**D-12 · SoilGrids is used only for one documented point estimate.** · 16 Dec 2026
The Gujarat soil value (76 dg/kg → 7.6 g/kg, 0–5 cm mean) is included as a verified modelled estimate with its coordinate, model, unit conversion and the documented 30–70% variation explained caveat. Soil for Ethiopia and Ghana is shown as a gap rather than sought from an unreliable extraction.
*Why:* a real, honestly scoped soil datum is better than a fabricated one or a blank where data exists; an unfiltered modelled value would be worse.

**D-13 · A first round of user research precedes deeper product work.** · 16 Dec 2026
The next step is testing comprehension and usefulness with a handful of readers, not adding categories or features.
*Why:* the MVP's central question is whether resource information is understandable and useful. Adding scope before answering it would not help.

---

## Repositioning — 16 December 2026

**D-14 · Unified business positioning.** · 16 Dec 2026
nxus is repositioned as a venture building **open economic intelligence infrastructure**: Measure (nxus Data) → Assess (nxus Assessment) → Value (nxus Valuation) → Participate (nxus Exchange). The evidence explorer previously branded Product Lens becomes the **current working demonstrator** within that architecture, not the company proposition. The website, README, deck and docs are rewritten to distinguish long-term ambition, commercial product in development, working prototype, and unbuilt or conditional work.
*Why:* the earlier public narrative described the prototype's boundaries so thoroughly that it read as the limits of the company. Accurate limitations must remain, but must not erase the larger direction.
*Supersedes:* parts of D-01 and D-05 (which framed the explorer as the product and excluded scoring/valuation).

**D-15 · Brand name is always lowercase `nxus`.** · 16 Dec 2026
The name is written `nxus` in every heading, title, logo, metadata field, document and code comment; capitalised variants are not used. "Product Lens" is retired as a brand (the pages are the demonstrator). A test scans public HTML, CSS, JS, README and docs for capitalised variants.
*Why:* single identity; avoids drift across documents and code.

**D-16 · Assessment and valuation are intended capabilities, developed transparently.** · 16 Dec 2026
Scoring, benchmarking, environmental cost estimation, shadow pricing and resource-adjusted valuation are part of the nxus platform being developed. The constraints: dimension-specific indicators rather than an opaque composite; evidence confidence and uncertainty shown; methods public and contestable; market price, environmental cost, modelled value and shadow price kept distinct; no product scored or valued until methods are documented and tested; certification delivered with independent accredited bodies, not claimed by nxus. D-16 supersedes D-05.
*Why:* the earlier blanket "no scores, no valuations" position protected against overclaiming but was becoming the company identity. The new position keeps the integrity rules while allowing the business to build the capabilities.

**D-17 · Market research is public; financial projections are internal.** · 16 Dec 2026
Regulation, market sizing scenarios, competitor landscape and moat are published in `docs/market-and-competition.md` with sources, dates, assumptions and limitations. TAM/SAM/SOM and pricing are labelled as hypotheses. The three-to-five-year financial model, detailed pricing assumptions and the updated application draft are held in the internal business workspace and not published on the website.
*Why:* credibility from sourced market analysis; no public financial projections.

**D-18 · First commercial wedge: coffee and the EU deforestation regulation.** · 16 Dec 2026
Initial category: coffee in Ethiopia, Kenya and Uganda, export-facing and EU-bound. Initial buyer: export-facing exporters, processors, cooperatives and their EU buyers/importers/roasters. First offer: fixed-fee 90-day paid pilot on one product line and one region. Hypothesis: the EUDR applies to coffee from 30 Dec 2026 (medium/large operators; 30 Jun 2027 micro/small), creating near-term demand for structured evidence. Channel and partner lists are prospects, not partnerships.
*Why:* deadline-driven demand, large export base (Ethiopia $3bn FY2025/26), and an existing coffee profile in the demonstrator.

**D-19 · Valuation Lab integrated as the Valuation layer.** · 16 Dec 2026
The former "Valuation Lab" is presented as Layer 3 of the platform (`/valuation`), with the synthetic simulator at `/app/` and model documentation in `docs/02-model.md`. `lab.html` remains as a redirect for existing links. It is not a separate venture or unrelated research track.
*Why:* one integrated platform; the valuation work supports assessment and the product identity.

**D-20 · New and revised public pages.** · 16 Dec 2026
Added: Platform (`platform.html`), Valuation (`valuation.html`), Contact/pilot (`contact.html`), concept product identity (`passport-coffee.html`). Rewritten: Home, For business, Methodology, About, deck (12-slide business pitch). Removed: the older money-first pages and the standalone Lab presentation. Navigation: Platform · Explore · For business · Methodology · Valuation · About, with a "Start a pilot" call to action. The deck uses sourced market figures and a fresh screenshot of the demonstrator.
*Why:* required product architecture and customer journey; one coherent navigation.


---

## Response to the independent review — 17 December 2026

**D-21 · Rights and governance made public.** · 17 Dec 2026
The site gains a `Rights & governance` page and a primary-nav entry. It publishes a draft producer-first, non-transferable, contract-based entitlement (candidate components: data-contribution credit and governance voice), a published contestability route for any nxus evidence record or assessment, and explicit statements that no entitlement is offered, funded, transferable or legally reviewed yet. The consumer version is not pursued now. *Why:* the independent review identified the entitlement as the missing distinctive proposition.
**D-22 · Layers plus cross-cutting governance; one vocabulary.** · 17 Dec 2026
The architecture is presented as four layers (Data / Assessment / Valuation / Exchange) with governance, assurance, attribution and uncertainty running across all of them, not a one-way ladder. "Participate" is the Exchange layer; allocation and rights sit there. The primary navigation replaces Valuation with Rights & governance; Valuation remains a research-prototype page linked from the platform and footer. *Why:* the review found three competing vocabularies and governance placed at the end.
**D-23 · First coffee pilot starts with EUDR evidence fields.** · 17 Dec 2026
The pilot's first evidence scope is plot or plot-group geolocation, land-use change against the 31 December 2020 cut-off, legality and chain of custody, checked by an independent verifier. Water, soil, land and resilience are differentiators, not a compliance answer. nxus does not perform due diligence, verify or certify. *Why:* the review correctly found the four resource dimensions do not meet the EUDR requirement.
**D-24 · Direct competition acknowledged.** · 17 Dec 2026
EUDR traceability and due-diligence platforms (Satelligence, Meridia, Koltiva, Farmforce) are recorded as direct competitors for the compliance job; nxus should start from their data fields or partner rather than claim to replace them. The landscape adds environmental-economic accounting, data cooperatives and trusts, commodity price benchmarks and payments infrastructure (as context/name-proximity risk, not a plan). *Why:* the review corrected an inflated view of the white space.
**D-25 · Valuation is a research prototype, not part of the first pilot.** · 17 Dec 2026
The valuation page remains but is labelled research prototype and linked from the platform/footer rather than the primary nav. It discloses that, of the 1,360 MVU objective, 1,080 comes from the energy limit and 280 from the invented 100-unit cap (a modelling choice). Valuation is not used in the first coffee pilot. *Why:* the review found the worked example unrelated to the goods and the value partly an artefact of an invented cap.
**D-26 · Public deck carries pricing and market hypotheses with a disclaimer.** · 17 Dec 2026
The public deck retains market-size and pricing hypotheses (the master brief required them) but now carries a prominent pitch-material disclaimer that they are for discussion and are not forecasts, offers or a rate card. The independent review recommended reconsidering whether to publish them. This remains an open founder decision (see RECOMMENDATIONS). *Why:* reconcile the brief with the review without silently dropping required content.
**D-27 · Attribution, assurance and time are named and not hidden.** · 17 Dec 2026
The default attribution rule is not to attribute historical degradation to the current farmer; a pilot must state its attribution assumption before any product-level claim. Independent verification is required for EUDR-related facts. Time and discounting are unresolved and unused. *Why:* the review found these omitted from the framework and site.
**D-28 · Independent review received; open decisions recorded.** · 17 Dec 2026
The independent review of 17 December 2026 is recorded as input, not endorsement. Its valuation decomposition is verified and now disclosed. Its legal/regulatory points require counsel's confirmation. Founder decisions outstanding: contracting entity and company email; entitlement legal review and cooperative tests; external verification partner; real cooperative pilot; whether to remove pricing and market-size hypotheses from the public deck; the ALX Ventures claim; Fellowship location eligibility. *Why:* honesty about stage and authority.


---

## East Africa primacy — 17 December 2026

**D-29 · East Africa is the primary reference point; EU rules are conditional.** · 17 Dec 2026
nxus is a Nairobi-based venture for East African producers, institutions and supply chains. The website, README, market report, deck, application and business plan start with Kenya, the EAC, AfCFTA and AU frameworks. EU legislation is considered only where a specific commercial or legal connection exists (for example, EU-bound coffee under the EUDR; very large firms under CSRD/CSDDD; EU data subjects). This supersedes the EUDR-first default framing in D-18 and D-23: for an EU-bound buyer, the EUDR evidence layer is added; for a domestic or regional buyer, it is not. Source: founder instruction, 17 December 2026.
*Why:* the venture's impact is in Africa; the EU is not the default legal framework, market or design driver.

**D-30 · Kenya first, the EAC next, AfCFTA as the horizon; Ethiopia is separate.** · 17 Dec 2026
The first pilot is a Kenyan coffee cooperative or exporter with a Kenyan buyer or lender. Expansion follows through EAC Partner States with country-specific legal and data agreements. Ethiopia, which is not an EAC member, is a separate East African market with its own legal, data, foreign-exchange and logistics context. AfCFTA is the long-run continental horizon. Evidence: EAC Quick Facts/Customs Union/Common Market; member list; AfCFTA Factsheet 2026; SAFIC coffee value chain.

**D-31 · Kenyan law and data protection are the default; EAC rules are country-specific.** · 17 Dec 2026
The legal starting point is the Data Protection Act, 2019 and ODPC guidance, including cross-border transfer conditions and the strategic-interest localisation rule. We do not assume the GDPR or an EAC-wide adequacy regime. Design for country-specific data agreements, transfer mechanisms, data minimisation, local hosting options and local counsel; register as a data controller and complete a DPIA before collecting producer data. AU and EAC frameworks inform but do not replace national law. Sources: ODPC Data Without Borders (2026); ODPC Guidance Notes for Cross-border Data Transfers (2026); EAC EARDIP Data Governance; AU Data Policy Framework (2022).

**D-32 · No imported TAM; state the East African evidence gap.** · 17 Dec 2026
No reliable published market measure exists for this category in East Africa. The deck, market report and plan state that gap and do not use the global DPP-platform market as nxus's TAM. SAM/SOM remain bottom-up planning hypotheses; the number of eligible organisations, ACV and willingness to pay are unvalidated. *Why:* the founder instruction to identify gaps rather than import assumptions; the independent review's warning about market figures.

**D-33 · East African channels and institutions shape the product.** · 17 Dec 2026
Design for USSD/SMS, cooperative offices and field agents before QR; English/Kiswahili and local languages where possible; no assumption of smartphones, cheap data or a single digital ID. Build around Kenyan institutions: county governments, Coffee Board/AFA, KCCE and county unions, Nairobi Coffee Exchange, Coffee Research Institute, SACCOs/banks, ODPC. Use EAC/AfCFTA institutions as policy and interoperability partners. Evidence and gap register in `docs/east-africa-context.md`.

**D-34 · Impact is judged from the East African producer and institution perspective.** · 17 Dec 2026
Proposed measures: producer/cooperative voice and data rights (access, correction, contestation, accepted entitlement terms); value and terms (buyer/lender decisions, finance or contract access, value share only where attributable); reduced evidence burden; EAC cross-border acceptance and standards engagement; inclusion (women, youth, low digital access, language, channel). None is achieved; the first pilot is designed to test assumptions. *Why:* founder instruction; independent review's point about producer-side data rights.

**D-35 · The 17 December review recommendations remain, reframed by East Africa primacy.** · 17 Dec 2026
The review's findings on producer rights, attribution, assurance, contestability, valuation disclosure, direct competition and the distinction between trade and ethics remain. Its recommendation to add EUDR evidence "as the first dimension" is now understood as conditional for EU-bound coffee; the first pilot's design basis is the Kenyan producer/buyer/lender problem. The public deck retains pricing/market hypotheses with a disclaimer and the explicit statement that TAM is not estimated; the founder's decision on whether to publish them is still open.

---

## The Field, the Compass, the Instrument and the canonical source — 17 December 2026

**D-36 · The GitHub repository is the canonical source.** · 17 Dec 2026
The canonical source is https://github.com/KiruthuR/nxus, with `main` as the canonical branch. A local folder is not canonical. `AUTHORITATIVE-SOURCES.md` at the repository root records the source hierarchy, branch authority, conflict rules and the current canonical commit. Preview branches are not authoritative until merged.
*Why:* the local root was a pre-Product-Lens snapshot and the public/working copies had diverged. The founder confirmed that the repository is always the source of truth and asked for an authoritative-sources index.

**D-37 · The pending review and East Africa changes enter the preview baseline.** · 17 Dec 2026
The 25 uncommitted review and East Africa changes are included in the preview branch (`preview/field-compass`) on top of `6762132`. The changes are committed as a reviewable baseline; `main` remains unchanged until the preview is approved. The old local root is preserved as historical reference.
*Why:* the founder confirmed that the pending 25 items should be included for review and must not be lost in the redesign.

**D-38 · The Field is the base identity; the Compass is its instrument; the Instrument is its dark mode.** · 17 Dec 2026
The public site uses The Field as its primary identity: warm paper, editorial serif typography, original illustration plates, field notes and measurement marks. The Compass is the logo and a functional navigation and route device; it is not forced into every component. The Instrument is the dark mode, using basalt, bone, a restrained solar accent and the same information architecture. The Ledger is withdrawn as a separate identity.
*Why:* founder direction. It combines the preferred Field identity with the Compass and keeps the darker Instrument system as a mode rather than a competing brand.

**D-39 · No paid image programme; open fonts and local illustrations.** · 17 Dec 2026
The field image programme is not approved. The site uses original SVG illustration plates and local open-licence typefaces (Newsreader, Archivo, IBM Plex Mono; SIL OFL, local copies and licence files). No paid photography, stock subscription or external font request is used. If a future asset requires spend, approval must be requested first.
*Why:* founder instruction to err on the side of caution, use free resources and ask before drawing on credits.

**D-40 · Stakeholder rights are a core public-benefit and commercial proposition.** · 17 Dec 2026
The public language is formal and concise. Stakeholder rights are presented as a core component of the business model and a distinguishing part of the proposition: qualifying contributors participate in the value the platform creates. The framework is in development; no right is currently issued. Detailed legal and economic caveats are confined to a compact research/design section rather than repeated through the public narrative. The current framework uses the broader classes and leaves fungibility and transferability open; the earlier producer-first public page is superseded for public communication and the redirect is retained.
*Why:* founder feedback that the language had become redundant and legalistic, and that the initiative should be framed as a public-benefit business and core value proposition.

**D-41 · New public IA and routes.** · 17 Dec 2026
Primary navigation: Platform · Explore · For business · Stakeholder rights · Research · Methodology · About, with a "Discuss a pilot" call to action. Added: Research, Stakeholder rights, Reconsidering Value (full treatise) and the interactive coffee record. `/governance` redirects to `/stakeholder-rights.html`; the legacy deck remains available but outside primary navigation.
*Why:* make the research and stakeholder-right proposition visible; preserve legacy links; connect the Compass to the product experience.

**D-42 · Preview first; publication follows explicit approval.** · 17 Dec 2026
The redesigned site is built and reviewed on the preview branch first. The founder has asked to see the preview before publication. Publication requires the explicit instruction "publish"; approval of the preview is not itself publication approval.
*Why:* founder instruction and the project's publication rule.

**D-43 · Unmerged experience branches are not authoritative.** · 17 Dec 2026
The remote branches `experience/economic-system-explorer` and `experience/interactive-treatise` were unmerged experimental work when the Field preview branch was created. They are not part of this preview and are not authoritative. Their use of external Google Fonts is not adopted.
*Why:* canonical-branch discipline; a different visual system and external font dependencies are not part of the approved Field/Instrument direction.

*Subsequent event (16 December 2026, 23:43 UTC):* The owner merged PR #1 (`experience/economic-system-explorer`) into `main` at `04e0360` while the Field preview was in progress. `main` now adds `/experience.html`, `/research.html`, and `web/assets/experience.css` and `.js` in a separate visual system. The Field preview was cut from the prior `main` and has Field pages at the same routes. This overlap requires founder direction before the preview is merged or published. The `experience/interactive-treatise` branch remains unmerged. See `AUTHORITATIVE-SOURCES.md` §§2 and 7.

**D-44 · The merged system explorer is preserved and restyled in the Field.** · 17 Dec 2026
The Field preview was merged with current `main` after PR #1 added `experience/economic-system-explorer`. The preview preserves the merged product-system explorer and the research framework content. The explorer remains at `/experience.html` with its original interaction logic, but its dark-green visual system is replaced by a Field/Instrument stylesheet; its Google Fonts import is removed; the brand is lowercase; and the question labels follow the Compass. The Field coffee record moves to `/coffee-record.html`. The research framework content is incorporated into the Field `/research.html` page, including the question and theme grids and the practical research proposition. Both experiences are linked from the home page and footer. The source register records the merge and the resolution.
*Why:* founder direction, after the canonical repository advanced during the preview build. Preserving the merged contribution avoids silently discarding work while maintaining the approved Field/Instrument direction and current brand and technical rules.

**D-45 · The Field preview was published to `main`.** · 17 Dec 2026
The founder approved publication after reviewing the integrated preview. The preview branch was fast-forwarded into `main` at `1be2ff2`; the live Vercel deployment follows `main`. This followed the merge of PR #1 and the preservation and restyling of the system explorer. The authoritative-sources register records the canonical commit and the publication.
*Why:* founder approval of the preview; the project's publication rule was satisfied by explicit approval after the preview.

**D-46 · PR #2 was closed as superseded.** · 17 Dec 2026
The founder directed that PR #2 (`experience/interactive-treatise`) be closed rather than merged. The PR was based on the pre-PR #1 main (`6762132`), conflicted with the published Field site, and would rewrite nine public routes to an older single-page dark-green experience with older vocabulary and no treatise or stakeholder-rights route. Its interaction ideas are represented in the published Field site. The PR was closed with a short superseded comment; the branch was preserved for history. The closure is recorded in the authoritative-sources register (AUTH-10).
*Why:* founder decision; the branch predates and conflicts with the approved and published Field implementation.

**D-47 · The public website becomes client-facing; research is secondary.** · 17 Dec 2026
The founder identified the published site as too bulky, hard to navigate and too close to a research paper. The public presentation now leads with the client proposition: what nxus is, the problem, the product and business offer, the demonstrations, and a route to engagement. Primary navigation is reduced to Platform, Explore, For business, Rights and About. Research, methodology and the public treatise move to secondary links. The home page is shortened, the Compass is retained on the Platform page with its grid-line defect fixed, and research-heavy status and capability language is removed from the public narrative. Short contextual disclosures remain where they prevent a material misunderstanding. A new internal standard, `docs/website-content-standard.md`, records the rule. The full limitation and maturity record remains in the internal brief, `docs/limitations.md`, the repository history and the decision log.
*Why:* founder correction of the website's purpose and register. The site must present a confident, commercially credible public-benefit venture without concealing what the product can currently support.

**D-48 · Investor and concept pages leave the public site.** · 17 Dec 2026
The old partner deck and product-passport concept are archived under `docs/archive/` and their public routes `deck.html` and `passport-coffee.html` now redirect to About and Explore. They are not part of the client journey and contained development-status language that belongs in the project record. The underlying content remains in the archive and in Git history.
*Why:* the founder's client-facing standard. These are investor and concept documents, not public client content.

**D-49 · The client-facing website correction is published.** · 17 Dec 2026
The client-facing revision was verified and published to `main` at `e86cb1b`. It applies D-47 and the website content standard: a five-item navigation, a shorter home, the Compass retained and corrected on Platform, internal-facing research and methodology demoted to secondary links, the prominent negative-capability statements removed, and short contextual disclosures left where needed. The partner deck and product-passport concept were archived and redirected. The website content tests, model tests, simulator tests, comparability checks and link checks pass.
*Why:* the founder's fundamental correction of the website direction; the live site should present nxus as a confident client-facing venture while keeping the full limitations record internally.


**D-50 Â· The first product expression is the Evidence Room for one coffee decision.** Â· 29 Dec 2026
The first working product is a browser-side evidence and assessment room at `/assessment` for one illustrative Kenyan coffee lot. The user is the buyer's sourcing reviewer; the buyer or lender defines the decision; the exporting seller is the initial payer hypothesis; producer-level cooperatives and individual producers are not charged for access to their own records. The case has 16 evidence items, six criteria, real public context indicators and a synthetic direct record. The product separates direct evidence from context, produces a decision memo and explicitly excludes price, valuation, certification, claims, tokens and exchange. The first commercial move is a scoped, paid 90-day pilot. The product is a working demonstrator, not a customer deployment; there is no customer, revenue or validated demand.
*Why:* the founder's reconstruction mandate required implementation and publication, not another plan. A buyer decision is narrow enough to build and test; it makes the economics of the first product concrete without pre-committing the long-term rights or exchange thesis.
*Revisitable:* yes â€” after a paid pilot and the customer evidence it produces.

**D-51 Â· Locsafe remains separate; only product-record and event concepts are adapted.** Â· 29 Dec 2026
Locsafe is not merged into nxus. No Locsafe source code, identity layer, database, brand, blockchain work or payment work is used. The Evidence Room adapts Locsafe's product-record vocabulary and event/custody trail idea into an illustrative product record and record trail. Locsafe remains its own venture and codebase. A future integration of shipment/custody events would require a shared customer need, a written agreement, and security, IP and data review.
*Why:* the Locsafe audit found a different product job, a Go/React/Firebase architecture, sample data in core workflows, unresolved identity/security issues and no automated tests at the audited head. Merging would slow nxus without proving customer value and would risk both histories. The conceptual overlap is real and worth preserving.
*Revisitable:* yes â€” if both ventures have real operating customers and a concrete integration need.

**D-52 · Evidence Room 0.1.0 is published to main and verified live.** · 29 Dec 2026
The Evidence Room implementation commit `1924400` was pushed on `product/evidence-room`, opened as PR #3, built by Vercel as a login-protected preview, merged to `main` at `a24ee4e`, and verified live at https://nxus-pi.vercel.app/assessment. Local build, tests, link checks, browser runtime, responsive, interaction, filter, validation, export, print and `file://` checks passed. The `.html` URL returns a 308 to `/assessment`. No customer, revenue or external validation is claimed.
*Why:* the founder's reconstruction mandate authorized implementation and publication; the product had to be shareable and verified, not left as a plan.
*Revisitable:* no — this is a publication record. Product scope changes require a new decision after customer evidence.
