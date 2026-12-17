"""Write the new Field primary pages and the governance redirect.

This runs after the legacy generators (scripts/build_lens.py and
scripts/build_site.py) and after scripts/fieldify.py. It overwrites the primary
pages with the new narrative and adds the research and stakeholder-right pages.
"""
from __future__ import annotations

from pathlib import Path

from site_chrome import page

ROOT = Path(__file__).resolve().parents[1]
WEB = ROOT / "web"

COMPASS_WALLPAPER = """<svg class="field-wallpaper" viewBox="0 0 760 760" aria-hidden="true" focusable="false">
  <circle cx="380" cy="380" r="310" fill="none" stroke="currentColor" stroke-width="1"/>
  <circle cx="380" cy="380" r="245" fill="none" stroke="currentColor" stroke-width=".8"/>
  <circle cx="380" cy="380" r="170" fill="none" stroke="currentColor" stroke-width=".8"/>
  <path d="M380 24V736M24 380H736" stroke="currentColor" stroke-width="1"/>
  <path d="M128 128L632 632M632 128L128 632" stroke="currentColor" stroke-width=".7" opacity=".65"/>
  <path d="M380 380L380 70M380 380L380 690M380 380L70 380M380 380L690 380" stroke="currentColor" stroke-width="1.4"/>
  <g fill="currentColor" opacity=".85">
    <circle cx="380" cy="70" r="4"/><circle cx="380" cy="690" r="4"/><circle cx="70" cy="380" r="4"/><circle cx="690" cy="380" r="4"/>
  </g>
  <g stroke="currentColor" stroke-width="1" opacity=".7">
    <path d="M380 315v-30M380 445v30M315 380h-30M445 380h30"/>
    <path d="M380 210l16 25-16 25-16-25zM380 500l16 25-16 25-16-25z"/>
  </g>
</svg>"""


