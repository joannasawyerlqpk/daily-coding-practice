# Day 26: Longest Increasing Subsequence

Given a list of numbers, find the length of the longest strictly
increasing subsequence (elements keep their original order but need
not be contiguous).

## Approach

Patience sorting: keep a list `tails` where `tails[k]` is the
smallest possible last value of an increasing subsequence of length
`k + 1` seen so far. `tails` is always sorted, so each new value is
placed with binary search (`bisect_left`): it either extends the
longest subsequence or replaces a larger tail, which can only make
future extensions easier. The final length of `tails` is the answer
(note `tails` itself is not necessarily a real subsequence).
Time complexity is O(n log n); extra space is O(n).

## Run

```bash
python3 day-26/longest_increasing_subsequence.py
```

The script runs a few `assert` self-tests (empty list, duplicates,
decreasing/increasing inputs, negatives) and prints
`All tests passed.` on success.
