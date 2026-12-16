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