def home_body() -> str:
    return f"""
<section class="field-hero">
  {COMPASS_WALLPAPER}
  <div class="wrap">
    <div class="field-hero__grid">
      <div>
        <p class="eyebrow">Economic intelligence · Nairobi, Kenya</p>
        <h1>The field is part of the <em>price.</em></h1>
        <p class="lede">nxus develops economic intelligence for the conditions behind products, beginning in East Africa. We make evidence usable, assessment transparent and economic relationships legible.</p>
        <div class="hero__actions">
          <a class="btn" href="explore.html">Explore the evidence</a>
          <a class="btn btn--ghost" href="for-business.html">For business</a>
        </div>
        <p class="hero__note">Current demonstrator: evidence and comparison for three illustrative product profiles, with sourced public indicators and explicit gaps. Assessment, product-level valuation, the interactive record and the stakeholder-right framework are in development or proposed.</p>
      </div>
      <aside class="field-side-note">
        <span>Field note 01</span>
        <strong>The first application is coffee.</strong>
        <p>The current demonstrator includes an illustrative Ethiopian coffee profile. The first field pilot is planned in Kenya, with the stakeholders who make a product record credible.</p>
      </aside>
    </div>
  </div>
</section>

<div class="wrap">
  <figure class="field-plate">
    <img src="assets/field-plate.svg" alt="Original illustration of terraced fields, trees and a long horizon in an East African coffee landscape." width="1400" height="540" loading="lazy">
    <figcaption><span>Original illustration. No photograph, farm or supplier is depicted.</span><span>The Field · nxus</span></figcaption>
  </figure>
</div>

<section class="section" aria-labelledby="compass-title">
  <div class="wrap">
    <p class="field-kicker">The Compass</p>
    <h2 class="section-title" id="compass-title">Four bearings. One connected system.</h2>
    <p class="section-intro">The Compass is nxus's analytical architecture. It connects the origin of value, the assessment of evidence, the navigation of economic significance and the exchange through which value circulates.</p>
    <div class="field-route">
      <div class="field-route__item">
        <div class="num"><span>01</span><span>South</span></div>
        <h3>Source</h3>
        <p>Origins, productive conditions and evidence: land, water, materials, labour and the systems that make production possible.</p>
      </div>
      <div class="field-route__item">
        <div class="num"><span>02</span><span>West</span></div>
        <h3>Weigh</h3>
        <p>Interpretation, comparison and uncertainty. Assessment, not monetary valuation.</p>
      </div>
      <div class="field-route__item">
        <div class="num"><span>03</span><span>North</span></div>
        <h3>Navigate</h3>
        <p>Economic significance under stated assumptions: constraints, models, scenarios and shadow prices.</p>
      </div>
      <div class="field-route__item">
        <div class="num"><span>04</span><span>East</span></div>
        <h3>Exchange</h3>
        <p>Trade, finance, rights, participation and the circulation of value.</p>
      </div>
    </div>
    <p class="small" style="margin-top:1.5rem"><a href="platform.html">Explore the platform</a> · <a href="experience.html">Open the system explorer</a> · <a href="coffee-record.html">Open the coffee record</a></p>
  </div>
</section>

<section class="field-participation" aria-labelledby="participation-title">
  <div class="wrap">
    <p class="field-kicker">A public-benefit business</p>
    <h2 id="participation-title">The people who create the value should share in it.</h2>
    <div class="field-two" style="margin-top:2.2rem">
      <div>
        <p>nxus is designed as a public-benefit business. Its commercial model and public purpose are connected: nxus earns by making the conditions behind products legible, and the people who make that intelligence credible are intended to share in the value it creates.</p>
      </div>
      <div>
        <p>Stakeholder rights are a core component of this model and a distinguishing part of our proposition. They establish a defined basis for participation: who qualifies, what they contribute, what they may receive and how decisions are governed.</p>
        <p>The framework is in development; no right is currently issued.</p>
        <div class="field-actions"><a class="btn" href="stakeholder-rights.html">Read the proposition</a></div>
      </div>
    </div>
  </div>
</section>

<section class="section" aria-labelledby="business-title">
  <div class="wrap">
    <div class="field-two">
      <div>
        <p class="field-kicker">For business</p>
        <h2 class="section-title" id="business-title">Economic intelligence for the decisions that follow the price.</h2>
        <p class="section-intro">nxus supports sourcing, reporting and finance decisions with structured evidence and transparent assessment. The first commercial engagement is a focused Kenyan coffee pilot.</p>
        <p><a class="btn" href="for-business.html">Explore the business proposition</a></p>
      </div>
      <div class="field-stack">
        <div><h3>Sourcing and supplier context</h3><p>Establish what can be known about origin, production conditions, resource dependencies and the evidence behind a supplier or product line.</p></div>
        <div><h3>Assessment and reporting</h3><p>Compare like with like where the basis is shared, with criteria, method and uncertainty visible. Present the record your team can defend.</p></div>
        <div><h3>Finance and risk</h3><p>Give lenders, insurers and decision-makers a clearer account of the ecological and productive conditions behind production.</p></div>
      </div>
    </div>
  </div>
</section>

<section class="section section--tint" aria-labelledby="research-title">
  <div class="wrap">
    <div class="field-two">
      <div>
        <p class="field-kicker">Research</p>
        <h2 class="section-title" id="research-title">The questions behind the platform.</h2>
        <p class="section-intro">nxus combines a commercial product with a public research programme. The work examines how evidence, assessment, valuation and exchange can become more credible, contestable and participatory.</p>
        <p><a class="btn btn--ghost" href="research.html">Explore the research programme</a></p>
      </div>
      <div class="field-stack">
        <div><h3>Reconsidering Value</h3><p>A public treatise on economic information, assessment, modeling and participation in exchange.</p><p><a href="reconsidering-value.html">Read the treatise</a></p></div>
        <div><h3>Stakeholder rights</h3><p>A core component of the business model and a distinguishing part of the proposition.</p><p><a href="stakeholder-rights.html">Read the proposition</a></p></div>
        <div><h3>East Africa as the starting context</h3><p>Kenya first, the EAC next, with AfCFTA as the longer horizon. The first pilot is planned in Kenya.</p></div>
      </div>
    </div>
  </div>
</section>
"""


