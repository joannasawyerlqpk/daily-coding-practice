"""Day 11: anagram checker.

Two strings are anagrams when they contain exactly the same letters
with the same counts, ignoring case and spaces.

Approach: count letters with collections.Counter (O(n) time, O(k) space
where k is the number of distinct letters) and compare the counters.
"""

from collections import Counter


def is_anagram(a: str, b: str) -> bool:
    """Return True if a and b are anagrams, ignoring case and spaces."""
    normalize = lambda s: Counter(ch for ch in s.lower() if ch != " ")
    return normalize(a) == normalize(b)


def group_anagrams(words: list[str]) -> list[list[str]]:
    """Group words that are anagrams of each other.

    Uses the sorted letters as a dictionary key; words sharing a key
    are anagrams of one another.
    """
    groups: dict[str, list[str]] = {}
    for word in words:
        key = "".join(sorted(word.lower()))
        groups.setdefault(key, []).append(word)
    return list(groups.values())


if __name__ == "__main__":
    # --- is_anagram self-tests ---
    assert is_anagram("listen", "silent") is True
    assert is_anagram("Astronomer", "Moon starer") is True
    assert is_anagram("hello", "world") is False
    assert is_anagram("apple", "papel") is True
    assert is_anagram("apple", "apples") is False
    assert is_anagram("", "") is True
    assert is_anagram("a", "A") is True

    # --- group_anagrams self-tests ---
    groups = group_anagrams(["eat", "tea", "tan", "ate", "nat", "bat"])
    as_sets = sorted(sorted(g) for g in groups)
    assert as_sets == [["ate", "eat", "tea"], ["bat"], ["nat", "tan"]]
    assert group_anagrams([]) == []
    assert group_anagrams(["solo"]) == [["solo"]]

    print("All Day 11 tests passed.")
    print(is_anagram("listen", "silent"))  # True
    print(group_anagrams(["eat", "tea", "tan", "ate", "nat", "bat"]))
