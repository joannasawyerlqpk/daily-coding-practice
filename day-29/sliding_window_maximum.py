"""Day 29: Sliding window maximum with a monotonic deque.

Given a list of numbers and a window size k, return the maximum of
every contiguous window of length k.
"""

from collections import deque


def sliding_window_maximum(nums: list[int], k: int) -> list[int]:
    """Return the maximum of each length-k window in ``nums``.

    A deque stores indices whose values are in decreasing order, so the
    front of the deque is always the maximum of the current window.
    Each index enters and leaves the deque at most once: O(n) time.
    """
    if k <= 0:
        raise ValueError("window size k must be positive")
    if k > len(nums):
        return []

    window: deque[int] = deque()  # indices, values decreasing front -> back
    result: list[int] = []

    for i, value in enumerate(nums):
        # Drop indices that have slid out of the window.
        if window and window[0] <= i - k:
            window.popleft()
        # Smaller-or-equal values behind can never become the maximum
        # while the new value is in the window, so discard them.
        while window and nums[window[-1]] <= value:
            window.pop()
        window.append(i)
        if i >= k - 1:
            result.append(nums[window[0]])

    return result


def _self_test() -> None:
    assert sliding_window_maximum([1, 3, -1, -3, 5, 3, 6, 7], 3) == [3, 3, 5, 5, 6, 7]
    assert sliding_window_maximum([1], 1) == [1]
    assert sliding_window_maximum([4, 2, 9, 1], 4) == [9]
    assert sliding_window_maximum([5, 4, 3, 2, 1], 2) == [5, 4, 3, 2]
    assert sliding_window_maximum([1, 2, 3, 4, 5], 2) == [2, 3, 4, 5]
    assert sliding_window_maximum([2, 2, 2], 2) == [2, 2]
    assert sliding_window_maximum([], 1) == []
    assert sliding_window_maximum([1, 2], 3) == []
    try:
        sliding_window_maximum([1, 2], 0)
    except ValueError:
        pass
    else:
        raise AssertionError("k=0 should raise ValueError")
    print("All tests passed.")


if __name__ == "__main__":
    _self_test()
    print(sliding_window_maximum([1, 3, -1, -3, 5, 3, 6, 7], 3))
