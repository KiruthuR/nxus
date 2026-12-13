# Evidence map for the Mozilla Fellowship LOI

**Review date:** 13 December 2026
**Rule:** project files establish what the project documents or implements; they do not independently verify the applicant's biography, user demand, public benefit, or legal eligibility.

## Source key

### Official Fellowship sources

- **O1 — RFP:** the supplied `attached_assets/PUBLIC_2027_2028_Fellowship_RFP-3_1797153679786.pdf`; also [official PDF](https://assets.mofoprod.net/network/documents/PUBLIC_2027_2028_Fellowship_RFP-3.pdf). Relevant areas: Applicant Eligibility, How We Decide, How to Apply, AI-Use Policy, and Letters of Intent Questions.
- **O2 — Call:** [2027 Fellowship call](https://www.mozillafoundation.org/en/what-we-do/grantmaking/fellowship/2027-call-for-applications/).
- **O3 — FAQ:** [2027 application FAQs](https://www.mozillafoundation.org/en/what-we-do/grantmaking/fellowship/2027-call-for-applications/faqs/), last updated 25 October 2026.
- **O4 — Eligibility:** [Mozilla Foundation Grant Eligibility Guidelines](https://www.mozillafoundation.org/documents/501/Mozilla_Foundation_Grant_Eligibility_Guidelines_tNhKrgM.pdf).
- **O5 — Form:** [live LOI form](https://mzl.la/fellowshipsLOI), checked without entering or submitting any information.

### Project and applicant-provided sources

- **P1 — Current workspace:** `README.md`, `data/public-scenario.json`, `web/app/`, `web/app/tests/public-simulator.test.js`, `docs/mvp-specification.md`, `docs/limitations.md`, `docs/roadmap.md`, `docs/data-governance.md`, `docs/worked-calculation.md`, `docs/decisions.md`, and `web/about.html`.
- **P2 — Current direction:** `docs/concept-brief.md`, `docs/project-overview.md`, `docs/source-inventory.md`, `docs/audit-existing-material.md`, and the supplied founder clarification `attached_assets/Pasted-Okay-so-let-s-start-Okay-This-is-of-course-Maxus-in-the_1797157671402.txt`.
- **A1 — Archived application scaffold:** `application-draft.md` inside `attached_assets/ezyZip_1797154665236.zip`. It explicitly says it is a scaffold for the applicant to rewrite.
- **A2 — Supplied master brief:** `attached_assets/Pasted-Yes-That-changes-the-assignment-substantially-Replit-sh_1797153643867.txt`.
- **A3 — Archived founder strategy:** `NXUS_Founder_Brief.md` and `How_To_Think_About_nxus_Strategy_Memo.docx` inside the ZIP. These describe prior strategy, not current implementation or market evidence.
- **A4 — Supplied project archive:** `attached_assets/ezyZip_1797154665236.zip`; it contains project/research documents and the scaffold, but no CV, resume, degree record, employment reference, or other primary biography record was found.
- **V1 — Public repository:** [github.com/KiruthuR/nxus](https://github.com/KiruthuR/nxus), reachable publicly when checked.
- **V2 — Old site URL:** [nxus.vercel.app](https://nxus.vercel.app/), checked publicly; it currently serves an unrelated Spanish-language “NEXUS” manual. Its `/app/` route returns 404.
- **V3 — LinkedIn URL in existing materials:** [linkedin.com/in/ryan-kiruthu](https://www.linkedin.com/in/ryan-kiruthu/); automated access was blocked, so this check does not verify or disprove the profile.

## Project claims for Builder Profile and Section 3

| Claim to support | Best evidence | Status | Use boundary / applicant action |
|---|---|---|---|
| Nxus is one vision for resource-aware money and lower-friction exchange of products and services. | Founder clarification in A2; archived currency and adaptive-currency proposals; updated `docs/concept-brief.md` and D-21. | Supported as founder intent; not a validated market proposition. | Keep the stablecoin/resource-aware valuation connected. Do not claim lower fees, liquidity, universal convertibility or adoption. |
| A working simulator demonstrates an early resource-valuation mechanism in that vision. | P1 `web/app/`, `web/app/lp.js`, `web/app/simulator.js`, scenario file, tests, `docs/worked-calculation.md`. | Implemented in the current local repository. | The current app models a synthetic resource-constrained service scenario. It is not a Nxus unit, currency, exchange or settlement system. |
| The model is a single-period synthetic digital-service scenario with two activity options, energy and water constraints, and two allocation rules. | P1 README, `data/public-scenario.json`, `web/app/`, and `docs/worked-calculation.md`. | Supported by files and tests. | State that all inputs and outputs are synthetic and conditional on chosen assumptions. |
| The baseline output is 1,360 modeled value units; the rules compare 80/20 and 50/50 allocations. | P1 README and `docs/worked-calculation.md`. | Reproducible model output, not external evidence. | “MVU” is not money, revenue, a market price, social value, ownership, or entitlement. |
| The code and documentation are openly licensed. | P1 README and `LICENSE`. | Supported for the current workspace: MIT for code; CC BY 4.0 for documentation/data. | Confirm that these are the intended final licences and that all submitted material can be redistributed under them. |
| Project calculations use synthetic inputs only. | P1 `data/public-scenario.json`, `docs/worked-calculation.md`, `docs/mvp-specification.md`, and D-22. | Explicit project constraint. | Do not introduce or imply live FX, customer, financial, loyalty, field or ecological data. |
| No validated user, payer, partner, pilot, independent review, or measured impact exists. | P1 README, `docs/limitations.md`, `docs/roadmap.md`, and `docs/mvp-specification.md`. | Explicitly recorded as absent in current project evidence. | Do not claim usage, demand, reduced exchange costs or ecological outcomes. |
| A public-interest version could be useful without purchasing a commercial service. | P1 README, `docs/mvp-specification.md`, and licence records. | Design intent; not demonstrated public benefit. | Explain an independently usable open tool/method as a proposed public benefit; name beneficiaries and evaluation evidence still needed. |
| The next year can improve and evaluate the existing simulator. | P1 `docs/roadmap.md` and `docs/mvp-specification.md`. | Proposed direction; no dated or committed milestones in current project records. | Applicant must approve the quarter plan in the workbook; do not promise a pilot, a partner, or real-data access. |
| Track II / Wildcard is the intended fit. | A2 states the intended Track II / Wildcard strategy; O1 and O2 include both. | Consistent with current direction, but the selection belongs to the applicant. | Explain the gap and test how the proposal responds to Agency, Commons, and Economic Conditions; do not choose Wildcard only because the project sounds broad. |
| A public repository can be linked now. | V1. | Reachable, but its current main-branch README and site pages still use the older cotton-first framing and do not match the current local project narrative. | Do not present it as the current demonstrator without the applicant reviewing and separately approving a public update. |
| A live public simulator can be linked now. | V2. | Not verified; the domain serves an unrelated product page and `/app/` is 404. | Do not use this URL in the application. Publishing/deployment is outside this task and needs separate approval. |

### Reconcile the older draft before using any content

The archived draft is not the source of truth for the current proposal:

- It describes an agricultural shadow-price/claim product, producer users, and a real-data pilot; those are archived possibilities, not the current evidence base. The current simulator and any next-stage exchange calculation must use synthetic data only.
- It claims that users, cooperatives, buyers, lenders, standards bodies, and regulators are target users or likely beneficiaries without evidence of their validation.
- It suggests a pilot, data partner, verification report, and standards-body submission; none is secured or in the current roadmap as a commitment.
- It selects multiple outputs, including a research publication, without an approved one-year deliverable plan.
- It selects “Concept or wireframe only”; the current local simulator runs and is interactive. “Working prototype” is the more defensible form choice, subject to the applicant's confirmation.
- It contains biography, experience years, availability, legal eligibility, permission, funding, and referral assertions that must not be reused without personal confirmation.
- The founder strategy archive includes loyalty conversion and agricultural claims among earlier explorations. They do not replace the founder's unified resource-aware money and global-exchange vision.

## Builder Profile evidence and link checks

| Profile element | Evidence / check | Status and required confirmation |
|---|---|---|
| Public project link | V1 returns a public repository page. Its main-branch README and `web/index.html` still describe an older cotton-first project. The current local method page links to `docs/initial-data-model.md` and `docs/worked-calculation.md`, but both corresponding main-branch raw URLs returned 404. | Link exists but does not yet support the current version well; some linked evidence paths are broken. Applicant to approve a suitable current public link before answering “Yes” to the live Builder Profile link question. |
| Live site/demo | V2 root title is “NEXUS - Manual de Alta Performance com IA”; `/app/` returns 404. | Do not use either URL as Nxus evidence. No replacement deployment was made. |
| Method and run instructions | P1 README, `docs/worked-calculation.md`, `docs/mvp-specification.md`, and public repository docs. | Current local version has documentation; public branch content must be checked against it before linking. |
| LinkedIn profile | V3 could not be fetched by automated check. | Applicant must confirm the exact URL, ownership, and public visibility. |
| Portfolio/website | No confirmed current portfolio URL in the workspace. | Leave blank unless applicant supplies and verifies one. |

## Builder Profile and Section 4: personal claims

No primary CV or employment/education records were present in the provided archive. The sources below are leads, not independent proof.

| Potential claim | Where it appears | Evidence status | What the applicant must verify before use |
|---|---|---|---|
| Full legal name, preferred name, email, and Nairobi, Kenya location. | A1 and `web/about.html`. | Recorded in applicant-provided materials; not identity-verified. | Exact form spelling, preferred name, current primary residence, email, and any future location change. |
| LLB from University of Essex, First-Class Honours. | A1 and `web/about.html`. | Self-reported only; no transcript or certificate in A4. | Degree title, awarding institution, classification, and dates; retain evidence if requested. |
| Undergraduate thesis received First-Class Honours and was published in Riara Law Journal, Vol. 1 (2023). | A2. | Assertion in supplied brief; publication not found in the archive. | Confirm exact title, journal citation, publication date, and public source; do not imply publication unless verified. |
| UNCTAD internship in Economic Affairs / Technology and Logistics, related to ASYCUDA and customs data. | A1, A2, and the applicant's supplied first-person narrative in `Pasted-Okay...txt`. | First-person account supports a lead; exact title, dates, responsibilities, and outcome are not documented by a CV/reference. | Confirm official role and dates; describe the work at the level personally performed. Do not claim responsibility for supervising systems unless accurate. |
| Leads ATLAS, an AI-governance symposium; prior draft says 200+ delegates. | `web/about.html` says “leads ATLAS”; A1 claims “200+ delegates.” | Role appears in project copy; attendance figure has no supporting source in A4. | Confirm formal role, organization, event status/date, actual attendance basis, and whether “200+” is documented. |
| ALX Ventures Founder Academy and Accelerator Programme alumnus. | A2 and A3 refer to the program/course. | No certificate, completion record, or dates found. | Confirm attendance and completion status; distinguish Academy from Accelerator and from ongoing coursework. |
| Locsafe / “Loxate” supply-chain/logistics venture using smart legal contracts and IoT. | A2 uses “Loxate”; A2 also describes trying the concept; A2's master brief uses “Locsafe.” | Name and role conflict; project stage is not established. | Confirm spelling, co-founder/team role, dates, shipped work, and whether it remained a concept. Do not imply deployment, customers, or trade-finance results. |
| Legal practice at H.M. Mudeizi & Co. Advocates; marketing/BT partnership; HSF events. | A2. | Assertions in supplied brief; no CV or primary record in archive. | Confirm employer/event names, dates, responsibilities, and whether each belongs among the 2–3 strongest examples. |
| Founded East African Society; ELSA Vice-President of Academic Activities; UNICEF Society involvement. | A2. | Assertions in supplied brief; no primary records in archive. | Confirm titles, dates, scope, and evidence. Do not claim signatory totals without a record. |
| Repatriation petition gathered 35 signatures; more than 2,500 files later returned to Kenya in December 2024. | A2. | Assertions in supplied brief; no petition or independent reporting source in the archive. | Verify petition count and public evidence. Do not imply that the petition caused the later transfer without evidence. |
| 3–5 years of relevant professional experience. | A1. | Uncalculated assertion; dates unavailable. | Recalculate from a dated CV using the form's definition; select the correct range yourself. |
| Technical expertise / implementation role in Nxus. | Current code and project documentation show a functioning project; A1 also describes prior code. | The repository shows artifacts, not who personally authored each part or proficiency level. | Describe only skills personally used and the applicant's actual contribution; be clear about any AI, collaborator, or external assistance. |
| End-of-fellowship role, future path, motivation, other support, referral, and prior Mozilla engagement. | A1 contains unverified draft assertions or suggestions; O5 asks these directly. | These are applicant-specific declarations, not established project facts. | Answer from personal records and intent; do not reuse the archive's guesses about funding, applications, or referral. |

## Eligibility, fit, and public benefit

| Question | Official evidence | What is established | Applicant confirmation required |
|---|---|---|---|
| Can an individual based outside the United States apply? | O2 FAQ says U.S. citizenship, permanent residency, and independent U.S. work authorization are not required. O4 says individuals may apply for charitable projects. | Kenya is not excluded by the published requirement for U.S. citizenship or work authorization. | This does **not** establish that this applicant can legally receive and retain the stipend/grant in Kenya or enter the grant agreement. Check banking, local tax/legal position, and whether the live portal accepts the location. |
| Does Track II require the Track I host geography? | O1/O2 distinguish Track I host eligibility from Track II independent work. O5 shows Track I-specific geographic eligibility. | The host/time-zone question is conditional on Track I; it is not shown as a Track II criterion. | Select Track II only if that is the applicant's choice. The live form also shows an unexplained location-funding hard-stop message; if triggered for Kenya, ask Mozilla rather than guessing. |
| Can this project serve a charitable purpose? | O4 says open-source licensing alone is not enough; benefit must flow outward to the public, not primarily to applicant/shareholders. O3 says commercial-connected work can be eligible if outputs are independently usable, openly available, and do not depend on buying the product. | The current simulator is designed as a free/open research artifact; code and materials are openly licensed. | Applicant must make a genuine public-benefit commitment that is distinct from commercial gain, explain who outside the venture benefits, and ensure promised outputs remain independently usable. A Yes/No declaration is theirs alone. |
| Is “Wildcard” plausible? | O1/O2 include Wildcards and evaluate agency, commons, and economic conditions. | The proposed work connects ecological carrying capacity to a monetary reference and simulated product/service exchange; the current tool is a synthetic resource model, not live currency or environmental measurement. | Explain why the issue spans existing categories and identify the concrete synthetic prototype. Avoid a novelty claim without research. |
| Is availability known? | O1/O2 specify a 12-month program starting 1 June 2027, with key gatherings/travel; O3 says full-time dedication is not required but project and participation expectations must be met. | Program dates and participation requirements are published. | Applicant must confirm personal availability and feasibility alongside work/study, travel, and other commitments. |

## AI-use disclosure evidence

The official policy allows supportive use (for example, brainstorming, language clarity, and translation) but says submitted text must reflect the applicant's original work, ideas, and voice. The live form asks whether AI was used and provides a 50-word follow-up.

- A1 records use of DeepSeek to organize existing notes, check requirements and limits, improve clarity, and help structure technical documentation.
- This review used an AI assistant to reconcile project evidence and official form fields, identify conflicts, and prepare an outline and short starters.
- No final personal answers were submitted. The applicant must write or substantially rewrite them, check every factual claim, and disclose all AI assistance accurately. Do not claim the application was rewritten by the applicant until that has happened.
