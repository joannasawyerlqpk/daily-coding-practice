# Day 12: Quicksort

用快速排序对列表排序，含两种实现：返回新列表的版本和原地排序版本。

## 做法

- `quicksort(items)`：取中间元素作 pivot，把其余元素分成小于 pivot、
  等于 pivot、大于 pivot 三组，递归排序两侧后拼接。平均时间复杂度
  O(n log n)，不修改原列表。
- `quicksort_in_place(items)`：Lomuto 分区法，以最后一个元素作 pivot，
  就地交换排序，不额外分配列表。

## 运行

```bash
python3 day-12/quicksort.py
```

内置 `assert` 自测全部通过后会打印 `All Day 12 tests passed.`。
