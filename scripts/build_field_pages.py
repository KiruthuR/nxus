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
        <p class="lede">A price tells you what a product costs. It does not show what makes it possible. nxus helps businesses understand the land, water, resources, labour and production systems behind their products, and use that evidence to make better decisions.</p>
        <div class="hero__actions">
          <a class="btn" href="assessment.html">Open the evidence room</a>
          <a class="btn btn--ghost" href="for-business.html">For business</a>
        </div>
      </div>
      <aside class="field-side-note">
        <span>Start with coffee</span>
        <strong>From the field to the decision.</strong>
        <p>Our demonstrator opens three everyday products to their origins, production conditions and evidence.</p>
      </aside>
    </div>
  </div>
</section>

<div class="wrap">
  <figure class="field-plate">
    <img src="assets/field-plate.svg" alt="Original illustration of terraced fields, trees and a long horizon in an East African coffee landscape." width="1400" height="540" loading="lazy">
    <figcaption><span>Original illustration.</span><span>The Field · nxus</span></figcaption>
  </figure>
</div>

<section class="section" aria-labelledby="explore-title">
  <div class="wrap">
    <p class="field-kicker">Explore</p>
    <h2 class="section-title" id="explore-title">See what sits behind the product.</h2>
    <p class="section-intro">Start with three everyday products, or follow the conditions and relationships that connect production to the market.</p>
    <div class="field-three">
      <div><h3>Product library</h3><p>Illustrative profiles for coffee, cotton and cocoa, with sourced regional evidence, clear gaps and comparison.</p><p><a href="explore.html">Browse products</a></p></div>
      <div><h3>System explorer</h3><p>Follow a product through land, production, processing, trade, markets and information.</p><p><a href="experience.html">Open the explorer</a></p></div>
      <div><h3>Coffee record</h3><p>Go deeper into one coffee profile with its conditions, evidence and economic relationships.</p><p><a href="coffee-record.html">Open the record</a></p></div>
    </div>
  </div>
</section>

<section class="section section--tint" aria-labelledby="business-title">
  <div class="wrap">
    <div class="field-two">
      <div>
        <p class="field-kicker">For business</p>
        <h2 class="section-title" id="business-title">Know what you are sourcing.</h2>
        <p class="section-intro">nxus gives sourcing, reporting and finance teams a clearer view of the conditions behind a product, so decisions rest on evidence rather than assumption.</p>
        <p><a class="btn" href="assessment.html">Open the evidence room</a> <a class="btn btn--ghost" href="for-business.html">For business</a></p>
      </div>
      <div class="field-stack">
        <div><h3>Supplier and origin context</h3><p>Understand the ecological and productive conditions behind a product line.</p></div>
        <div><h3>Assessment and reporting</h3><p>Compare like with like and present the basis, method and confidence of the evidence.</p></div>
        <div><h3>Finance and risk</h3><p>Give lenders and insurers a clearer account of the conditions behind production.</p></div>
      </div>
    </div>
  </div>
</section>

<section class="field-participation" aria-labelledby="participation-title">
  <div class="wrap">
    <p class="field-kicker">A public-benefit business</p>
    <h2 id="participation-title">The people who create the value should share in it.</h2>
    <div class="field-two" style="margin-top:2rem">
      <div>
        <p>nxus is designed as a public-benefit business. Its commercial model and public purpose are connected: nxus earns by making the conditions behind products legible, and the people who make that intelligence credible are intended to share in the value it creates.</p>
      </div>
      <div>
        <p>Stakeholder rights are a core component of this model and a distinguishing part of our proposition. They establish a defined basis for participation: who qualifies, what they contribute, what they may receive and how decisions are governed.</p>
        <div class="field-actions"><a class="btn" href="stakeholder-rights.html">Explore our model</a></div>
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
    <h1>Know the conditions behind the product.</h1>
    <p class="lede">nxus connects evidence about origin, production, resources and trade with the decisions a business makes. The Compass is the framework behind that work.</p>
  </div>
</header>

