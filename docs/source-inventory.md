# Nxus source inventory and reconciliation

**Review draft · 13 December 2026**

This inventory separates what runs today from research, concepts, proposals and claims
that still need evidence. It is based on the repository, the supplied archive
`attached_assets/ezyZip_1797154665236.zip`, the older repository snapshot
`attached_assets/nxus-repo_1797153215239.zip`, and the supplied text briefs. The archive
entries are preserved; this document does not replace or delete them.

## Current implementation and evidence

| Source | Date / version evidence | What it establishes | Status and limits |
|---|---|---|---|
| Current repository: `engine/`, `models/`, `data/`, `tests/`, `web/app/` | Repository files; the archive snapshot lists files at 13 Dec 2026, 09:36 | A runnable Python linear-programming reference engine, resource-accounting code, claim and clearing arithmetic, tests, a static browser dashboard and a static site | **Implemented reference demonstrations.** The public browser simulator uses a synthetic digital-service scenario; the retained agricultural reference uses synthetic cotton inputs and is reserved for a video. Neither is a farmer-facing product, real registry, verification service or live financial system. |
| `data/scenario.json`, `data/fixtures.json`, `data/synthetic/cotton_farm_data.csv` | Scenario metadata identifies synthetic data; CSV has a deterministic generator | Reproducible, illustrative inputs and model outputs | **Synthetic only.** The scenario and plot CSV are separate illustrations, not one reconciled dataset. |
| `README.md`, `docs/02-model.md`, `docs/limitations.md`, `docs/data-governance.md`, `docs/technical-architecture.md` | Model note version 0.2 dated 13 Dec 2026; decision entries dated 13 Dec 2026 | Public explanation of the current agricultural proof of concept, assumptions, model limits, data principles and static implementation | **Current implementation documentation**, not a validated product strategy. Claims about ownership, portability and proportional value are principles or hypotheses, not demonstrated outcomes. |
| `decks/nxus_Deck_2026-12-13.pptx` | Dated 13 Dec 2026 in filename and closing slide | Presentation of the current agricultural model, synthetic arithmetic, status and proposed one-year roadmap | **Current implementation deck.** Its farming case is suitable for a narrowly labelled explainer, not a default representation of every Nxus asset. |
| `attached_assets/nxus-repo_1797153215239.zip` | Archive entries show 13 Dec 2026 timestamps, mostly 08:48–09:41 | Earlier snapshot of substantially the same current public repository | **Historical repository snapshot.** Preserve; use to compare changes, not as an additional independent implementation. |
| `attached_assets/ezyZip_1797154665236.zip` | ZIP entries show 13 Dec 2026, 09:36; includes repository and older source documents | Bundles a repository snapshot, strategy/research documents, draft application, presentations and supporting materials | **Mixed archive**, not a single source of truth. Internal dates and version notes take precedence over archive timestamp where present. |

## Earlier research and architecture

| Source | Date / version evidence | What it contributes | Status and limits |
|---|---|---|---|
| `NTU_IGP_Proposal_Recognising_What_Counts.docx` in the archive | Version 1.0 · November 2026 | Research frame of institutional recognition; separates measurement, validation, issuance and distribution; compares payment, ecological registry and contribution cases | **Research proposal, not evidence of deployed systems or accepted academic contribution.** Its breadth is not a one-year build plan. |
| `Arch_Architecture_From_Recognition_to_Settlement.docx` in the archive | Version 1.0 · November 2026 | Eight-stage recognition chain, separation of powers, authorisation, provenance, contestability and a conceptual settlement boundary | **Design specification.** It describes governance bodies, validators, claim registries, smart-contract inputs and licensed settlement that do not exist in the current repository. |
| `The_Conversion_Rule_Research_Proposal.docx` and `What_This_Field_Is_Called_Literature_Map.docx` in the archive | Archive entries dated 13 Dec 2026; document text identifies research themes but no final accepted study | Conversion between forms of value as an institutional and research question; literature and precedent map | **Research work in progress.** Claims of novelty, a “first” or a gap require a systematic review before publication. |
| `docs/research-foundations.md` | Current repository; references established research traditions | Positions the possible contribution as an inspectable operational join between evidence, valuation, claims and clearing | **Research framing.** Novelty remains an open question in the document itself. |

## Prior product concepts and strategy

| Source | Date / version evidence | What it contributes | Status and limits |
|---|---|---|---|
| `nxus_AI-Powered_Adaptive_Currency_System_20260710_154058_0000__1797153730981.pdf` | Filename dates it 10 Jul 2026; cover says “AI-Powered Adaptive Currency System” | Earlier proposal for a basket-backed adaptive stablecoin using currency, commodity, digital-asset and ecological signals, with forecasting, mint/burn and reserve mechanisms | **Prior concept, not implementation.** Its claims about stability, live signals, reserve backing, planetary constraints and automatic market outcomes are unsupported by this repository. |
| `NXUS_Founder_Brief.md` and companion PDF/DOCX in the archive | Markdown title says “The next 90 days”; prepared 13 Nov 2026 | Founder framing of Nxus as a venture in value infrastructure; recommends a verified agricultural-contribution product after comparing wedges | **Prior strategy proposal.** Its recommended agricultural claim is not validated by a buyer, data partner, pilot, verification method or legal analysis. |
| `How_To_Think_About_nxus_Strategy_Memo.docx` in the archive | Prepared November 2026 | Reframes Nxus away from a new currency toward conversion infrastructure; scores loyalty highest and recommends loyalty first, ecology second, contribution claims as research frontier | **Prior commercial recommendation.** Its wedge scores, buyer willingness, network effects, partner list and regulatory feasibility are founder hypotheses, not market evidence. |
| `attached_assets/Pasted-Okay-so-let-s-start-Okay-This-is-of-course-Maxus-in-the_1797157671402.txt` | Founder voice transcript supplied 13 Dec 2026 | Separates the SupCoin reward origin, the Schiphol exchange experience, the earlier Nexus currency idea, current resource-aware Nxus, and the participation/ownership question associated with Ark | **Founder clarification, not market evidence.** It makes resource-aware economics and benefit distribution the current Nxus thesis; it does not select a commercial payer or prove the present-day mechanics of SupCoin. “Art”/“Ark” wording in the transcript needs confirmation. |
| `Arch_Architecture_From_Recognition_to_Settlement.docx` | November 2026 | Connects recognition to valuation, authorisation, issuance and clearing; preserves non-commodification and governance concerns | **Prior conceptual architecture**, broader than the current engine and the proposed MVP. |
| `nxus_Convertibility_Deck.pdf`, `nxus_Convertibility_Deck.pptx`, `nxus_Convertibility_Console.html` | Archive entries dated 13 Dec 2026; no validation evidence found | Communicates the convertibility thesis and illustrative console | **Prior concept materials.** Do not treat a deck or console as an operating conversion product. |

