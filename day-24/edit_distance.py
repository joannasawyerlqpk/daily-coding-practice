"""Day 24: Edit distance (Levenshtein distance).

Compute the minimum number of single-character insertions, deletions,
or substitutions needed to turn one string into another, using dynamic
programming with a single rolling row.
"""


def edit_distance(a: str, b: str) -> int:
    """Return the Levenshtein distance between strings ``a`` and ``b``."""
    # Keep ``b`` as the shorter string so the row stays small.
    if len(a) < len(b):
        a, b = b, a
    previous = list(range(len(b) + 1))
    for i, char_a in enumerate(a, start=1):
        current = [i]
        for j, char_b in enumerate(b, start=1):
            current.append(
                min(
                    previous[j] + 1,  # delete char_a
                    current[j - 1] + 1,  # insert char_b
                    previous[j - 1] + (char_a != char_b),  # substitute / match
                )
            )
        previous = current
    return previous[-1]


if __name__ == "__main__":
    assert edit_distance("", "") == 0
    assert edit_distance("abc", "abc") == 0
    assert edit_distance("", "abc") == 3
    assert edit_distance("abc", "") == 3
    assert edit_distance("kitten", "sitting") == 3
    assert edit_distance("flaw", "lawn") == 2
    assert edit_distance("intention", "execution") == 5
    print("All tests passed.")
    print("edit_distance('kitten', 'sitting') =", edit_distance("kitten", "sitting"))
