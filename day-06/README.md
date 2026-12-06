# Day 6: Balanced Parentheses Checker

用栈检查字符串里的括号是否配对正确，支持 `()`、`[]`、`{}` 三种括号。

## 做法

- 遇到左括号就压入栈；
- 遇到右括号就弹出栈顶，检查是否与之配对，不配对或栈为空即不平衡；
- 遍历结束后栈为空才算平衡。
- `first_mismatch()` 还会返回第一个不匹配括号的位置（平衡时返回 `-1`）。

## 运行

```bash
python3 day-06/balanced_parentheses.py
```

内置少量 `assert` 自测，全部通过会打印 `All Day 6 tests passed.`。
