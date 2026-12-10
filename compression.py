
from collections import Counter


class CompressedDFA:

    def __init__(self, dfa):
        self.pattern = dfa.pattern

        # Build transitions for all 256 byte values
        self.alphabet = [chr(i) for i in range(256)]

        self.default_states = {}
        self.default_transitions = {}
        self.bitmaps = {}
        self.exceptions = {}

        self.compress(dfa)

    def compress(self, dfa):

        for state in dfa.states:

            row = [
                dfa.transitions.get((state, char), 0)
                for char in self.alphabet
            ]

            # Find the most frequent destination state
            default_state = Counter(row).most_common(1)[0][0]

            self.default_states[state] = default_state

            # 256-bit bitmap and non-default transitions
            bitmap = 0
            exceptions = {}

            for char_code, target in enumerate(row):

                if target != default_state:
                    bitmap |= (1 << char_code)
                    exceptions[char_code] = target

            self.bitmaps[state] = bitmap
            self.exceptions[state] = exceptions

        self.default_transitions = self.default_states.copy()

    def get_next_state(self, state, char):

        char_code = ord(char)

        if not 0 <= char_code < 256:
            return 0

        bitmap = self.bitmaps[state]

        # Check whether this transition is exceptional
        if bitmap & (1 << char_code):
            return self.exceptions[state][char_code]

        return self.default_transitions[state]


if __name__ == "__main__":

    from dfa import DFA

    pattern = "ab"
    alphabet = [chr(i) for i in range(256)]

    dfa = DFA(pattern, alphabet)
    compressed = CompressedDFA(dfa)

    print("Pattern:", pattern)
    print("Number of DFA states:", len(dfa.states))
    print("Bitmap size per state:", 256, "bits")

    print("\nTransition comparison:")

    for state in dfa.states:
        for char in ["a", "b", "x"]:
            original = dfa.transitions[(state, char)]
            compact = compressed.get_next_state(state, char)

            print(
                f"State {state}, char {char}: "
                f"DFA={original}, Compressed={compact}"
            )
