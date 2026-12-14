# Day 14: Sieve of Eratosthenes

埃拉托色尼筛法：求不超过 n 的全部素数。先假设 2..n 都是素数，
再从每个素数 p 的平方开始，把它的倍数标记为合数，最后未被
标记的数即为素数。时间复杂度约 O(n log log n)，空间 O(n)。

## 运行

```bash
python3 day-14/sieve_of_eratosthenes.py
```
