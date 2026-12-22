"""Day 19: prefix sum （前缀和）

先算出每个位置之前所有数之和，之后任意区间 [left, right]
的和只要做一次减法，不用每次重新遍历。

运行方法：
    python3 day-19/prefix_sum.py
"""


class PrefixSum:
    """Range-sum queries over a fixed list, answered in O(1)."""

    def __init__(self, values: list) -> None:
        # _prefix[i] is the sum of values[:i]; _prefix[0] is 0.
        self._prefix = [0]
        for value in values:
            self._prefix.append(self._prefix[-1] + value)

    def range_sum(self, left: int, right: int):
        """Sum of values[left:right + 1], both ends included."""
        if left < 0 or right >= len(self._prefix) - 1 or left > right:
            raise IndexError("range out of bounds")
        return self._prefix[right + 1] - self._prefix[left]

    def total(self):
        """Sum of the whole list."""
        return self._prefix[-1]


def main() -> None:
    numbers = [3, 1, 4, 1, 5, 9]
    prefix = PrefixSum(numbers)
    print("range_sum(0, 2) =", prefix.range_sum(0, 2))
    print("range_sum(2, 4) =", prefix.range_sum(2, 4))
    print("total() =", prefix.total())


if __name__ == "__main__":
    # 自测
    p = PrefixSum([3, 1, 4, 1, 5, 9])
    assert p.range_sum(0, 0) == 3
    assert p.range_sum(0, 2) == 8
    assert p.range_sum(2, 4) == 10
    assert p.range_sum(5, 5) == 9
    assert p.total() == 23
    assert PrefixSum([]).total() == 0
    assert PrefixSum([-2, 5, -1]).range_sum(0, 2) == 2
    try:
        p.range_sum(0, 6)
    except IndexError:
        pass
    else:
        raise AssertionError("out-of-range query should raise IndexError")
    print("All tests passed.")
    main()
