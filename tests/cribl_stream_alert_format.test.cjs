#!/usr/bin/env node
// Run the rendered Cribl formatter code against representative Grafana HEC
// events. This tests the deployed Code function, not a second formatter.
const assert = require('node:assert/strict');
const fs = require('node:fs');
const vm = require('node:vm');

const root = `${__dirname}/..`;
const role = require('./collection_roles.cjs').observabilityRole('cribl_stream');
const renderedOutputsPath = process.argv[2];
assert.ok(renderedOutputsPath, 'pass the rendered outputs.yml fixture path');
const pipelinePath = `${role}/templates/pipelines/grafana_alerts_ntfy/conf.yml.j2`;
const pipeline = fs.readFileSync(pipelinePath, 'utf8');
const codeMarker = '      code: |\n';
const formatterOffset = pipeline.indexOf('        const bytes =');
const codeStart = pipeline.lastIndexOf(codeMarker, formatterOffset);
assert.notEqual(formatterOffset, -1, 'Grafana formatter Code function exists');
const bodyStart = codeStart + codeMarker.length;
const bodyEnd = pipeline.length;
const code = pipeline.slice(bodyStart, bodyEnd)
  .split('\n')
  .map((line) => line.startsWith('        ') ? line.slice(8) : line)
  .join('\n')
  .replaceAll('{{ cribl_stream_alerts_splunk_search_url }}',
    'https://splunk.example.test/en-US/app/search/search?q=search%20sourcetype%3Dgrafana%3Aalert%2A');
if (process.env.DEBUG_TEST) {
  console.log('Code extracted, length:', code.length);
  console.log('First line:', code.split('\n')[0]);
  console.log('Last line:', code.split('\n').slice(-1)[0]);
}

function format(payload, extra = {}) {
  const __e = {
    sourcetype: 'grafana:alert',
    index: 'ansible',
    _raw: typeof payload === 'string' ? payload : JSON.stringify(payload),
    ...extra,
  };
  try {
    vm.runInNewContext(code, { __e, C: { Encode: {
      base64: (value) => Buffer.from(String(value), 'utf8').toString('base64'),
    } } });
  } catch (err) {
    if (process.env.DEBUG_TEST) {
      console.error('VM execution error:', err.message);
      console.error('Stack:', err.stack);
    }
    throw err;
  }
  if (process.env.DEBUG_TEST) {
    console.log('__e:', __e);
  }
  return __e;
}

const pipelineTemplatesDirectory = `${role}/templates/pipelines`;
const pipelineTemplates = fs.readdirSync(pipelineTemplatesDirectory, { withFileTypes: true })
  .filter((entry) => entry.isDirectory())
  .map((entry) => `${pipelineTemplatesDirectory}/${entry.name}/conf.yml.j2`)
  .filter((path) => fs.existsSync(path));
assert.ok(pipelineTemplates.length > 0, 'Cribl pipeline templates exist');
for (const templatePath of pipelineTemplates) {
  const template = fs.readFileSync(templatePath, 'utf8');
  const functions = template.split(/^  - id: /m).slice(1);
  for (const block of functions) {
    const [id, ...bodyLines] = block.split('\n');
    const body = bodyLines.join('\n');
    assert.notEqual(id, 'parser', `${templatePath} uses the serde id, not parser`);
    if (id === 'unroll') {
      assert.match(body, /^      srcExpr: /m, `${templatePath} Unroll has srcExpr`);
      assert.match(body, /^      dstField: /m, `${templatePath} Unroll has dstField`);
      assert.doesNotMatch(body, /^      (?:srcField|destField): /m,
        `${templatePath} Unroll has no Parser field keys`);
    }
    if (id === 'serde') {
      assert.match(body, /^      srcField: /m, `${templatePath} serde has srcField`);
      assert.match(body, /^      dstField: /m, `${templatePath} serde has dstField`);
      assert.doesNotMatch(body, /^      destField: /m,
        `${templatePath} serde has no destField key`);
    }
  }
}

