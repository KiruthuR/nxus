/* nxus Evidence Room assessment rules.
   Shared by the browser and Node tests. No dependencies. */
(function (root, factory) {
  if (typeof module === "object" && module.exports) {
    module.exports = factory();
  } else {
    root.nxus_ASSESSMENT_LOGIC = factory();
  }
})(typeof globalThis !== "undefined" ? globalThis : this, function () {
  "use strict";

  var STATUS_ORDER = ["verified", "reported", "illustrative", "unknown"];
  var STATUS_LABELS = {
    verified: "Verified source",
    reported: "Reported claim",
    illustrative: "Illustrative",
    unknown: "Not known"
  };
  var LEVEL_LABELS = {
    direct: "Direct record",
    context: "Context only"
  };
  var CRITERION_LABELS = {
    supported: "Supported",
    partial: "Conditional",
    "not-yet": "Not yet supported"
  };
  var DECISION_LABELS = {
    ready: "Ready for buyer decision",
    conditional: "Conditional next step",
    "not-yet": "Not yet sufficient"
  };

  function isStatus(value) {
    return STATUS_ORDER.indexOf(value) !== -1;
  }

  function isLevel(value) {
    return value === "direct" || value === "context";
  }

  function emptyCounts() {
    return {
      verified: 0,
      reported: 0,
      illustrative: 0,
      unknown: 0,
      total: 0
    };
  }

  function countStatus(items) {
    var counts = emptyCounts();
    (items || []).forEach(function (item) {
      if (isStatus(item.status)) {
        counts[item.status] += 1;
      }
      counts.total += 1;
    });
    return counts;
  }

  function criterionItems(criterion, evidence) {
    var ids = new Set(criterion.evidenceIds || []);
    return (evidence || []).filter(function (item) {
      return ids.has(item.id) || (item.criterionIds || []).indexOf(criterion.id) !== -1;
    });
  }

  function criterionSummary(criterion, evidence) {
    var items = criterionItems(criterion, evidence);
    var directItems = items.filter(function (item) { return item.level === "direct"; });
    var contextItems = items.filter(function (item) { return item.level === "context"; });
    var directCounts = countStatus(directItems);
    var contextCounts = countStatus(contextItems);
    var status = "not-yet";

    if (directCounts.verified > 0) {
      status = "supported";
    } else if (directCounts.reported > 0) {
      status = "partial";
    }

    return {
      id: criterion.id,
      name: criterion.name,
      description: criterion.description,
      nextEvidence: criterion.nextEvidence,
      status: status,
      statusLabel: CRITERION_LABELS[status],
      items: items,
      directItems: directItems,
      contextItems: contextItems,
      directCounts: directCounts,
      contextCounts: contextCounts
    };
  }

  function assess(criteria, evidence) {
    var summaries = (criteria || []).map(function (criterion) {
      return criterionSummary(criterion, evidence);
    });
    var counts = countStatus(evidence);
    var supported = summaries.filter(function (item) { return item.status === "supported"; });
    var partial = summaries.filter(function (item) { return item.status === "partial"; });
    var notYet = summaries.filter(function (item) { return item.status === "not-yet"; });
    var decisionState = "conditional";

    if (summaries.length > 0 && supported.length === summaries.length) {
      decisionState = "ready";
    } else if (notYet.length > 0) {
      decisionState = "not-yet";
    }

    var conclusions = {
      ready: "The current record supports referring the case to the buyer's decision process. The buyer still decides; the record is not an approval, certification or legal opinion.",
      conditional: "The record supports a conditional next step. The seller-reported items are claims to verify, not confirmed conditions. The buyer should use the conditions below as the evidence plan.",
      "not-yet": "The record is not yet sufficient for this decision. The conditions below form the evidence plan."
    };

    return {
      criteria: summaries,
      counts: counts,
      supported: supported,
      partial: partial,
      notYet: notYet,
      decisionState: decisionState,
      decisionLabel: DECISION_LABELS[decisionState],
      conclusion: conclusions[decisionState],
      conditions: summaries
        .filter(function (item) { return item.status !== "supported"; })
        .map(function (item) {
          return {
            criterionId: item.id,
            criterion: item.name,
            status: item.status,
            statusLabel: item.statusLabel,
            nextEvidence: item.nextEvidence
          };
        })
    };
  }

  function itemLabel(item) {
    if (!item) return "";
    if (item.displayValue) return item.title + " — " + item.displayValue;
    if (item.value !== null && item.value !== undefined) return item.title + " — " + item.value;
    return item.title;
  }

  function buildMemo(caseData, evidence) {
    var result = assess(caseData.criteria, evidence);
    var itemsById = {};
    (evidence || []).forEach(function (item) { itemsById[item.id] = item; });

    function pick(status, level) {
      return (evidence || []).filter(function (item) {
        return item.status === status && item.level === level;
      });
    }

    var contextVerified = pick("verified", "context");
    var directVerified = pick("verified", "direct");
    var directReported = pick("reported", "direct");
    var directIllustrative = pick("illustrative", "direct");
    var directUnknown = pick("unknown", "direct");

    var decision = caseData.case.decision;

    return {
      decisionState: result.decisionState,
      decisionLabel: result.decisionLabel,
      conclusion: result.conclusion,
      question: decision.question,
      owner: decision.owner,
      timing: decision.timing,
      decisionType: decision.type,
      counts: result.counts,
      criteria: result.criteria,
      conditions: result.conditions,
      contextVerified: contextVerified,
      directVerified: directVerified,
      directReported: directReported,
      directIllustrative: directIllustrative,
      directUnknown: directUnknown,
      facts: {
        verifiedContextCount: contextVerified.length,
        verifiedDirectCount: directVerified.length,
        reportedDirectCount: directReported.length,
        illustrativeDirectCount: directIllustrative.length,
        unknownDirectCount: directUnknown.length
      },
      caveat: "This is an evidence and decision record. It does not set a price, monetary valuation, certification or legal due-diligence statement.",
      notes: caseData.meta.notice,
      commercialNote: caseData.meta.commercialNote
    };
  }

  function validateEvidence(input) {
    var errors = [];
    var title = String(input.title || "").trim();
    var criterionId = String(input.criterionId || "").trim();
    var status = String(input.status || "").trim();
    var level = String(input.level || "").trim();
    var scope = String(input.scope || "").trim();
    var source = String(input.source || "").trim();
    var method = String(input.method || "").trim();
    var limitations = String(input.limitations || "").trim();
    var value = String(input.value || "").trim();
    var unit = String(input.unit || "").trim();
    var period = String(input.period || "").trim();

    if (!title) errors.push("Add a title.");
    if (!criterionId) errors.push("Choose the criterion the evidence applies to.");
    if (!isStatus(status)) errors.push("Choose an evidence status.");
    if (!isLevel(level)) errors.push("Choose whether this is a direct record or context only.");
    if (!scope) errors.push("State the scope, such as lot, cooperative or country.");
    if (!limitations) errors.push("State the limitation or uncertainty.");

    if (status === "verified") {
      if (!source) errors.push("A verified source needs a source name or reference.");
      if (!method) errors.push("A verified source needs a method or review note.");
    }

    if (status === "reported" || status === "illustrative") {
      if (!source) errors.push("A reported or illustrative item needs a source name or reference.");
    }

    if (status === "unknown" && value) {
      errors.push("An unknown item cannot carry a value.");
    }

    return {
      ok: errors.length === 0,
      errors: errors,
      values: {
        title: title,
        criterionId: criterionId,
        status: status,
        level: level,
        scope: scope,
        value: value || null,
        unit: unit || null,
        period: period || null,
        source: source || (status === "unknown" ? "No reviewed source" : ""),
        method: method || (status === "unknown" ? "No reviewed method or measurement." : ""),
        limitations: limitations
      }
    };
  }

  return {
    STATUS_ORDER: STATUS_ORDER,
    STATUS_LABELS: STATUS_LABELS,
    LEVEL_LABELS: LEVEL_LABELS,
    CRITERION_LABELS: CRITERION_LABELS,
    DECISION_LABELS: DECISION_LABELS,
    countStatus: countStatus,
    criterionSummary: criterionSummary,
    assess: assess,
    buildMemo: buildMemo,
    validateEvidence: validateEvidence,
    itemLabel: itemLabel,
    isStatus: isStatus,
    isLevel: isLevel
  };
});
