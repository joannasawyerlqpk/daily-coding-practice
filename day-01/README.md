# Day 1: Palindrome Check

## 做法

`is_palindrome(text)` 先把字符串清洗一遍：只保留字母和数字，并统一转成小写；然后把清洗后的字符列表和它的逆序比较，相同就是回文，不同就不是。

这样可以正确处理带空格、标点和大小写混合的经典句子，例如 `A man a plan a canal Panama`。

## 运行方法

```bash
python3 day-01/palindrome.py
```

运行后会执行文件末尾的 `assert` 自测，全部通过时输出 `All palindrome checks passed.`
