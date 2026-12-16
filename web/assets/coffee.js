(function () {
  "use strict";

  const EVIDENCE = {
    water: {
      label: "Water stress",
      value: "32.3%",
      status: "Verified",
      period: "2022",
      scope: "Country (Ethiopia)",
      source: "World Bank WDI · ER.H2O.FWST.ZS",
      sourceUrl: "https://data.worldbank.org/indicator/ER.H2O.FWST.ZS",
      what: "Around a third of Ethiopia's available freshwater resources were reported as withdrawn in 2022. That describes national water pressure. It is context for where the coffee is grown; it is not a water footprint.",
      limits: "National indicator for Ethiopia. It measures pressure on freshwater resources overall and does not measure the water used by this product."
    },
    forest: {
      label: "Forest area",
      value: "23.8%",
      status: "Verified",
      period: "2024",
      scope: "Country (Ethiopia)",
      source: "World Bank WDI · AG.LND.FRST.ZS",
      sourceUrl: "https://data.worldbank.org/indicator/AG.LND.FRST.ZS",
      what: "Forest area as a share of land area. It is national context, not evidence about shade trees or forest loss linked to this product.",
      limits: "National forest-area share. It does not show whether forest loss or gain is linked to this product."
    },
    agri: {
      label: "Agricultural land",
      value: "34.3%",
      status: "Verified",
      period: "2024",
      scope: "Country (Ethiopia)",
      source: "World Bank WDI · AG.LND.AGRI.ZS",
      sourceUrl: "https://data.worldbank.org/indicator/AG.LND.AGRI.ZS",
      what: "Agricultural land as a share of land area, following the FAO definition (arable land, permanent crops and permanent pasture).",
      limits: "National agricultural-land share; not specific to coffee or to this region."
    },
    irrigated: {
      label: "Irrigated land",
      value: "0.47%",
      status: "Verified",
      period: "2020",
      scope: "Country (Ethiopia)",
      source: "World Bank WDI · AG.LND.IRIG.AG.ZS",
      sourceUrl: "https://data.worldbank.org/indicator/AG.LND.IRIG.AG.ZS",
      what: "Share of agricultural land reported as irrigated. It is a structural indicator, not a prediction of how this product fares under changing rainfall.",
      limits: "Latest year available in this retrieval is 2020. Reported irrigation share is a structural indicator; it does not predict how this product fares under changing rainfall."
    },
    soil: {
      label: "Soil organic carbon",
      value: "No reviewed observation",
      status: "Not known",
      period: "—",
      scope: "Not available",
      source: "No reviewed source in the current record",
      sourceUrl: "",
      what: "No checked soil observation was included for this region. A missing value is not evidence of good or poor soil.",
      limits: "A gap in the current record, not a finding."
    }
  };

  const STAGES = [
    { id: "grow", name: "Growing", desc: "Coffee is cultivated and harvested. The farm system depends on water, land and soil, labour and the ecological context; processing comes later.", note: "Illustrative stage. The record holds national indicators, not a farm measurement." },
    { id: "wet", name: "Wet mill", desc: "Cherries are processed. Water use, water quality and energy are relevant to this stage.", note: "No processor-level data in the current record." },
    { id: "dry", name: "Dry mill", desc: "Sorting, hulling, storage and preparation for sale. Labour and energy are relevant.", note: "No dry-mill data in the current record." },
    { id: "export", name: "Export", desc: "Transport, documentation and logistics move coffee toward buyers. Energy and labour are relevant.", note: "No lot-level trace or logistics data in the current record." },
    { id: "roast", name: "Roast & retail", desc: "Roasting, packaging and distribution. Labour and energy are relevant.", note: "The product is fictional; no retail or brand data exists." },
    { id: "consume", name: "Consumption", desc: "Preparation and use. Household or café water and energy are relevant, but outside the current product evidence.", note: "Not modelled in the current record." }
  ];

  const RESOURCES = [
    { id: "water", name: "Water", desc: "Water is relevant to growing and wet milling. Water availability, source and treatment would each need their own evidence.", note: "Verified national context: water stress 32.3% (2022); irrigated land 0.47% (2020). Neither is a product footprint." },
    { id: "land", name: "Land & soil", desc: "Coffee depends on land and soil. Soil organic carbon is an explicit gap in this record.", note: "National context: agricultural land 34.3% (2024); forest area 23.8% (2024). No farm-level soil or land-use measurement." },
    { id: "forest", name: "Forest / ecosystem", desc: "Coffee landscapes can include trees, shade and surrounding ecosystems. The record does not measure those relationships.", note: "National context only: forest area 23.8% (2024). Not a shade-tree or biodiversity measurement." },
    { id: "labour", name: "Labour", desc: "Growing, processing, logistics and retail all involve people. Labour conditions are not covered by the current evidence stack.", note: "Not in the current record. Any future data would require consent and a clear purpose." },
    { id: "energy", name: "Energy", desc: "Processing, transport, roasting and retail can use energy. No energy data is held for this profile.", note: "Not in the current record. Stage-specific energy data would need to be collected." }
  ];

  const DEPENDENCIES = {
    water: { grow: "direct", wet: "direct", dry: "none", export: "none", roast: "none", consume: "none" },
    land: { grow: "direct", wet: "none", dry: "none", export: "none", roast: "none", consume: "none" },
    forest: { grow: "context", wet: "none", dry: "none", export: "none", roast: "none", consume: "none" },
    labour: { grow: "direct", wet: "direct", dry: "direct", export: "direct", roast: "direct", consume: "none" },
    energy: { grow: "indirect", wet: "direct", dry: "direct", export: "direct", roast: "direct", consume: "indirect" }
  };

  const DEP_SYMBOL = { direct: "●", indirect: "◐", context: "◇", none: "—" };
  const DEP_LABEL = { direct: "direct dependency", indirect: "indirect or uncertain dependency", context: "ecological context", none: "not modelled" };

  const QUESTIONS = [
    { id: "water", title: "Water use and stress", status: "No assessment published", evidence: "National water stress 32.3% (2022) and irrigated land 0.47% (2020).", supports: "National context about water pressure and irrigation structure.", not: "Water use, water source, treatment or water quality at this product's farms or wet mill.", needed: "Farm and processor data, with method and consent. A product water footprint would need primary data; the current record does not have it." },
    { id: "soil", title: "Soil condition", status: "No assessment published", evidence: "No reviewed soil observation is included for this region.", supports: "Nothing yet about soil condition. The gap itself is explicit.", not: "Soil organic carbon, soil health, erosion or historical land condition.", needed: "Plot-level soil sampling and a stated method. A missing value is not good or poor performance." },
    { id: "land", title: "Land and ecosystems", status: "No assessment published", evidence: "National agricultural land 34.3% and forest area 23.8% (2024).", supports: "National land-cover context.", not: "The product's land footprint, shade trees, biodiversity or ecosystem change.", needed: "Product- and landscape-level data, plus a clear attribution rule for historical conditions." },
    { id: "resilience", title: "Production resilience", status: "No assessment published", evidence: "No resilience observation is included in this record.", supports: "Nothing yet; this is a gap.", not: "Drought exposure, climate risk, practice resilience or future supply.", needed: "Location, climate, practice and time-series data, and a stated uncertainty method." },
    { id: "labour", title: "Labour conditions", status: "No assessment published", evidence: "Labour is not covered by the current evidence stack.", supports: "Nothing yet; this is a gap.", not: "Wages, working conditions, representation or child-labour risk.", needed: "Primary social data collected with consent, clear safeguards and an independent assurance route." },
    { id: "origin", title: "Origin and provenance", status: "No assessment published", evidence: "Yirgacheffe is the illustrative product origin; Buna Ridge Coffee is a fictional brand.", supports: "A stated origin in the demonstrator; not a verified lot or farm.", not: "A verified producer, plot, cooperative, processing route or chain of custody.", needed: "Verifiable provenance data and a chain-of-custody design. Product identity is currently a concept, not a live passport." }
  ];

  const PARTICIPANTS = [
    { id: "producer", name: "Producer", cls: "Primary contributor", role: "The people who cultivate, manage and harvest coffee. Their contribution includes labour, land, knowledge and possibly data.", contributes: "Coffee, land and labour, productive knowledge, and potentially farm-level records.", evidence: "No farm-level evidence is held for this profile. National indicators are context, not a record of a producer.", rights: "Could be a producer/primary-contributor class. Eligibility, evidence standards and the class of right are unresolved. No right is offered." },
    { id: "cooperative", name: "Cooperative", cls: "Supply-chain participant", role: "A member organisation that aggregates, supports and represents producers and may hold records on their behalf.", contributes: "Aggregation, training, representation and possibly data stewardship.", evidence: "No cooperative-level record is held here.", rights: "Could be a supply-chain participant and/or a steward of member data. The relationship to individual producers' eligibility must be defined." },
    { id: "processor", name: "Processor", cls: "Supply-chain participant", role: "Wet mill or dry mill. It transforms the product and may generate processing records.", contributes: "Processing, water and energy use, quality and handling data.", evidence: "No processor record is held here.", rights: "Could be a supply-chain participant. Contribution evidence and auditability would need a defined standard." },
    { id: "exporter", name: "Exporter", cls: "Supply-chain participant", role: "Moves coffee across borders and may hold trade, documentation and logistics records.", contributes: "Logistics, trade access, documentation and market relationships.", evidence: "No exporter or shipment record is held here.", rights: "Could be a supply-chain participant; trade-route data would need consent and commercial confidentiality safeguards." },
    { id: "roaster", name: "Roaster / retailer", cls: "Commercial customer?", role: "Roasts, packages and sells the coffee. It may also be a commercial customer of nxus intelligence.", contributes: "Transformation, packaging, market access, demand signals and possibly purchasing data.", evidence: "The product and brand are fictional; no retail relationship exists.", rights: "Could be a commercial customer or a supply-chain participant. The concept note says categories are not automatic entitlements." },
    { id: "consumer", name: "Consumer", cls: "End user", role: "Buys, prepares and uses coffee; may contribute demand, feedback and engagement with information.", contributes: "Purchasing activity, feedback, product exploration and market participation.", evidence: "No consumer data is collected for this prototype.", rights: "The current concept note includes consumers as a possible class. Earlier working-copy drafts excluded them. The scope is explicitly unresolved." },
    { id: "nxus", name: "nxus", cls: "Platform operator", role: "Builds the evidence, assessment, model and exchange environment. Any defined right would be owed by nxus itself, not by a producer or supplier.", contributes: "The platform, methods, records and the proposed framework. The commercial model is still being built.", evidence: "The current demonstrator is evidence and comparison; no operational entitlement exists.", rights: "nxus would be the obligor, not the holder. A right requires a defined obligation and a credible source of value; neither is settled." }
  ];

  const state = { stage: "grow", resource: "water", indicator: "water", question: "water", participant: "producer" };

  function el(id) { return document.getElementById(id); }
  function esc(s) { return String(s).replace(/[&<>"']/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c])); }
  function tag(text, cls) { return `<span class="tag ${cls || ""}">${esc(text)}</span>`; }

  function renderMatrix() {
    const head = ["Condition", ...STAGES.map(s => s.name)];
    // Build a header with a button for each stage.
    el("matrix-head").innerHTML = `<tr>${head.map((h, i) => {
      if (i === 0) return `<th scope="col">${esc(h)}</th>`;
      const st = STAGES[i - 1];
      return `<th scope="col"><button type="button" class="label-btn" data-stage="${st.id}" aria-pressed="${state.stage === st.id}">${esc(st.name)}</button></th>`;
    }).join("")}</tr>`;
    el("matrix-body").innerHTML = RESOURCES.map(r => {
      const cells = STAGES.map(s => {
        const dep = DEPENDENCIES[r.id][s.id];
        return `<td><button type="button" class="cell dep-${dep}" data-resource="${r.id}" data-stage="${s.id}" aria-pressed="${state.resource === r.id && state.stage === s.id}" aria-label="${esc(r.name)} at ${esc(s.name)}: ${DEP_LABEL[dep]}">${DEP_SYMBOL[dep]}</button></td>`;
      }).join("");
      return `<tr><th scope="row"><button type="button" class="label-btn" data-resource="${r.id}" aria-pressed="${state.resource === r.id}">${esc(r.name)}</button></th>${cells}</tr>`;
    }).join("");
  }

  function renderSourceDetail() {
    const st = STAGES.find(s => s.id === state.stage) || STAGES[0];
    const res = RESOURCES.find(r => r.id === state.resource) || RESOURCES[0];
    el("stage-title").textContent = st.name;
    el("stage-desc").textContent = st.desc;
    el("stage-note").textContent = st.note;
    el("resource-title").textContent = res.name;
    el("resource-desc").textContent = res.desc;
    el("resource-note").textContent = res.note;
  }

  function renderEvidenceList() {
    const order = ["water", "forest", "agri", "irrigated", "soil"];
    el("evidence-list").innerHTML = order.map(id => {
      const e = EVIDENCE[id];
      return `<li><button type="button" data-indicator="${id}" aria-pressed="${state.indicator === id}"><span><span class="ev-name">${esc(e.label)}</span><span class="ev-meta">${esc(e.status)} · ${esc(e.period)} · ${esc(e.scope)}</span></span><span class="ev-val ${e.status === "Not known" ? "unknown" : ""}">${esc(e.value)}</span></button></li>`;
    }).join("");
  }

  function renderEvidenceDetail() {
    const e = EVIDENCE[state.indicator] || EVIDENCE.water;
    const statusCls = e.status === "Verified" ? "green" : (e.status === "Not known" ? "rust" : "");
    el("evidence-detail").innerHTML = `
      <p class="meta">${tag(e.status, statusCls)} ${esc(e.period)} · ${esc(e.scope)}</p>
      <h4>${esc(e.label)}</h4>
      <p><strong>${esc(e.value)}</strong></p>
      <p>${esc(e.what)}</p>
      <p class="limit"><strong>Limits.</strong> ${esc(e.limits)}</p>
      <p class="meta">Source: ${esc(e.source)}</p>
      ${e.sourceUrl ? `<p><a href="${esc(e.sourceUrl)}" target="_blank" rel="noopener noreferrer">Open source ↗</a></p>` : ""}
    `;
  }

  function renderQuestionList() {
    el("question-list").innerHTML = QUESTIONS.map(q => `<button type="button" data-question="${q.id}" aria-pressed="${state.question === q.id}">${esc(q.title)}</button>`).join("");
  }

  function renderQuestion() {
    const q = QUESTIONS.find(x => x.id === state.question) || QUESTIONS[0];
    el("assessment-box").innerHTML = `
      <p class="status">${esc(q.status)}</p>
      <h3>${esc(q.title)}</h3>
      <p>${esc(q.evidence)}</p>
      <dl>
        <dt>What the evidence can support</dt><dd>${esc(q.supports)}</dd>
        <dt>What it cannot support</dt><dd>${esc(q.not)}</dd>
        <dt>What a defensible assessment would need</dt><dd>${esc(q.needed)}</dd>
        <dt>Assessment and valuation</dt><dd>This is not a monetary valuation. A later assessment would still need to state its criteria, weights and limits.</dd>
      </dl>
    `;
  }

  function solveModel(W) {
    const L = 100, A = { v: 100, w: 8 }, B = { v: 90, w: 5 };
    const pts = [
      [0, 0], [L, 0], [0, L], [0, Math.min(L, W / B.w)], [Math.min(L, W / A.w), 0]
    ];
    const xCross = (W - B.w * L) / (A.w - B.w);
    pts.push([xCross, L - xCross]);
    let best = { x: 0, y: 0, val: 0 };
    for (const p of pts) {
      const x = p[0], y = p[1];
      if (x < -1e-9 || y < -1e-9) continue;
      if (x + y > L + 1e-7) continue;
      if (A.w * x + B.w * y > W + 1e-7) continue;
      const val = A.v * x + B.v * y;
      if (val > best.val + 1e-9) best = { x, y, val };
    }
    return best;
  }

  function updateModel() {
    const slider = el("water-slider");
    const W = Number(slider.value);
    const b = solveModel(W);
    const next = solveModel(W + 1);
    const shadow = next.val - b.val;
    el("water-value").textContent = W + " units";
    el("model-value").textContent = b.val.toFixed(1);
    el("shadow-value").textContent = shadow.toFixed(2);
    el("land-value").textContent = (b.x + b.y).toFixed(1);
    el("water-used").textContent = (8 * b.x + 5 * b.y).toFixed(1) + " units";
    const total = b.x + b.y || 1;
    el("mix-a").textContent = b.x.toFixed(1) + " units";
    el("mix-b").textContent = b.y.toFixed(1) + " units";
    el("bar-a").style.width = (b.x / total * 100) + "%";
    el("bar-b").style.width = (b.y / total * 100) + "%";
  }

  function renderParticipantList() {
    el("participant-list").innerHTML = PARTICIPANTS.map(p => `<button type="button" data-participant="${p.id}" aria-pressed="${state.participant === p.id}">${esc(p.name)}</button>`).join("");
  }

  function renderParticipant() {
    const p = PARTICIPANTS.find(x => x.id === state.participant) || PARTICIPANTS[0];
    el("participant-detail").innerHTML = `
      <p class="class">${esc(p.cls)}</p>
      <h3>${esc(p.name)}</h3>
      <p>${esc(p.role)}</p>
      <p><strong>Contribution.</strong> ${esc(p.contributes)}</p>
      <p><strong>What this record knows.</strong> ${esc(p.evidence)}</p>
      <div class="rights"><p><strong>Stakeholder-right research.</strong> ${esc(p.rights)}</p><span class="rights-tag">Research only · no right offered</span></div>
    `;
  }

  const tabs = Array.from(document.querySelectorAll('[role="tab"]'));
  const panels = Array.from(document.querySelectorAll('[role="tabpanel"]'));

  function activateTab(tab) {
    tabs.forEach(t => {
      const on = t === tab;
      t.setAttribute("aria-selected", on ? "true" : "false");
      t.tabIndex = on ? 0 : -1;
    });
    panels.forEach(p => { p.hidden = p.id !== tab.getAttribute("aria-controls"); });
    if (tab.id === "tab-navigate") updateModel();
  }

  tabs.forEach((tab, idx) => {
    tab.addEventListener("click", () => activateTab(tab));
    tab.addEventListener("keydown", (ev) => {
      if (ev.key !== "ArrowRight" && ev.key !== "ArrowLeft" && ev.key !== "Home" && ev.key !== "End") return;
      ev.preventDefault();
      let next = idx;
      if (ev.key === "ArrowRight") next = (idx + 1) % tabs.length;
      if (ev.key === "ArrowLeft") next = (idx - 1 + tabs.length) % tabs.length;
      if (ev.key === "Home") next = 0;
      if (ev.key === "End") next = tabs.length - 1;
      tabs[next].focus();
      activateTab(tabs[next]);
    });
  });

  function bindDynamic(id, fn) {
    const root = el(id);
    if (!root) return;
    root.addEventListener("click", (ev) => {
      const target = ev.target.closest("button");
      if (!target) return;
      fn(target);
    });
  }

  bindDynamic("dependency-matrix", (btn) => {
    if (btn.dataset.stage) state.stage = btn.dataset.stage;
    if (btn.dataset.resource) state.resource = btn.dataset.resource;
    renderMatrix();
    renderSourceDetail();
  });

  bindDynamic("evidence-list", (btn) => {
    if (btn.dataset.indicator) {
      state.indicator = btn.dataset.indicator;
      renderEvidenceList();
      renderEvidenceDetail();
    }
  });

  bindDynamic("question-list", (btn) => {
    if (btn.dataset.question) {
      state.question = btn.dataset.question;
      renderQuestionList();
      renderQuestion();
    }
  });

  bindDynamic("participant-list", (btn) => {
    if (btn.dataset.participant) {
      state.participant = btn.dataset.participant;
      renderParticipantList();
      renderParticipant();
    }
  });

  el("water-slider").addEventListener("input", updateModel);

  renderMatrix();
  renderSourceDetail();
  renderEvidenceList();
  renderEvidenceDetail();
  renderQuestionList();
  renderQuestion();
  renderParticipantList();
  renderParticipant();
  updateModel();

  // Optional deep link for review: ?view=source|weigh|navigate|exchange
  try {
    const requested = new URLSearchParams(window.location.search).get("view");
    if (requested) {
      const linkedTab = tabs.find(t => t.id === "tab-" + requested);
      if (linkedTab) activateTab(linkedTab);
    }
  } catch (e) {
    // Query strings are optional; the prototype still works without them.
  }
})();
