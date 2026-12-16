/* Tests for Product Lens comparability rules.
   Run from the repository root (nxus/):
       node web/assets/tests/compare-logic.test.js
   Reads data/lens/*.json directly so the test does not depend on a browser. */
'use strict';

const fs = require('fs');
const path = require('path');
const assert = require('assert');

const ROOT = path.resolve(__dirname, '..', '..', '..');
const DATA = path.join(ROOT, 'data', 'lens');
const C = require(path.join(ROOT, 'web', 'assets', 'compare-logic.js'));

function read(name) {
  return JSON.parse(fs.readFileSync(path.join(DATA, name), 'utf8'));
}

const lens = {
  products: read('products.json'),
  regions: read('regions.json'),
  dimensions: read('dimensions.json'),
  observations: read('observations.json'),
  relationships: read('relationships.json'),
  sources: read('sources.json')
};

function bySlug(slug) {
  return lens.products.filter(p => p.slug === slug)[0];
}

function rowsFor(a, b) {
  const result = C.comparePair(lens, bySlug(a), bySlug(b));
  const rows = {};
  result.rows.forEach(r => { rows[r.metric] = r; });
  return rows;
}

let passed = 0;
function check(name, fn) {
  try {
    fn();
    passed += 1;
    console.log('ok  ' + name);
  } catch (err) {
    console.error('FAIL ' + name + ': ' + err.message);
    process.exitCode = 1;
  }
}

check('baseline: three products, sixteen observations', () => {
  assert.strictEqual(lens.products.length, 3);
  assert.strictEqual(lens.observations.length, 16);
  assert.strictEqual(lens.relationships.length, 16);
});

check('water stress is comparable across coffee and cotton (same source, scope, year)', () => {
  const rows = rowsFor('coffee', 'cotton');
  assert.strictEqual(rows.water_stress.comparability.status, 'comparable');
  assert.strictEqual(rows.water_stress.a.display_value, '32.3%');
  assert.strictEqual(rows.water_stress.b.display_value, '66.5%');
});

check('forest and agricultural land are comparable across coffee and cotton', () => {
  const rows = rowsFor('coffee', 'cotton');
  assert.strictEqual(rows.forest_area_share.comparability.status, 'comparable');
  assert.strictEqual(rows.agricultural_land_share.comparability.status, 'comparable');
});

check('irrigated land is NOT comparable for coffee vs cotton (2020 vs 2024)', () => {
  const rows = rowsFor('coffee', 'cotton');
  assert.strictEqual(rows.irrigated_land_share.comparability.status, 'not_comparable');
  assert.ok(/Reporting periods differ/.test(rows.irrigated_land_share.comparability.reason));
});

check('soil is NOT comparable across coffee and cotton (only cotton has a reviewed estimate)', () => {
  const rows = rowsFor('coffee', 'cotton');
  assert.strictEqual(rows.soil_organic_carbon_0_5.comparability.status, 'not_comparable');
  assert.strictEqual(rows.soil_organic_carbon_0_5.a.evidence_status, 'unknown');
  assert.strictEqual(rows.soil_organic_carbon_0_5.b.display_value, '7.6 g/kg');
});

check('cotton vs cocoa: irrigated land is comparable (both 2024)', () => {
  const rows = rowsFor('cotton', 'cocoa');
  assert.strictEqual(rows.irrigated_land_share.comparability.status, 'comparable');
  assert.strictEqual(rows.water_stress.comparability.status, 'comparable');
});

check('cotton vs cocoa: soil is NOT comparable (only cotton has a value)', () => {
  const rows = rowsFor('cotton', 'cocoa');
  assert.strictEqual(rows.soil_organic_carbon_0_5.comparability.status, 'not_comparable');
});

check('cotton vs cocoa: the producer claim is never compared numerically', () => {
  const rows = rowsFor('cotton', 'cocoa');
  assert.strictEqual(rows.shade_grown_claim.comparability.status, 'not_comparable');
  assert.strictEqual(rows.shade_grown_claim.b.evidence_status, 'reported');
});

check('coffee vs cocoa: soil is no_data (both unknown, not treated as equal)', () => {
  const rows = rowsFor('coffee', 'cocoa');
  assert.strictEqual(rows.soil_organic_carbon_0_5.comparability.status, 'no_data');
  assert.strictEqual(rows.irrigated_land_share.comparability.status, 'not_comparable');
});

check('coffee vs cocoa: producer claim on cocoa is not comparable', () => {
  const rows = rowsFor('coffee', 'cocoa');
  assert.strictEqual(rows.shade_grown_claim.comparability.status, 'not_comparable');
  assert.strictEqual(rows.shade_grown_claim.a, null);
});

check('hasValue treats unknown and null as missing', () => {
  assert.strictEqual(C.hasValue({ evidence_status: 'unknown', value: null }), false);
  assert.strictEqual(C.hasValue({ evidence_status: 'verified', value: 12 }), true);
  assert.strictEqual(C.hasValue(null), false);
});

check('scopeLevel distinguishes country from region', () => {
  assert.strictEqual(C.scopeLevel('Country (India)'), 'country');
  assert.strictEqual(C.scopeLevel('Region (point estimate at 22.30°N, 71.50°E, Gujarat)'), 'region');
});

check('every product pair produces rows in the fixed indicator order', () => {
  const result = C.comparePair(lens, bySlug('coffee'), bySlug('cocoa'));
  const metrics = result.rows.map(r => r.metric);
  assert.deepStrictEqual(metrics, [
    'water_stress',
    'soil_organic_carbon_0_5',
    'forest_area_share',
    'agricultural_land_share',
    'irrigated_land_share',
    'shade_grown_claim'
  ]);
});

console.log('\n' + passed + ' checks passed');
if (process.exitCode) console.log('some checks failed');
