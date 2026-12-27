import unittest
from unittest.mock import patch
from verify import *
class Tests(unittest.TestCase):
    def test_fields(self):
        self.assertEqual(schema(json.loads(Path('ticket.json').read_text())),['items','next_cursor','request_id'])
    def test_bad_key(self):
        with self.assertRaises(ValueError):schema(dict(feature='issues',revision=17,collection='bad'))
    def test_baseline(self):self.assertEqual(len(review([{},{}])),6)
    def test_missing_null(self):
        self.assertIn('page 2 / next',review([{},dict(items=[],trace='req-2')]))
    @patch('api_agent.call')
    def test_ambiguity(self,m):
        for n in (0,2):
            m.return_value=json.dumps(dict(results=dict(memory=[dict(memory=PREFIX+'a')]*n)))
            with self.assertRaises(ValueError):recall('pack',PREFIX)
    def test_alternate(self):
        self.assertIn('page_token',render(['issues','page_token','trace_id']))
