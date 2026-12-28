/* nxus Evidence Room: a small, dependency-free working product.
   All case data is illustrative; the browser stores edits only in localStorage. */
(function () {
  "use strict";

  var data = window.nxus_ASSESSMENT;
  var logic = window.nxus_ASSESSMENT_LOGIC;
  var root = document.getElementById("assessment-rail");

  if (!data || !logic) {
    if (root) {
      root.innerHTML = "<p class=\"assessment-loading\">The case data could not be loaded.</p>";
    }
    return;
  }

  var STORAGE_KEY = "nxus-evidence-room-v1";
  var tabNames = ["overview", "evidence", "assessment", "decision", "method"];
  var criteriaById = {};
  var sourcesById = {};
  var state = null;
  var filters = { status: "all", level: "all" };
  var storageAvailable = true;

  data.criteria.forEach(function (criterion) {
    criteriaById[criterion.id] = criterion;
  });
  data.sources.forEach(function (source) {
    sourcesById[source.id] = source;
  });

  function clone(value) {
    return JSON.parse(JSON.stringify(value));
  }

  function escapeHtml(value) {
    return String(value === null || value === undefined ? "" : value)
      .replace(/&/g, "&amp;")
      .replace(/</g, "&lt;")
      .replace(/>/g, "&gt;")
      .replace(/"/g, "&quot;")
      .replace(/'/g, "&#39;");
  }

  function safeUrl(value) {
    return /^https?:\/\//i.test(String(value || "")) ? String(value) : null;
  }

  function freshState() {
    return {
      version: data.meta.version,
      evidence: clone(data.evidence),
      activity: clone(data.activity || []),
      activeTab: "overview",
      lastSavedAt: null
    };
  }

  function loadState() {
    var fallback = freshState();
    try {
      var raw = window.localStorage.getItem(STORAGE_KEY);
      if (!raw) return fallback;
      var stored = JSON.parse(raw);
      if (!stored || stored.version !== data.meta.version || !Array.isArray(stored.evidence)) {
        return fallback;
      }
      return {
        version: data.meta.version,
        evidence: stored.evidence,
        activity: Array.isArray(stored.activity) ? stored.activity : clone(data.activity || []),
        activeTab: tabNames.indexOf(stored.activeTab) !== -1 ? stored.activeTab : "overview",
        lastSavedAt: stored.lastSavedAt || null
      };
    } catch (error) {
      storageAvailable = false;
      return fallback;
    }
  }

  function saveState() {
    state.lastSavedAt = new Date().toISOString();
    try {
      window.localStorage.setItem(STORAGE_KEY, JSON.stringify(state));
    } catch (error) {
      storageAvailable = false;
    }
  }

  function setStatus(message) {
    var node = document.getElementById("assessment-save-state");
    if (node) node.textContent = message;
  }

  function addEvent(type, label, detail) {
    state.activity.push({
      at: new Date().toISOString(),
      type: type,
      label: label,
      detail: detail
    });
  }

  function formatDate(value) {
    if (!value) return "";
    var text = String(value);
    var date = /^\d{4}-\d{2}-\d{2}$/.test(text) ? new Date(text + "T12:00:00") : new Date(text);
    if (Number.isNaN(date.getTime())) return text;
    return date.toLocaleDateString("en-GB", {
      day: "numeric",
      month: "short",
      year: "numeric"
    });
  }

  function formatDateTime(value) {
    if (!value) return "";
    var date = new Date(value);
    if (Number.isNaN(date.getTime())) return String(value);
    return date.toLocaleString("en-GB", {
      day: "numeric",
      month: "short",
      year: "numeric",
      hour: "2-digit",
      minute: "2-digit"
    });
  }

  function statusBadge(status, label) {
    return '<span class="badge badge--' + escapeHtml(status) + '">' + escapeHtml(label || logic.STATUS_LABELS[status] || status) + "</span>";
  }

  function criterionBadge(status) {
    return '<span class="badge badge--' + escapeHtml(status) + '">' + escapeHtml(logic.CRITERION_LABELS[status] || status) + "</span>";
  }

  function decisionBadge(stateName) {
    return '<span class="badge badge--' + escapeHtml(stateName) + '">' + escapeHtml(logic.DECISION_LABELS[stateName] || stateName) + "</span>";
  }

  function criterionNames(item) {
    return (item.criterionIds || []).map(function (id) {
      return criteriaById[id] ? criteriaById[id].name : id;
    }).join(" · ");
  }

  function sourceFor(item) {
    return item.sourceId ? sourcesById[item.sourceId] : null;
  }

  function sourceHtml(item) {
    var source = sourceFor(item);
    if (!source) {
      return item.source ? escapeHtml(item.source) : "No reviewed source";
    }
    if (source.id === "src-none") {
      return "No reviewed source";
    }
    var label = escapeHtml(source.organisation);
    if (source.title) label += " — " + escapeHtml(source.title);
    var href = safeUrl(source.url);
    if (href) {
      return '<a href="' + escapeHtml(href) + '" target="_blank" rel="noopener noreferrer">' + label + "</a>";
    }
    return label;
  }

  function displayValue(item) {
    if (item.displayValue) return item.displayValue;
    if (item.value !== null && item.value !== undefined) return item.value;
    if (item.status === "unknown") return "No reviewed observation";
    if (item.status === "illustrative") return "Illustrative record";
    return "No value recorded";
  }

  function countLine(counts) {
    var parts = [];
    logic.STATUS_ORDER.forEach(function (status) {
      if (counts[status]) {
        parts.push(counts[status] + " " + logic.STATUS_LABELS[status].toLowerCase());
      }
    });
    return parts.length ? parts.join(" · ") : "None";
  }

  function evidenceSummaryText(item) {
    var parts = [];
    if (item.displayValue) parts.push(item.displayValue);
    else if (item.value !== null && item.value !== undefined) parts.push(String(item.value));
    return parts.join(" ");
  }

  function renderRail() {
    var counts = logic.countStatus(state.evidence);
    var caseData = data.case;
    var record = caseData.productRecord;

    root.innerHTML =
      '<div class="assessment-rail-head">' +
        '<span class="assessment-micro">Case record · Kenya coffee</span>' +
        '<span class="badge badge--illustrative">Illustrative</span>' +
      "</div>" +
      '<div class="assessment-rail-title">' +
        "<p>" + escapeHtml(caseData.seller) + "</p>" +
        "<small>" + escapeHtml(caseData.buyer) + "</small>" +
      "</div>" +
      '<p class="assessment-rail-question">' + escapeHtml(caseData.decision.question) + "</p>" +

      '<div class="assessment-rail-section">' +
        '<h3>Evidence position</h3>' +
        '<div class="assessment-count-grid">' +
          '<div><strong>' + counts.total + '</strong><span>Total items</span></div>' +
          '<div><strong>' + counts.verified + '</strong><span>Verified</span></div>' +
          '<div><strong>' + counts.reported + '</strong><span>Reported</span></div>' +
          '<div><strong>' + counts.unknown + '</strong><span>Not known</span></div>' +
        "</div>" +
        '<p class="assessment-rail-hint">' + counts.illustrative + " illustrative item" + (counts.illustrative === 1 ? "" : "s") + " not counted toward a supported criterion.</p>" +
      "</div>" +

      '<div class="assessment-rail-actions">' +
        '<button class="btn btn--ghost" type="button" data-action="export">Export case data</button>' +
        '<button class="btn btn--ghost" type="button" data-action="reset">Reset demonstration</button>' +
      "</div>" +

      '<details class="assessment-rail-details" open>' +
        "<summary>Product record</summary>" +
        '<dl class="assessment-record">' +
          "<div><dt>Product</dt><dd>" + escapeHtml(record.productName) + "</dd></div>" +
          "<div><dt>Batch / lot</dt><dd>" + escapeHtml(record.batchNumber) + "</dd></div>" +
          "<div><dt>Producer</dt><dd>" + escapeHtml(record.manufacturerName) + "</dd></div>" +
          "<div><dt>Origin</dt><dd>" + escapeHtml(record.originCountry) + "</dd></div>" +
          "<div><dt>Stage</dt><dd>" + escapeHtml(record.currentStage) + "</dd></div>" +
          "<div><dt>Lifecycle</dt><dd>" + escapeHtml(record.supplyChainStages.join(" → ")) + "</dd></div>" +
        "</dl>" +
      "</details>" +

      '<details class="assessment-rail-details">' +
        "<summary>Record trail</summary>" +
        '<ol class="assessment-trail">' +
          caseData.recordTrail.map(function (event) {
            return "<li><strong>" + escapeHtml(event.label) + "</strong><span>" + escapeHtml(formatDate(event.date)) + " · " + escapeHtml(event.place) + "</span></li>";
          }).join("") +
        "</ol>" +
        '<p class="assessment-rail-hint">Illustrative events adapted from the Locsafe shipment and event vocabulary. They are not an audited custody chain or a blockchain record.</p>' +
      "</details>" +

      '<p class="assessment-rail-note">' + escapeHtml(data.meta.demonstratorNote) + "</p>";
  }

  function renderOverview() {
    var memo = logic.buildMemo(data, state.evidence);
    var decision = data.case.decision;

    var criteriaHtml = memo.criteria.map(function (item) {
      return '<li><span>' + escapeHtml(item.name) + "</span>" + criterionBadge(item.status) + "</li>";
    }).join("");

    var activityHtml = state.activity
      .slice()
      .sort(function (a, b) { return String(b.at).localeCompare(String(a.at)); })
      .slice(0, 5)
      .map(function (event) {
        return "<li><strong>" + escapeHtml(event.label) + "</strong><span>" + escapeHtml(formatDateTime(event.at)) + " · " + escapeHtml(event.detail) + "</span></li>";
      }).join("");

    document.getElementById("panel-overview").innerHTML =
      '<div class="assessment-section-head">' +
        '<div><p class="field-kicker">Overview</p><h2 class="assessment-h2">What the record supports.</h2></div>' +
        decisionBadge(memo.decisionState) +
      "</div>" +
      '<p class="assessment-lede">' + escapeHtml(memo.conclusion) + "</p>" +

      '<div class="assessment-overview-grid">' +
        '<section class="assessment-card">' +
          '<p class="assessment-micro">The decision</p>' +
          "<h3>" + escapeHtml(decision.question) + "</h3>" +
          '<dl class="assessment-facts">' +
            "<div><dt>Decision owner</dt><dd>" + escapeHtml(decision.owner) + "</dd></div>" +
            "<div><dt>Timing</dt><dd>" + escapeHtml(decision.timing) + "</dd></div>" +
            "<div><dt>Type</dt><dd>" + escapeHtml(decision.type) + "</dd></div>" +
          "</dl>" +
        "</section>" +
        '<section class="assessment-card">' +
          '<p class="assessment-micro">Current position</p>' +
          "<h3>" + escapeHtml(memo.decisionLabel) + "</h3>" +
          '<p>' + escapeHtml(memo.caveat) + "</p>" +
          '<p class="assessment-help">The record is a decision aid. The buyer, lender or producer makes the commercial decision.</p>' +
        "</section>" +
      "</div>" +

      '<div class="assessment-overview-grid">' +
        '<section class="assessment-card">' +
          '<p class="assessment-micro">Evidence ledger</p>' +
          "<h3>" + memo.counts.total + " items, " + memo.counts.verified + " verified</h3>" +
          '<p class="assessment-help">Every item records its source, scope, status and limitation. Context indicators are shown separately from direct claims about the lot.</p>' +
          '<div class="assessment-count-grid assessment-count-grid--compact">' +
            '<div><strong>' + memo.counts.verified + '</strong><span>Verified</span></div>' +
            '<div><strong>' + memo.counts.reported + '</strong><span>Reported</span></div>' +
            '<div><strong>' + memo.counts.illustrative + '</strong><span>Illustrative</span></div>' +
            '<div><strong>' + memo.counts.unknown + '</strong><span>Not known</span></div>' +
          "</div>" +
          '<p class="assessment-actions"><button class="btn btn--ghost" type="button" data-open-tab="evidence">Review the ledger</button></p>' +
        "</section>" +
        '<section class="assessment-card">' +
          '<p class="assessment-micro">Criterion position</p>' +
          '<ul class="assessment-criteria-summary">' + criteriaHtml + "</ul>" +
          '<p class="assessment-actions"><button class="btn btn--ghost" type="button" data-open-tab="assessment">See the assessment</button></p>' +
        "</section>" +
      "</div>" +

      '<section class="assessment-card">' +
        '<p class="assessment-micro">Recent activity</p>' +
        '<ol class="assessment-activity">' + (activityHtml || "<li><span>No activity recorded.</span></li>") + "</ol>" +
      "</section>" +

      '<section class="assessment-card assessment-card--memo-link">' +
        '<p class="assessment-micro">Decision memo</p>' +
        "<h3>" + escapeHtml(memo.decisionLabel) + "</h3>" +
        "<p>" + escapeHtml(memo.conditions.length) + " condition" + (memo.conditions.length === 1 ? "" : "s") + " to resolve before the buyer can rely on an unconditional inclusion decision.</p>" +
        '<p class="assessment-actions"><button class="btn" type="button" data-open-tab="decision">Read the decision memo</button></p>' +
      "</section>";
  }

  function evidenceCard(item) {
    var isAdded = item.addedBy === "demo-user";
    var value = displayValue(item);
    var source = sourceHtml(item);
    return (
      '<article class="evidence-card evidence-card--' + escapeHtml(item.status) + '" data-evidence-id="' + escapeHtml(item.id) + '">' +
        '<header class="evidence-card-head">' +
          '<div><p class="assessment-micro">' + escapeHtml(criterionNames(item)) + "</p>" +
          "<h3>" + escapeHtml(item.title) + "</h3></div>" +
          statusBadge(item.status) +
        "</header>" +
        '<p class="evidence-value">' + escapeHtml(value) + "</p>" +
        '<dl class="evidence-meta">' +
          "<div><dt>Level</dt><dd>" + escapeHtml(logic.LEVEL_LABELS[item.level] || item.level) + "</dd></div>" +
          "<div><dt>Scope / period</dt><dd>" + escapeHtml([item.scope, item.period].filter(Boolean).join(" · ") || "Not stated") + "</dd></div>" +
          "<div><dt>Source</dt><dd>" + source + "</dd></div>" +
        "</dl>" +
        '<details class="evidence-details">' +
          "<summary>Method, limitation and meaning</summary>" +
          "<p><strong>Method.</strong> " + escapeHtml(item.method || "No method is recorded.") + "</p>" +
          "<p><strong>Limitation.</strong> " + escapeHtml(item.limitations || "No limitation is recorded.") + "</p>" +
          (item.whatItMeans ? "<p><strong>Meaning.</strong> " + escapeHtml(item.whatItMeans) + "</p>" : "") +
        "</details>" +
        (isAdded ? '<button class="assessment-text-button" type="button" data-remove-evidence="' + escapeHtml(item.id) + '">Remove demonstration addition</button>' : "") +
      "</article>"
    );
  }

  function filterEvidence() {
    return state.evidence.filter(function (item) {
      var statusOk = filters.status === "all" || item.status === filters.status;
      var levelOk = filters.level === "all" || item.level === filters.level;
      return statusOk && levelOk;
    });
  }

  function renderEvidenceCards() {
    var list = filterEvidence();
    var host = document.getElementById("evidence-cards");
    var count = document.getElementById("evidence-count");
    if (!host) return;
    if (count) {
      count.textContent = "Showing " + list.length + " of " + state.evidence.length + " items" +
        (filters.status === "all" && filters.level === "all" ? "." : " with the current filters.");
    }
    host.innerHTML = list.length
      ? list.map(evidenceCard).join("")
      : '<p class="assessment-empty">No evidence items match these filters.</p>';
  }

  function renderEvidence() {
    var panel = document.getElementById("panel-evidence");
    var statusOptions = '<option value="all">All statuses</option>' + logic.STATUS_ORDER.map(function (status) {
      return '<option value="' + status + '"' + (filters.status === status ? " selected" : "") + ">" + escapeHtml(logic.STATUS_LABELS[status]) + "</option>";
    }).join("");
    var levelOptions = '<option value="all">All levels</option><option value="direct"' + (filters.level === "direct" ? " selected" : "") + ">Direct record</option><option value=\"context\"" + (filters.level === "context" ? " selected" : "") + ">Context only</option>";
    var criterionOptions = data.criteria.map(function (criterion) {
      return '<option value="' + escapeHtml(criterion.id) + '">' + escapeHtml(criterion.name) + "</option>";
    }).join("");
    var statusChoices = logic.STATUS_ORDER.map(function (status) {
      return '<option value="' + status + '"' + (status === "reported" ? " selected" : "") + ">" + escapeHtml(logic.STATUS_LABELS[status]) + "</option>";
    }).join("");

    panel.innerHTML =
      '<div class="assessment-section-head">' +
        '<div><p class="field-kicker">Evidence ledger</p><h2 class="assessment-h2">What sits behind the decision.</h2></div>' +
        '<span class="badge badge--illustrative">' + state.evidence.length + " items</span>" +
      "</div>" +
      '<p class="assessment-lede">Read the source, the claim, the gap and the limitation together. A verified country indicator is not a measurement of this lot.</p>' +
      '<div class="assessment-legend">' +
        statusBadge("verified") + statusBadge("reported") + statusBadge("illustrative") + statusBadge("unknown") +
      "</div>" +
      '<div class="assessment-filter-row">' +
        '<label for="evidence-filter-status">Status<select id="evidence-filter-status">' + statusOptions + "</select></label>" +
        '<label for="evidence-filter-level">Level<select id="evidence-filter-level">' + levelOptions + "</select></label>" +
      "</div>" +
      '<p class="assessment-count-line" id="evidence-count"></p>' +
      '<div class="evidence-list" id="evidence-cards"></div>' +

      '<details class="assessment-add" id="assessment-add">' +
        "<summary>Add evidence to this case</summary>" +
        '<p class="assessment-help">This demonstration records the classification you choose. It does not verify a source. A verified item needs a source and a review note.</p>' +
        '<form id="evidence-form" class="assessment-form" novalidate>' +
          '<div class="assessment-form-grid">' +
            '<label for="evidence-title">Title<input id="evidence-title" name="title" type="text" maxlength="120" required></label>' +
            '<label for="evidence-criterion">Criterion<select id="evidence-criterion" name="criterionId" required>' + criterionOptions + "</select></label>" +
            '<label for="evidence-status">Evidence status<select id="evidence-status" name="status" required>' + statusChoices + "</select></label>" +
            '<label for="evidence-level">Level<select id="evidence-level" name="level" required><option value="direct">Direct record</option><option value="context">Context only</option></select></label>' +
            '<label for="evidence-value">Observation or value<input id="evidence-value" name="value" type="text" maxlength="160"></label>' +
            '<label for="evidence-unit">Unit<input id="evidence-unit" name="unit" type="text" maxlength="80"></label>' +
            '<label for="evidence-period">Period<input id="evidence-period" name="period" type="text" maxlength="80"></label>' +
            '<label for="evidence-scope">Scope<input id="evidence-scope" name="scope" type="text" maxlength="120" placeholder="e.g. lot, cooperative, country" required></label>' +
            '<label for="evidence-source" class="assessment-form-wide">Source name or reference<input id="evidence-source" name="source" type="text" maxlength="200"></label>' +
            '<label for="evidence-method" class="assessment-form-wide">Method or review note<textarea id="evidence-method" name="method" rows="2" maxlength="600"></textarea></label>' +
            '<label for="evidence-limitations" class="assessment-form-wide">Limitation or uncertainty<textarea id="evidence-limitations" name="limitations" rows="2" maxlength="600" required></textarea></label>' +
          "</div>" +
          '<p class="assessment-form-help">For a not-known item, leave the value blank. The record will show the gap rather than a zero.</p>' +
          '<p id="evidence-form-error" class="assessment-error" role="alert" hidden></p>' +
          '<div class="assessment-form-actions"><button class="btn" type="submit">Add evidence</button><span class="assessment-help">Saved only in this browser.</span></div>' +
        "</form>" +
      "</details>";

    renderEvidenceCards();
  }

  function renderAssessment() {
    var result = logic.assess(data.criteria, state.evidence);
    var criteriaHtml = result.criteria.map(function (criterion, index) {
      var evidenceItems = criterion.directItems.concat(criterion.contextItems).map(function (item) {
        return '<li><span>' + escapeHtml(item.title) + "</span>" + statusBadge(item.status) + "</li>";
      }).join("");
      return (
        '<article class="criterion-card">' +
          '<header class="criterion-head">' +
            '<div><p class="assessment-micro">Criterion ' + String(index + 1).padStart(2, "0") + "</p><h3>" + escapeHtml(criterion.name) + "</h3></div>" +
            criterionBadge(criterion.status) +
          "</header>" +
          "<p>" + escapeHtml(criterion.description) + "</p>" +
          '<div class="criterion-counts">' +
            "<span><strong>Direct:</strong> " + escapeHtml(countLine(criterion.directCounts)) + "</span>" +
            "<span><strong>Context:</strong> " + escapeHtml(countLine(criterion.contextCounts)) + "</span>" +
          "</div>" +
          '<ul class="criterion-evidence">' + (evidenceItems || "<li><span>No evidence items mapped.</span></li>") + "</ul>" +
          '<p class="criterion-next"><strong>Next evidence:</strong> ' + escapeHtml(criterion.nextEvidence) + "</p>" +
        "</article>"
      );
    }).join("");

    document.getElementById("panel-assessment").innerHTML =
      '<div class="assessment-section-head">' +
        '<div><p class="field-kicker">Assessment</p><h2 class="assessment-h2">Six questions, one visible position.</h2></div>' +
        decisionBadge(result.decisionState) +
      "</div>" +
      '<p class="assessment-lede">Each criterion is assessed from its direct records. Context indicators are shown, but they cannot support a claim about this lot. There is no composite score.</p>' +
      '<p class="assessment-help">' + escapeHtml(result.conclusion) + "</p>" +
      '<div class="criterion-list">' + criteriaHtml + "</div>" +
      '<p class="assessment-method-links"><button class="assessment-text-button" type="button" data-open-tab="method">Read the method</button> or <button class="assessment-text-button" type="button" data-open-tab="evidence">review the ledger</button>.</p>';
  }

  function renderDecision() {
    var memo = logic.buildMemo(data, state.evidence);
    var caseData = data.case;
    var directRows = memo.directReported.concat(memo.directVerified, memo.directIllustrative, memo.directUnknown).map(function (item) {
      return '<li><span><strong>' + escapeHtml(item.title) + '</strong> — ' + escapeHtml(displayValue(item)) + "</span>" + statusBadge(item.status) + "</li>";
    }).join("");
    var conditions = memo.conditions.map(function (condition) {
      return '<li><span><strong>' + escapeHtml(condition.criterion) + "</strong><br>" + escapeHtml(condition.nextEvidence) + "</span>" + criterionBadge(condition.status) + "</li>";
    }).join("");

    document.getElementById("panel-decision").innerHTML =
      '<article class="decision-memo" id="decision-memo">' +
        '<div class="assessment-section-head assessment-section-head--memo">' +
          '<div><p class="field-kicker">Decision memo</p><h2 class="assessment-h2">What the evidence can support.</h2></div>' +
          decisionBadge(memo.decisionState) +
        "</div>" +
        '<p class="assessment-memo-case">' + escapeHtml(caseData.seller) + " · " + escapeHtml(caseData.buyer) + " · " + escapeHtml(caseData.product.name) + " · lot " + escapeHtml(caseData.product.lot) + "</p>" +
        '<p class="assessment-memo-question">' + escapeHtml(memo.question) + "</p>" +
        '<dl class="assessment-facts">' +
          "<div><dt>Owner</dt><dd>" + escapeHtml(memo.owner) + "</dd></div>" +
          "<div><dt>Timing</dt><dd>" + escapeHtml(memo.timing) + "</dd></div>" +
          "<div><dt>Type</dt><dd>" + escapeHtml(memo.decisionType) + "</dd></div>" +
          "<div><dt>As of</dt><dd>" + escapeHtml(formatDate(data.meta.date)) + "</dd></div>" +
        "</dl>" +
        "<p>" + escapeHtml(memo.conclusion) + "</p>" +

        '<h3 class="assessment-h3">Criterion position</h3>' +
        '<div class="assessment-table-wrap">' +
          '<table class="assessment-table">' +
            "<thead><tr><th>Criterion</th><th>Position</th><th>Next evidence</th></tr></thead>" +
            "<tbody>" + memo.criteria.map(function (criterion) {
              return "<tr><td>" + escapeHtml(criterion.name) + "</td><td>" + criterionBadge(criterion.status) + "</td><td>" + escapeHtml(criterion.nextEvidence) + "</td></tr>";
            }).join("") + "</tbody>" +
          "</table>" +
        "</div>" +

        '<h3 class="assessment-h3">Direct evidence in the record</h3>' +
        '<ul class="assessment-direct-list">' + (directRows || "<li><span>No direct evidence is recorded.</span></li>") + "</ul>" +
        '<p class="assessment-help">' + escapeHtml(memo.facts.verifiedContextCount) + " verified context item" + (memo.facts.verifiedContextCount === 1 ? "" : "s") + " and " + escapeHtml(memo.facts.reportedDirectCount) + " seller-reported direct claim" + (memo.facts.reportedDirectCount === 1 ? "" : "s") + " are recorded. Context only informs; it does not support a lot-level claim. Illustrative items are not counted as support.</p>" +

        '<h3 class="assessment-h3">Conditions before the buyer can rely on an unconditional inclusion decision</h3>' +
        (memo.conditions.length ? '<ol class="assessment-conditions">' + conditions + "</ol>" : "<p>The criteria are currently supported. The buyer should still record its own decision and any conditions.</p>") +

        "<h3 class=\"assessment-h3\">Participation</h3>" +
        '<p>The current governance items are a draft data-sharing record and an illustrative correction route. A live pilot would execute consent, data-use and correction terms with the cooperative before production data is used.</p>' +
        '<p class="assessment-caveat">' + escapeHtml(memo.caveat) + "</p>" +
        '<p class="assessment-caveat">' + escapeHtml(memo.commercialNote) + "</p>" +
        '<div class="assessment-memo-actions assessment-no-print">' +
          '<button class="btn" type="button" data-action="print">Print decision memo</button>' +
          '<button class="btn btn--ghost" type="button" data-action="export">Export case data</button>' +
          '<button class="btn btn--ghost" type="button" data-open-tab="evidence">Review the ledger</button>' +
        "</div>" +
      "</article>";
  }

  function applyTab() {
    document.querySelectorAll(".assessment-tab").forEach(function (button) {
      var active = button.dataset.tab === state.activeTab;
      button.setAttribute("aria-selected", active ? "true" : "false");
      button.setAttribute("tabindex", active ? "0" : "-1");
    });
    tabNames.forEach(function (name) {
      var panel = document.getElementById("panel-" + name);
      if (panel) panel.hidden = name !== state.activeTab;
    });
  }

  function activateTab(name) {
    if (tabNames.indexOf(name) === -1) return;
    state.activeTab = name;
    applyTab();
    var activeButton = document.getElementById("tab-" + name);
    if (activeButton && document.activeElement !== activeButton) {
      activeButton.focus();
    }
  }

  function renderAll() {
    renderRail();
    renderOverview();
    renderEvidence();
    renderAssessment();
    renderDecision();
    applyTab();
    if (!storageAvailable) {
      setStatus("Local storage is unavailable; changes last only on this page.");
    } else if (state.lastSavedAt) {
      setStatus("Saved locally at " + formatDateTime(state.lastSavedAt) + ".");
    } else {
      setStatus("Illustrative case loaded.");
    }
  }

  function resetDemo() {
    if (!window.confirm("Reset the demonstration to its illustrative seed data? Any evidence you added in this browser will be removed.")) return;
    try {
      window.localStorage.removeItem(STORAGE_KEY);
    } catch (error) {
      storageAvailable = false;
    }
    state = freshState();
    filters = { status: "all", level: "all" };
    saveState();
    renderAll();
    activateTab("overview");
    setStatus("Demonstration reset to the illustrative seed.");
  }

  function exportCase() {
    var payload = {
      exportedAt: new Date().toISOString(),
      meta: data.meta,
      case: data.case,
      sources: data.sources,
      criteria: data.criteria,
      evidence: state.evidence,
      assessment: logic.assess(data.criteria, state.evidence),
      memo: logic.buildMemo(data, state.evidence),
      activity: state.activity
    };
    var blob = new Blob([JSON.stringify(payload, null, 2)], { type: "application/json" });
    var url = URL.createObjectURL(blob);
    var link = document.createElement("a");
    link.href = url;
    link.download = "nxus-evidence-room-case.json";
    document.body.appendChild(link);
    link.click();
    link.remove();
    window.setTimeout(function () { URL.revokeObjectURL(url); }, 1000);
    setStatus("Case data exported.");
  }

  function showFormError(message) {
    var error = document.getElementById("evidence-form-error");
    if (!error) return;
    error.textContent = message;
    error.hidden = false;
  }

  function addEvidence(form) {
    var formData = new FormData(form);
    var input = {
      title: formData.get("title"),
      criterionId: formData.get("criterionId"),
      status: formData.get("status"),
      level: formData.get("level"),
      value: formData.get("value"),
      unit: formData.get("unit"),
      period: formData.get("period"),
      scope: formData.get("scope"),
      source: formData.get("source"),
      method: formData.get("method"),
      limitations: formData.get("limitations")
    };
    var validation = logic.validateEvidence(input);
    if (!validation.ok) {
      showFormError(validation.errors.join(" "));
      return;
    }
    var values = validation.values;
    state.evidence.push({
      id: "ev-user-" + Date.now(),
      title: values.title,
      criterionIds: [values.criterionId],
      status: values.status,
      level: values.level,
      scope: values.scope,
      value: values.value,
      displayValue: values.value || (values.status === "unknown" ? "No reviewed observation" : "No value supplied"),
      unit: values.unit,
      period: values.period,
      geography: data.case.product.origin,
      method: values.method,
      sourceId: null,
      source: values.source,
      limitations: values.limitations,
      whatItMeans: "Added in this demonstration.",
      addedBy: "demo-user",
      addedAt: new Date().toISOString()
    });
    addEvent("evidence.added", "Evidence added", values.title + " — " + logic.STATUS_LABELS[values.status]);
    filters = { status: "all", level: "all" };
    saveState();
    renderAll();
    activateTab("evidence");
    setStatus("Evidence added and saved in this browser.");
  }

  function removeEvidence(id) {
    var item = state.evidence.find(function (entry) { return entry.id === id; });
    if (!item || item.addedBy !== "demo-user") return;
    if (!window.confirm("Remove this demonstration addition from the ledger?")) return;
    state.evidence = state.evidence.filter(function (entry) { return entry.id !== id; });
    addEvent("evidence.removed", "Demonstration addition removed", item.title);
    saveState();
    renderAll();
    activateTab("evidence");
    setStatus("Evidence removed and the record updated.");
  }

  function handlePrint() {
    activateTab("decision");
    window.print();
  }

  function init() {
    state = loadState();
    var hash = window.location.hash.replace(/^#/, "");
    if (tabNames.indexOf(hash) !== -1) state.activeTab = hash;

    renderAll();

    document.addEventListener("click", function (event) {
      var openButton = event.target.closest("[data-open-tab]");
      if (openButton) {
        event.preventDefault();
        activateTab(openButton.dataset.openTab);
        if (!openButton.closest(".assessment-tabs")) {
          document.querySelector(".assessment-shell").scrollIntoView({ behavior: "smooth", block: "start" });
        }
        return;
      }
      var actionButton = event.target.closest("[data-action]");
      if (actionButton) {
        var action = actionButton.dataset.action;
        if (action === "reset") resetDemo();
        if (action === "export") exportCase();
        if (action === "print") handlePrint();
        return;
      }
      var removeButton = event.target.closest("[data-remove-evidence]");
      if (removeButton) {
        removeEvidence(removeButton.dataset.removeEvidence);
      }
    });

    document.addEventListener("change", function (event) {
      if (event.target.id === "evidence-filter-status") {
        filters.status = event.target.value;
        renderEvidenceCards();
      }
      if (event.target.id === "evidence-filter-level") {
        filters.level = event.target.value;
        renderEvidenceCards();
      }
    });

    document.addEventListener("submit", function (event) {
      if (event.target.id !== "evidence-form") return;
      event.preventDefault();
      addEvidence(event.target);
    });

    document.querySelectorAll(".assessment-tab").forEach(function (button) {
      button.addEventListener("click", function () {
        activateTab(button.dataset.tab);
      });
    });

    var tablist = document.querySelector(".assessment-tabs");
    if (tablist) {
      tablist.addEventListener("keydown", function (event) {
        var currentIndex = tabNames.indexOf(state.activeTab);
        var nextIndex = currentIndex;
        if (event.key === "ArrowRight") nextIndex = (currentIndex + 1) % tabNames.length;
        else if (event.key === "ArrowLeft") nextIndex = (currentIndex - 1 + tabNames.length) % tabNames.length;
        else if (event.key === "Home") nextIndex = 0;
        else if (event.key === "End") nextIndex = tabNames.length - 1;
        else return;
        event.preventDefault();
        activateTab(tabNames[nextIndex]);
      });
    }
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", init);
  } else {
    init();
  }
})();
