# Data governance and rule authority

Data governance is a design constraint, not a statement that Nxus currently holds or processes
real participant data. The public simulator uses only a published synthetic scenario. The
commercial direction is not selected and no commercial system or dataset exists.

## Principles for any future real-data work

### Purpose-specific permission

Before using real records, identify the data source, purpose, authorized users, retention period,
sharing scope, withdrawal or correction route, and applicable legal basis. Permission for one
purpose does not authorize use for a different decision. Records from unrelated domains must not
be merged without an agreed purpose and governance process.

### Keep participants in control

The project should not claim to own a participant's source records or silently make them portable.
Any future system would need to define control, access, correction, export, deletion, retention and
dispute rights with affected participants and legal advice before collecting data.

### Name rule authority and versions

Every limit and allocation rule should state who set it, which version applies, its review date or
cycle, and how affected people can contest it. A label such as “Scenario author” is illustrative
metadata, not a legitimate authority. A calculation does not make its rule neutral.

### Carry status with outputs

Every result should state whether its inputs are synthetic or real, whether they were validated,
and which model and rule versions produced it. A shadow price is a conditional model output, not a
measurement or market price. Reproducibility does not prove source truth.

### Minimize collection and exposure

If a future test uses real records, collect only fields needed for the approved purpose; avoid
credentials and unnecessary identifiers; define access, retention and deletion; and assess
re-identification, fraud and misuse risks before the test. Do not build storage, accounts or
integrations without a specific approved operational need.

### Open formats and licences

The source code is MIT-licensed; documentation and data are CC BY 4.0. Open formats and field
definitions support inspection, but openness does not replace participant consent or privacy
protection.

## Current data status

- The public simulator's digital-service values are synthetic and publicly downloadable.
- No personal data, private points balances, account credentials or production records are used.
- The browser simulator runs locally; it has no account, storage, analytics or network data request.
- The download contains the selected synthetic inputs and model outputs, not a user identity or
  cryptographic claim of truth.
- The separate legacy agricultural example uses synthetic files and is reserved for its video
  explanation; it is not used in the public simulator.

## Unresolved questions before any live use

1. Who would act as data controller, processor or custodian in a named jurisdiction?
2. Which legal, contractual and institutional rules apply to a specific future use?
3. How can permission remain meaningful where one party controls access to a market or service?
4. Who is liable for an incorrect input, rule, calculation or verification?
5. Which records must be retained for audit, and when should they be deleted?
6. What appeal route can challenge an authority, eligibility decision or allocation rule?
7. What security, fraud, access-control and incident-response measures are required for a real
   operator?

These questions are unresolved. The project has no legal opinion, live data-sharing agreement or
production governance institution.

## What the project will not do

- Use real records without purpose-specific permission and a defined governance process.
- Present synthetic model outputs as measurements, market prices, fair allocations or guaranteed
  outcomes.
- Collect credentials, private keys, bank details or unnecessary personal data for the public
  simulator.
- Claim legal compliance or participant rights that have not been assessed and agreed.
