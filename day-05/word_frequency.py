"""Day 5: word frequency counter.

Count how often each word appears in a piece of text, using a dict.
Words are lowercased and stripped of surrounding punctuation.
"""

import re
from collections import Counter


def word_frequency(text: str) -> dict[str, int]:
    """Return a dict mapping each word to its number of occurrences."""
    words = re.findall(r"[a-z0-9']+", text.lower())
    freq: dict[str, int] = {}
    for word in words:
        freq[word] = freq.get(word, 0) + 1
    return freq


def most_common(text: str, n: int = 3) -> list[tuple[str, int]]:
    """Return the n most frequent words, most frequent first."""
    return Counter(word_frequency(text)).most_common(n)


if __name__ == "__main__":
    sample = "The cat sat on the mat. The cat was happy, and the mat was warm."
    print(word_frequency(sample))
    print(most_common(sample, 2))


# --- self tests ---
assert word_frequency("") == {}
assert word_frequency("hello hello world") == {"hello": 2, "world": 1}
assert word_frequency("Hello, HELLO! hello.") == {"hello": 3}
assert word_frequency("don't stop don't") == {"don't": 2, "stop": 1}
assert word_frequency("a1 b2 a1") == {"a1": 2, "b2": 1}
assert most_common("b a b a b c", 2) == [("b", 3), ("a", 2)]
assert most_common("one two three", 5) == [("one", 1), ("two", 1), ("three", 1)]
print("All tests passed.")
