import unittest
from dfa import DFA
from compression import CompressedDFA


class CompressionTests(unittest.TestCase):
    def compare_all_transitions(self, pattern, text):
        alphabet = [chr(i) for i in range(256)]
        dfa = DFA(pattern, alphabet)
        compressed = CompressedDFA(dfa)

        # Every stored transition must be preserved by compression.
        for state in dfa.states:
            for char in alphabet:
                self.assertEqual(
                    dfa.transitions[(state, char)],
                    compressed.get_next_state(state, char),
                    msg=f"Mismatch at state={state}, char={ord(char)}",
                )

        # The complete search result must also remain identical.
        state = 0
        compressed_matches = []
        for index, char in enumerate(text):
            state = compressed.get_next_state(state, char)
            if state == dfa.final_state:
                compressed_matches.append(index - len(pattern) + 1)

        self.assertEqual(dfa.search(text), compressed_matches)

    def test_compression_for_multiple_patterns(self):
        for pattern, text in [
            ("ab", "xxabyyab"),
            ("aba", "ababaaba"),
            ("xyz", "xyz--xyz--x"),
            ("a", "banana"),
        ]:
            with self.subTest(pattern=pattern):
                self.compare_all_transitions(pattern, text)


if __name__ == "__main__":
    unittest.main(verbosity=2)