<section class="section" aria-labelledby="bearings">
  <div class="wrap">
    <p class="field-kicker" id="bearings">How nxus works</p>
    <h2 class="section-title">Four connected bearings.</h2>
    <p class="section-intro">Each bearing answers a different question. Together they connect what makes a product possible to how its value is understood and shared.</p>
    <div class="field-route">
      <div class="field-route__item">
        <div class="num"><span>01</span><span>South</span></div>
        <h3>Source</h3>
        <p>See where a product comes from and the conditions behind it.</p>
      </div>
      <div class="field-route__item">
        <div class="num"><span>02</span><span>West</span></div>
        <h3>Weigh</h3>
        <p>Compare evidence with criteria, context and uncertainty visible.</p>
      </div>
      <div class="field-route__item">
        <div class="num"><span>03</span><span>North</span></div>
        <h3>Navigate</h3>
        <p>Understand how constraints and assumptions shape a decision.</p>
      </div>
      <div class="field-route__item">
        <div class="num"><span>04</span><span>East</span></div>
        <h3>Exchange</h3>
        <p>Explore how value, rights and participation flow through a supply chain.</p>
      </div>
    </div>
    <p class="small" style="margin-top:1.5rem"><a href="experience.html">See the system explorer</a> · <a href="methodology.html">How we treat evidence</a></p>
  </div>
</section>

<section class="section section--tint" aria-labelledby="decisions">
  <div class="wrap">
    <div class="field-two">
      <div>
        <p class="field-kicker">Built for decisions</p>
        <h2 class="section-title" id="decisions">Useful from the first supplier conversation.</h2>
        <p class="section-intro">nxus turns scattered evidence about a product into something a commercial team can use with confidence.</p>
        <p><a class="btn" href="for-business.html">Explore the business proposition</a></p>
      </div>
      <div class="field-stack">
        <div><h3>Supplier and origin context</h3><p>Understand the ecological and productive conditions behind a product line.</p></div>
        <div><h3>Reporting and claims</h3><p>Show the evidence, its limits and the method behind a statement.</p></div>
        <div><h3>Finance and risk</h3><p>Give lenders and insurers a clearer account of the conditions behind production.</p></div>
      </div>
    </div>
  </div>
</section>

<section class="section" aria-labelledby="evidence">
  <div class="wrap">
    <p class="field-kicker">See it working</p>
    <h2 class="section-title" id="evidence">Start with the evidence.</h2>
    <div class="field-four">
      <div><h3>Evidence room</h3><p>Work through one Kenyan coffee lot: source, status, gaps and the decision the record can support.</p><p><a href="assessment.html">Open the evidence room</a></p></div>
      <div><h3>Product library</h3><p>Illustrative profiles for coffee, cotton and cocoa with sourced regional evidence and comparison.</p><p><a href="explore.html">Browse products</a></p></div>
      <div><h3>System explorer</h3><p>Follow a product through six stages of its production and exchange system.</p><p><a href="experience.html">Open the explorer</a></p></div>
      <div><h3>Coffee record</h3><p>Go deeper into one coffee profile, its conditions and its economic relationships.</p><p><a href="coffee-record.html">Open the record</a></p></div>
    </div>
  </div>
</section>
"""


def business_body() -> str:
    return """
<header class="page-head">
  <div class="wrap">
    <p class="eyebrow">For business</p>
    <h1>See what sits behind your product.</h1>
    <p class="lede">nxus gives sourcing, reporting and finance teams structured evidence about origin, production conditions and risk, beginning with coffee.</p>
    <p class="field-actions"><a class="btn" href="assessment.html">Open the evidence room</a> <a class="btn btn--ghost" href="contact.html">Discuss a pilot</a></p>
  </div>
</header>

