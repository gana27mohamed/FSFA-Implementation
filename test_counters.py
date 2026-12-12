import unittest
from counters import OverlappingCounter, ForbiddenCounter


class CounterTests(unittest.TestCase):
    def setUp(self):
        self.oc = OverlappingCounter()
        self.fc = ForbiddenCounter()

    def test_non_overlapping_positions_are_valid(self):
        self.assertTrue(self.oc.is_valid(2, 2))
        self.assertTrue(self.oc.is_valid(2, 5))

    def test_overlapping_positions_are_invalid(self):
        self.assertFalse(self.oc.is_valid(4, 2))

    def test_forbidden_character_absent(self):
        self.assertTrue(self.fc.is_valid("abxyzcd", 2, 5, "b"))

    def test_forbidden_character_present(self):
        self.assertFalse(self.fc.is_valid("abxb ycd", 2, 6, "b"))

    def test_no_forbidden_character_configured(self):
        self.assertTrue(self.fc.is_valid("abxyzcd", 2, 5, None))

    def test_invalid_positions_are_rejected(self):
        self.assertFalse(self.fc.is_valid("abc", 3, 2, "x"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
