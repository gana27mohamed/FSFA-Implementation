
from dfa import DFA
from compression import CompressedDFA


def search_compressed(dfa, text):
    compressed = CompressedDFA(dfa)

    state = 0
    matches = []

    for index, char in enumerate(text):
        state = compressed.get_next_state(state, char)

        if state == dfa.final_state:
            matches.append(index - len(dfa.pattern) + 1)

    return matches


pattern = "ab"
text = "xxabyyab"

alphabet = [chr(i) for i in range(256)]

dfa = DFA(pattern, alphabet)

original_results = dfa.search(text)
compressed_results = search_compressed(dfa, text)

print("Original DFA:", original_results)
print("Compressed DFA:", compressed_results)

print("Results are identical:",
      original_results == compressed_results)
