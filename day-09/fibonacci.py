"""Day 9: Fibonacci numbers with memoization.

Compute the n-th Fibonacci number (fib(0) = 0, fib(1) = 1) three ways:

* ``fib_recursive`` -- plain recursion, exponential time, only for small n.
* ``fib_memo`` -- recursion plus a memo dict, O(n) time and O(n) space.
* ``fib_iterative`` -- bottom-up loop, O(n) time and O(1) space.

Memoization keeps the natural recursive definition while avoiding the
repeated work that makes plain recursion slow: each fib(k) is computed
once and then read back from the cache.
"""


def fib_recursive(n):
    """Plain recursion. O(2^n) time -- slow for n > ~30."""
    if n < 0:
        raise ValueError("n must be non-negative")
    if n < 2:
        return n
    return fib_recursive(n - 1) + fib_recursive(n - 2)


def fib_memo(n, memo=None):
    """Recursion with memoization. O(n) time, O(n) space."""
    if n < 0:
        raise ValueError("n must be non-negative")
    if memo is None:
        memo = {}
    if n in memo:
        return memo[n]
    if n < 2:
        memo[n] = n
    else:
        memo[n] = fib_memo(n - 1, memo) + fib_memo(n - 2, memo)
    return memo[n]


def fib_iterative(n):
    """Bottom-up loop. O(n) time, O(1) space."""
    if n < 0:
        raise ValueError("n must be non-negative")
    a, b = 0, 1
    for _ in range(n):
        a, b = b, a + b
    return a


def fib_sequence(count):
    """Return the first ``count`` Fibonacci numbers as a list."""
    return [fib_iterative(i) for i in range(count)]


if __name__ == "__main__":
    assert [fib_memo(i) for i in range(10)] == [0, 1, 1, 2, 3, 5, 8, 13, 21, 34]
    assert fib_memo(0) == 0
    assert fib_memo(1) == 1
    assert fib_memo(50) == 12586269025
    assert fib_memo(100) == fib_iterative(100) == 354224848179261915075
    assert fib_recursive(10) == 55
    assert fib_sequence(8) == [0, 1, 1, 2, 3, 5, 8, 13]
    assert fib_iterative(20) == 6765
    try:
        fib_memo(-1)
    except ValueError:
        pass
    else:
        raise AssertionError("negative n should raise ValueError")
    print("fib(10) =", fib_memo(10))
    print("fib(50) =", fib_memo(50))
    print("First 10:", fib_sequence(10))
    print("All Day 9 tests passed.")
