
from regex_parser import split_regex
from dfa import DFA
from counters import OverlappingCounter, ForbiddenCounter
from compression import CompressedDFA


class FSFA:

    def __init__(self, pattern, text):
        self.pattern = pattern
        self.text = text

        # Split the regular expression
        self.parts = split_regex(pattern)

        self.prefix = self.parts["prefix"]
        self.suffix = self.parts["suffix"]
        self.forbidden = self.parts["forbidden"]

        # Initialize counters
        self.oc = OverlappingCounter()
        self.fc = ForbiddenCounter()

    def find_occurrences(self, sub_pattern):
        """Find occurrences using the compressed DFA."""

        if sub_pattern == "":
            return list(range(len(self.text) + 1))

        alphabet = [chr(i) for i in range(256)]

        automaton = DFA(sub_pattern, alphabet)
        compressed = CompressedDFA(automaton)

        state = 0
        matches = []

        for index, char in enumerate(self.text):

            state = compressed.get_next_state(state, char)

            if state == automaton.final_state:
                matches.append(index - len(sub_pattern) + 1)

        return matches

    def search(self):
        """Search using prefix, suffix, OC and FC."""

        prefix_positions = self.find_occurrences(self.prefix)
        suffix_positions = self.find_occurrences(self.suffix)

        matches = []

        for prefix_start in prefix_positions:

            prefix_end = prefix_start + len(self.prefix)

            for suffix_start in suffix_positions:

                # Check overlap
                if not self.oc.is_valid(prefix_end, suffix_start):
                    continue

                # Check forbidden character
                if not self.fc.is_valid(
                    self.text,
                    prefix_end,
                    suffix_start,
                    self.forbidden
                ):
                    continue

                suffix_end = suffix_start + len(self.suffix)

                matches.append({
                    "start": prefix_start,
                    "end": suffix_end,
                    "matched_text": self.text[prefix_start:suffix_end],
                    "prefix_position": prefix_start,
                    "suffix_position": suffix_start
                })

        return matches
