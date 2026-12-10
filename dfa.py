
class DFA:
    def __init__(self, pattern, alphabet):
        self.pattern = pattern
        self.alphabet = set(alphabet) | set(pattern)
        self.states = list(range(len(pattern) + 1))
        self.final_state = len(pattern)

        self.transitions = self.build_transitions()

    def build_transitions(self):
        transitions = {}

        for state in self.states:
            for char in self.alphabet:

                current = self.pattern[:state] + char

                # Find the longest suffix that is also
                # a prefix of the pattern.
                next_state = 0

                for length in range(len(self.pattern) + 1):
                    prefix = self.pattern[:length]

                    if current.endswith(prefix):
                        next_state = length

                transitions[(state, char)] = next_state

        return transitions

    def search(self, text):
        state = 0
        matches = []

        for index, char in enumerate(text):
            state = self.transitions.get((state, char), 0)

            if state == self.final_state:
                matches.append(index - len(self.pattern) + 1)

        return matches


if __name__ == "__main__":
    text = "xxabyyab"
    pattern = "ab"

    dfa = DFA(pattern, text)

    print("Pattern:", pattern)
    print("Input:", text)
    print("States:", dfa.states)
    print("Final State:", dfa.final_state)
    print("Transitions:", dfa.transitions)
    print("Match positions:", dfa.search(text))
