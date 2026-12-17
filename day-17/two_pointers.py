"""Day 17: two pointers （双指针）

在已排序的列表里用左右两个指针找和为目标值的两个数：
和太小就右移左指针，和太大就左移右指针，
每个元素最多被看一次，所以是 O(n) 时间、O(1) 额外空间。

运行方法：
    python3 day-17/two_pointers.py
"""


def two_sum_sorted(values: list, target) -> tuple | None:
    """Return indices (i, j) with values[i] + values[j] == target.

    `values` must be sorted in ascending order. Return None when no
    such pair exists.
    """
    left = 0
    right = len(values) - 1
    while left < right:
        total = values[left] + values[right]
        if total == target:
            return (left, right)
        if total < target:
            left += 1
        else:
            right -= 1
    return None


def remove_duplicates(values: list) -> list:
    """Return a new list with duplicates removed from a sorted list."""
    result = []
    for value in values:
        if not result or result[-1] != value:
            result.append(value)
    return result


def main() -> None:
    numbers = [2, 7, 11, 15]
    print("two_sum_sorted([2, 7, 11, 15], 9) =", two_sum_sorted(numbers, 9))
    print("two_sum_sorted([2, 7, 11, 15], 100) =", two_sum_sorted(numbers, 100))
    print(
        "remove_duplicates([1, 1, 2, 3, 3]) =",
        remove_duplicates([1, 1, 2, 3, 3]),
    )


if __name__ == "__main__":
    # 自测
    assert two_sum_sorted([], 0) is None
    assert two_sum_sorted([5], 5) is None
    assert two_sum_sorted([2, 7, 11, 15], 9) == (0, 1)
    assert two_sum_sorted([2, 7, 11, 15], 26) == (2, 3)
    assert two_sum_sorted([2, 7, 11, 15], 100) is None
    assert two_sum_sorted([-3, 0, 4, 9], 6) == (0, 3)
    assert remove_duplicates([]) == []
    assert remove_duplicates([1]) == [1]
    assert remove_duplicates([1, 1, 2, 3, 3]) == [1, 2, 3]
    assert remove_duplicates([1, 2, 3]) == [1, 2, 3]
    print("All tests passed.")
    main()
