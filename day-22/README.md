# Day 22: Coin Change

## 做法

用动态规划求凑出目标金额所需的最少硬币数（每种面额可用任意多次）：

1. `dp[x]` 表示凑出金额 `x` 所需的最少硬币数，`dp[0] = 0`，其余初始化为不可达哨兵 `amount + 1`。
2. 对每个金额 `total` 从 1 到 `amount`，尝试每种面额 `coin <= total`，用 `dp[total - coin] + 1` 更新 `dp[total]`。
3. 若 `dp[amount]` 仍为哨兵，说明无法凑出，返回 `-1`；否则返回该值。

注意贪心不总是正确，例如面额 `[1, 3, 4]` 凑 6：贪心得到 `4 + 1 + 1` 共 3 枚，动态规划得到 `3 + 3` 共 2 枚。

时间复杂度 O(amount × len(coins))，空间复杂度 O(amount)。

## 运行方法

```bash
python3 day-22/coin_change.py
```

脚本内带 assert 自测（经典用例、无解、金额为 0、贪心反例、空面额、非法输入），全部通过时打印结果和 `all tests passed`。
