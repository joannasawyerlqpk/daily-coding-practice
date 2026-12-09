# Day 9: Fibonacci with Memoization

用三种方式计算斐波那契数（fib(0) = 0，fib(1) = 1），对比递归、记忆化递归与迭代的效率。

## 做法

- `fib_recursive`：朴素递归，时间 O(2ⁿ)，n 稍大就很慢，仅作对比。
- `fib_memo`：递归 + 记忆化字典，每个 fib(k) 只算一次，时间 O(n)、空间 O(n)。
- `fib_iterative`：自底向上循环，时间 O(n)、空间 O(1)。
- `fib_sequence`：返回前 `count` 个斐波那契数。

记忆化的关键：递归定义本身很自然，慢的原因是大量重复计算；用字典缓存已算出的值，之后直接查表，递归的简洁和线性的速度兼得。

## 运行

```bash
python3 day-09/fibonacci.py
```

内置少量 `assert` 自测，全部通过会打印 `All Day 9 tests passed.`。
