import os
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))


class ScoreTests(unittest.TestCase):
    def test_who5_and_cfpb_scoring(self):
        with tempfile.TemporaryDirectory() as directory:
            os.environ["COACH_DATA_DIR"] = directory
            from server import score

            answers = {f"who5_{i}": "5" for i in range(1, 6)}
            answers.update({f"cfpb_{i}": "0" for i in range(1, 11)})
            result = score(answers)
            self.assertEqual(result["who5_0_100"], 100)
            self.assertEqual(result["cfpb_raw"], 16)


if __name__ == "__main__":
    unittest.main()
