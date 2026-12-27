# Day 27: Trie 前缀树

实现一棵 Trie（前缀树）：每个节点保存子节点字典和“是否为单词结尾”标记。

- `insert(word)`：逐字符向下走，缺节点就新建，最后标记结尾。
- `search(word)`：走完整个单词且结尾标记为真，才算精确命中（`appl` 不是已插入的单词）。
- `starts_with(prefix)`：只要能走完前缀即为真，不要求是完整单词。

三种操作的时间复杂度都是 O(len(word))，与已存单词总数无关。

## 运行

```bash
python3 day-27/trie_prefix_tree.py
```
