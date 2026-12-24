"""Day 21: dynamic programming （动态规划）

把大问题拆成小问题并记住小问题的答案：
爬楼梯的方法数 = 前一级的方法数 + 前两级的方法数；
凑硬币则对每个金额试遍所有面额，取硬币数最少的。

运行方法：
    python3 day-21/dynamic_programming.py
"""


def climb_stairs(n: int) -> int:
    """Ways to climb n stairs taking 1 or 2 steps at a time."""
    if n < 0:
        raise ValueError("n must be non-negative")
    a, b = 1, 1  # ways for 0 and 1 stairs
    for _ in range(n):
        a, b = b, a + b
    return a


def coin_change(coins: list, amount: int) -> int:
    """Fewest coins summing to amount, or -1 if impossible."""
    if amount < 0:
        raise ValueError("amount must be non-negative")
    unreachable = amount + 1
    best = [0] + [unreachable] * amount
    for total in range(1, amount + 1):
        for coin in coins:
            if coin <= total:
                best[total] = min(best[total], best[total - coin] + 1)
    return best[amount] if best[amount] != unreachable else -1


def main() -> None:
    print("climb_stairs(5) =", climb_stairs(5))
    print("climb_stairs(10) =", climb_stairs(10))
    print("coin_change([1, 2, 5], 11) =", coin_change([1, 2, 5], 11))
    print("coin_change([2], 3) =", coin_change([2], 3))


if __name__ == "__main__":
    # 自测
    assert climb_stairs(0) == 1
    assert climb_stairs(1) == 1
    assert climb_stairs(2) == 2
    assert climb_stairs(5) == 8
    assert climb_stairs(10) == 89
    assert coin_change([1, 2, 5], 0) == 0
    assert coin_change([1, 2, 5], 11) == 3
    assert coin_change([2], 3) == -1
    assert coin_change([1], 7) == 7
    print("All tests passed.")
    main()
