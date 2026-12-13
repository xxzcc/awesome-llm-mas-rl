import sys
import unittest
from copy import deepcopy
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from generate_stats import PAPERS, load_csv, validate


class CatalogTests(unittest.TestCase):
    def test_input(self):
        rows = load_csv(PAPERS)
        readme = (ROOT / "README.md").read_text()
        validate(rows, readme)
        for field, value in [("key", rows[1]["key"]), ("category", "unknown"),
                             ("credit_granularity", "typo"), ("url", "")]:
            trial = deepcopy(rows)
            trial[0][field] = value
            with self.subTest(field=field), self.assertRaises(ValueError):
                validate(trial, readme)

    def test_stopping_evidence(self):
        rows = {p["key"]: p for p in load_csv(PAPERS)}
        review = load_csv(ROOT / "papers/stopping.csv")
        self.assertEqual(len(review), len({r["key"] for r in review}))
        self.assertEqual(len(review), 6)
        for r in review:
            p = rows[r["key"]]
            self.assertEqual(p["credit_granularity"], "orchestrator")
            self.assertIn(p["arxiv_id"], r["source_url"])
            self.assertIn(r["source_url"], (ROOT / "docs/stopping.md").read_text())
