# Day 7: Linked List Reversal

用迭代和递归两种方法反转单向链表。

## 做法

- 迭代法：用 `prev` / `current` / `nxt` 三个指针逐个翻转 `next` 指向，时间 O(n)、额外空间 O(1)；
- 递归法：先反转剩余链表，再把当前节点的 `next` 指回自己，时间 O(n)、递归栈空间 O(n)。
- `build()` / `to_list()` 在链表与 Python 列表之间转换，方便自测。

## 运行

```bash
python3 day-07/linked_list_reversal.py
```

内置少量 `assert` 自测，全部通过会打印 `All Day 7 tests passed.`。
