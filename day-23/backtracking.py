"""Day 23: backtracking （回溯）

一步步做选择，走不通就退回上一步换一个选项：
枚举所有子集、所有排列，都是在选择树上深度优先地走，
走完一条路就撤销最后的选择，再试下一条。

运行方法：
    python3 day-23/backtracking.py
"""


def subsets(nums: list) -> list:
    """All subsets of nums, via choose / skip backtracking.

    At each position, branch: take nums[i] or leave it out.
    The current path is copied when a leaf is reached.
    """
    result = []
    path = []

    def dfs(i: int) -> None:
        if i == len(nums):
            result.append(list(path))
            return
        path.append(nums[i])  # choose
        dfs(i + 1)
        path.pop()  # undo
        dfs(i + 1)  # skip

    dfs(0)
    return result


def permutations(nums: list) -> list:
    """All permutations of nums, via swap backtracking.

    Fix one position at a time by swapping each remaining
    element into it, recurse, then swap back.
    """
    result = []
    arr = list(nums)

    def dfs(start: int) -> None:
        if start == len(arr):
            result.append(list(arr))
            return
        for i in range(start, len(arr)):
            arr[start], arr[i] = arr[i], arr[start]
            dfs(start + 1)
            arr[start], arr[i] = arr[i], arr[start]  # undo

    dfs(0)
    return result


def main() -> None:
    print("subsets([1, 2, 3]) =", subsets([1, 2, 3]))
    print("permutations([1, 2, 3]) =", permutations([1, 2, 3]))


if __name__ == "__main__":
    # 自测
    assert subsets([]) == [[]]
    assert sorted(map(tuple, subsets([1, 2, 3]))) == sorted(
        map(tuple, [[], [1], [2], [3], [1, 2], [1, 3], [2, 3], [1, 2, 3]])
    )
    assert len(subsets([1, 2, 3, 4])) == 16
    assert permutations([]) == [[]]
    assert sorted(map(tuple, permutations([1, 2, 3]))) == sorted(
        map(tuple, [[1, 2, 3], [1, 3, 2], [2, 1, 3], [2, 3, 1], [3, 1, 2], [3, 2, 1]])
    )
    assert len(permutations([1, 2, 3, 4])) == 24
    print("All tests passed.")
    main()
