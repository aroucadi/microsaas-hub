"""
test_hub.py — Unit test suite for microsaas-hub scripts.
"""

import sys
import unittest
from pathlib import Path

# Add scripts directory to sys.path
REPO_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO_ROOT / "scripts"))

import evaluate_system
import verify_microsaas_hub


class TestEvaluateSystem(unittest.TestCase):
    def test_calculate_score_defaults(self):
        scores = {
            "correctness": 9.0,
            "evidence_quality": 9.0,
            "decision_quality": 9.0,
            "execution_quality": 8.5,
            "consistency": 9.0,
            "state_management": 9.5,
            "commercial_outcomes": 8.5,
        }
        total, breakdown = evaluate_system.calculate_score(scores)
        self.assertGreaterEqual(total, 8.0)
        self.assertEqual(len(breakdown), len(evaluate_system.DIMENSIONS))

    def test_score_bounds(self):
        scores = {"correctness": 15.0}  # Should be clamped to 10.0
        total, breakdown = evaluate_system.calculate_score(scores)
        correctness_entry = next(b for b in breakdown if b["name"].startswith("Correctness"))
        self.assertEqual(correctness_entry["score"], 10.0)


class TestVerifyHub(unittest.TestCase):
    def test_verify_repo_structure(self):
        ok, issues = verify_microsaas_hub.verify_repo_structure(REPO_ROOT)
        self.assertTrue(ok, f"Repository structure verification failed: {issues}")


if __name__ == "__main__":
    unittest.main()
