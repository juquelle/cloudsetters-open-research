import json
import unittest
from pathlib import Path
from audit import audit

a, b = json.loads(Path(__file__).with_name("sample.json").read_text())


class AuditTests(unittest.TestCase):
    def test_clean(self):
        self.assertFalse(audit([a])["review_required"])

    def test_disagreement(self):
        self.assertEqual(audit([a,b])["conflicts"][0]["values_by_row_number"], {"42":[1],"45":[2]})

    def test_period(self):
        self.assertFalse(audit([a,dict(b,period="2026-Q2")])["conflicts"])

    def test_bad_fields(self):
        for key, value in dict(accessed="2026-02-30", url="https://[", excerpt=" ", value=42).items():
            with self.subTest(key=key):
                self.assertTrue(audit([dict(a, **{key:value})])["findings"])

    def test_invalid_input(self):
        for rows in ([], {}, [None]):
            self.assertRaises(ValueError, audit, rows)
