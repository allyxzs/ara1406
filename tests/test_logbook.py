import json
import os
import re
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from telescope_logbook.core import analyze, chart_svg, demo_sessions
from telescope_logbook.web import PAGE

ROOT = os.path.join(os.path.dirname(__file__), "..")

class TestCore(unittest.TestCase):
    def test_demo_totals(self):
        res = analyze(demo_sessions())
        self.assertEqual(res["sessions"], 6)
        self.assertAlmostEqual(res["totalHours"], 490 / 60, places=2)
        self.assertEqual(res["bestSession"]["target"], "Orion Nebula (M42)")
        self.assertEqual(res["bestSession"]["quality"], 100.0)

    def test_targets_ranked(self):
        res = analyze(demo_sessions())
        self.assertEqual(res["targets"][0]["target"], "Orion Nebula (M42)")
        self.assertEqual(res["targets"][0]["sessions"], 2)
        for t in res["targets"]:
            self.assertTrue(0 <= t["avgSeeingPct"] <= 100)

    def test_validation(self):
        bad = [
            [],
            [{"date": "2026-12-01", "target": "", "seeing": 3, "transparency": 3, "durationMin": 60}],
            [{"date": "01/12/2026", "target": "Moon", "seeing": 3, "transparency": 3, "durationMin": 60}],
            [{"date": "2026-12-01", "target": "Moon", "seeing": 9, "transparency": 3, "durationMin": 60}],
            [{"date": "2026-12-01", "target": "Moon", "seeing": 3, "transparency": 3, "durationMin": 0}],
        ]
        for sessions in bad:
            with self.assertRaises(ValueError):
                analyze(sessions)

    def test_chart_deterministic(self):
        self.assertEqual(chart_svg(), chart_svg())
        self.assertTrue(chart_svg().startswith("<svg"))

class TestTrilingual(unittest.TestCase):
    def test_dictionaries_same_keys(self):
        m = re.search(r'<script id="i18n-data" type="application/json">(.*?)</script>', PAGE, re.S)
        self.assertIsNotNone(m)
        dicts = json.loads(m.group(1))
        self.assertEqual(sorted(dicts), ["en", "es", "pt"])
        en = set(dicts["en"])
        for lang in ("pt", "es"):
            self.assertEqual(set(dicts[lang]), en)
            self.assertTrue(all(v.strip() for v in dicts[lang].values()))
        self.assertTrue(all(v.strip() for v in dicts["en"].values()))

    def test_selector_default_and_storage(self):
        for s in ('data-lang="en"', 'data-lang="pt"', 'data-lang="es"',
                  'localStorage.getItem("ara1406-lang") || "en"',
                  'localStorage.setItem("ara1406-lang"', '<html lang="en">'):
            self.assertIn(s, PAGE)
        self.assertIsNone(re.search(r"https?://", PAGE))

    def test_readmes_link_each_other(self):
        files = ["README.md", "README.pt-BR.md", "README.es.md"]
        for f in files:
            with open(os.path.join(ROOT, f), encoding="utf-8") as fh:
                text = fh.read()
            for other in files:
                if other != f:
                    self.assertIn(other, text[:400])
            self.assertIn("assets/demo.gif", text)
            self.assertIn("127.0.0.1:14060", text)

if __name__ == "__main__":
    unittest.main()
