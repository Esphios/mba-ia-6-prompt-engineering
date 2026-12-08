import unittest
from consensus import ABSTAIN, choose_answer, extract_answer


class ConsensusTests(unittest.TestCase):
    def test_empty_response(self):
        self.assertIsNone(extract_answer("", "Answer:"))

    def test_empty_marker_value(self):
        self.assertIsNone(extract_answer("Answer:", "Answer:"))

    def test_missing_marker(self):
        self.assertIsNone(extract_answer("unverified conclusion", "Answer:"))

    def test_duplicate_marker(self):
        self.assertIsNone(extract_answer("Answer: A\nAnswer: B", "Answer:"))

    def test_embedded_marker(self):
        self.assertEqual(extract_answer("Use Answer: as label\nAnswer: B", "Answer:"), "B")

    def test_tie(self):
        self.assertEqual(choose_answer(["A", "A", "B", "B"])[0], ABSTAIN)

    def test_plurality(self):
        self.assertEqual(choose_answer(["A", "A", "B", "C"])[0], ABSTAIN)

    def test_invalids_count_against_majority(self):
        self.assertEqual(choose_answer(["A", "A", None, None, None])[0], ABSTAIN)

    def test_majority(self):
        self.assertEqual(choose_answer(["A", "A", "B"])[0], "A")

    def test_all_distinct(self):
        self.assertEqual(choose_answer(["A", "B", "C"])[0], ABSTAIN)

    def test_all_invalid(self):
        self.assertEqual(choose_answer([None, None, None])[0], ABSTAIN)

    def test_one_sample(self):
        self.assertEqual(choose_answer(["A"])[0], "A")

    def test_no_samples(self):
        with self.assertRaises(ValueError):
            choose_answer([])

    def test_invalid_marker(self):
        with self.assertRaises(ValueError):
            extract_answer("Answer: A", "")


if __name__ == "__main__":
    unittest.main()
