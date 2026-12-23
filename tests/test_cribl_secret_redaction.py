"""Run the rendered credential mask over stored text, with made-up values."""
import json
import subprocess
import unittest

from test_cribl_litellm_trace_contract import render

BODY = 'A' * 40
UUID = '01234567-89ab-cdef-0123-456789abcdef'
# The text around a credential, and the part that must go.
CREDENTIALS = [('{}', value) for value in (
    'ghp_' + BODY, 'github_pat_' + BODY, 'hvs.' + BODY, 'dp.st.' + BODY, 'xoxb-' + BODY, 'xapp-1-' + BODY,
    'xoxe-1-' + BODY, 'sk-' + BODY, 'pk-lf-' + BODY, 'AKIA' + 'A' * 16, 'hf_' + 'a' * 34, 'AIza' + 'A' * 35,
    'tk_' + 'z' * 29, 'tk_' + 'a' * 40, 'K005' + 'A' * 27, 'eyJ' + BODY + '.eyJ' + BODY + '.' + BODY)]
CREDENTIALS += [('PVEAPIToken=user@pve!name={}', UUID), ('user@pve!name={}', UUID),
                ('Authorization: Bearer {}', BODY), ('Authorization: Basic {}', 'QUFB' * 6 + '=='),
                ('Authorization: Splunk {}', UUID), ('{{"Authorization": "Splunk {}"}}', UUID),
                ('https://user:{}@example.com/path', 'made-up-value')]
PLAIN = ['Splunk infrastructure and Basic authentication', 'http://example.com:8080/a@b', 'hf_home_directory',
         'user@example.com!', 'id ' + UUID, 'QQ-tk_' + 'a' * 40, 'QQ/K005' + 'A' * 27, 'QQ+K005' + 'A' * 60]
BEFORE = {'start': '', 'space': ' ', 'quote': '"', 'equals': '=', 'line break': '\n', 'windows line break': '\r\n',
          'tab': '\t', 'colour': '\x1b[32m', 'nested line break': json.dumps('\n')[1:-1], 'escaped sign': '\\u003e'}
APPLY = """const [rules, texts] = JSON.parse(require('fs').readFileSync(0));
const mask = t => rules.reduce((s, r) => s.replace(eval(r.matchRegex), eval(r.replaceExpr)), t);
console.log(JSON.stringify(texts.map(mask)));"""


class SecretRedaction(unittest.TestCase):
    def setUp(self):
        functions = render('trace_archive_sessions')['functions']
        self.rules = next(f for f in functions if f['id'] == 'mask')['conf']['rules']

    def mask(self, texts, rules=None):
        result = subprocess.run(['node', '-e', APPLY], input=json.dumps([rules or self.rules, texts]),
                                capture_output=True, text=True, check=True)
        return json.loads(result.stdout)

    def test_credentials_are_masked_after_every_separator(self):
        cases = [(name, value, ('x' if before else '') + before + around.format(value))
                 for name, before in BEFORE.items() for around, value in CREDENTIALS]
        plain = self.mask([text for _, _, text in cases])
        stored = self.mask([json.dumps({'text': text + '\nend'}) for _, _, text in cases])
        for (name, value, text), masked, line in zip(cases, plain, stored, strict=True):
            with self.subTest(before=name, text=text[:40]):
                self.assertNotIn(value, masked)
                self.assertIn('<redacted', masked)
                self.assertNotIn(value, line)
                self.assertTrue(json.loads(line)['text'].endswith('\nend'))

    def test_other_text_is_kept(self):
        self.assertEqual(self.mask(PLAIN), PLAIN)

    def test_email_mask_keeps_stored_json_valid(self):
        functions = render('llm_to_clickhouse_claude')['functions']
        rules = [rule for f in functions if f['id'] == 'mask' for rule in f['conf']['rules']]
        texts = ['read\n@AGENTS.md', 'mail\nuser@example.com', 'caf\u00e9user@example.com', 'to user@example.com.']
        masked = [json.loads(line) for line in self.mask([json.dumps(text) for text in texts], rules)]
        self.assertEqual(masked, ['read\n@AGENTS.md', 'mail\n*', 'caf\u00e9*', 'to *.'])


if __name__ == '__main__':
    unittest.main()
