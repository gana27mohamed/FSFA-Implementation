
import re


def split_regex(pattern):
    """
    Split a supported regular expression into:
    prefix, forbidden character, suffix.

    Examples:
        ab.*cd     -> prefix='ab', forbidden=None, suffix='cd'
        ab[^b]*bcd -> prefix='ab', forbidden='b', suffix='bcd'

    This first version supports one single-character Kleene closure.
    """

    # Case 1: Wildcard Kleene closure (.*)
    wildcard = re.fullmatch(r"(.*?)\.\*(.*)", pattern)

    if wildcard:
        prefix = wildcard.group(1)
        suffix = wildcard.group(2)

        return {
            "prefix": prefix,
            "forbidden": None,
            "suffix": suffix
        }

    # Case 2: Negated character class, such as [^b]*
    forbidden = re.fullmatch(r"(.*?)\[\^(.?)\]\*(.*)", pattern)

    if forbidden:
        prefix = forbidden.group(1)
        forbidden_char = forbidden.group(2)
        suffix = forbidden.group(3)

        if not forbidden_char:
            raise ValueError("Only one forbidden character is supported.")

        return {
            "prefix": prefix,
            "forbidden": forbidden_char,
            "suffix": suffix
        }

    raise ValueError(
        "Unsupported pattern. Try 'ab.*cd' or 'ab[^b]*bcd'."
    )


if __name__ == "__main__":
    examples = [
        "ab.*cd",
        "ab[^b]*bcd"
    ]

    for pattern in examples:
        print(f"\nPattern: {pattern}")
        print(split_regex(pattern))
