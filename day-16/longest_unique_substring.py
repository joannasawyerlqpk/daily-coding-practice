"""Day 16: Longest substring without repeating characters (sliding window).

Given a string, find the length of the longest substring that contains
no repeated character, and also return one such substring.

Approach: sliding window with a dict of each character's last index.
The window [left, right] always holds distinct characters. When the
character at `right` was last seen inside the window, jump `left`
past that previous occurrence instead of shrinking one step at a time.

Time: O(n), Space: O(min(n, alphabet size)).
"""


def longest_unique_substring(s: str) -> tuple[int, str]:
    """Return (length, substring) for the longest repeat-free substring."""
    last_seen: dict[str, int] = {}
    left = 0
    best_len = 0
    best_start = 0

    for right, ch in enumerate(s):
        if ch in last_seen and last_seen[ch] >= left:
            left = last_seen[ch] + 1
        last_seen[ch] = right
        window_len = right - left + 1
        if window_len > best_len:
            best_len = window_len
            best_start = left

    return best_len, s[best_start:best_start + best_len]


def _tests() -> None:
    assert longest_unique_substring("abcabcbb") == (3, "abc")
    assert longest_unique_substring("bbbbb") == (1, "b")
    assert longest_unique_substring("pwwkew") == (3, "wke")
    assert longest_unique_substring("") == (0, "")
    assert longest_unique_substring("a") == (1, "a")
    assert longest_unique_substring("abcdef") == (6, "abcdef")
    assert longest_unique_substring("abba") == (2, "ab")
    assert longest_unique_substring("dvdf") == (3, "vdf")
    print("All tests passed.")


if __name__ == "__main__":
    _tests()
    for text in ("abcabcbb", "pwwkew", "slidingwindow"):
        length, sub = longest_unique_substring(text)
        print(f"{text!r}: length={length}, substring={sub!r}")
