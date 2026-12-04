import json
import unittest
from pathlib import Path


ROOT = Path(__file__).parents[1]


class CoachingKnowledgeTests(unittest.TestCase):
    def test_original_situational_judgment_set_is_complete(self):
        data = json.loads((ROOT / "content" / "coaching-self-test.json").read_text(encoding="utf-8"))
        self.assertEqual(len(data["cases"]), 18)
        for case in data["cases"]:
            with self.subTest(case=case["id"]):
                self.assertTrue(case["best"])
                self.assertTrue(case["worst"])
                self.assertTrue(case["rationale"])

    def test_knowledge_base_contains_runtime_boundaries(self):
        text = (ROOT / "content" / "COACHING_KNOWLEDGE_BASE.md").read_text(encoding="utf-8")
        for phrase in ("client-directed", "permission", "missed", "country, currency", "imminent danger", "dependency"):
            with self.subTest(phrase=phrase):
                self.assertIn(phrase, text)

    def test_context_endpoint_material_is_present(self):
        import server

        context = server.coach_context()
        self.assertEqual(context["version"], "0.1.2")
        self.assertEqual(context["load_order"][0], "COACHER_PERSONA.md")
        self.assertIn("COACHING_KNOWLEDGE_BASE.md", context["content"])


if __name__ == "__main__":
    unittest.main()