<section class="section" aria-labelledby="use">
  <div class="wrap">
    <p class="field-kicker" id="use">What the record supports</p>
    <h2 class="section-title">Understand the conditions behind what you source, finance or describe.</h2>
    <div class="field-three" style="margin-top:1.6rem">
      <div><h3>Sourcing and supplier context</h3><p>Establish what can be known about origin, production conditions, resource dependencies and the evidence behind a product line or supplier.</p></div>
      <div><h3>Assessment and reporting</h3><p>Compare products and suppliers where the basis is shared. Criteria, evidence status, method and uncertainty remain visible.</p></div>
      <div><h3>Finance and risk</h3><p>Give lenders, insurers and commercial teams a clearer account of the ecological and productive conditions behind production.</p></div>
    </div>
  </div>
</section>

<section class="section section--tint" aria-labelledby="pilot">
  <div class="wrap">
    <p class="field-kicker" id="pilot">First engagement</p>
    <h2 class="section-title">A focused 90-day Kenyan coffee pilot.</h2>
    <div class="field-two" style="margin-top:1.4rem">
      <div>
        <p>Our proposed pilot works with one Kenyan coffee cooperative or exporter, one product line and one commercial decision, alongside a Kenyan buyer or lender.</p>
        <p>The exporting seller commissions the assessment; the buyer or lender defines the decision; producer-level cooperatives and individual producers are not charged for access to their own data.</p>
        <p>Where an EU-bound buyer requires it, the scope includes the relevant due-diligence fields: plot or plot-group geolocation, land-use change against the 31 December 2020 cut-off, legality and chain of custody.</p>
        <p>We are now selecting the first Kenyan coffee partner for this engagement.</p>
      </div>
      <div>
        <h3>What you hold on day 90</h3>
        <ul class="tick-list">
          <li>A scoped evidence record for one product line and region, with source, status and gaps.</li>
          <li>A production-context assessment where the data supports it.</li>
          <li>A working evidence-room record, assessment and decision memo.</li>
          <li>A clear statement of evidence scope and any outstanding gaps.</li>
          <li>A route to challenge the record through the published contestability process.</li>
        </ul>
      </div>
    </div>
    <p style="margin-top:1.4rem"><a class="btn" href="contact.html">Discuss a pilot</a></p>
  </div>
</section>

<section class="section" aria-labelledby="proposition">
  <div class="wrap">
    <div class="field-two">
      <div>
        <p class="field-kicker">Our proposition</p>
        <h2 class="section-title" id="proposition">The evidence is only as credible as the participation behind it.</h2>
      </div>
      <div>
        <p>nxus is being designed as a public-benefit business. Its commercial model and public purpose are connected: nxus earns by making the conditions behind products legible, and the people who make that intelligence credible are intended to share in the value it creates.</p>
        <p>Stakeholder rights are a core component of this model and a distinguishing part of our offer. They give producers, supply-chain participants, customers and research contributors a defined basis for participation.</p>
        <p><a class="btn btn--ghost" href="stakeholder-rights.html">Read our model</a></p>
      </div>
    </div>
    <p class="field-page-note" style="margin-top:2rem">nxus provides evidence and assessment, not certification or legal due diligence. Proposed pilot scope is subject to agreed project terms.</p>
  </div>
</section>
"""


def employment_disclaimer() -> str:
    return ""


def stakeholder_rights_body() -> str:
    return """
<header class="page-head">
  <div class="wrap">
    <p class="eyebrow">A public-benefit business</p>
    <h1>The people who create the value should share in it.</h1>
    <p class="lede">Stakeholder rights are a core part of our model: a defined basis for the people who contribute to an economic record to participate in the value their contribution helps create.</p>
  </div>
</header>

