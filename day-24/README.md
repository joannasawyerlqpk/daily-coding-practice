# Day 24: Edit Distance

Compute the Levenshtein distance between two strings: the minimum number
of single-character insertions, deletions, or substitutions needed to turn
one string into the other.

## Approach

Classic dynamic programming over prefixes of the two strings. The cell for
prefixes `a[:i]` and `b[:j]` takes the cheapest of deleting `a[i-1]`,
inserting `b[j-1]`, or substituting/matching the last characters. Only the
previous row is kept, and the shorter string is used for the columns, so
extra space is `O(min(len(a), len(b)))` while time is `O(len(a) * len(b))`.

## Run

```bash
python3 day-24/edit_distance.py
```

The script runs a few `assert` self-tests (including the classic
`kitten` -> `sitting` example, distance 3) and prints the result.
