"""Regression tests for web deployment, healthcheck, and ranked recorded mode."""

import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from chc.v2.web import PropagationService


class WebDeploymentTests(unittest.TestCase):
    """Verify lightweight recorded web mode and optional short-answer ranking."""

    def test_recorded_examples_and_ranked_selection(self) -> None:
        """Recorded examples expose split metadata and apply optional answer ranker."""
        service = PropagationService(ROOT)
        listing = service.examples()
        examples = listing["examples"]
        if not examples:
            self.skipTest("No recorded pilot episodes present")

        test_ep = next((e for e in examples if e.get("split") == "test"), examples[0])
        self.assertIn("split", test_ep)

        raw_res = service.analyze({"episode_id": test_ep["episode_id"], "answer_selection": "raw"})
        ranked_res = service.analyze({"episode_id": test_ep["episode_id"], "answer_selection": "ranked"})
        self.assertEqual(raw_res["mode"], "recorded")
        self.assertEqual(raw_res["answer_selection"], "raw")
        self.assertEqual(ranked_res["answer_selection"], "ranked")
        self.assertIn("raw_answer", ranked_res["before"])
        self.assertIn("answer", ranked_res["after"])

    def test_app_health_and_static_routes_smoke(self) -> None:
        """Ensure app.py static assets exist and are valid UTF-8 HTML."""
        for rel in ("chc/static/propagate.html", "chc/static/chc.html"):
            html = (ROOT / rel).read_text(encoding="utf-8")
            self.assertIn("<!doctype html>", html.lower())
        propagate_html = (ROOT / "chc/static/propagate.html").read_text(encoding="utf-8")
        self.assertIn("answerMode", propagate_html)
        self.assertIn("/api/chc-v2", propagate_html)


if __name__ == "__main__":
    unittest.main()
