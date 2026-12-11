# Day 11: Anagram Checker

判断两个字符串是否为变位词（anagram），并把一组单词按变位词分组。

## 做法

- `is_anagram(a, b)`：忽略大小写和空格，用 `collections.Counter` 统计两边
  每个字母的出现次数，计数器相等即为变位词。时间复杂度 O(n)，空间复杂度
  O(k)（k 为不同字母数）。
- `group_anagrams(words)`：以排序后的字母作为字典键，键相同的单词互为
  变位词，分到同一组。

## 运行

```bash
python3 day-11/anagram_check.py
```

内置 `assert` 自测全部通过后会打印 `All Day 11 tests passed.`。