<section class="section">
  <div class="wrap narrow field-article">
    <h2>A commercial model built on participation.</h2>
    <p>nxus is designed as a public-benefit business. Its commercial model and public purpose are connected: nxus earns by making the conditions behind products legible, and the people who make that intelligence credible are intended to share in the value it creates.</p>
    <p>Stakeholder rights are how we intend to make that participation real. They define who qualifies, what they contribute, what they may receive and how decisions are governed.</p>

    <h2>Why rights are central.</h2>
    <div class="field-three">
      <div><h3>Better evidence</h3><p>The people closest to production hold knowledge that public data cannot supply. A defined right gives contributors a reason to provide, correct and defend the record.</p></div>
      <div><h3>Trust</h3><p>Buyers, lenders and institutions need to know how a record was made and who stands behind it. Participation makes the intelligence more credible and more durable.</p></div>
      <div><h3>Shared value</h3><p>nxus is not designed as another data vendor. It is an economic intelligence business in which the people who create the value have a defined role in it.</p></div>
    </div>

    <h2>Designed with integrity.</h2>
    <p>The framework will be transparent in eligibility and terms, auditable in its records and open to challenge. Participation must not distort the evidence or assessment that nxus publishes. Any right would be owed by nxus itself, not by a producer, buyer or other participant.</p>
    <p class="field-page-note">The framework is in development; no right is currently issued.</p>
  </div>
</section>

<section class="field-participation" aria-labelledby="work-with-us">
  <div class="wrap">
    <p class="field-kicker">Work with nxus</p>
    <h2 id="work-with-us">Build the model with us.</h2>
    <div class="field-two" style="margin-top:1.8rem">
      <div>
        <p>We are talking with producers, cooperatives, buyers and institutions about how participation should work in practice.</p>
        <div class="field-actions"><a class="btn" href="contact.html">Start a conversation</a></div>
      </div>
      <div>
        <p>For the wider argument behind the framework, read the <a href="reconsidering-value.html">public treatise</a> or our <a href="research.html">research programme</a>.</p>
      </div>
    </div>
  </div>
</section>
"""


def research_body() -> str:
    return """
<header class="page-head">
  <div class="wrap">
    <p class="eyebrow">Research</p>
    <h1>From economic information to <em>participation in exchange.</em></h1>
    <p class="lede">The research programme examines how evidence about production and ecological conditions can become credible assessments, inform economic decisions and support more meaningful participation in the value created through exchange.</p>
    <div class="field-meta"><span>Research programme</span><span>Public treatise</span><span>East African starting point</span></div>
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
        <div>
          <p class="field-kicker">Economic modelling</p>
          <h3>Navigate</h3>
          <p>Research on how resource constraints and assumptions shape economic significance.</p>
          <p><a href="valuation.html">Read the modelling research</a></p>
        </div>
      </div>
    </div>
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
        <p>nxus is exploring whether participation in an economic intelligence infrastructure could create defined rights owed by the infrastructure provider itself.</p>
        <div class="field-actions"><a class="btn" href="stakeholder-rights.html">Read the proposition</a></div>
      </div>
    </div>
  </div>
</section>
"""


def about_body() -> str:
    return """
<header class="page-head">
  <div class="wrap">
    <p class="eyebrow">About</p>
    <h1>Economic intelligence for the conditions behind products.</h1>
    <p class="lede">nxus is a Nairobi-based venture building open economic intelligence infrastructure for East African production systems.</p>
  </div>
</header>

<section class="section">
  <div class="wrap narrow">
    <p class="field-kicker">Why nxus exists</p>
    <h2 class="section-title">A price records an exchange. It does not describe everything production depends on.</h2>
    <p>Soil, water, labour, knowledge, infrastructure and place shape what a product can become. Those conditions are rarely visible in the transaction, and the value created along a supply chain is not always shared with the people who create it.</p>
    <p>nxus is building the infrastructure to make those conditions legible: evidence, transparent assessment, economic context and a model for participation.</p>
  </div>
</section>

<section class="section section--tint">
  <div class="wrap">
    <p class="field-kicker">What we build</p>
    <h2 class="section-title">Evidence, assessment and participation.</h2>
    <div class="field-three">
      <div><h3>Evidence</h3><p>Structured information about origin, resources, production conditions and the people behind a product.</p></div>
      <div><h3>Assessment</h3><p>Clear criteria and comparison, with method, context and uncertainty visible.</p></div>
      <div><h3>Participation</h3><p>A public-benefit model in which the people who create value have a defined role in it.</p></div>
    </div>
  </div>
