# Data governance and ownership

Data governance here is a design constraint, not a compliance annex. A project that asks producers
to make the condition of their land legible must answer, before it asks, who controls the record
and what they get from it.

## Principles

**1. The producer holds the record.**
The default holder of a claim is the actor that generated the contribution. The claim schema
carries issuer, validator, provenance hash, validity period and holder restrictions. Sharing is a
grant, not a default.

**2. Consent is scoped, not blanket.**
Information is shared for a stated purpose, with a stated counterparty, for a stated period. "Share
my farm data with the project" is not a consent that anyone can meaningfully give. A scope looks
like: *water-use records for the 2026 season, shared with Lender A, for a credit assessment, for 12
months, revocable*.

**3. Portability is the value proposition.**
The commercial argument depends on a producer's record travelling between institutions so they do
not start from zero with every buyer and lender. That also makes portability the hardest thing to
sustain: incumbents benefit from records that do not travel. The design must assume that data
sharing will face commercial resistance and plan for it institutionally, not only technically.

**4. Every constraint has a named authority, and every valuation a contest route.**
A limit is not a natural fact. The model requires an authority, a review cycle and a decision rule
for each objective, constraint and conversion rule. A price set by an authority that cannot be
challenged is an exercise of power wearing the clothes of arithmetic.

**5. Model outputs travel labelled.**
A shadow price is not a measurement. The dashboard carries a permanent banner, and every price is
displayed next to the calculation that produced it. Any export of a number should carry the same
caveat; a number that leaves its caveat behind becomes a fact.

**6. Recognition does not require monetisation.**
The model can issue a claim with a conversion limit of zero — care work, for instance — so that a
contribution can be recognised without being turned into an asset. Non-commodification is
represented structurally, not prohibited in a policy document.

**7. Least intrusive verification.**
Verification should use the least intrusive evidence that works: existing records, sampling,
attestation, aggregate remote sensing. A regime that turns a farm into a monitored site has failed
even if its numbers are good. Specific red lines: no continuous individual location tracking, no
inference about labour conditions from movement data, no sharing of raw data when an aggregate
answer would do.

**8. Open licences, open formats.**
Code is MIT; documentation and data are CC BY 4.0. Exported records should be in open formats with
documented field definitions. A producer's own record should never be trapped in a vendor's
schema.

## Ownership and rights: the position, stated plainly

- **The producer owns the observations taken on their land.** The project's role is to hold,
  verify and transmit them under the producer's instruction, not to acquire them.
- **A claim is a right held by its issuer**, subject to the conversion rules and any contractual
  conditions attached to it. It is not a bearer instrument and carries no cash value until a legal
  instrument says otherwise.
- **The model's code and method are a commons.** Anyone may fork, audit or contest them. The
  contribution this project asks for from a producer is data, and the return is a method they can
  use without permission.
- **The project will not sell raw producer data.** Aggregated, de-identified results may support
  research; individual records are not a product.

## Retention, security, and the minimum viable obligation

Even a prototype should not invent an indefinite retention policy. The intended defaults:

| Question | Default |
|---|---|
| What is retained? | Only the fields the claim requires; raw sensor or imagery data is processed and discarded unless the producer asks otherwise |
| How long? | For the validity period of the claim plus the audit window (proposed: 24 months), then deleted or re-consented |
| Who can read it? | The producer, the named validator, and the counterparties named in the consent scope |
| Where is it held? | Jurisdiction to be decided with the pilot partner; no transfer to a jurisdiction without an adequacy determination |
| How is it protected? | Encryption at rest and in transit; access logged; no analytics, trackers or third-party scripts on any interface |
| How does a producer withdraw? | One action revokes future sharing; claims already issued are not erased but are marked as no longer actively backed |

The prototype stores nothing: it is a static page with no network calls and no storage. The
obligations above are the design requirements for the first system that does store data.

## Unresolved questions

1. **Who is the data controller under Kenyan law, and under the law of whichever jurisdiction a
   buyer sits in?** The project's role — holder, processor, or intermediary — changes the
   obligations. This needs counsel, and is a Q1 item.
2. **Can consent be genuinely informed when the buyer is a monopsonist?** A producer who must share
   data to sell a crop has not freely consented. This is a structural problem, not a design one.
3. **What happens to a claim when a producer withdraws consent?** Revocation and an already-issued
   claim are in tension; the answer is likely contractual and must be negotiated with the first
   pilot partner.
4. **Who is liable for a verification error?** Issuer, validator, or neither. Unresolved.
5. **What aggregation threshold prevents re-identification** in a cooperative of a few dozen farms?
   To be set empirically, not guessed.
6. **How does a producer contest a valuation?** The schema has a field for a contest route; the
   institution that would hear a contest does not exist.

## What the project will not do

- Publish a producer's data without written, scoped consent.
- Present a model output as a measurement or a market price.
- Use continuous individual surveillance as the default verification method.
- Sell or licence raw producer data.
- Claim compliance with a data-protection regime it has not been assessed against.
