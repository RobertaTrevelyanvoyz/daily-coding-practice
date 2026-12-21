"""Day 18: sliding window （滑动窗口）

维护一个在列表上滑动的固定大小窗口：窗口右移一格时，
加上新进入的元素、减去刚离开的元素，不必每次重新求和，
所以找长度为 k 的子数组最大和只需 O(n) 时间、O(1) 额外空间。

运行方法：
    python3 day-18/sliding_window.py
"""


def max_subarray_sum(values: list, k: int):
    """Return the largest sum of any contiguous subarray of length k.

    Return None when k is not positive or longer than the list.
    """
    if k <= 0 or k > len(values):
        return None
    window_sum = sum(values[:k])
    best = window_sum
    for i in range(k, len(values)):
        window_sum += values[i] - values[i - k]
        if window_sum > best:
            best = window_sum
    return best


def longest_unique_substring(text: str) -> int:
    """Return the length of the longest substring without repeats.

    The window [left, right] always holds distinct characters:
    when a character repeats, move `left` past its last occurrence.
    """
    last_seen = {}
    left = 0
    best = 0
    for right, char in enumerate(text):
        if char in last_seen and last_seen[char] >= left:
            left = last_seen[char] + 1
        last_seen[char] = right
        best = max(best, right - left + 1)
    return best


def main() -> None:
    numbers = [2, 1, 5, 1, 3, 2]
    print("max_subarray_sum([2, 1, 5, 1, 3, 2], 3) =", max_subarray_sum(numbers, 3))
    print("max_subarray_sum([2, 1, 5, 1, 3, 2], 2) =", max_subarray_sum(numbers, 2))
    print('longest_unique_substring("abcabcbb") =', longest_unique_substring("abcabcbb"))
    print('longest_unique_substring("pwwkew") =', longest_unique_substring("pwwkew"))


if __name__ == "__main__":
    # 自测
    assert max_subarray_sum([], 1) is None
    assert max_subarray_sum([1, 2], 0) is None
    assert max_subarray_sum([1, 2], 3) is None
    assert max_subarray_sum([2, 1, 5, 1, 3, 2], 3) == 9
    assert max_subarray_sum([2, 1, 5, 1, 3, 2], 2) == 6
    assert max_subarray_sum([-1, -2, -3], 2) == -3
    assert max_subarray_sum([5], 1) == 5
    assert longest_unique_substring("") == 0
    assert longest_unique_substring("a") == 1
    assert longest_unique_substring("abcabcbb") == 3
    assert longest_unique_substring("bbbbb") == 1
    assert longest_unique_substring("pwwkew") == 3
    print("All tests passed.")
    main()
