# Day 5: Word Frequency Counter

## 做法

用字典统计一段文本中每个单词出现的次数：

- 先把文本转成小写，再用正则 `[a-z0-9']+` 提取单词（自动去掉标点，保留 `don't` 这类带撇号的词）；
- 遍历单词，用 `dict.get(word, 0) + 1` 累计次数；
- `most_common()` 借助 `collections.Counter` 返回出现次数最多的前 n 个单词。

## 运行方法

```bash
python3 day-05/word_frequency.py
```

输出示例：

```
{'the': 4, 'cat': 2, 'sat': 1, 'on': 1, 'mat': 2, 'was': 2, 'happy': 1, 'and': 1, 'warm': 1}
[('the', 4), ('cat', 2)]
All tests passed.
```

文件末尾带少量 `assert` 自测，运行即验证。
