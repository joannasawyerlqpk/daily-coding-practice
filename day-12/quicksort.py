"""Day 12: quicksort.

Sort a list with the quicksort algorithm: pick a pivot, partition the
remaining items into those smaller than the pivot and those greater
than or equal to it, then recursively sort each side.

This version returns a new sorted list (out-of-place) and uses the
middle element as the pivot, which avoids the worst case on already
sorted input that a first-element pivot would hit. Average time is
O(n log n); worst case is O(n^2) when the pivot is always an extreme.
"""


def quicksort(items: list[int]) -> list[int]:
    """Return a new list with the items of `items` in ascending order."""
    if len(items) <= 1:
        return list(items)
    pivot = items[len(items) // 2]
    less = [x for x in items if x < pivot]
    equal = [x for x in items if x == pivot]
    greater = [x for x in items if x > pivot]
    return quicksort(less) + equal + quicksort(greater)


def quicksort_in_place(items: list[int], lo: int = 0, hi: int | None = None) -> None:
    """Sort `items` in place between indices lo and hi (inclusive).

    Lomuto-style partition with the last element as pivot.
    """
    if hi is None:
        hi = len(items) - 1
    if lo >= hi:
        return
    pivot = items[hi]
    i = lo
    for j in range(lo, hi):
        if items[j] < pivot:
            items[i], items[j] = items[j], items[i]
            i += 1
    items[i], items[hi] = items[hi], items[i]
    quicksort_in_place(items, lo, i - 1)
    quicksort_in_place(items, i + 1, hi)


if __name__ == "__main__":
    # --- quicksort self-tests ---
    assert quicksort([]) == []
    assert quicksort([1]) == [1]
    assert quicksort([3, 1, 2]) == [1, 2, 3]
    assert quicksort([5, 5, 5]) == [5, 5, 5]
    assert quicksort([5, 4, 3, 2, 1]) == [1, 2, 3, 4, 5]
    assert quicksort([1, 2, 3, 4, 5]) == [1, 2, 3, 4, 5]
    assert quicksort([3, 1, 4, 1, 5, 9, 2, 6]) == [1, 1, 2, 3, 4, 5, 6, 9]
    assert quicksort([-3, 0, -1, 7, 2]) == [-3, -1, 0, 2, 7]
    # Input is not mutated.
    original = [3, 1, 2]
    assert quicksort(original) == [1, 2, 3] and original == [3, 1, 2]

    # --- quicksort_in_place self-tests ---
    for case in ([], [1], [3, 1, 2], [5, 5, 5], [5, 4, 3, 2, 1],
                 [1, 2, 3, 4, 5], [3, 1, 4, 1, 5, 9, 2, 6]):
        data = list(case)
        quicksort_in_place(data)
        assert data == sorted(case), case

    print("All Day 12 tests passed.")
    print(quicksort([3, 1, 4, 1, 5, 9, 2, 6]))
