# Day 4: Merge Sort（归并排序）

## 做法

- `merge_sort(items)`：递归地把列表对半拆分，直到只剩单个元素（天然有序），
  再用 `_merge` 把相邻的有序子列表两两合并，得到最终的有序列表。
  返回一个新列表，不修改原列表。
- `_merge(left, right)`：用双指针按顺序取两个有序列表中较小的元素，
  剩余部分直接拼接。相等时先取左边的元素，所以排序是稳定的。
- 时间复杂度 O(n log n)，空间复杂度 O(n)。

## 运行方法

```bash
python3 day-04/merge_sort.py
```

脚本内置少量 `assert` 自测，通过后会输出 `All merge sort checks passed.`。
