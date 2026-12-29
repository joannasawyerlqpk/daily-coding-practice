# Day 29: Sliding Window Maximum

Given a list of numbers and a window size `k`, find the maximum of every
contiguous window of length `k`.

## Approach

Use a monotonic deque that stores indices whose values are in decreasing
order, so the front of the deque is always the current window's maximum:

1. Before inserting a new index, drop the front index if it has slid out
   of the window.
2. Pop smaller-or-equal values from the back: they can never become the
   maximum while the new, larger value is still in the window.
3. Append the new index; once the first full window is formed, record the
   value at the front of the deque.

Each index enters and leaves the deque at most once, so the running time is
O(n) with O(k) extra space, instead of the O(nk) brute-force scan.

## Run

```bash
python3 day-29/sliding_window_maximum.py
```
