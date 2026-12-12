from regex_parser import split_regex
from dfa import DFA
from counters import OverlappingCounter, ForbiddenCounter
from compression import CompressedDFA


class FSFA:
    """Educational FSFA-inspired matcher for the supported regex subset.

    This is a simplified prototype, not a complete reproduction of the
    paper's active-state vectors, dynamic counters, or FlagOC/FlagFC logic.
    """

    def __init__(self, pattern, text):
        self.pattern = pattern
        self.text = text

        # Decompose the supported expression into its two sub-patterns.
        self.parts = split_regex(pattern)
        self.prefix = self.parts["prefix"]
        self.suffix = self.parts["suffix"]
        self.forbidden = self.parts["forbidden"]

        if not self.prefix or not self.suffix:
            raise ValueError("Prefix and suffix must both be non-empty.")

        self.oc = OverlappingCounter()
        self.fc = ForbiddenCounter()

    def find_occurrences(self, sub_pattern):
        """Return every start index of sub_pattern using a compressed DFA."""
        if not sub_pattern:
            return list(range(len(self.text) + 1))

        alphabet = [chr(i) for i in range(256)]
        automaton = DFA(sub_pattern, alphabet)
        compressed = CompressedDFA(automaton)

        state = 0
        positions = []

        for index, char in enumerate(self.text):
            state = compressed.get_next_state(state, char)
            if state == automaton.final_state:
                positions.append(index - len(sub_pattern) + 1)

        return positions

    def search(self):
        """Find left-to-right, non-overlapping prefix-to-suffix matches.

        For each prefix, choose the earliest suffix that satisfies the OC and
        FC checks. After accepting a match, continue after its end so the same
        suffix or an overlapping prefix is not reused. This pairing policy is
        an explicit simplification for this prototype.
        """
        prefix_positions = self.find_occurrences(self.prefix)
        suffix_positions = self.find_occurrences(self.suffix)
        matches = []
        next_allowed_prefix = 0
        suffix_index = 0

        for prefix_start in prefix_positions:
            if prefix_start < next_allowed_prefix:
                continue

            prefix_end = prefix_start + len(self.prefix)

            # Skip suffixes that are before the end of this prefix.
            while (suffix_index < len(suffix_positions)
                   and suffix_positions[suffix_index] < prefix_end):
                suffix_index += 1

            # Find the earliest suffix satisfying the forbidden-char rule.
            candidate_index = suffix_index
            accepted_suffix = None
            while candidate_index < len(suffix_positions):
                suffix_start = suffix_positions[candidate_index]

                if not self.oc.is_valid(prefix_end, suffix_start):
                    candidate_index += 1
                    continue

                if self.fc.is_valid(
                    self.text, prefix_end, suffix_start, self.forbidden
                ):
                    accepted_suffix = suffix_start
                    break

                candidate_index += 1

            if accepted_suffix is None:
                continue

            suffix_end = accepted_suffix + len(self.suffix)
            matches.append({
                "start": prefix_start,
                "end": suffix_end,
                "matched_text": self.text[prefix_start:suffix_end],
                "prefix_position": prefix_start,
                "suffix_position": accepted_suffix,
            })

            next_allowed_prefix = suffix_end
            # A later prefix may use a later suffix, but not this one again.
            suffix_index = candidate_index + 1

        return matches