def platform_body() -> str:
    return """
<header class="page-head">
  <div class="wrap">
    <p class="eyebrow">Platform</p>
    <h1>Four bearings. One connected system.</h1>
    <p class="lede">The Compass is the analytical architecture behind nxus. It connects origins and evidence, assessment, economic significance and exchange. The four bearings inform one another; they are not a mandatory sequence.</p>
  </div>
</header>

<section class="section" aria-labelledby="bearings">
  <div class="wrap">
    <p class="field-kicker" id="bearings">The four bearings</p>
    <div class="field-two" style="padding:1.5rem 0;border-top:1px solid var(--field-rule)">
      <div><p class="field-kicker">01 · South</p><h2>Source</h2></div>
      <div><p>Source establishes the origins and conditions of economic activity: land, water, materials, labour, infrastructure and the evidence that describes them. It asks who contributed, what was contributed, where, and what can be known about it.</p><p class="small"><strong>Central question.</strong> Where does economic activity originate, and what can we know about its foundations?</p></div>
    </div>
    <div class="field-two" style="padding:1.5rem 0;border-top:1px solid var(--field-rule)">
      <div><p class="field-kicker">02 · West</p><h2>Weigh</h2></div>
      <div><p>Weigh interprets the evidence. It establishes criteria, assesses comparability, records uncertainty and shows where an observation cannot support a conclusion. It produces assessment; it is not monetary valuation.</p><p class="small"><strong>Central question.</strong> How should we interpret and assess what we know?</p></div>
    </div>
    <div class="field-two" style="padding:1.5rem 0;border-top:1px solid var(--field-rule)">
      <div><p class="field-kicker">03 · North</p><h2>Navigate</h2></div>
      <div><p>Navigate examines economic significance under stated assumptions: constraints, models, scenarios and shadow prices. A model is a representation under assumptions; it is not a price or an entitlement.</p><p class="small"><strong>Central question.</strong> How can we navigate the economic significance of the conditions behind products?</p></div>
    </div>
    <div class="field-two" style="padding:1.5rem 0;border-top:1px solid var(--field-rule);border-bottom:1px solid var(--field-rule)">
      <div><p class="field-kicker">04 · East</p><h2>Exchange</h2></div>
      <div><p>Exchange addresses how value circulates: trade, finance, rights, governance, participation and the distribution of benefits. It is where the stakeholder-right proposition is being designed.</p><p class="small"><strong>Central question.</strong> How does economic value circulate, and how do people participate in its creation and distribution?</p></div>
    </div>
  </div>
</section>

<section class="section section--tint" aria-labelledby="working">
  <div class="wrap">
    <p class="field-kicker">Working architecture</p>
    <h2 class="section-title" id="working">The bearings are connected, not a ladder.</h2>
    <div class="field-two" style="margin-top:1.5rem">
      <div>
        <p>Evidence changes assessment. Assessment changes the questions put to a model. Exchange generates new records, obligations and points of contestation that return to Source. The architecture is iterative, and the relationships between the bearings remain part of the research.</p>
      </div>
      <div>
        <ul class="clean-list">
          <li><strong>Source</strong> supplies the record of conditions and contributions.</li>
          <li><strong>Weigh</strong> assesses what the record can support.</li>
          <li><strong>Navigate</strong> explores economic significance under assumptions.</li>
          <li><strong>Exchange</strong> concerns circulation, rights and participation.</li>
        </ul>
      </div>
    </div>
  </div>
</section>

<section class="section" aria-labelledby="status">
  <div class="wrap">
    <p class="field-kicker">Current position</p>
    <h2 class="section-title" id="status">What exists, and what is being built.</h2>
    <div class="field-table-wrap">
      <table class="field-table">
        <caption class="visually-hidden">Current capability and development status</caption>
        <thead><tr><th scope="col">Capability</th><th scope="col">Status</th><th scope="col">Position</th></tr></thead>
        <tbody>
          <tr><td>Evidence and comparison</td><td>Current demonstrator</td><td>Three illustrative product profiles with sourced national indicators, explicit gaps and comparability rules.</td></tr>
          <tr><td>Economic system explorer</td><td>Working prototype</td><td>An interactive map of six stages for coffee, cotton and cocoa, with illustrative profiles and evidence limits.</td></tr>
          <tr><td>Interactive coffee record</td><td>Working prototype</td><td>A stage and condition map, an evidence inspector, an illustrative teaching model and a participant view.</td></tr>
          <tr><td>Assessment</td><td>In development</td><td>Assessment questions and evidence limits are being designed; no score is published.</td></tr>
          <tr><td>Product-level valuation</td><td>Research</td><td>The synthetic value simulator is separate; no product has been valued.</td></tr>
          <tr><td>Stakeholder rights</td><td>Research and development</td><td>The framework is being designed; no right is currently issued.</td></tr>
        </tbody>
      </table>
    </div>
    <p class="small" style="margin-top:1rem">The first field pilot is planned in Kenya. The current product profiles are illustrative and do not represent an operating customer, supplier or partnership.</p>
    <p><a class="btn" href="explore.html">Explore the evidence</a> <a class="btn btn--ghost" href="experience.html">Open the system explorer</a> <a class="btn btn--ghost" href="coffee-record.html">Open the coffee record</a> <a class="btn btn--ghost" href="research.html">Research</a></p>
  </div>
</section>
"""


