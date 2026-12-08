"""Day 8: recursion （递归）

用递归算阶乘和斐波那契数，再用递归求列表元素的和。

运行方法：
    python3 day-08/recursion.py
"""


def factorial(n: int) -> int:
    """Return n! (0! is 1). Raises ValueError for negative n."""
    if n < 0:
        raise ValueError("factorial is not defined for negative numbers")
    if n <= 1:
        return 1
    return n * factorial(n - 1)


def fibonacci(n: int) -> int:
    """Return the n-th Fibonacci number (fib(0)=0, fib(1)=1)."""
    if n < 0:
        raise ValueError("fibonacci is not defined for negative numbers")
    if n <= 1:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)


def recursive_sum(values: list[int]) -> int:
    """Return the sum of `values`, computed recursively."""
    if not values:
        return 0
    return values[0] + recursive_sum(values[1:])


def main() -> None:
    print("factorial(5) =", factorial(5))
    print("fibonacci(10) =", fibonacci(10))
    print("recursive_sum([1, 2, 3, 4]) =", recursive_sum([1, 2, 3, 4]))


if __name__ == "__main__":
    # 自测
    assert factorial(0) == 1
    assert factorial(1) == 1
    assert factorial(5) == 120
    assert factorial(10) == 3628800
    assert fibonacci(0) == 0
    assert fibonacci(1) == 1
    assert fibonacci(2) == 1
    assert fibonacci(10) == 55
    assert recursive_sum([]) == 0
    assert recursive_sum([7]) == 7
    assert recursive_sum([1, 2, 3, 4]) == 10
    assert recursive_sum([-1, 1, 5]) == 5
    try:
        factorial(-1)
    except ValueError:
        pass
    else:
        raise AssertionError("factorial(-1) should raise ValueError")
    print("All tests passed.")
    main()
