"""Execute rendered native Eval/Drop functions at the trace export boundary."""
import json
import subprocess
import unittest

from ansible.plugins.filter.core import to_bool
from jinja2 import Environment, FileSystemLoader, StrictUndefined
import yaml

from test_cribl_litellm_trace_contract import NODE, ROLE, enrich, fixture_vars, render
from test_cribl_stream_hec_pipeline_reconcile import _task_named


class AgentTelemetry(unittest.TestCase):
    tags = dict(agent='test-agent', tier=0, privacy_class='public', model='test-model',
                accelerator='gpu-primary', caller='test-caller', correlation_id='test-request')

    def test_defaults_and_explicit_tags_reach_every_trace_leg(self):
        for leg in ('otel_traces', 'otel_traces_phoenix', 'otel_traces_to_splunk'):
            with self.subTest(leg=leg):
                self.assertEqual({k: enrich(leg, {})['attributes'][k] for k in self.tags},
                                 dict(agent='unknown', tier=2, privacy_class='private', model='unknown',
                                      accelerator='unknown', caller='unknown', correlation_id='unknown'))
                actual = enrich(leg, self.tags)['attributes']
                self.assertEqual({k: actual[k] for k in self.tags}, self.tags)
                aliases = {f'litellm.metadata.{k}': v for k, v in self.tags.items()}
                actual = enrich(leg, aliases)['attributes']
                self.assertEqual({k: actual[k] for k in self.tags}, self.tags)
                standard = {'gen_ai.agent.name': 'tool'}
                self.assertEqual(enrich(leg, standard)['attributes']['agent'], 'tool')
                self.assertEqual(enrich(leg, {}, resource={'attributes': standard})['attributes']['agent'], 'tool')

    def test_start_labels_reach_stores(self):
        labels = {'service.name': 'zcode', 'service.version': '1', 'host.name': 'node',
                  'deployment.environment.name': 'production', 'container.id': 'a',
                  'container.image.name': 'image', 'langfuse.trace.tags': 'coding'}
        step = {'agent': 'tool', 'gen_ai.system': 'lab', 'session.id': 'talk'}
        start = {'resource': {'attributes': labels}}
        sent = enrich('otel_traces', step, **start)['attributes']
        self.assertLessEqual({'coding', 'zcode', 'node'}, set(sent['langfuse.trace.tags']))
        self.assertEqual(sent['langfuse.environment'], 'production')
        splunk = self._splunk_boundary(enrich('otel_traces_to_splunk', step, **start))
        self.assertEqual(splunk['host'], 'node')
        labels |= {'gen_ai.agent.name': 'tool', 'gen_ai.provider.name': 'lab', 'gen_ai.conversation.id': 'talk'}
        self.assertLessEqual(labels.items(), splunk['attributes'].items())
        self.assertNotIn('gen_ai.agent.name', enrich('otel_traces', {})['attributes'])

    def test_log_and_metric_legs_preserve_canonical_tags(self):
        for leg, signal in (('otel_logs', 'logs'), ('otel_metrics_to_splunk', 'metrics'),
                            ('otel_metrics_to_victoriametrics', 'metrics')):
            actual = enrich(leg, self.tags, __otlp={'type': signal})['attributes']
            self.assertEqual({k: actual[k] for k in self.tags}, self.tags)
            defaults = enrich(leg, None, __otlp={'type': signal})['attributes']
            self.assertEqual(set(defaults), set(self.tags))
            self.assertEqual(defaults['privacy_class'], 'private')

    def test_splunk_log_keeps_declared_metadata_attributes(self):
        attrs = {
            'agent': 'test-agent', 'tier': 1, 'privacy_class': 'private',
            'model': 'fixture-model', 'accelerator': 'cpu', 'event': 'run',
            'status': 'error', 'exit': 1, 'reason': 'timeout', 'secs': 12,
            'score_name': 'latency', 'score_value': 12.5,
            'source': 'fixture-runner', 'mode': 'local', 'route': 'direct',
            'run_id': 'fixture-run',
        }
        actual = self._splunk_log(attrs)
        self.assertEqual(actual['index'], 'ai_usage')
        self.assertEqual(actual['sourcetype'], 'otel:log')
        self.assertEqual(actual['source'], 'claude-code-otel')
        self.assertEqual(actual['resource']['attributes']['service.name'], 'local-agent')
        self.assertEqual(actual['attributes'], attrs)

    def test_splunk_log_drops_unknown_attributes(self):
        attrs = {
            'event': 'run', 'unlisted_field': 'fixture-value',
            'constructor': 'fixture-value',
        }
        actual = self._splunk_log(attrs)
        self.assertEqual(actual['attributes'], {
            'agent': 'unknown', 'tier': 2, 'privacy_class': 'private',
            'model': 'unknown', 'accelerator': 'unknown', 'event': 'run',
        })

    def test_splunk_log_from_other_service_keeps_all_attributes(self):
        attrs = {
            'agent': 'test-agent', 'tier': 1, 'privacy_class': 'private',
            'model': 'fixture-model', 'accelerator': 'cpu', 'event': 'run',
            'caller': 'fixture-caller', 'correlation_id': 'fixture-request',
            'unlisted_field': 'fixture-value',
        }
        actual = self._splunk_log(attrs, service_name='other-service')
        self.assertEqual(actual['attributes'], attrs)

    def test_splunk_log_applies_existing_tag_defaults(self):
        actual = self._splunk_log({'event': 'run'})
        self.assertEqual({key: actual['attributes'][key] for key in (
            'agent', 'tier', 'privacy_class', 'model', 'accelerator')}, {
                'agent': 'unknown', 'tier': 2, 'privacy_class': 'private',
                'model': 'unknown', 'accelerator': 'unknown',
            })

    def test_openshell_log_gets_its_own_sourcetype(self):
        actual = self._splunk_log({'ocsf.class_uid': 4001}, service_name='openshell-gateway')
        self.assertEqual((actual['index'], actual['sourcetype'], actual['source']),
                         ('ai_usage', 'openshell:ocsf', 'openshell'))
        self.assertEqual(actual['attributes']['ocsf.class_uid'], 4001)

    def _splunk_log(self, attrs, service_name='local-agent'):
        event = enrich('otel_logs', attrs, __otlp={'type': 'logs'},
                       resource={'attributes': {'service.name': service_name}})
        return self._splunk_boundary(event)

    def _splunk_boundary(self, event):
        result = subprocess.run(
            ['node', '-e', NODE], input=json.dumps({
                'event': event, 'pipeline': render('secret_redaction')}),
            text=True, capture_output=True, check=True,
        )
        return json.loads(result.stdout)

    def test_agent_run_facets_keep_zero_trace_identity_and_every_phoenix_span(self):
        run_tags = {key: value for key, value in self.tags.items()
                    if key not in ('caller', 'correlation_id')}
        for carrier in ('canonical', 'aliases', 'event'):
            for snake_case in (False, True):
                attrs = {'session.id': 'test-session', 'metadata': '{"other":"keep","tier":2}'}
                fields = {('trace_id' if snake_case else 'traceId'): 'a' * 31 + '1',
                          ('span_id' if snake_case else 'spanId'): 'b' * 16,
                          ('parent_span_id' if snake_case else 'parentSpanId'): 'c' * 16,
                          'startTimeUnixNano': '1793923200000000000'}
                if carrier == 'event':
                    fields.update(self.tags)
                else:
                    prefix = 'litellm.metadata.' if carrier == 'aliases' else ''
                    attrs.update({prefix + key: value for key, value in self.tags.items()})
                for leg in ('otel_traces', 'otel_traces_phoenix'):
                    with self.subTest(carrier=carrier, snake_case=snake_case, leg=leg):
                        event = enrich(leg, attrs, **fields)
                        self.assertIsNotNone(event)
                        for key, value in fields.items():
                            self.assertEqual(event[key], value)
                        actual = event['attributes']
                        if leg == 'otel_traces':
                            for level in ('trace', 'observation'):
                                self.assertEqual({key: actual[f'langfuse.{level}.metadata.{key}']
                                                  for key in run_tags}, run_tags)
                            self.assertTrue({f'{key}:{value}' for key, value in run_tags.items()}
                                            .issubset(actual['langfuse.trace.tags']))
                        else:
                            metadata = json.loads(actual['metadata'])
                            self.assertEqual({key: metadata[key] for key in run_tags}, run_tags)
                            self.assertEqual(metadata['other'], 'keep')
                        self.assertIs(type(actual['tier']), int)

    def test_arize_privacy_gate_fails_closed(self):
        for privacy in (None, '', 'private', 'zdr', 'PUBLIC', True, ['public'], {'value': 'public'}):
            with self.subTest(privacy=privacy):
                self.assertIsNone(enrich('otel_traces_arize', {'privacy_class': privacy},
                                        __otlp={'type': 'traces', 'extracted': True}))
        for signal in ('logs', 'metrics', 'traces'):
            self.assertIsNone(enrich('otel_traces_arize', self.tags, __otlp={'type': signal}))
        self.assertIsNone(enrich('otel_traces_arize', {}, __otlp={'type': 'traces', 'extracted': True}))

    def test_arize_drops_invalid_tag_values_at_both_projection_boundaries(self):
        invalid = {
            'agent': ['a', 'A-agent', 'a' * 64, 'valid-agent\n'],
            'tier': [-1, 3, '0', '1', '2', False],
            'accelerator': ['unknown', 'gpu-tertiary', 'cloud\n'],
            'model': ['', 'm' * 129, 'model\n', 'model?query', 'mødel'],
            'privacy_class': ['unknown', 'PUBLIC', 'public\n', 'internal', 'private'],
        }
        for tag, values in invalid.items():
            for value in values + ['free text', 'Summarize this prompt: private input and output.',
                                   None, [], {'prompt': 'body-marker'}, True]:
                for carrier in ('canonical', 'alias', 'event'):
                    with self.subTest(tag=tag, value=value, carrier=carrier):
                        attrs = dict(self.tags)
                        fields = {'__otlp': {'type': 'traces', 'extracted': True}}
                        del attrs[tag]
                        if carrier == 'event':
                            fields[tag] = value
                        else:
                            attrs[('litellm.metadata.' if carrier == 'alias' else '') + tag] = value
                        event = enrich('otel_traces_arize', attrs, **fields)
                        if tag == 'privacy_class':
                            self.assertIsNone(event)
                            continue
                        expected = {key: item for key, item in self.tags.items()
                                    if key not in (tag, 'caller', 'correlation_id')}
                        self.assertEqual(event['attributes'], expected)
                        result = subprocess.run(['node', '-e', NODE], text=True, capture_output=True, check=True,
                                                input=json.dumps({'event': event,
                                                                  'pipeline': render('otel_traces_arize')}))
                        self.assertEqual(json.loads(result.stdout), event)

    def test_arize_accepts_only_closed_vocabularies_and_fixed_shapes(self):
        valid = {
            'tier': [0, 1, 2],
            'accelerator': ['gpu-primary', 'gpu-secondary', 'mac-primary', 'mac-secondary', 'cloud', 'cpu', 'agent'],
            'agent': ['ab', 'a' * 63, 'agent-01'],
            'model': ['M', 'm' * 128, 'provider/model:v1.0_test'],
        }
        for tag, values in valid.items():
            for value in values:
                event = enrich('otel_traces_arize', dict(self.tags, **{tag: value}),
                               __otlp={'type': 'traces', 'extracted': True})
                self.assertEqual(event['attributes'][tag], value)
                self.assertIs(type(event['attributes']['tier']), int)

    def test_tag_defaults_handle_empty_and_malformed_attributes(self):
        for attrs in (None, [], 'text', {tag: '' for tag in self.tags}):
            actual = enrich('otel_traces_to_splunk', attrs)['attributes']
            self.assertEqual(actual['privacy_class'], 'private')
            self.assertEqual(actual['agent'], 'unknown')
            self.assertEqual(actual['tier'], 2)
        for tier in (0, 1, 2, '0', '1', '2', False, 3):
            actual = enrich('otel_traces_to_splunk', {'tier': tier})['attributes']['tier']
            self.assertEqual(actual, int(tier) if type(tier) is not bool and str(tier) in '012' else 2)
        actual = enrich('otel_traces_to_splunk', {'gen_ai.request.model': 'test-model'})['attributes']
        self.assertEqual(actual['model'], 'test-model')

    def test_arize_removes_all_unlisted_content_and_resource_identity(self):
        attrs = dict(self.tags, **{key: 'body-marker' for key in (
            'gen_ai.prompt', 'gen_ai.completion', 'gen_ai.input.messages', 'gen_ai.output.messages',
            'llm.input_messages.0.message.content', 'input.value', 'output.value', 'metadata',
            'host.name', 'host.ip', 'service.instance.id', 'cloud.resource_id', 'custom.future.body')})
        event = enrich('otel_traces_arize', attrs,
                       __otlp={'type': 'traces', 'extracted': True, 'resource': 'body-marker'},
                       resource={'attributes': {'host.name': 'body-marker'}},
                       scope={'name': 'body-marker', 'attributes': {'identity': 'body-marker'}},
                       status={'code': 2, 'message': 'body-marker'}, events=[{'name': 'body-marker'}],
                       links=[{'attributes': {'message': 'body-marker'}}], name='body-marker',
                       trace_id='a' * 32, span_id='b' * 16, start_time_unix_nano='123',
                       startTime=123, endTime=456, duration=333,
                       _raw='body-marker', host='body-marker', __headers={'authorization': 'body-marker'})
        self.assertEqual(event['attributes'], {key: value for key, value in self.tags.items()
                                               if key not in ('caller', 'correlation_id')})
        self.assertEqual(event['resource'], {'attributes': {}})
        self.assertEqual(event['scope'], {})
        self.assertEqual(event['status'], {'code': 2})
        self.assertEqual(event['trace_id'], 'a' * 32)
        self.assertEqual(event['span_id'], 'b' * 16)
        self.assertEqual((event['startTime'], event['endTime'], event['duration']), (123, 456, 333))
        self.assertNotIn('body-marker', json.dumps(event))
        # Running the output's post-processor a second time is idempotent.
        result = subprocess.run(['node', '-e', NODE], text=True, capture_output=True, check=True,
                                input=json.dumps({'event': event, 'pipeline': render('otel_traces_arize')}))
        self.assertEqual(json.loads(result.stdout), event)

    def test_splunk_final_projection_preserves_schema_and_drops_bodies(self):
        event = enrich('otel_traces_to_splunk', dict(self.tags, **{'gen_ai.prompt': 'body-marker'}))
        result = subprocess.run(['node', '-e', NODE], text=True, capture_output=True, check=True,
                                input=json.dumps({'event': event, 'pipeline': render('secret_redaction')}))
        actual = json.loads(result.stdout)
        self.assertEqual({k: actual['attributes'][k] for k in self.tags}, self.tags)
        self.assertNotIn('body-marker', json.dumps(actual))

    def test_otlp_and_s2s_inputs_connect_all_four_trace_destinations(self):
        for path in ('inputs.yml.j2', 'inputs/open_telemetry.yml.j2'):
            source = (ROLE / 'templates' / path).read_text()
            for output, pipeline in (('langfuse_otlp', 'otel_traces'), ('phoenix_otlp', 'otel_traces_phoenix'),
                                     ('arize_otlp', 'otel_traces_arize'), ('splunk_hec', 'otel_traces_to_splunk')):
                self.assertIn(f'- output: {output}\n        pipeline: {pipeline}', source)

    def test_arize_output_uses_parameters_and_enforces_projection(self):
        fixture = fixture_vars('cribl_stream_phoenix')
        fixture['cribl_stream_arize_enabled'] = True
        env = Environment(undefined=StrictUndefined, loader=FileSystemLoader(ROLE / 'templates'))
        env.filters['bool'] = to_bool
        env.filters['to_uuid'] = lambda value, namespace: 'fixture-token'
        output = yaml.safe_load(env.get_template('outputs.yml.j2').render(fixture))['outputs']['arize_otlp']
        self.assertEqual(output['endpoint'], fixture['cribl_stream_arize_url'])
        self.assertEqual(output['pipeline'], 'otel_traces_arize')
        self.assertEqual(output['systemFields'], [])
        self.assertTrue(output['rejectUnauthorized'])
        self.assertEqual(output['failedRequestLoggingMode'], 'none')
        self.assertEqual(output['extraHttpHeaders'], [
            {'name': 'arize-api-key', 'value': fixture['cribl_stream_arize_api_key']},
            {'name': 'arize-space-id', 'value': fixture['cribl_stream_arize_space_id']}])
        guard = _task_named('Deploy Cribl Stream outputs configuration')['when'][1]
        for field in ('endpoint', 'extraHttpHeaders', 'pipeline', 'systemFields', 'rejectUnauthorized',
                      'failedRequestLoggingMode', 'safeHeaders'):
            self.assertIn(f"cribl_stream_arize_live.get('{field}'", guard)


if __name__ == '__main__':
    unittest.main(verbosity=2)
