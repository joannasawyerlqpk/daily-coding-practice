"""Day 28: KMP string matching.

Find all (possibly overlapping) occurrences of a pattern in a text in
O(len(text) + len(pattern)) time using the Knuth-Morris-Pratt algorithm.
"""


def build_lps(pattern: str) -> list[int]:
    """Longest proper prefix of pattern[:i+1] that is also a suffix."""
    lps = [0] * len(pattern)
    length = 0  # length of the current longest prefix-suffix
    i = 1
    while i < len(pattern):
        if pattern[i] == pattern[length]:
            length += 1
            lps[i] = length
            i += 1
        elif length > 0:
            length = lps[length - 1]
        else:
            lps[i] = 0
            i += 1
    return lps


def kmp_search(text: str, pattern: str) -> list[int]:
    """Return start indices of every occurrence of pattern in text."""
    if not pattern:
        return list(range(len(text) + 1))
    if len(pattern) > len(text):
        return []

    lps = build_lps(pattern)
    result: list[int] = []
    i = 0  # index in text
    j = 0  # index in pattern
    while i < len(text):
        if text[i] == pattern[j]:
            i += 1
            j += 1
            if j == len(pattern):
                result.append(i - j)
                j = lps[j - 1]  # allow overlapping matches
        elif j > 0:
            j = lps[j - 1]
        else:
            i += 1
    return result


if __name__ == "__main__":
    assert build_lps("ababaca") == [0, 0, 1, 2, 3, 0, 1]
    assert build_lps("aaaa") == [0, 1, 2, 3]
    assert build_lps("") == []

    assert kmp_search("ababcabcabababd", "ababd") == [10]
    assert kmp_search("aaaaa", "aa") == [0, 1, 2, 3]  # overlapping
    assert kmp_search("hello world", "world") == [6]
    assert kmp_search("hello", "xyz") == []
    assert kmp_search("hi", "hello") == []
    assert kmp_search("", "a") == []
    assert kmp_search("abc", "") == [0, 1, 2, 3]

    print("All tests passed.")
    print(kmp_search("ababcabcabababd", "ababd"))  # [10]