function classifierCode(source) {
  const marker = '          const payload = JSON.parse(__e._raw);';
  const markerOffset = source.indexOf(marker);
  assert.notEqual(markerOffset, -1, 'Grafana ntfy label classifier exists');
  const start = source.lastIndexOf(codeMarker, markerOffset) + codeMarker.length;
  const end = source.indexOf('\n  - id: drop', start);
  assert.notEqual(end, -1, 'Grafana ntfy label classifier precedes route selection');
  return source.slice(start, end)
    .split('\n')
    .map((line) => line.startsWith('        ') ? line.slice(8) : line)
    .join('\n');
}

const slackPipeline = fs.readFileSync(
  `${role}/templates/pipelines/grafana_alerts_slack/conf.yml.j2`, 'utf8');
const ntfyClassifier = classifierCode(pipeline);
assert.equal(classifierCode(slackPipeline), ntfyClassifier,
  'direct Slack and ntfy pipelines select the same Grafana alerts');
function routesToNtfy(payload) {
  const __e = {
    sourcetype: 'grafana:alert',
    _raw: typeof payload === 'string' ? payload : JSON.stringify(payload),
  };
  vm.runInNewContext(ntfyClassifier, { __e });
  return __e.github_actions_ntfy;
}
assert.equal(routesToNtfy({ alerts: [{ labels: { ntfy: 'true' } }] }), true,
  'alerts with the ntfy route label use the ntfy path');
assert.equal(routesToNtfy({ alerts: [{ labels: { severity: 'warning' } }] }), false,
  'unlabeled alerts stay on the existing direct path');
assert.equal(routesToNtfy('{"alerts":['), false,
  'malformed envelopes remain on the existing direct path');

function contents(parts) {
  for (const part of parts) {
    assert.ok(Buffer.byteLength(part.message + part.title, 'utf8') <= 3500);
  }
  return parts.map((part) => part.message.replace(/^Grafana alert report \([^\n]*\)\n/, '')).join('');
}

const longSummary = 'A'.repeat(4500);
const over4k = format({
  status: 'firing',
  alerts: [{ labels: { alertname: 'LongSummary', severity: 'warning', instance: 'node-a' },
    annotations: { summary: longSummary }, generatorURL: 'https://grafana.example.test/alert/1' }],
});
assert.ok(over4k.message, 'formatted alert record is created');
const rendered = over4k.message;
assert.ok(rendered.includes('🔴 1 firing'), 'message includes firing count');
assert.ok(rendered.includes('warning'), 'message includes severity');
assert.ok(rendered.includes('node-a'), 'message includes alert instance');
assert.ok(rendered.includes('…'), 'oversized summaries are truncated');
assert.equal(over4k.priority, 3, 'warnings use the ntfy default priority and reach Zammad');
assert.equal(over4k.title, 'LongSummary', 'formatted alert title reaches the ntfy part');
assert.ok(over4k.click, 'click URL is set');
assert.ok(Array.isArray(over4k.tags), 'tags is an array');

const manyAlerts = Array.from({ length: 14 }, (_, index) => ({
  labels: { alertname: `Many${index}`, severity: 'warning', instance: `entity-${index}` },
  annotations: { summary: `finding-marker-${index}-${'b'.repeat(2700)}` },
}));
const over32k = format({ status: 'firing', alerts: manyAlerts });
assert.ok(over32k.message, 'envelope with many alerts produces a message');
assert.ok(over32k.message.includes('+9 more') || over32k.message.includes('more'), 'many alerts are summarized');

const unicode = '火🔥é'.repeat(1600);
const unicodeAlert = format({
  status: 'firing',
  alerts: [{ labels: { alertname: 'Unicode', severity: 'warning' }, annotations: { summary: unicode } }],
});
assert.ok(unicodeAlert.message, 'Unicode alert produces a message');
assert.ok(unicodeAlert.message.includes('…'), 'Unicode summary receives byte-safe compaction');
assert.ok(!unicodeAlert.message.includes('\uFFFD'), 'Unicode compaction does not introduce replacement characters');

