"""Run the rendered credential mask over stored JSON text, with made-up values."""
import json
import subprocess
import unittest

from test_cribl_litellm_trace_contract import render

BODY = 'A' * 40
CREDENTIALS = ['ghp_' + BODY, 'github_pat_' + BODY, 'hvs.' + BODY, 'dp.st.' + BODY, 'xoxb-' + BODY,
               'sk-' + BODY, 'pk-lf-' + BODY, 'AKIA' + 'A' * 16, 'eyJ' + BODY + '.eyJ' + BODY + '.' + BODY]
BEFORE = {'start': '', 'space': ' ', 'quote': '"', 'equals': '=', 'line break': '\n', 'windows line break': '\r\n',
          'tab': '\t', 'colour': '\x1b[32m', 'nested line break': json.dumps('\n')[1:-1], 'escaped sign': '\\u003e'}
APPLY = """const [rules, texts] = JSON.parse(require('fs').readFileSync(0));
const mask = t => rules.reduce((s, r) => s.replace(eval(r.matchRegex), eval(r.replaceExpr)), t);
console.log(JSON.stringify(texts.map(mask)));"""


class SecretRedaction(unittest.TestCase):
    def test_credentials_are_masked_after_every_separator(self):
        rules = next(f for f in render('trace_archive_sessions')['functions'] if f['id'] == 'mask')['conf']['rules']
        cases = [(name, value, text) for name, before in BEFORE.items() for value in CREDENTIALS
                 for text in (f'x{before}{value}', json.dumps({'text': f'x{before}{value}\nend'}))
                 if before]
        cases += [('start', value, value) for value in CREDENTIALS]
        result = subprocess.run(['node', '-e', APPLY], input=json.dumps([rules, [c[2] for c in cases]]),
                                capture_output=True, text=True, check=True)
        for (name, value, text), masked in zip(cases, json.loads(result.stdout), strict=True):
            with self.subTest(before=name, kind=value[:6], stored=text.startswith('{')):
                self.assertNotIn(value, masked)
                self.assertIn('<redacted:', masked)
                if text.startswith('{'):
                    self.assertTrue(json.loads(masked)['text'].endswith('\nend'))


if __name__ == '__main__':
    unittest.main()
