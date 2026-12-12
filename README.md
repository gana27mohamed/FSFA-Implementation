# FSFA Implementation – Regular Expression Matcher

## 1. Project Overview

This project presents a simplified implementation inspired by **Failureless Segmented Finite Automata (FSFA)** for regular expression pattern matching.

The main goal is to explore how regular expressions can be divided into smaller sub-patterns and processed using finite automata, while reducing transition storage through default-state compression.

The implementation is developed as part of the CS311 – Introduction to Theoretical Computer Science project.

## 2. Research Paper

**Paper Title:** A Memory Efficient Pattern Matching Scheme for Regular Expressions

**Authors:** Yeim-Kuan Chang and Ching-Hsuan Shih

**Publication:** Procedia Computer Science, Volume 110, 2017, Pages 250–257.

**DOI:** https://doi.org/10.1016/j.procs.2017.06.092

The paper proposes FSFA as a memory-efficient approach for regular expression matching, particularly in network intrusion detection systems.

## 3. Main Idea

Traditional Deterministic Finite Automata (DFA) can require large amounts of memory when processing complex regular expressions.

The research paper introduces FSFA to reduce memory requirements by:

- Dividing regular expressions into smaller sub-rules.
- Building finite automata for the sub-rules.
- Checking dependencies between matched sub-rules.
- Using counters to validate matching conditions.
- Applying default-state compression to reduce transition storage.

## 4. Project Structure

```text
FSFA-Implementation/
│
├── main.py
├── fsfa.py
├── dfa.py
├── regex_parser.py
├── counters.py
├── compression.py
├── test_counters.py
├── test_compression.py
├── test_fsfa.py
├── .gitignore
└── README.md
```

### File Descriptions

| File | Description |
|---|---|
| `main.py` | Runs the program and displays matching results. |
| `fsfa.py` | Implements the simplified FSFA-inspired matching process. |
| `dfa.py` | Builds and processes DFA transitions. |
| `regex_parser.py` | Splits supported regular expressions into sub-patterns. |
| `counters.py` | Contains overlapping and forbidden-character validation helpers. |
| `compression.py` | Implements default-state transition compression. |
| `test_counters.py` | Tests the counter helper functions. |
| `test_compression.py` | Tests compressed DFA behavior against DFA transitions. |
| `test_fsfa.py` | Tests FSFA matching cases. |

## 5. Technologies Used

- Python 3
- Object-Oriented Programming
- Deterministic Finite Automata (DFA)
- Regular Expressions
- Finite State Machines
- Default-State Compression
- Python unittest framework

## 6. Supported Pattern Examples

The current parser supports specific simple regular expression structures, including:

**Example 1:**

```text
ab.*cd
```

This pattern contains:
- Prefix: `ab`
- Suffix: `cd`
- No forbidden character.

**Example 2:**

```text
ab[^b]*bcd
```

This pattern contains:
- Prefix: `ab`
- Forbidden character: `b`
- Suffix: `bcd`

Note: The parser supports these specific structures and is not a complete regular expression parser.

## 7. How to Run the Project

### Requirements

- Python 3 installed on your computer.
- No external Python packages are required.

### Run the Program

Open a terminal in the project directory and execute:

```bash
python main.py
```

Enter a supported regular expression and the input text when prompted.

### Run All Automated Tests

Execute:

```bash
python -m unittest -v
```

The tests check counter validation, DFA/compressed-DFA transition equivalence, and FSFA matching cases.

## 8. Sample Execution

**Input:**

```text
Regular Expression: ab.*cd
Input Text: xxab12cd yy abZZcd
```

**Output:**

```text
--- Pattern Analysis ---
Prefix: ab
Suffix: cd
Forbidden character: None

--- Matching Results ---

Match 1:
Matched text: ab12cd
Start position: 2
End position: 8

Match 2:
Matched text: abZZcd
Start position: 12
End position: 18

Total matches: 2
```

## 9. Implementation Scope and Limitations

This project is an educational prototype inspired by the research paper. It is not a complete reproduction of the original FSFA algorithm.

Current limitations include:

- The regular expression parser supports only specific pattern structures.
- The implementation uses simplified prefix and suffix matching.
- The matching policy selects the earliest valid suffix for each prefix and returns non-overlapping matches.
- The counter helpers do not reproduce the complete dynamic counter mechanism described in the paper.
- The full active-state-vector processing and FlagOC/FlagFC mechanisms are not implemented.
- The implementation does not reproduce the complete Snort24 experimental evaluation.

Therefore, its results should not be interpreted as a performance reproduction of the original research.

## 10. Conclusion

This project demonstrates fundamental concepts of regular expression matching, finite automata, pattern decomposition, and transition compression.

It provides a practical starting point for understanding the memory-efficiency ideas behind Failureless Segmented Finite Automata.

## 11. References

Chang, Y.-K., & Shih, C.-H. (2017). *A Memory Efficient Pattern Matching Scheme for Regular Expressions*. Procedia Computer Science, 110, 250–257.

https://doi.org/10.1016/j.procs.2017.06.092