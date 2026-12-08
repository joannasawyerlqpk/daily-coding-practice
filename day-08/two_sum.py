"""Day 8: Two Sum with a hash table.

Given a list of integers and a target, return the indices of the two
numbers that add up to the target. Exactly one solution is assumed.

The hash table maps each value seen so far to its index, so the
complement (target - current) can be looked up in O(1). One pass gives
O(n) time and O(n) extra space, instead of the O(n^2) brute force.
"""


def two_sum(nums, target):
    """Return [i, j] with nums[i] + nums[j] == target, or None."""
    seen = {}
    for i, num in enumerate(nums):
        complement = target - num
        if complement in seen:
            return [seen[complement], i]
        seen[num] = i
    return None


def two_sum_all_pairs(nums, target):
    """Return all index pairs (i, j), i < j, whose values sum to target."""
    positions = {}
    pairs = []
    for j, num in enumerate(nums):
        for i in positions.get(target - num, []):
            pairs.append((i, j))
        positions.setdefault(num, []).append(j)
    return pairs


if __name__ == "__main__":
    assert two_sum([2, 7, 11, 15], 9) == [0, 1]
    assert two_sum([3, 2, 4], 6) == [1, 2]
    assert two_sum([3, 3], 6) == [0, 1]
    assert two_sum([-1, -2, -3, -4, -5], -8) == [2, 4]
    assert two_sum([1, 2, 3], 7) is None
    assert two_sum([], 0) is None
    assert two_sum([5], 5) is None

    assert two_sum_all_pairs([1, 2, 3, 4, 3], 6) == [(1, 3), (2, 4)]
    assert two_sum_all_pairs([3, 3, 3], 6) == [(0, 1), (0, 2), (1, 2)]
    assert two_sum_all_pairs([1, 2, 3], 10) == []

    print("All Day 8 tests passed.")