def business_body() -> str:
    return """
<header class="page-head">
  <div class="wrap">
    <p class="eyebrow">For business</p>
    <h1>Economic intelligence for the decisions that follow the price.</h1>
    <p class="lede">nxus provides structured evidence and transparent assessment for sourcing, reporting and finance decisions. The first commercial engagement is a focused Kenyan coffee pilot.</p>
  </div>
</header>

<section class="section" aria-labelledby="use">
  <div class="wrap">
    <p class="field-kicker" id="use">What the record supports</p>
    <h2 class="section-title">Understand the conditions behind what you source, finance or describe.</h2>
    <div class="field-three" style="margin-top:1.6rem">
      <div><h3>Sourcing and supplier context</h3><p>Establish what can be known about origin, production conditions, resource dependencies and the evidence behind a product line or supplier.</p></div>
      <div><h3>Assessment and reporting</h3><p>Compare products and suppliers only where the basis is shared. Criteria, evidence status, method and uncertainty remain visible.</p></div>
      <div><h3>Finance and risk</h3><p>Give lenders, insurers and commercial teams a clearer account of the ecological and productive conditions behind production.</p></div>
    </div>
  </div>
</section>

<section class="section section--tint" aria-labelledby="proposition">
  <div class="wrap">
    <div class="field-two">
      <div>
        <p class="field-kicker">Our proposition</p>
        <h2 class="section-title" id="proposition">The evidence is only as credible as the participation behind it.</h2>
      </div>
      <div>
        <p>nxus is being designed as a public-benefit business. Its commercial model and public purpose are connected: nxus earns by making the conditions behind products legible, and the people who make that intelligence credible are intended to share in the value it creates.</p>
        <p>Stakeholder rights are a core component of this model and a distinguishing part of our offer. They give producers, supply-chain participants, customers and research contributors a defined basis for participation rather than leaving their contribution to discretionary arrangements.</p>
        <p><a class="btn btn--ghost" href="stakeholder-rights.html">Read the stakeholder-rights proposition</a></p>
      </div>
    </div>
  </div>
</section>

<section class="section" aria-labelledby="pilot">
  <div class="wrap">
    <p class="field-kicker" id="pilot">First engagement</p>
    <h2 class="section-title">A focused 90-day Kenyan coffee pilot.</h2>
    <div class="field-two" style="margin-top:1.4rem">
      <div>
        <p>The first pilot is being designed around one Kenyan coffee cooperative or exporter, one product line and one commercial decision, with a Kenyan buyer or lender. The evidence scope starts with what the producer and the counterparty need to decide.</p>
        <p>Where an EU-bound buyer requires it, the pilot includes the relevant due-diligence fields: plot or plot-group geolocation, land-use change against the 31 December 2020 cut-off, legality and chain of custody. Those fields are added only for the relevant transaction; they are not the default framework for every pilot.</p>
      </div>
      <div>
        <h3>What you hold on day 90</h3>
        <ul class="tick-list">
          <li>A scoped evidence record for one product line and region, with source, status and gaps.</li>
          <li>A production-context assessment where the data supports it.</li>
          <li>A product dossier and prototype evidence page.</li>
          <li>A written statement of what has not been verified and does not constitute certification.</li>
          <li>A route to challenge the record through the published contestability process.</li>
        </ul>
      </div>
    </div>
    <div class="field-callout"><strong>Current position.</strong> The pilot is not yet underway. nxus is seeking a Kenyan coffee cooperative or exporter, a Kenyan buyer or lender, and cooperatives for consultation on the stakeholder-right framework. No customers, pilots or partnerships are claimed.</div>
    <p><a class="btn" href="contact.html">Discuss a pilot</a></p>
  </div>
</section>

<section class="section section--tint" aria-labelledby="boundaries">
  <div class="wrap narrow">
    <p class="field-kicker" id="boundaries">Boundaries</p>
    <h2 class="section-title">Evidence infrastructure, not a certification body.</h2>
    <p>nxus structures evidence and assessment. It does not perform audits, issue legal opinions, certify products or replace a buyer's due diligence. Independent assurance and legal review are separate functions and would be secured with appropriate partners before any such claim is made.</p>
    <p class="small">The current demonstrator covers evidence and comparison. Product-level measurement, assessment scoring, valuation and stakeholder rights are in development or proposed unless stated otherwise.</p>
  </div>
</section>
"""


