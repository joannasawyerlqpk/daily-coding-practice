# Day 28: KMP String Matching

Find all occurrences (including overlapping ones) of a pattern in a text
with the Knuth-Morris-Pratt algorithm.

## Approach

1. Build the LPS table for the pattern: for each prefix, the length of the
   longest proper prefix that is also a suffix.
2. Scan the text once. On a mismatch, fall back through the LPS table
   instead of restarting, so the text index never moves backwards.
3. After a full match, continue from `lps[-1]` to allow overlapping matches.

Time complexity: O(n + m), where n is the text length and m the pattern length.

## Run

```bash
python3 day-28/kmp_search.py
```
