// Verify the frozen synthetic state contract and the committed report.
// No network, model, evaluator changes, or automatic snapshot updates.
'use strict';
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const {spawnSync} = require('node:child_process');
try {
  const run = spawnSync(process.execPath, [path.join(__dirname, 'formal-checks.js')], {encoding: 'utf8'});
  if (run.error) throw run.error;
  assert.equal(run.status, 0, 'Formal checks process failed');
  const actual = run.stdout;
  const {coarse, strict, vectors} = JSON.parse(actual);
  assert.equal(coarse.total, 648, 'Coarse enumeration count');
  assert.equal(coarse.overlap, 0, 'Overlapping formal verdicts');
  assert.equal(coarse.disagree, 0, 'Formula/decision disagreement');
  assert.equal(Object.values(coarse.results).reduce((a, b) => a+b, 0), coarse.total);
  assert.equal(strict.total, 1920, 'Strict enumeration count');
  assert.equal(strict.valid, 15);
  assert.equal(strict.reject, 1905);
  assert.equal(strict.formal, 5);
  assert.equal(strict.other, 10);
  assert.equal(strict.valid + strict.reject, strict.total);
  assert.equal(strict.formal + strict.other, strict.valid);
  assert.equal(strict.overlap, 0);
  assert.equal(strict.rejectFormal, 0);
  assert.equal(vectors.total, 43, 'Frozen vector count');
  assert.equal(vectors.results.length, vectors.total);
  assert.equal(new Set(vectors.results.map(v => v.name)).size, vectors.total);
  assert.equal(vectors.passed, vectors.total);
  assert.deepEqual(vectors.failed, []);
  assert.ok(vectors.results.every(v => v.expected === v.actual), 'Vector assertion failed');
  const expected = fs.readFileSync(path.join(__dirname, 'formal-checks-result.json'), 'utf8');
  // Git can check out LF text as CRLF on Windows; everything else must agree.
  const normalizeEol = text => text.replace(/\r\n/g, '\n');
  assert.ok(normalizeEol(actual) === normalizeEol(expected),
            'Generated report differs from committed formal-checks-result.json');
  console.log('Formal checks verified: 648/1920 states, 43/43 vectors; report matches.');
} catch (error) {
  console.error('Formal verification failed:', error.message);
  process.exitCode = 1;
}
