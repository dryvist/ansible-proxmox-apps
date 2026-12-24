const fs = require('node:fs');
const vm = require('node:vm');
const role = require('./tests/collection_roles.cjs').observabilityRole('cribl_stream');
const pipeline = fs.readFileSync(`${role}/templates/pipelines/grafana_alerts_ntfy/conf.yml.j2`, 'utf8');
const codeMarker = '      code: |\n';
const formatterOffset = pipeline.indexOf('        const byteLength =');
const codeStart = pipeline.lastIndexOf(codeMarker, formatterOffset);
const bodyStart = codeStart + codeMarker.length;
const bodyEnd = pipeline.indexOf('\n  - id: unroll', bodyStart);
const code = pipeline.slice(bodyStart, bodyEnd)
  .split('\n')
  .map((line) => line.startsWith('        ') ? line.slice(8) : line)
  .join('\n')
  .replaceAll('{{ cribl_stream_alerts_splunk_search_url }}', 'https://splunk.example.test');

const __e = { sourcetype: 'grafana:alert', index: 'ansible', _raw: JSON.stringify({
  status: 'firing',
  alerts: [{ labels: { alertname: 'LongSummary', severity: 'warning', instance: 'node-a' },
    annotations: { summary: 'A'.repeat(4500) }, generatorURL: 'https://grafana.example.test/alert/1' }],
}) };
try {
  vm.runInNewContext(code, { __e, C: { Encode: { base64: (v) => Buffer.from(v).toString('base64') } } });
  console.log('ntfy_parts:', __e.ntfy_parts);
} catch (err) {
  console.error('Error:', err);
}