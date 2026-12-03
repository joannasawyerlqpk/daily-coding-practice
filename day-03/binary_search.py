"""Day 3: Binary search.

在已排序列表中用二分查找定位目标值，并用 bisect 风格的
lower_bound / upper_bound 找出目标值的区间。
"""


def binary_search(sorted_list: list[int], target: int) -> int:
    """返回 target 在 sorted_list 中的下标，未找到返回 -1。"""
    left, right = 0, len(sorted_list) - 1
    while left <= right:
        mid = (left + right) // 2
        if sorted_list[mid] == target:
            return mid
        if sorted_list[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    return -1


def lower_bound(sorted_list: list[int], target: int) -> int:
    """返回第一个 >= target 的元素下标（不存在则返回 len）。"""
    left, right = 0, len(sorted_list)
    while left < right:
        mid = (left + right) // 2
        if sorted_list[mid] < target:
            left = mid + 1
        else:
            right = mid
    return left


def upper_bound(sorted_list: list[int], target: int) -> int:
    """返回第一个 > target 的元素下标（不存在则返回 len）。"""
    left, right = 0, len(sorted_list)
    while left < right:
        mid = (left + right) // 2
        if sorted_list[mid] <= target:
            left = mid + 1
        else:
            right = mid
    return left


def count_occurrences(sorted_list: list[int], target: int) -> int:
    """返回 target 在 sorted_list 中出现的次数。"""
    return upper_bound(sorted_list, target) - lower_bound(sorted_list, target)


if __name__ == "__main__":
    nums = [1, 3, 5, 5, 5, 7, 9, 11]

    assert binary_search(nums, 7) == 5
    assert binary_search(nums, 1) == 0
    assert binary_search(nums, 11) == 7
    assert binary_search(nums, 4) == -1
    assert binary_search(nums, 12) == -1
    assert binary_search([], 1) == -1

    assert lower_bound(nums, 5) == 2
    assert lower_bound(nums, 6) == 5
    assert lower_bound(nums, 0) == 0
    assert lower_bound(nums, 12) == 8

    assert upper_bound(nums, 5) == 5
    assert upper_bound(nums, 6) == 5
    assert upper_bound(nums, 11) == 8

    assert count_occurrences(nums, 5) == 3
    assert count_occurrences(nums, 7) == 1
    assert count_occurrences(nums, 4) == 0

    print("All binary search checks passed.")
