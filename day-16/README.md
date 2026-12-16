# Day 16: Longest Substring Without Repeating Characters

Find the length of the longest substring with no repeated character,
using the sliding-window technique.

## Approach

- Keep a window `[left, right]` that always contains distinct characters.
- Record each character's last seen index in a dictionary.
- When the character at `right` was last seen inside the current window,
  jump `left` to just past that previous occurrence.
- Track the longest window seen; return its length and the substring.

Time complexity: O(n). Space complexity: O(min(n, alphabet size)).

## Run

```bash
python3 day-16/longest_unique_substring.py
```

The script runs a few `assert` self-tests, then prints examples.