def employment_disclaimer() -> str:
    return ""


def stakeholder_rights_body() -> str:
    return """
<header class="page-head">
  <div class="wrap">
    <p class="eyebrow">Research · Exchange · Core component of the business</p>
    <h1>The people who create the value should share in it.</h1>
    <p class="lede">nxus is designing a stakeholder right as a core part of its business model: a defined basis through which qualifying contributors can participate in the value created by the platform.</p>
  </div>
</header>

<section class="section">
  <div class="wrap narrow field-article">
    <p class="field-callout"><strong>Status.</strong> The framework is in development. No right is currently issued or offered.</p>

    <h2>A public-benefit business with a commercial model built on participation.</h2>
    <p>nxus is designed as a public-benefit business. Its commercial model and public purpose are connected: nxus earns by making the conditions behind products legible, and the people who make that intelligence credible are intended to share in the value it creates.</p>
    <p>Stakeholder rights are a core component of this model and a distinguishing part of our proposition. They establish a defined basis for participation: who qualifies, what they contribute, what they may receive and how decisions are governed. This is not a peripheral commitment or a loyalty scheme. It is how nxus intends to build an economic intelligence business whose value grows with the stakeholders who make its evidence credible.</p>

    <h2>Why this is core to the business</h2>
    <div class="field-stack">
      <div><h3>Better evidence</h3><p>The people closest to production hold knowledge that public data cannot supply. A defined right gives contributors a reason to provide, correct and defend the record.</p></div>
      <div><h3>Trust and participation</h3><p>Buyers, lenders and institutions need to know how a record was made and who stands behind it. Participation makes the intelligence more credible and more durable.</p></div>
      <div><h3>A distinctive commercial position</h3><p>nxus is not designed as another data vendor. Its proposition is an economic intelligence business in which the people who create the value have a defined role in it.</p></div>
      <div><h3>Public benefit</h3><p>Better information improves decisions across the supply chain. A defined right gives the people who contribute a clearer route to participate in the value created through East African production.</p></div>
    </div>

    <h2>What the right could include</h2>
    <p>The research separates four dimensions. They need not be combined into a single right, and the precise form is still being designed.</p>
    <ul>
      <li><strong>Recognition</strong> of qualifying contribution, with a defined consequence rather than a symbolic badge.</li>
      <li><strong>Access</strong> to specified services, intelligence or capabilities.</li>
      <li><strong>Governance voice</strong> in decisions concerning the operation or evolution of the framework.</li>
      <li><strong>Participation in value</strong> through a defined mechanism, where the legal and economic analysis supports one.</li>
    </ul>

    <h2>Governance and integrity</h2>
    <p>The framework is intended to be transparent in eligibility and terms, auditable in its records and open to challenge. Participation must not distort the evidence, assessment or valuation that nxus publishes. The right is also being designed to avoid reproducing existing inequalities through its own eligibility or allocation rules.</p>
    <p>Any right would be owed by nxus itself. It would not automatically confer equity, ownership of a product, a claim on another business's assets or a guaranteed return. The legal and economic character is being developed with counsel and relevant advisers.</p>

    <details class="field-details">
      <summary>Design framework: stakeholder classes and rights</summary>
      <p class="small">This is research material, not an offer or a legal classification. No class has an automatic entitlement.</p>
      <div class="field-table-wrap">
        <table class="field-table">
          <caption class="visually-hidden">Preliminary stakeholder classes</caption>
          <thead><tr><th scope="col">Class</th><th scope="col">Contribution</th><th scope="col">Status</th></tr></thead>
          <tbody>
            <tr><td>Producers and primary contributors</td><td>Land, labour, materials, production knowledge and potentially consented data.</td><td>Research; eligibility and evidence standards under design.</td></tr>
            <tr><td>Supply-chain participants</td><td>Processing, logistics, aggregation, infrastructure and trade access.</td><td>Research; scope and auditability under design.</td></tr>
            <tr><td>Commercial customers</td><td>Purchase or use of nxus services, decision data and feedback.</td><td>Research; relationship between payment and rights under design.</td></tr>
            <tr><td>Consumers and end users</td><td>Purchasing activity, feedback and engagement with product information.</td><td>Research; scope remains open.</td></tr>
            <tr><td>Research and institutional participants</td><td>Knowledge, infrastructure, data, review or other contributions.</td><td>Research; contribution agreements and conflict disclosure required.</td></tr>
          </tbody>
        </table>
      </div>
      <p class="small"></p>
    </details>

    <h2>Current position</h2>
    <p>The framework is at the research and development stage. Its economic foundation, legal character, eligibility rules, governance and technical representation are unresolved. The legal and economic analysis will be completed before any operational version is offered. No token, currency, payment rail or guaranteed benefit is proposed.</p>

    <h2>Contestability</h2>
    <p>nxus is committed to a published route through which any evidence record or assessment can be challenged. The route will be available before any assessment is published. It is part of the same commitment to participation: the people who contribute to a record should be able to question how it is used.</p>
  </div>
</section>
"""


