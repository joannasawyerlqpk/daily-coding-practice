# Day 3: Binary Search（二分查找）

## 做法

- `binary_search(sorted_list, target)`：在已排序列表中查找目标值，
  每次取中间元素比较，排除一半区间，找到返回下标，未找到返回 -1。
  时间复杂度 O(log n)。
- `lower_bound(sorted_list, target)`：返回第一个大于等于目标值的元素下标。
- `upper_bound(sorted_list, target)`：返回第一个大于目标值的元素下标。
- `count_occurrences(sorted_list, target)`：用上下界之差统计目标值出现次数。

## 运行方法

```bash
python3 day-03/binary_search.py
```

脚本内置少量 `assert` 自测，通过后会输出 `All binary search checks passed.`。
