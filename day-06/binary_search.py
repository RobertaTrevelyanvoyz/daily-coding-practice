"""Day 6: binary search （二分查找）

在已排序的整数列表中查找目标值，返回它的下标，找不到返回 -1。

运行方法：
    python3 day-06/binary_search.py
"""


def binary_search(values: list[int], target: int) -> int:
    """Return the index of `target` in sorted `values`, or -1 if absent."""
    left, right = 0, len(values) - 1
    while left <= right:
        mid = (left + right) // 2
        if values[mid] == target:
            return mid
        if values[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    return -1


def main() -> None:
    numbers = [1, 3, 5, 7, 9, 11, 13]
    for target in [7, 1, 13, 4, 0, 20]:
        print(f"{target:3} in {numbers} -> {binary_search(numbers, target)}")


if __name__ == "__main__":
    # 自测
    data = [1, 3, 5, 7, 9, 11, 13]
    assert binary_search(data, 7) == 3
    assert binary_search(data, 1) == 0
    assert binary_search(data, 13) == 6
    assert binary_search(data, 4) == -1
    assert binary_search(data, 0) == -1
    assert binary_search(data, 20) == -1
    assert binary_search([], 5) == -1
    assert binary_search([42], 42) == 0
    assert binary_search([42], 7) == -1
    assert binary_search([-5, -1, 0, 3], -1) == 1
    assert binary_search([2, 4, 6, 8, 10], 10) == 4
    print("All tests passed.")
    main()
