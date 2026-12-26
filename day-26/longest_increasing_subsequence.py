"""Day 26: Longest increasing subsequence (patience sorting).

Given a list of numbers, return the length of the longest strictly
increasing subsequence (not necessarily contiguous).

Approach: keep `tails`, where tails[k] is the smallest possible last
value of an increasing subsequence of length k + 1 seen so far.
`tails` stays sorted, so each new value x is placed with binary
search (bisect_left): it either extends the longest subsequence or
replaces a larger tail, keeping future extensions easier. The length
of `tails` at the end is the answer. Time is O(n log n), space O(n).
Note `tails` itself is not necessarily a real subsequence.
"""

from bisect import bisect_left


def length_of_lis(nums):
    tails = []
    for x in nums:
        i = bisect_left(tails, x)
        if i == len(tails):
            tails.append(x)
        else:
            tails[i] = x
    return len(tails)


if __name__ == "__main__":
    assert length_of_lis([]) == 0
    assert length_of_lis([7]) == 1
    assert length_of_lis([10, 9, 2, 5, 3, 7, 101, 18]) == 4  # 2, 3, 7, 18
    assert length_of_lis([0, 1, 0, 3, 2, 3]) == 4  # 0, 1, 2, 3
    assert length_of_lis([7, 7, 7, 7]) == 1  # strictly increasing
    assert length_of_lis([5, 4, 3, 2, 1]) == 1  # decreasing
    assert length_of_lis([1, 2, 3, 4, 5]) == 5  # already increasing
    assert length_of_lis([-5, -1, -3, 0, 2]) == 4  # -5, -3, 0, 2
    print("All tests passed.")