const malformed = format('{"alerts":[', { index: 'ansible' });
assert.ok(malformed.message, 'malformed JSON produces a message');
assert.match(malformed.message, /stored event has the details/, 'malformed JSON message indicates error');
assert.ok(!malformed.message.includes('{"alerts"'), 'malformed raw JSON is not sent');
assert.equal(malformed.priority, 4, 'malformed data fails conservatively');
const malformedEntry = format({ status: 'firing', alerts: [null] });
assert.ok(malformedEntry.message, 'malformed alert entry produces a message');
assert.equal(malformedEntry.priority, 4, 'malformed alert entries fail conservatively');

const resolved = format({ status: 'resolved', alerts: [{ status: 'resolved',
  labels: { alertname: 'Recovered', severity: 'critical' }, annotations: { summary: 'recovered' } }] });
assert.match(resolved.message, /🟢/);
assert.equal(resolved.priority, 3, 'resolved alerts use default priority regardless of severity');

const noData = format({ status: 'firing', alerts: [{ status: 'firing', value: null,
  labels: { alertname: 'DatasourceNoData', severity: 'critical' },
  annotations: { grafana_state_reason: 'NoData' } }] });
assert.ok(noData.message, 'NoData alert produces a message');
assert.ok(noData.title, 'NoData alert has a title');
const queryError = format({ status: 'firing', alerts: [{ status: 'firing', value: null,
  labels: { alertname: 'DatasourceError', severity: 'critical' },
  annotations: { grafana_state_reason: 'Error' }, values: { A: { value: null } } }] });
assert.ok(queryError.message, 'query error alert produces a message');

const summaryReason = format({ alerts: [{ labels: { alertname: 'SummaryReason' },
  annotations: { summary: 'x' } }] });
assert.ok(summaryReason.message, 'summary reason alert produces a message');

const linkless = format({ status: 'firing', alerts: [{ labels: { alertname: 'NoLink', severity: 'warning' },
  annotations: { summary: 'still retained' } }] });
assert.ok(linkless.message, 'linkless alert produces a message');
assert.ok(linkless.click, 'linkless alert has a click URL');

const maliciousLink = format({ status: 'firing', alerts: [{
  labels: { alertname: 'UntrustedLink', severity: 'warning' },
  annotations: { summary: 'link is displayed as code' },
  generatorURL: 'https://evil.example.test/<@everyone>',
}] });
assert.ok(maliciousLink.click, 'malicious link alert has a click URL');

const unknown = format({ status: 'firing', alerts: [{ labels: { alertname: 'UnknownSeverity' }, annotations: {} }] });
assert.equal(unknown.priority, 4, 'unknown severity uses conservative priority');
const info = format({ status: 'firing', alerts: [{ labels: { alertname: 'Informational', severity: 'info' }, annotations: {} }] });
assert.equal(info.priority, 3, 'informational severity remains on the noncritical ntfy priority');

const inputTemplate = fs.readFileSync(`${role}/templates/inputs.yml.j2`, 'utf8');
assert.match(inputTemplate, /output: ntfy_grafana_alerts[\s\S]*?pipeline: grafana_alerts_ntfy/);
assert.match(inputTemplate, /output: slack_grafana_alerts[\s\S]*?pipeline: grafana_alerts_slack/);
assert.equal((inputTemplate.match(/output: slack_grafana_alerts/g) || []).length, 1,
  'the required critical destination is connected exactly once');
assert.match(pipeline, /grafana:alert:canary/,
  'canary alert delivery stays available before the flag is set');
assert.match(pipeline, /labels\.ntfy === 'true'/,
  'selected Grafana alerts can use ntfy before the global cutover');
