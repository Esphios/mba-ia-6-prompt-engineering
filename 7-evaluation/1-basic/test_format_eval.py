"""Offline regression: load actual schema and validator without SDK side effects."""
import ast
import json
from pathlib import Path
from types import SimpleNamespace
from typing import Optional
import unittest
import jsonschema

SOURCE = Path(__file__).with_name("1-format-eval.py")
tree = ast.parse(SOURCE.read_text(encoding="utf-8"))
nodes = [n for n in tree.body if (
    isinstance(n, ast.Assign) and any(isinstance(t, ast.Name) and t.id == "EXPECTED_SCHEMA" for t in n.targets)
) or (isinstance(n, ast.FunctionDef) and n.name in {"validate_schema", "_reject_constant", "_unique_object"})]
namespace = {"json": json, "jsonschema": jsonschema, "Optional": Optional,
             "Run": SimpleNamespace, "Example": SimpleNamespace}
exec(compile(ast.Module(body=nodes, type_ignores=[]), str(SOURCE), "exec"), namespace)
validate = namespace["validate_schema"]


def finding(line=1):
    return {"type": "error", "line": line, "description": "detail", "severity": "high"}


def payload(line=1):
    return json.dumps({"findings": [finding(line)], "summary": "review"})


class FormatTests(unittest.TestCase):
    def score(self, value):
        return validate(SimpleNamespace(outputs={"output": value}), None)["score"]

    def test_valid(self): self.assertEqual(self.score(payload()), 1)
    def test_empty_findings(self): self.assertEqual(self.score('{"findings":[],"summary":"ok"}'), 1)
    def test_zero_line(self): self.assertEqual(self.score(payload(0)), 1)
    def test_fractional_line(self): self.assertEqual(self.score(payload(1.5)), 0)
    def test_negative_line(self): self.assertEqual(self.score(payload(-1)), 0)
    def test_boolean_line(self): self.assertEqual(self.score(payload(True)), 0)
    def test_nan(self): self.assertEqual(self.score(payload(float("nan"))), 0)
    def test_infinity(self): self.assertEqual(self.score(payload(float("inf"))), 0)
    def test_duplicate_key(self): self.assertEqual(self.score('{"findings":[],"summary":"a","summary":"b"}'), 0)
    def test_duplicate_nested(self): self.assertEqual(self.score(payload().replace('"line": 1', '"line": 2, "line": 1')), 0)
    def test_non_text(self): self.assertEqual(self.score(None), 0)
    def test_bytes(self): self.assertEqual(self.score(payload().encode()), 0)
    def test_dict(self): self.assertEqual(self.score(json.loads(payload())), 0)
    def test_missing_summary(self): self.assertEqual(self.score('{"findings":[]}'), 0)
    def test_malformed(self): self.assertEqual(self.score('not json'), 0)
    def test_fenced(self): self.assertEqual(self.score('```json\n' + payload() + '\n```'), 0)
    def test_extra_root(self): self.assertEqual(self.score('{"findings":[],"summary":"ok","extra":1}'), 0)
    def test_extra_finding(self): self.assertEqual(self.score(payload().replace('"line": 1', '"line": 1, "extra": 1')), 0)


if __name__ == "__main__":
    unittest.main()
