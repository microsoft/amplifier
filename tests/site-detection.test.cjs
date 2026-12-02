const { test } = require('node:test');
const assert = require('node:assert/strict');
const { target } = require('../site/app.js');

test('ambiguous or unsupported systems never receive an architecture guess', () => {
  for (const [platform, arch] of [['Windows', ''], ['Linux', 'x86'], ['Android', 'arm'], ['iPhone', 'arm']])
    assert.equal(target(platform, arch), null);
});
test('Windows ARM never receives the x64 link', () => {
  assert.equal(target('Windows', 'arm'), 'windows-arm64');
  assert.equal(target('Windows', 'x86'), 'windows-x64');
});
test('Mac selects the universal package, subject to DOM equality check', () => {
  assert.equal(target('macOS', 'arm'), 'mac-arm64');
  assert.equal(target('MacIntel', ''), 'mac-arm64');
});
