#!/usr/bin/env node
// Check how Grafana alerts are routed, and what the rendered webhook sends.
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

process.stdout.write('Grafana alert routing and webhook checks passed.\n');
