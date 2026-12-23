#!/usr/bin/env node
// Execute the ai_stamp Splunk drop filter against the role defaults.
const assert = require('node:assert/strict');
const fs = require('node:fs');
const vm = require('node:vm');

const role = require('./collection_roles.cjs').observabilityRole('cribl_stream');
const defaultsPath = `${role}/defaults/main/41-agent-telemetry.yml`;
const templatePath = `${role}/templates/pipelines/ai_stamp/conf.yml.j2`;
const defaults = fs.readFileSync(defaultsPath, 'utf8');
const template = fs.readFileSync(templatePath, 'utf8');

function readList(name) {
  const match = defaults.match(new RegExp(`^${name}:(?: \\[\\]|\\n((?:[ \\t]+- [^\\n]*\\n)+))`, 'm'));
  assert.ok(match, `${name} is a YAML list in the defaults`);
  if (match[0].endsWith('[]')) return [];
  return [...match[1].matchAll(/^[ \t]+- ([^\n]+)$/gm)].map((item) => item[1].trim());
}

const dropInputs = readList('cribl_stream_ai_splunk_drop_inputs');
const keepSourcetypes = readList('cribl_stream_ai_splunk_keep_sourcetypes');

function compileFilter() {
  const line = template.match(/^ *filter: "([^"]*cribl_stream_ai_splunk_keep_sourcetypes[^"]*)"$/m);
  assert.ok(line, 'the ai_stamp drop filter is one double-quoted line');
  const rendered = line[1]
    .replace("{% for input_id in cribl_stream_ai_splunk_drop_inputs | default([]) %} || __inputId.includes('{{ input_id }}'){% endfor %}",
      () => dropInputs.map((inputId) => ` || __inputId.includes(${JSON.stringify(inputId)})`).join(''))
    .replace("{% for _sourcetype in cribl_stream_ai_splunk_keep_sourcetypes | default([]) %}'{{ _sourcetype }}'{{ ', ' if not loop.last else '' }}{% endfor %}",
      () => keepSourcetypes.map((sourcetype) => `'${sourcetype}'`).join(', '));
  assert.ok(!rendered.includes('{{') && !rendered.includes('{%'),
    'default values resolve every template expression');
  assert.ok(!/=>|\bfunction\b|\b(?:let|const|var)\s/.test(rendered),
    'the filter declares nothing');
  return rendered;
}

function drops(filter, event) {
  return vm.runInNewContext(filter, event);
}

assert.deepEqual(keepSourcetypes, ['claude:cli:delegation', 'claude:cli:history'],
  'the defaults keep structured delegation and history events');

const filter = compileFilter();
assert.equal(drops(filter, {
  __inputId: 'in_ai_claude_code:in_ai_claude_code',
  sourcetype: 'claude:cli:delegation',
}), false, 'keeps Claude delegation events');
assert.equal(drops(filter, {
  __inputId: 'in_ai_claude_code:in_ai_claude_code',
  sourcetype: 'claude:cli:history',
}), false, 'keeps Claude history events');
assert.equal(drops(filter, {
  __inputId: 'in_ai_claude_code:in_ai_claude_code',
  sourcetype: 'claude:cli:session',
}), true, 'drops raw Claude session transcripts');
assert.equal(drops(filter, { __inputId: 'in_other:in_other' }), false,
  'keeps events from other inputs with no sourcetype');

console.log('Cribl ai_stamp Splunk drop filter tests passed.');
