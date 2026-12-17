import json, os, re, sys, unittest
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from curador_museus.core import chart_svg, curate, demo_payload, score
from curador_museus.web import PAGE

ROOT = os.path.join(os.path.dirname(__file__), "..")

class TestCurador(unittest.TestCase):
    def test_demo_selection(self):
        r = curate(demo_payload())
        self.assertEqual(len(r["selected"]), 5)
        self.assertEqual(r["selected"][0]["title"], "Portrait of the Archivist")
        self.assertEqual(r["selected"][0]["score"], 90.2)
        self.assertEqual(r["period_coverage"]["pct"], 100.0)
        self.assertEqual(r["theme_coverage"]["missing"], ["ceramics"])
        self.assertEqual(len(r["reserve"]), 3)
    def test_conservation_exclusion(self):
        r = curate(demo_payload())
        self.assertEqual([o["title"] for o in r["excluded"]], ["Fragile Silk Banner"])
        self.assertEqual(r["excluded"][0]["reason"], "conservation")
        for lang in ("en", "pt", "es"):
            self.assertIn("28", r["excluded"][0]["reason_text"][lang])
    def test_diversity_bonus_beats_duplicate_theme(self):
        payload = {"slots": 2, "objects": [
            {"title": "A portrait", "period": "1900s", "theme": "portrait", "condition": 100, "rarity": 100},
            {"title": "B portrait", "period": "1900s", "theme": "portrait", "condition": 96, "rarity": 96},
            {"title": "C vase", "period": "1800s", "theme": "ceramics", "condition": 80, "rarity": 80}]}
        r = curate(payload)
        self.assertEqual([o["title"] for o in r["selected"]], ["A portrait", "C vase"])
        self.assertEqual(r["selected"][1]["diversity_bonus"], 20.0)
    def test_score_and_context_trilingual(self):
        self.assertEqual(score({"condition": 100, "rarity": 0}), 45.0)
        ctx = curate(demo_payload())["selected"][0]["context"]
        self.assertEqual(set(ctx), {"en", "pt", "es"})
        self.assertIn("Portrait of the Archivist", ctx["pt"])
    def test_errors(self):
        for bad in [{}, {"slots": 0, "objects": [{}]},
                    {"slots": 1, "objects": [{"title": "x", "period": "p", "theme": "t", "condition": 101, "rarity": 1}]},
                    {"slots": 1, "objects": [{"title": "x", "period": "p", "theme": "t", "condition": 50, "rarity": 1},
                                             {"title": "x", "period": "p", "theme": "t", "condition": 50, "rarity": 1}]}]:
            with self.assertRaises(ValueError):
                curate(bad)
    def test_chart_deterministic(self):
        self.assertEqual(chart_svg(), chart_svg())
        self.assertIn("Portrait of the Archivist", chart_svg())
    def test_trilingual_page(self):
        for needle in ["en:{", "pt:{", "es:{", "localStorage", "ara1310-lang",
                       'data-lang="en"', 'data-lang="pt"', 'data-lang="es"']:
            self.assertIn(needle, PAGE)
        # extract each dictionary's keys and require identical sets
        dicts = {}
        for lang in ("en", "pt", "es"):
            m = re.search(lang + r":\{(.*?)\}(?:,|\};)", PAGE, re.S)
            self.assertIsNotNone(m, lang)
            dicts[lang] = set(re.findall(r'(?<![A-Za-z])(\w+):"', m.group(1)))
        self.assertEqual(dicts["en"], dicts["pt"])
        self.assertEqual(dicts["en"], dicts["es"])
        self.assertGreaterEqual(len(dicts["en"]), 20)
    def test_readmes(self):
        for f in ["README.md", "README.pt-BR.md", "README.es.md"]:
            with open(os.path.join(ROOT, f), encoding="utf-8") as fh:
                txt = fh.read()
            for link in ["README.md", "README.pt-BR.md", "README.es.md", "assets/demo.gif",
                         "assets/print.png", "assets/grafico.svg", "assets/logo.svg"]:
                self.assertIn(link, txt, f)
    def test_example_file(self):
        with open(os.path.join(ROOT, "exemplo/acervo.json"), encoding="utf-8") as fh:
            r = curate(json.load(fh))
        self.assertEqual(len(r["selected"]), 5)

if __name__ == "__main__":
    unittest.main()
