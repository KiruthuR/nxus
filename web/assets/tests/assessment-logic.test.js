/* Tests for the nxus Evidence Room assessment rules.
   Run from the repository root:
       node web/assets/tests/assessment-logic.test.js */
'use strict';

const fs = require('fs');
const path = require('path');
const assert = require('assert');

const ROOT = path.resolve(__dirname, '..', '..', '..');
const logic = require(path.join(ROOT, 'web', 'assets', 'assessment-logic.js'));
const data = JSON.parse(fs.readFileSync(path.join(ROOT, 'data', 'assessment', 'kenya-coffee.json'), 'utf8'));

let passed = 0;
function check(name, fn) {
  try {
    fn();
    passed += 1;
    console.log('ok  ' + name);
  } catch (error) {
    console.error('FAIL ' + name + ': ' + error.message);
    process.exitCode = 1;
  }
}

check('seed case is illustrative and has 16 evidence items', () => {
  assert.strictEqual(data.meta.illustrative, true);
  assert.strictEqual(data.evidence.length, 16);
  assert.strictEqual(data.criteria.length, 6);
});

check('status counts follow the evidence labels', () => {
  assert.deepStrictEqual(logic.countStatus(data.evidence), {
    verified: 4,
    reported: 7,
    illustrative: 3,
    unknown: 2,
    total: 16
  });
});

check('all six criteria are conditional on the seed case', () => {
  const result = logic.assess(data.criteria, data.evidence);
  assert.strictEqual(result.decisionState, 'conditional');
  assert.strictEqual(result.decisionLabel, 'Conditional next step');
  assert.strictEqual(result.criteria.length, 6);
  result.criteria.forEach((criterion) => {
    assert.strictEqual(criterion.status, 'partial', criterion.name);
  });
  assert.strictEqual(result.conditions.length, 6);
  assert.match(result.conclusion, /conditional next step/i);
});

check('country context is counted separately from direct evidence', () => {
  const ecological = logic.assess(data.criteria, data.evidence).criteria.find((item) => item.id === 'ecological');
  assert.strictEqual(ecological.directCounts.reported, 1);
  assert.strictEqual(ecological.directCounts.verified, 0);
  assert.strictEqual(ecological.contextCounts.verified, 4);
  assert.strictEqual(ecological.status, 'partial');
});

check('illustrative direct evidence does not support a criterion', () => {
  const criterion = {
    id: 'test',
    name: 'Test criterion',
    description: 'Test',
    evidenceIds: [],
    nextEvidence: 'Add a verified record.'
  };
  const items = [{
    id: 'test-evidence',
    title: 'Illustrative item',
    status: 'illustrative',
    level: 'direct',
    criterionIds: ['test']
  }];
  const result = logic.criterionSummary(criterion, items);
  assert.strictEqual(result.status, 'not-yet');
  assert.strictEqual(result.statusLabel, 'Not yet supported');
});

check('a direct verified item supports a criterion and can make the case ready', () => {
  const evidence = data.evidence.map((item) => ({ ...item }));
  const addVerified = (criterionId, index) => {
    evidence.push({
      id: 'test-verified-' + index,
      title: 'Verified test item',
      status: 'verified',
      level: 'direct',
      criterionIds: [criterionId]
    });
  };
  data.criteria.forEach((criterion, index) => addVerified(criterion.id, index));
  const result = logic.assess(data.criteria, evidence);
  assert.strictEqual(result.decisionState, 'ready');
  assert.strictEqual(result.decisionLabel, 'Ready for buyer decision');
  assert.strictEqual(result.supported.length, 6);
  assert.strictEqual(result.conditions.length, 0);
});

check('reported direct evidence is conditional but context does not support', () => {
  const criterion = {
    id: 'test',
    name: 'Test criterion',
    description: 'Test',
    evidenceIds: [],
    nextEvidence: 'Verify the claim.'
  };
  const reported = {
    id: 'reported-1',
    title: 'Reported item',
    status: 'reported',
    level: 'direct',
    criterionIds: ['test']
  };
  assert.strictEqual(logic.criterionSummary(criterion, [reported]).status, 'partial');
  const unknown = { ...reported, id: 'unknown-1', status: 'unknown' };
  assert.strictEqual(logic.criterionSummary(criterion, [unknown]).status, 'not-yet');
});

check('validation requires source, method and limitation for verified evidence', () => {
  const result = logic.validateEvidence({
    title: 'Soil sample',
    criterionId: 'production',
    status: 'verified',
    level: 'direct',
    scope: 'Production unit',
    source: '',
    method: '',
    limitations: ''
  });
  assert.strictEqual(result.ok, false);
  assert.ok(result.errors.some((message) => /verified source needs a source/i.test(message)));
  assert.ok(result.errors.some((message) => /method or review note/i.test(message)));
});

check('validation rejects a value on an unknown item', () => {
  const result = logic.validateEvidence({
    title: 'Not yet measured',
    criterionId: 'production',
    status: 'unknown',
    level: 'direct',
    scope: 'Production unit',
    value: '42',
    limitations: 'No measurement exists.'
  });
  assert.strictEqual(result.ok, false);
  assert.ok(result.errors.some((message) => /cannot carry a value/i.test(message)));
});

check('validation accepts a reported claim with a source and limitation', () => {
  const result = logic.validateEvidence({
    title: 'Cooperative water claim',
    criterionId: 'production',
    status: 'reported',
    level: 'direct',
    scope: 'Cooperative',
    source: 'Cooperative record',
    method: 'Self-reported',
    limitations: 'Not independently verified.'
  });
  assert.strictEqual(result.ok, true);
});

check('decision memo carries the caveat and the correct direct/context counts', () => {
  const memo = logic.buildMemo(data, data.evidence);
  assert.match(memo.caveat, /does not set a price, monetary valuation, certification/i);
  assert.strictEqual(memo.facts.verifiedContextCount, 4);
  assert.strictEqual(memo.facts.reportedDirectCount, 6);
  assert.strictEqual(memo.facts.unknownDirectCount, 2);
  assert.strictEqual(memo.decisionState, 'conditional');
});

console.log(`\n${passed} assessment checks passed.`);

if (passed !== 11) {
  console.error('Expected 11 assessment checks.');
  process.exitCode = 1;
}
