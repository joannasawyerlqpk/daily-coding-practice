# Day 8: Two Sum (Hash Table)

用哈希表（字典）一次遍历找出和为目标值的两个数下标。

## 做法

- `two_sum`：边遍历边把已见过的数存入字典 `{值: 下标}`；对当前数 `num`，查 `target - num` 是否已在字典中，在则返回两下标。时间 O(n)、额外空间 O(n)，优于 O(n²) 的暴力双重循环。
- `two_sum_all_pairs`：字典存 `{值: [下标列表]}`，找出所有和为目标值的下标对（`i < j`），含重复值的情况。
- 找不到时返回 `None`（或空列表）。

## 运行

```bash
python3 day-08/two_sum.py
```

内置少量 `assert` 自测，全部通过会打印 `All Day 8 tests passed.`。
