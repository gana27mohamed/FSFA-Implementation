import unittest
from fsfa import FSFA


class FSFATests(unittest.TestCase):
    def test_wildcard_closure_returns_separate_non_overlapping_matches(self):
        matcher = FSFA("ab.*cd", "xxab12cd yy abZZcd")
        results = matcher.search()
        self.assertEqual(
            [item["matched_text"] for item in results],
            ["ab12cd", "abZZcd"],
        )
        self.assertEqual(
            [(item["start"], item["end"]) for item in results],
            [(2, 8), (12, 18)],
        )

    def test_forbidden_character_rejects_candidate(self):
        matcher = FSFA("ab[^b]*cd", "abxbcd abxycd")
        results = matcher.search()
        self.assertEqual([item["matched_text"] for item in results], ["abxycd"])

    def test_no_match(self):
        matcher = FSFA("ab.*cd", "xxab12ef")
        self.assertEqual(matcher.search(), [])

    def test_prefix_without_suffix(self):
        matcher = FSFA("ab.*cd", "xxab123")
        self.assertEqual(matcher.search(), [])


if __name__ == "__main__":
    unittest.main(verbosity=2)
