class OverlappingCounter:
    """Validate that a suffix starts at or after the prefix ends.

    Positions use Python's half-open interval convention: a prefix occupying
    [prefix_start, prefix_end) does not overlap a suffix starting at
    suffix_start when prefix_end <= suffix_start.
    """

    def is_valid(self, prefix_end, suffix_start):
        if prefix_end < 0 or suffix_start < 0:
            return False
        return suffix_start >= prefix_end


class ForbiddenCounter:
    """Check that the forbidden character is absent from the middle region."""

    def is_valid(self, text, prefix_end, suffix_start, forbidden_char):
        if not (0 <= prefix_end <= suffix_start <= len(text)):
            return False

        if forbidden_char is None:
            return True

        if len(forbidden_char) != 1:
            raise ValueError("The forbidden character must be one character.")

        return forbidden_char not in text[prefix_end:suffix_start]
