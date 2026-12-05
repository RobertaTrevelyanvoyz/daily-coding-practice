"""Day 5: sorting （排序）

用冒泡排序把一列整数从小到大排好，并验证结果确实有序。

运行方法：
    python3 day-05/sort.py
"""


def bubble_sort(values: list[int]) -> list[int]:
    """Return a new list with `values` sorted ascending (bubble sort)."""
    result = list(values)
    n = len(result)
    for end in range(n, 1, -1):
        swapped = False
        for i in range(end - 1):
            if result[i] > result[i + 1]:
                result[i], result[i + 1] = result[i + 1], result[i]
                swapped = True
        if not swapped:
            break
    return result


def is_sorted(values: list[int]) -> bool:
    """Return True if `values` is in non-decreasing order."""
    return all(values[i] <= values[i + 1] for i in range(len(values) - 1))


def main() -> None:
    for example in ([5, 2, 9, 1, 7], [3, 3, 1, 2], [], [42]):
        print(f"{example} -> {bubble_sort(example)}")


if __name__ == "__main__":
    # 自测
    assert bubble_sort([5, 2, 9, 1, 7]) == [1, 2, 5, 7, 9]
    assert bubble_sort([3, 3, 1, 2]) == [1, 2, 3, 3]
    assert bubble_sort([]) == []
    assert bubble_sort([42]) == [42]
    assert bubble_sort([3, 2, 1]) == [1, 2, 3]
    assert bubble_sort([1, 2, 3]) == [1, 2, 3]
    assert bubble_sort([-1, -5, 0, 3]) == [-5, -1, 0, 3]
    assert bubble_sort([5, 2, 9, 1, 7]) == sorted([5, 2, 9, 1, 7])
    assert is_sorted(bubble_sort([9, 4, 6, 2, 8])) is True
    assert is_sorted([2, 1]) is False
    assert is_sorted([]) is True
    print("All tests passed.")
    main()
