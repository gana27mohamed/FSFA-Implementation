
class OverlappingCounter:
    """
    Checks that the suffix starts after the prefix ends.
    """

    def is_valid(self, prefix_end, suffix_start):
        return suffix_start >= prefix_end


class ForbiddenCounter:
    """
    Checks that a forbidden character does not
    appear between the prefix and suffix.
    """

    def is_valid(self, text, prefix_end, suffix_start, forbidden_char):

        if forbidden_char is None:
            return True

        middle_part = text[prefix_end:suffix_start]

        return forbidden_char not in middle_part