## Proposed work and application materials

| Source | Date / version evidence | What it proposes | Status and limits |
|---|---|---|---|
| `attached_assets/Pasted-Yes-That-changes-the-assignment-substantially-Replit-sh_1797153643867.txt` | Supplied brief; includes Mozilla 2027–28 context and a proposed execution sequence | Treat Nxus and Ark as related questions; asks for a bounded public demonstrator and names a resource-aware economic simulator as a candidate | **Assignment brief, not an approved product specification.** It explicitly says the simulator is a candidate and tells the reviewer not to default to a farm, stablecoin or DAO. |
| `application-draft.md` in the archive | Draft says stage was recorded 13 Dec 2026; explicitly labels itself a scaffold to be rewritten | Letter-of-intent field map and draft answers centred on agricultural shadow pricing and a pilot | **Incomplete application draft.** It conflicts with the broader simulator candidate and loyalty-first commercial memo. It includes unverified eligibility, biography, link, deadline and traction fields that must be checked by the applicant. |
| `attached_assets/Pasted-Absolutely-Since-you-ve-chosen-Replit-the-best-next-ste_1797154712772.txt` | Supplied text; no authoring date in the document | Recommends building a separate “Nxus Studio” for creative work and an Identity Lab | **Superseded direction for this assignment.** It treats the design workspace as the build target, while the later brief explicitly says to work on the actual Nxus project and not create a separate Studio. |
| `PUBLIC_2027_2028_Fellowship_RFP-3.pdf` | Referenced in the supplied brief; not included as a standalone file in the current workspace or inspected archive listing | Official Fellowship requirements are cited by the application materials | **Source to verify directly before application use.** This review does not certify eligibility or current form requirements. |
| This review set: `docs/concept-brief.md`, `docs/mvp-specification.md`, `docs/architecture-direction.md`, `docs/initial-data-model.md`, `docs/worked-calculation.md`, `docs/farmer-video-use-case.md` | Review draft updated after founder clarification · 13 Dec 2026 | Separates the current resource-aware Nxus thesis, the unselected commercial route and the working public simulator | **Concept and architecture guidance, not market evidence or proof of a validated product.** |

## Contradictions and unsupported assertions to retain visibly

1. **Currency versus conversion:** the July currency deck proposes a new adaptive stablecoin and automated monetary stabilization. The November strategy says a new unit adds legitimacy, reserve, redemption and regulatory problems, and recommends converting existing closed-loop value instead. The current engine implements neither.
2. **Loyalty versus resource-aware economics:** the November strategy memo ranks loyalty conversion first, but the founder's later clarification centres current Nxus on resource-aware economic decisions and benefit distribution. Loyalty remains a separate candidate, not the current proposition or an approved commercial MVP. The public simulator uses a synthetic digital-service scenario; the repository also retains separate synthetic agricultural arithmetic. No buyer preference is established.
3. **Farm-first versus broad public question:** earlier materials led with cotton; the current public simulator instead uses a synthetic digital-service scenario to make resource limits and allocation inspectable. The agricultural reference is reserved for a focused video.
4. **Research breadth versus build scope:** the NTU proposal and Arch design include comparative institutions, governance, legal authorisation and settlement. The current code has a small optimisation model, illustrative claim arithmetic and mathematical netting—not those institutions or operations.
5. **Claimed results versus evidence:** “verified,” “portable,” “claimable,” “exchangeable,” “improved terms,” “network effects,” “stability,” and “market adoption” are proposed properties or hoped-for outcomes. No real data, user, customer, partner, validator, payment, settlement, legal opinion or field outcome is evidenced here.
6. **AI / world-model language:** the July concept proposes AI and predictive operation; the current implementation is a deterministic, single-period linear programme. No AI, live data feed, forecast or world model is implemented.
7. **Studio versus product work:** the first supplied prompt asks for a standalone creative application; the later brief explicitly rejects that scope. Nxus Studio is not part of the recommended MVP.

## Source of truth by question

- **What runs now:** the current code and its tests; see `README.md`, `docs/02-model.md` and `docs/limitations.md`.
- **Why the ideas evolved:** the dated strategy and research materials in the archive; neither overrides current executable evidence.
- **Current concept direction:** the founder clarification in the supplied voice transcript and its interpretation in `docs/concept-brief.md`; commercial user and payer remain undecided.
- **What to build next:** the bounded Fellowship candidate in `docs/mvp-specification.md`, pending scenario and public-evidence review in `docs/decisions.md`.
- **What is factually validated about commercial demand or public impact:** nothing in this workspace establishes users, demand, partner acceptance, verification, payments or outcomes.