</section>

<section class="section">
  <div class="wrap narrow">
    <p class="field-kicker">Rooted in East Africa</p>
    <h2 class="section-title">Built in Nairobi for East African production.</h2>
    <p>nxus starts with Kenyan coffee and the institutions around it, and is designed to extend across the East African Community and wider markets.</p>
  </div>
</section>

<section class="section section--tint">
  <div class="wrap narrow">
    <p class="field-kicker">Founder</p>
    <h2 class="section-title">Ryan Kiruthu</h2>
    <p>Ryan Kiruthu is a Kenyan lawyer and builder based in Nairobi. He holds an LLB (First Class) from the University of Essex, studied public international law at Stockholm University, and is Project Lead of ATLAS, a continental symposium on AI governance and agentic law. He previously worked with UNCTAD in Geneva on trade logistics.</p>
    <p><a href="mailto:mrkiruthu@gmail.com">mrkiruthu@gmail.com</a> · <a href="https://www.linkedin.com/in/ryan-kiruthu/" rel="noopener noreferrer">LinkedIn</a> · Nairobi, Kenya</p>
    <p class="field-actions"><a class="btn" href="for-business.html">Explore the business proposition</a> <a class="btn btn--ghost" href="contact.html">Start a conversation</a></p>
  </div>
</section>
"""


def methodology_body() -> str:
    return """
<header class="page-head">
  <div class="wrap">
    <p class="eyebrow">Methodology</p>
    <h1>How we treat evidence.</h1>
    <p class="lede">Every observation is presented with its source, scope, date and limits. We distinguish what is measured from what is reported, modelled or missing.</p>
  </div>
</header>

<section class="section">
  <div class="wrap">
    <p class="field-kicker">Evidence labels</p>
    <h2 class="section-title">What a label means.</h2>
    <div class="field-four">
      <div><p class="field-kicker">Verified source</p><h3>Documented evidence</h3><p>Traceable to a dataset or source with its method, date, scope and limitations recorded.</p></div>
      <div><p class="field-kicker">Reported claim</p><h3>Supplied by a participant</h3><p>A claim from a producer, supplier or brand that has not been independently checked here.</p></div>
      <div><p class="field-kicker">Illustrative</p><h3>A designed example</h3><p>A fictional product or scenario used to demonstrate how the evidence model works.</p></div>
      <div><p class="field-kicker">Not known</p><h3>An explicit gap</h3><p>No reviewed observation is available. Missing information is not treated as good or poor performance.</p></div>
    </div>
  </div>
</section>

<section class="section section--tint">
  <div class="wrap">
    <div class="field-two">
      <div>
        <p class="field-kicker">Comparison</p>
        <h2 class="section-title">Comparable means comparable.</h2>
      </div>
      <div>
        <p>Indicators are compared only when the indicator, unit, source, geographic scope and reporting period match. Where they do not, the comparison explains the difference.</p>
        <p>Evidence status describes the source, not a product's environmental or commercial performance.</p>
      </div>
    </div>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="field-two">
      <div>
        <p class="field-kicker">What the demonstrator uses</p>
        <h2 class="section-title">Regional context, clearly framed.</h2>
      </div>
      <div>
        <p>The current demonstrator uses public regional indicators for three illustrative products. They describe the conditions in a country or region; they are not measurements of a particular farm or product.</p>
        <p>The next phase extends the method to product-level evidence with partners and scoped consent.</p>
        <p><a href="https://github.com/KiruthuR/nxus/blob/main/docs/evidence-model.md" rel="noopener noreferrer">Evidence model</a> · <a href="https://github.com/KiruthuR/nxus/blob/main/docs/data-governance.md" rel="noopener noreferrer">Data governance</a> · <a href="https://github.com/KiruthuR/nxus/blob/main/docs/limitations.md" rel="noopener noreferrer">Limitations</a></p>
      </div>
    </div>
  </div>
</section>

