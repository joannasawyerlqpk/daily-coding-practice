# Day 10: Queue with Two Stacks

只用两个栈（Python 列表）实现一个先进先出（FIFO）队列。

## 做法

- `enqueue`：直接把元素压入 `in_stack`（入队栈）。
- `dequeue` / `peek`：若 `out_stack`（出队栈）为空，把 `in_stack` 全部倒进
  `out_stack`；倒置后最早入队的元素到了 `out_stack` 栈顶，弹出即为队首。
- 空队列时 `dequeue` / `peek` 抛 `IndexError`。

关键点：每个元素最多进出栈各两次，所以 `enqueue` 是 O(1)，
`dequeue` / `peek` 均摊 O(1)；只有 `out_stack` 为空时才倒栈，
避免每次出队都重复搬运。

## 运行

```bash
python3 day-10/queue_two_stacks.py
```

内置少量 `assert` 自测，全部通过会打印 `All Day 10 tests passed.`。
