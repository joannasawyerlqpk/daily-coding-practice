"""Day 4: Merge Sort（归并排序）

把列表不断对半拆分，直到只剩单个元素（天然有序），
再把相邻的有序子列表两两合并，得到最终的有序列表。
时间复杂度 O(n log n)，空间复杂度 O(n)，是稳定排序。
"""


def merge_sort(items):
    """返回一个新的已排序列表，不修改原列表。"""
    if len(items) <= 1:
        return list(items)
    mid = len(items) // 2
    left = merge_sort(items[:mid])
    right = merge_sort(items[mid:])
    return _merge(left, right)


def _merge(left, right):
    merged = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            merged.append(left[i])
            i += 1
        else:
            merged.append(right[j])
            j += 1
    merged.extend(left[i:])
    merged.extend(right[j:])
    return merged


if __name__ == "__main__":
    assert merge_sort([]) == []
    assert merge_sort([1]) == [1]
    assert merge_sort([5, 2, 9, 1, 7, 6]) == [1, 2, 5, 6, 7, 9]
    assert merge_sort([3, 3, 1, 2, 2]) == [1, 2, 2, 3, 3]
    assert merge_sort([9, 8, 7, 6, 5]) == [5, 6, 7, 8, 9]
    assert merge_sort([1, 2, 3, 4]) == [1, 2, 3, 4]
    assert merge_sort([-3, 0, -1, 5, 2]) == [-3, -1, 0, 2, 5]
    original = [4, 1, 3, 2]
    assert merge_sort(original) == [1, 2, 3, 4]
    assert original == [4, 1, 3, 2], "merge_sort must not mutate the input"
    print("All merge sort checks passed.")
