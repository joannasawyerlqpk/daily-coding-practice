"""Day 22: Coin change (dynamic programming).

Given coin denominations and a target amount, find the fewest coins
needed to make up that amount. Each coin may be used any number of
times. Returns -1 when the amount cannot be formed.
"""


def coin_change(coins: list[int], amount: int) -> int:
    """Return the minimum number of coins summing to `amount`, or -1."""
    if amount < 0:
        raise ValueError("amount must be non-negative")
    if any(coin <= 0 for coin in coins):
        raise ValueError("coin denominations must be positive")

    unreachable = amount + 1
    # dp[x] = fewest coins to make amount x
    dp = [unreachable] * (amount + 1)
    dp[0] = 0
    for total in range(1, amount + 1):
        for coin in coins:
            if coin <= total:
                dp[total] = min(dp[total], dp[total - coin] + 1)

    return dp[amount] if dp[amount] != unreachable else -1


if __name__ == "__main__":
    assert coin_change([1, 2, 5], 11) == 3      # 5 + 5 + 1
    assert coin_change([2], 3) == -1            # cannot form 3
    assert coin_change([1], 0) == 0             # no coins needed
    assert coin_change([1, 3, 4], 6) == 2       # 3 + 3 beats greedy 4 + 1 + 1
    assert coin_change([5, 10, 25], 30) == 2    # 25 + 5
    assert coin_change([], 5) == -1

    try:
        coin_change([1], -1)
    except ValueError:
        pass
    else:
        raise AssertionError("negative amount should raise ValueError")

    print("coin_change([1, 2, 5], 11) =", coin_change([1, 2, 5], 11))
    print("all tests passed")