def research_body() -> str:
    return """
<header class="page-head">
  <div class="wrap">
    <p class="eyebrow">Research programme · In development</p>
    <h1>From economic information to <em>participation in exchange.</em></h1>
    <p class="lede">nxus is developing a research framework to examine how information about production and ecological conditions can become credible assessments, inform economic decisions and support more meaningful participation in the value created through exchange.</p>
    <div class="field-meta"><span>Research direction</span><span>Not an operational product</span><span>East African starting point</span></div>
  </div>
</header>

<section class="section" aria-labelledby="questions-title">
  <div class="wrap">
    <p class="field-kicker">Research questions</p>
    <h2 class="section-title" id="questions-title">Questions under investigation.</h2>
    <div class="field-four">
      <div><p class="field-kicker">01 / Source</p><h3>What makes production possible?</h3><p>Resources, land, labour, knowledge, infrastructure, institutions and the relationships connecting them.</p></div>
      <div><p class="field-kicker">02 / Weigh</p><h3>What can the evidence support?</h3><p>Provenance, scope, comparability, uncertainty and the authority to assess competing claims.</p></div>
      <div><p class="field-kicker">03 / Navigate</p><h3>What is recognised economically?</h3><p>Prices, costs, scarcity, productive capacity and forms of value not fully represented in exchange prices.</p></div>
      <div><p class="field-kicker">04 / Exchange</p><h3>Who can influence and benefit?</h3><p>Rights, obligations, ownership, governance, allocation and the distribution of benefits and risks.</p></div>
    </div>
  </div>
</section>

<section class="section section--tint" aria-labelledby="architecture-title">
  <div class="wrap">
    <div class="field-two">
      <div>
        <p class="field-kicker">A question, not a settled architecture</p>
        <h2 class="section-title" id="architecture-title">These relationships may be cyclical, overlapping and institutionally shaped.</h2>
      </div>
      <div>
        <p>The current platform separates Source, Weigh, Navigate and Exchange as useful working functions. Research will test whether these are the right concepts, how information moves between them, and where feedback, contestability and governance belong.</p>
      </div>
    </div>
  </div>
</section>

<section class="section" aria-labelledby="themes-title">
  <div class="wrap">
    <p class="field-kicker">Research themes</p>
    <h2 class="section-title" id="themes-title">Distinctive research themes.</h2>
    <div class="field-four">
      <div><p class="field-kicker">Production</p><h3>Ecological and productive foundations</h3><p>Natural capital, resource constraints, agricultural systems, resilience and supply-chain conditions.</p></div>
      <div><p class="field-kicker">Information</p><h3>Evidence and computational models</h3><p>Data provenance, classification, measurement, uncertainty, assessment and model accountability.</p></div>
      <div><p class="field-kicker">Institutions</p><h3>Rights and economic participation</h3><p>Contracts, smart legal agreements, stakeholder rights, institutional obligations and governance.</p></div>
      <div><p class="field-kicker">Exchange</p><h3>Value and distribution</h3><p>Valuation, pricing, allocation, ownership, bargaining power and regional and global trade infrastructure.</p></div>
    </div>
  </div>
</section>

<section class="section section--tint" aria-labelledby="outputs-title">
  <div class="wrap">
    <div class="field-two">
      <div>
        <p class="field-kicker">Public research</p>
        <h2 class="section-title" id="outputs-title">Work in public.</h2>
        <p class="section-intro">The research programme is published where possible. The full treatise and the stakeholder-rights proposition are available alongside the regional and methodological record.</p>
      </div>
      <div class="field-stack">
        <div>
          <p class="field-kicker">Public treatise · Draft 1</p>
          <h3>Reconsidering Value</h3>
          <p>From economic information to participation in exchange. The treatise sets out the wider argument behind nxus and is reproduced in full.</p>
          <p><a href="reconsidering-value.html">Read the treatise</a></p>
        </div>
        <div>
          <p class="field-kicker">Core business proposition</p>
          <h3>Stakeholder rights</h3>
          <p>A defined basis for qualifying contributors to participate in the value created by the platform. The framework is a core component of the business model and is being designed with legal and economic input.</p>
          <p><a href="stakeholder-rights.html">Read the proposition</a></p>
        </div>
        <div>
          <p class="field-kicker">Regional context</p>
          <h3>East Africa</h3>
          <p>Kenya first, the EAC next, with AfCFTA as the longer horizon. The research and pilot design treat the region's legal, data and institutional environments as the starting point.</p>
          <p><a href="https://github.com/KiruthuR/nxus/blob/main/docs/east-africa-context.md" rel="noopener noreferrer">Read the East Africa context</a></p>
        </div>
        <div>
          <p class="field-kicker">Method</p>
          <h3>Evidence before conclusion</h3>
          <p>The methodology records the source, scope, period, method and limitations of every observation. The distinction between established practice, documented evidence and nxus propositions is maintained.</p>
          <p><a href="methodology.html">Read the methodology</a></p>
        </div>
      </div>
    </div>
    <p class="field-page-note" style="margin-top:2rem">The research programme is part of a venture in development. It does not represent an operating product, a legal conclusion or a guarantee of any outcome.</p>
  </div>
</section>

<section class="field-participation" aria-labelledby="practice-title">
  <div class="wrap">
    <p class="field-kicker">Research in service of a product</p>
    <h2 id="practice-title">The immediate task remains practical.</h2>
    <div class="field-two" style="margin-top:1.8rem">
      <div>
        <p>Build a product that helps a business understand the conditions behind its goods, then test whether that information is useful enough to pay for. The research should strengthen that product and guide its responsible evolution.</p>
        <div class="field-actions"><a class="btn" href="for-business.html">Explore the business proposition</a></div>
      </div>
      <div>
        <p class="field-note" style="color:var(--field-band-ink);opacity:.72">Longer-term question</p>
        <h3 style="color:var(--field-band-ink);font-family:var(--font-display);font-size:1.7rem;font-weight:400;margin:.3rem 0 .6rem">Stakeholder rights</h3>
        <p>nxus is exploring whether participation in an economic intelligence infrastructure could create defined rights owed by the infrastructure provider itself. No right, token, financial product or holder obligation is currently issued. The legal and economic mechanics remain unresolved.</p>
        <div class="field-actions"><a class="btn" href="stakeholder-rights.html">Read the proposition</a></div>
      </div>
    </div>
  </div>
</section>
"""


