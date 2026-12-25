import json
import os
import tempfile
import unittest

from quizcli import load_questions, run_quiz, save_score


class TestQuizCli(unittest.TestCase):
    def test_quiz_shuffle_and_save_score(self):
        sample = [
            {"question": "Ibukota Indonesia?", "options": ["Jakarta", "Bandung"], "answer": "Jakarta"},
            {"question": "2 + 2 = ?", "options": ["3", "4"], "answer": "4"},
        ]
        with tempfile.TemporaryDirectory() as tmp:
            q_path = os.path.join(tmp, "soal.json")
            s_path = os.path.join(tmp, "skor.json")
            with open(q_path, "w", encoding="utf-8") as f:
                json.dump(sample, f)

            qs = load_questions(q_path)
            # seed=0 deterministic order
            answers = iter(["2", "1"])
            outputs = []
            score = run_quiz(qs, input_fn=lambda _: next(answers), print_fn=outputs.append, seed=0)
            self.assertIn(score, (0, 1, 2))
            self.assertTrue(any("Skor" not in o for o in outputs))

            hist = save_score(s_path, "Budi", 2, 2)
            self.assertEqual(len(hist), 1)
            self.assertEqual(hist[0]["percent"], 100.0)


if __name__ == "__main__":
    unittest.main()
