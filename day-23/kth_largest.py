"""Day 23: kth largest element with a min-heap.

Keep a min-heap of size k holding the k largest values seen so far.
The heap top is the smallest among them, i.e. the kth largest overall.
"""

import heapq


def kth_largest(nums: list[int], k: int) -> int:
    if not nums:
        raise ValueError("nums must not be empty")
    if not 1 <= k <= len(nums):
        raise ValueError("k must be between 1 and len(nums)")

    heap: list[int] = []
    for value in nums:
        if len(heap) < k:
            heapq.heappush(heap, value)
        elif value > heap[0]:
            heapq.heapreplace(heap, value)
    return heap[0]


def main() -> None:
    assert kth_largest([3, 2, 1, 5, 6, 4], 2) == 5
    assert kth_largest([3, 2, 3, 1, 2, 4, 5, 5, 6], 4) == 4
    assert kth_largest([7], 1) == 7
    assert kth_largest([-1, -5, 0, -3], 1) == 0
    assert kth_largest([-1, -5, 0, -3], 4) == -5
    assert kth_largest([2, 2, 2], 2) == 2

    for bad_nums, bad_k in [([], 1), ([1, 2], 0), ([1, 2], 3)]:
        try:
            kth_largest(bad_nums, bad_k)
        except ValueError:
            pass
        else:
            raise AssertionError(f"expected ValueError for {bad_nums}, k={bad_k}")

    print("kth largest of [3, 2, 1, 5, 6, 4] with k=2:", kth_largest([3, 2, 1, 5, 6, 4], 2))
    print("all tests passed")


if __name__ == "__main__":
    main()