def governance_redirect() -> str:
    return """<!doctype html>
<html lang="en-GB">
<head>
  <meta charset="utf-8">
  <title>Stakeholder rights — nxus</title>
  <meta name="robots" content="noindex">
  <meta http-equiv="refresh" content="0; url=stakeholder-rights.html">
  <link rel="canonical" href="stakeholder-rights.html">
</head>
<body>
  <p>This page has moved to <a href="stakeholder-rights.html">Stakeholder rights</a>.</p>
</body>
</html>
"""


def main() -> int:
    pages = {
        "index.html": ("nxus — economic intelligence for East African value chains", "nxus develops economic intelligence for the conditions behind products, beginning in East Africa. A public-benefit business designed around participation in the value it creates.", "home", home_body()),
        "platform.html": ("Platform — nxus", "The nxus Compass: Source, Weigh, Navigate and Exchange as a connected analytical architecture for economic intelligence.", "platform", platform_body()),
        "for-business.html": ("For business — nxus", "Structured evidence and transparent assessment for sourcing, reporting and finance decisions, beginning with a focused Kenyan coffee pilot.", "business", business_body()),
        "stakeholder-rights.html": ("Stakeholder rights — nxus", "nxus is designing a stakeholder right as a core component of its business model and public-benefit proposition.", "rights", stakeholder_rights_body()),
        "research.html": ("Research framework — nxus", "The research programme behind nxus: questions, themes, stakeholder rights, East Africa context, the public treatise and methodology.", "research", research_body()),
    }
    for name, (title, description, active, body) in pages.items():
        (WEB / name).write_text(page(title, description, active, body), encoding="utf-8")
        print("wrote web/" + name)
    (WEB / "governance.html").write_text(governance_redirect(), encoding="utf-8")
    print("wrote web/governance.html (redirect)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