<section class="section section--tint">
  <div class="wrap narrow">
    <p class="field-kicker">Data protection</p>
    <h2 class="section-title">Scoped consent and national law.</h2>
    <p>Personal data is handled under applicable national law, beginning with Kenya's Data Protection Act 2019 and ODPC guidance. Participation is based on scoped consent, and data is held for the purpose for which it was provided.</p>
    <p>Any right described in our stakeholder-rights framework would be owed by nxus itself and would be subject to the legal and economic analysis described on that page.</p>
  </div>
</section>
"""


def valuation_body() -> str:
    return """
<header class="page-head">
  <div class="wrap">
    <p class="eyebrow">Research · Navigate</p>
    <h1>What a constraint can tell us.</h1>
    <p class="lede">Economic models can show how a limit on land, water or energy changes the value of one more unit of a resource. This is a research strand of nxus's Navigate bearing.</p>
  </div>
</header>

<section class="section">
  <div class="wrap">
    <p class="field-kicker">Four concepts</p>
    <h2 class="section-title">Keep the questions distinct.</h2>
    <div class="field-four">
      <div><p class="field-kicker">Price</p><h3>What an exchange agrees</h3><p>The amount agreed in a transaction, shaped by its market conditions.</p></div>
      <div><p class="field-kicker">Productive capacity</p><h3>What makes production possible</h3><p>The people, assets, skills, infrastructure and ecological conditions behind output.</p></div>
      <div><p class="field-kicker">Environmental cost</p><h3>What a method estimates</h3><p>An estimate of environmental effects under a defined method and boundary.</p></div>
      <div><p class="field-kicker">Shadow price</p><h3>What a constraint implies</h3><p>A modelled marginal value associated with a limit in a defined model.</p></div>
    </div>
  </div>
</section>

<section class="section section--tint">
  <div class="wrap">
    <p class="field-kicker">Explore the model</p>
    <h2 class="section-title">See how a resource limit changes a decision.</h2>
    <p>The public simulator shows a synthetic cotton scenario with two activities, resource constraints and allocation rules. It demonstrates the method; it is a research model.</p>
    <p><a class="btn" href="app/">Open the research simulator</a> <a class="btn btn--ghost" href="https://github.com/KiruthuR/nxus/blob/main/docs/02-model.md" rel="noopener noreferrer">Read the model documentation</a></p>
    <p class="small">Research model. Outputs are illustrative and do not set a price.</p>
  </div>
</section>
"""


def legacy_redirect(title: str, target: str) -> str:
    return f"""<!doctype html>
<html lang="en-GB">
<head>
  <meta charset="utf-8">
  <title>{title} — nxus</title>
  <meta name="robots" content="noindex">
  <meta http-equiv="refresh" content="0; url={target}">
  <link rel="canonical" href="{target}">
</head>
<body>
  <p>This page has moved to <a href="{target}">{title}</a>.</p>
</body>
</html>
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
        "research.html": ("Research — nxus", "The research programme behind nxus: questions, themes, stakeholder rights, East Africa context, the public treatise and methodology.", "research", research_body()),
        "about.html": ("About — nxus", "nxus is a Nairobi-based venture building open economic intelligence infrastructure for East African production systems.", "about", about_body()),
        "methodology.html": ("Methodology — nxus", "How nxus treats evidence: labels, comparability, provenance and data protection.", "methodology", methodology_body()),
        "valuation.html": ("Navigate research — nxus", "Economic modelling research on constraints, productive capacity and value.", "", valuation_body()),
    }
    for name, (title, description, active, body) in pages.items():
        (WEB / name).write_text(page(title, description, active, body), encoding="utf-8")
        print("wrote web/" + name)
    (WEB / "governance.html").write_text(governance_redirect(), encoding="utf-8")
    print("wrote web/governance.html (redirect)")
    for name, target, title in [
        ("deck.html", "about.html", "About nxus"),
        ("passport-coffee.html", "explore.html", "Explore products"),
    ]:
        (WEB / name).write_text(legacy_redirect(title, target), encoding="utf-8")
        print(f"wrote web/{name} (redirect to {target})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
