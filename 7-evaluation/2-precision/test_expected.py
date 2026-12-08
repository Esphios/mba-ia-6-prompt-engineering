"""Offline reference extraction contract (no SDK)."""
import ast
from pathlib import Path
from types import SimpleNamespace
import unittest

# Extract the real helper's function body to avoid importing the remote SDK.
source = Path(__file__).with_name('metrics.py').read_text(encoding='utf-8')
tree = ast.parse(source)
node = next(n for n in tree.body if isinstance(n, ast.FunctionDef) and n.name == 'extract_expected')
module = ast.Module(body=[node], type_ignores=[])
namespace = {'Example': SimpleNamespace}
exec(compile(module, 'metrics.py', 'exec'), namespace)
extract = namespace['extract_expected']


class ReferenceTests(unittest.TestCase):
    def test_explicit_empty(self):
        self.assertEqual(extract(SimpleNamespace(outputs={'expected_findings':[]})), set())

    def test_normal(self):
        self.assertEqual(extract(SimpleNamespace(outputs={'expected_findings':[{'type':'bug','severity':'HIGH'}]})), {('bug','high')})

    def test_missing(self):
        with self.assertRaises(ValueError): extract(SimpleNamespace(outputs={}))

    def test_none(self):
        with self.assertRaises(ValueError): extract(SimpleNamespace(outputs=None))

    def test_nonlist(self):
        with self.assertRaises(ValueError): extract(SimpleNamespace(outputs={'expected_findings':{}}))

    def test_blank_type(self):
        with self.assertRaises(ValueError): extract(SimpleNamespace(outputs={'expected_findings':[{'type':' ','severity':'high'}]}))

    def test_numeric_type(self):
        with self.assertRaises(ValueError): extract(SimpleNamespace(outputs={'expected_findings':[{'type':123,'severity':'high'}]}))

    def test_blank_severity(self):
        with self.assertRaises(ValueError): extract(SimpleNamespace(outputs={'expected_findings':[{'type':'bug','severity':' '}]}))


if __name__ == '__main__':
    unittest.main()
