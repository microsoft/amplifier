const { test } = require('node:test');
const assert = require('node:assert/strict');
const { target } = require('../site/app.js');

test('ambiguous or unsupported systems never receive an architecture guess', () => {
  for (const [platform, arch] of [['Windows', ''], ['MacIntel', ''], ['macOS', ''], ['Linux', 'x86'], ['Android', 'arm'], ['iPhone', 'arm']])
    assert.equal(target(platform, arch), null);
});
test('Windows ARM never receives the x64 link', () => {
  assert.equal(target('Windows', 'arm'), 'windows-arm64');
  assert.equal(target('Windows', 'x86'), 'windows-x64');
});
test('Mac matches explicit architecture without guessing when unknown', () => {
  assert.equal(target('macOS', 'arm'), 'mac-arm64');
  assert.equal(target('macOS', 'x86'), 'mac-x64');
  assert.equal(target('MacIntel', 'x64'), 'mac-x64');
  assert.equal(target('MacIntel', ''), null);
});
test('Universal Mac download is suggested cleanly including on Safari without architecture hints', () => {
  assert.equal(target('MacIntel', '', { universalMac: true }), 'mac-universal');
  assert.equal(target('macOS', '', { universalMac: true }), 'mac-universal');
  assert.equal(target('macOS', 'arm', { universalMac: true }), 'mac-universal');
  assert.equal(target('macOS', 'x86', { universalMac: true }), 'mac-universal');
  assert.equal(target('Windows', '', { universalMac: true }), null);
  assert.equal(target('iPhone', 'arm', { universalMac: true }), null);
});