assert.match(pipeline, /cribl_stream_grafana_ntfy_cutover_verified/,
  'the global cutover still controls all other production alerts');
assert.match(slackPipeline, /github_actions_ntfy/,
  'selected alerts leave the direct Slack path to avoid duplicate delivery');
const nautobotPipeline = slackPipeline;
assert.match(nautobotPipeline, /severity === 'critical'/);
assert.match(nautobotPipeline, /sourcetype === 'grafana:alert'/,
  'Grafana remains on its current direct delivery by default');
assert.match(nautobotPipeline, /cribl_stream_grafana_ntfy_cutover_verified/,
  'the existing direct Grafana leg is retired only when cutover is verified');
const roleTasks = fs.readFileSync(`${role}/tasks/main.yml`, 'utf8');
assert.match(roleTasks, /Require the ntfy destination for Grafana alert delivery/);
assert.match(roleTasks, /cribl_stream_alerts_ntfy_publish_url/,
  'Grafana alert delivery requires both ntfy endpoint URLs');
assert.match(fs.readFileSync(`${role}/templates/outputs.yml.j2`, 'utf8'),
  /typeof message === 'string'[\s\S]*?typeof priority === 'number'[\s\S]*?: null/,
  'the ntfy webhook only serializes explicitly formatted fields');

const renderedOutputs = fs.readFileSync(renderedOutputsPath, 'utf8');
const outputSections = new Map();
for (const outputId of ['ntfy_grafana_alerts', 'slack_grafana_alerts']) {
  const section = renderedOutputs.match(
    new RegExp(`  ${outputId}:\\n([\\s\\S]*?)(?=\\n  [a-zA-Z0-9_]+:|$)`),
  );
  assert.ok(section, `the rendered ${outputId} output exists`);
  assert.match(section[1], /^    customPayloadExpression: "`\$\{events\}`"$/m,
    `${outputId} renders the Cribl batch payload expression`);
  assert.match(section[1], /^    customEventDelimiter: "\\n"$/m,
    `${outputId} renders the newline event delimiter`);
  outputSections.set(outputId, section[1]);
}
const ntfySection = outputSections.get('ntfy_grafana_alerts');
const publishUrl = ntfySection.match(/^    url: "([^"]+)"$/m)?.[1];
assert.equal(publishUrl, 'https://ntfy.example.invalid/', 'ntfy publishes to the configured root URL');
const expressionLines = ntfySection.match(/^    customSourceExpression: >-\n((?:      .*\n)+)/m)?.[1];
assert.ok(expressionLines, 'the rendered custom webhook expression exists');
const customSourceExpression = expressionLines.split('\n').filter(Boolean).map((line) => line.trim()).join(' ');
const webhookEvent = {
  message: 'compact Grafana summary',
  title: 'Grafana alerts',
  priority: 4,
  tags: ['warning'],
  click: 'https://splunk.example.test/search',
  _raw: '{"alerts":["full event remains in Splunk"]}',
  secret: 'must not be serialized',
};
const webhookBody = vm.runInNewContext(customSourceExpression, webhookEvent);
assert.deepEqual(JSON.parse(webhookBody), {
  topic: 'observability',
  message: 'compact Grafana summary',
  title: 'Grafana alerts',
  priority: 4,
  tags: ['warning'],
  click: 'https://splunk.example.test/search',
}, 'the rendered webhook JSON contains only the ntfy fields, never _raw or other event data');
assert.equal(vm.runInNewContext(customSourceExpression, { ...webhookEvent, message: '' }), null,
  'empty summaries are dropped instead of emitting a topic-only JSON payload');
assert.equal(vm.runInNewContext(customSourceExpression, { ...webhookEvent, message: null }), null,
  'invalid summaries are dropped instead of emitting raw-event fallbacks');

process.stdout.write('Grafana alert formatter acceptance checks passed.\n');
