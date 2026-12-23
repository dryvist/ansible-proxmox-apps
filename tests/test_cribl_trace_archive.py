"""Run the raw trace archive's pipelines and path expression as Cribl evaluates them."""
import json
import subprocess
import unittest

from jinja2 import Environment
import yaml

from test_cribl_litellm_trace_contract import ROLE, render

NODE = r"""
const { pipeline, output, events } = JSON.parse(require('fs').readFileSync(0, 'utf8'));
const C = { os: { hostname: () => 'stream01' }, Time: { strftime: (t, f) => {
  const iso = new Date(t * 1000).toISOString();
  return f.replace('%Y', iso.slice(0, 4)).replace('%m', iso.slice(5, 7))
    .replace('%d', iso.slice(8, 10)).replace('%H', iso.slice(11, 13));
} } };
// A field the event lacks reads as undefined, as it does in Cribl.
const run = (code, event) => new Function('C', 'scope', 'with (scope) { return (' + code + '); }')(C,
  new Proxy(event, {
    has: (t, k) => k in t || !(k in globalThis || k === 'C'),
    get: (t, k) => k === '__e' ? t : t[k],
  }));
process.stdout.write(JSON.stringify(events.map(event => {
  for (const step of pipeline.functions) {
    if (!run(step.filter, event)) continue;
    if (step.id === 'drop') return null;
    if (step.id === 'code') new Function('__e', step.conf.code)(event);
    if (step.id === 'eval') for (const entry of step.conf.add) event[entry.name] = run(entry.value, event);
  }
  const path = run(output.partitionExpr, event) + '/' + run(output.baseFileName, event);
  return [path, event.attributes];
})));
"""


def archive(pipeline, *events):
    template = (ROLE / 'templates/outputs/s3_archive_path.yml.j2').read_text()
    output = yaml.safe_load(Environment().from_string(template).render())
    result = subprocess.run(['node', '-e', NODE], text=True, capture_output=True, check=True, input=json.dumps(
        {'pipeline': render(pipeline), 'output': output, 'events': events}))
    return json.loads(result.stdout)


def paths(pipeline, *events):
    return [stored and stored[0] for stored in archive(pipeline, *events)]


def span(resource, **attributes):
    """A span that arrives two days after it started."""
    return {'__otlp': {'type': 'traces'}, '_time': 1798033005, 'start_time_unix_nano': '1797856605000000000',
            'resource': {'attributes': resource}, 'attributes': attributes}


class TraceArchivePath(unittest.TestCase):
    def test_a_span_lands_under_its_labels_and_its_own_start_time(self):
        self.assertEqual(
            paths('trace_archive_spans', span({'service.name': 'litellm', 'host.name': 'router01'}, agent='clerk')),
            ['kind=trace/source=litellm/instance=clerk/2026/12/21/12/router01-stream01'])

    def test_every_source_has_seven_folders_whatever_its_labels_hold(self):
        found = paths('trace_archive_spans', span({}), span({'service.name': ''}),
                      span({'service.name': 'a/b', 'host.name': '../x'}, agent='c/d e'))
        inputs = yaml.safe_load((ROLE / 'defaults/main/45-trace-archive.yml').read_text())[
            'cribl_stream_trace_archive_session_inputs']
        found += paths('trace_archive_sessions',
                       *({'__inputId': f'tcpjson:in_ai_{name}', '_time': 1, 'host': 'h'} for name in inputs),
                       {'__inputId': 'tcpjson:in_ai_agy_cli', '_time': 1, 'datatype': 'gemini-cli-chat'},
                       {'__inputId': 'tcpjson:in_cribl_s2s', '_time': 1, 'sourcetype': 'zcode:cli', 'host': 'h/i'})
        for path in found:
            with self.subTest(path=path):
                self.assertRegex(path, r'^kind=[^/]+/source=[^/]+/instance=[^/]+/\d{4}/\d\d/\d\d/\d\d/[^/]+-stream01$')

    def test_the_routers_text_is_stored_once_and_never_lost(self):
        copies = {'input.value': 'Q', 'llm.input_messages.0.message.content': 'Q',
                  'langfuse.observation.input': '[Q]', 'langfuse.observation.output': '[A]',
                  'output.value': 'A', 'llm.output_messages.0.message.content': 'A', 'llm.is_streaming': True}
        router = {'service.name': 'litellm'}
        both, question_only, other = (stored[1] for stored in archive(
            'trace_archive_spans',
            span(router, **copies, **{'gen_ai.input.messages': '[Q]', 'gen_ai.output.messages': '[A]'}),
            span(router, **copies, **{'gen_ai.input.messages': '[Q]'}),
            span({'service.name': 'other'}, **copies)))
        self.assertEqual(both, {'gen_ai.input.messages': '[Q]', 'gen_ai.output.messages': '[A]',
                                'llm.is_streaming': True})
        self.assertEqual(question_only['output.value'], 'A')
        self.assertNotIn('input.value', question_only)
        self.assertEqual(other, copies)

    def test_only_zcode_sessions_leave_the_shared_input(self):
        self.assertEqual(paths('trace_archive_sessions', {'__inputId': 'tcpjson:in_cribl_s2s', '_time': 1,
                                                          'sourcetype': 'syslog'}), [None])


if __name__ == '__main__':
    unittest.main(verbosity=2)
