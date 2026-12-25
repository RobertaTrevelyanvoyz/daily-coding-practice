"""Day 22: greedy （贪心算法）

每一步都选当前看起来最好的选项：安排互不重叠的活动时，
总是先选结束得最早的那个，这样给后面留下的时间最多，
选出的活动数量也最多。

运行方法：
    python3 day-22/greedy.py
"""


def max_activities(activities: list) -> list:
    """Pick the most non-overlapping activities.

    Each activity is a (start, end) pair. Greedy choice:
    sort by end time, then take every activity that starts
    at or after the last chosen one ends.
    """
    chosen = []
    last_end = None
    for start, end in sorted(activities, key=lambda a: a[1]):
        if end < start:
            raise ValueError("end must not be before start")
        if last_end is None or start >= last_end:
            chosen.append((start, end))
            last_end = end
    return chosen


def min_coins_greedy(coins: list, amount: int) -> list:
    """Make change greedily, largest coin first.

    Works for canonical coin systems like [1, 5, 10, 25];
    for arbitrary denominations it can miss the optimum
    (that is what Day 21's dynamic programming is for).
    """
    if amount < 0:
        raise ValueError("amount must be non-negative")
    result = []
    for coin in sorted(coins, reverse=True):
        while amount >= coin:
            result.append(coin)
            amount -= coin
    if amount != 0:
        raise ValueError("cannot make exact change")
    return result


def main() -> None:
    activities = [(1, 4), (3, 5), (0, 6), (5, 7), (3, 9), (5, 9), (6, 10), (8, 11)]
    print("max_activities =", max_activities(activities))
    print("min_coins_greedy([1, 5, 10, 25], 63) =", min_coins_greedy([1, 5, 10, 25], 63))


if __name__ == "__main__":
    # 自测
    assert max_activities([]) == []
    assert max_activities([(1, 4), (3, 5), (0, 6), (5, 7), (3, 9), (5, 9), (6, 10), (8, 11)]) == [(1, 4), (5, 7), (8, 11)]
    assert max_activities([(1, 2), (2, 3), (3, 4)]) == [(1, 2), (2, 3), (3, 4)]
    assert max_activities([(0, 10), (1, 2), (3, 4)]) == [(1, 2), (3, 4)]
    assert min_coins_greedy([1, 5, 10, 25], 0) == []
    assert min_coins_greedy([1, 5, 10, 25], 63) == [25, 25, 10, 1, 1, 1]
    assert min_coins_greedy([1, 2, 5], 11) == [5, 5, 1]
    print("All tests passed.")
    main()
