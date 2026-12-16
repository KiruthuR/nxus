/* Comparability rules for Nxus Product Lens.
   Shared by the browser (window.NXUS_COMPARE) and by Node tests. */
(function (root, factory) {
  if (typeof module === 'object' && module.exports) module.exports = factory();
  else root.NXUS_COMPARE = factory();
})(typeof self !== 'undefined' ? self : this, function () {
  'use strict';

  var METRIC_LABELS = {
    water_stress: { label: 'Water stress', note: 'Freshwater withdrawal as a share of available freshwater resources' },
    soil_organic_carbon_0_5: { label: 'Soil organic carbon, 0–5 cm', note: 'Modelled mean from SoilGrids' },
    forest_area_share: { label: 'Forest area', note: 'Share of land area' },
    agricultural_land_share: { label: 'Agricultural land', note: 'Share of land area' },
    irrigated_land_share: { label: 'Irrigated agricultural land', note: 'Share of agricultural land' },
    shade_grown_claim: { label: 'Shade-grown agroforestry', note: 'Producer claim' }
  };

  var ORDER = [
    'water_stress',
    'soil_organic_carbon_0_5',
    'forest_area_share',
    'agricultural_land_share',
    'irrigated_land_share',
    'shade_grown_claim'
  ];

  function hasValue(obs) {
    return !!obs && obs.evidence_status !== 'unknown' && obs.value !== null && obs.value !== undefined;
  }

  function scopeLevel(scope) {
    var s = String(scope || '').toLowerCase();
    if (s.indexOf('country') === 0) return 'country';
    if (s.indexOf('region') === 0) return 'region';
    return 'other';
  }

  function metricMap(lens, product) {
    var rels = lens.relationships.filter(function (r) { return r.product_id === product.id; });
    var ids = {};
    rels.forEach(function (r) { ids[r.observation_id] = true; });
    var map = {};
    lens.observations.forEach(function (o) {
      if (ids[o.id]) {
        if (!map[o.metric_id]) map[o.metric_id] = [];
        map[o.metric_id].push(o);
      }
    });
    return map;
  }

  function pickObservation(list) {
    if (!list || !list.length) return null;
    for (var i = 0; i < list.length; i++) {
      if (hasValue(list[i])) return list[i];
    }
    return list[0];
  }

  function comparability(a, b) {
    if (!a && !b) {
      return {
        status: 'no_data', css: 'comp--nodata', label: 'No observation for either product',
        reason: 'Neither product has an observation included for this indicator.'
      };
    }
    if (!a || !b) {
      return {
        status: 'not_comparable', css: 'comp--nocompare', label: 'Cannot compare',
        reason: 'Only one product has an observation for this indicator; the other has none. A missing value is not a performance signal.'
      };
    }
    var aHas = hasValue(a);
    var bHas = hasValue(b);
    if (!aHas && !bHas) {
      var bothUnknown = a.evidence_status === 'unknown' && b.evidence_status === 'unknown';
      return {
        status: bothUnknown ? 'no_data' : 'not_comparable',
        css: bothUnknown ? 'comp--nodata' : 'comp--nocompare',
        label: bothUnknown ? 'No observation for either product' : 'Cannot compare',
        reason: bothUnknown
          ? 'Both products report this indicator as not known. Two gaps are not a comparison.'
          : 'Neither product has a numeric observation for this indicator.'
      };
    }
    if (!aHas || !bHas) {
      var nonNumeric = aHas ? b : a;
      var reason = nonNumeric.evidence_status === 'reported'
        ? 'One product has a producer-reported claim, not a numeric observation; the other has a numeric value.'
        : 'Only one product has a numeric observation; the other reports this indicator as not known.';
      return { status: 'not_comparable', css: 'comp--nocompare', label: 'Cannot compare', reason: reason };
    }
    if (a.observation_type !== 'quantitative' || b.observation_type !== 'quantitative') {
      return {
        status: 'not_comparable', css: 'comp--nocompare', label: 'Cannot compare',
        reason: 'At least one entry is a qualitative claim or context note, not a numeric measurement.'
      };
    }
    if (a.evidence_status !== 'verified' || b.evidence_status !== 'verified') {
      return {
        status: 'not_comparable', css: 'comp--nocompare', label: 'Cannot compare',
        reason: 'At least one value is not backed by a verified source.'
      };
    }
    if (a.unit !== b.unit) {
      return {
        status: 'not_comparable', css: 'comp--nocompare', label: 'Cannot compare',
        reason: 'Units differ (' + a.unit + ' vs ' + b.unit + ').'
      };
    }
    if (a.source_id !== b.source_id) {
      return {
        status: 'not_comparable', css: 'comp--nocompare', label: 'Cannot compare',
        reason: 'The values come from different sources or methods.'
      };
    }
    if (scopeLevel(a.geographic_scope) !== scopeLevel(b.geographic_scope)) {
      return {
        status: 'not_comparable', css: 'comp--nocompare', label: 'Cannot compare',
        reason: 'The geographic scopes differ (for example a country-level indicator and a point estimate).'
      };
    }
    if (String(a.period_start) !== String(b.period_start) || String(a.period_end) !== String(b.period_end)) {
      return {
        status: 'not_comparable', css: 'comp--nocompare', label: 'Cannot compare',
        reason: 'Reporting periods differ (' + (a.period_start || 'not stated') + ' vs ' + (b.period_start || 'not stated') + ').'
      };
    }
    return {
      status: 'comparable', css: 'comp--comparable', label: 'Comparable',
      reason: 'Same indicator, unit, source, scope and reporting year.'
    };
  }

  function comparePair(lens, productA, productB) {
    var mapA = metricMap(lens, productA);
    var mapB = metricMap(lens, productB);
    var metrics = [];
    ORDER.forEach(function (m) {
      if (mapA[m] || mapB[m]) metrics.push(m);
    });
    var rows = metrics.map(function (metric) {
      var a = pickObservation(mapA[metric]);
      var b = pickObservation(mapB[metric]);
      var c = comparability(a, b);
      return {
        metric: metric,
        label: (METRIC_LABELS[metric] || {}).label || metric,
        note: (METRIC_LABELS[metric] || {}).note || '',
        a: a || null,
        b: b || null,
        comparability: c
      };
    });
    return { productA: productA, productB: productB, rows: rows };
  }

  return {
    METRIC_LABELS: METRIC_LABELS,
    ORDER: ORDER,
    comparePair: comparePair,
    comparability: comparability,
    metricMap: metricMap,
    hasValue: hasValue,
    scopeLevel: scopeLevel
  };
});
