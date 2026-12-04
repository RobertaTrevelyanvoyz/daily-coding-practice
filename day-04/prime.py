"""Day 4: prime check （素数判断）

判断一个整数是否为素数，并列出给定范围内的素数。

运行方法：
    python3 day-04/prime.py
"""


def is_prime(n: int) -> bool:
    """Return True if `n` is a prime number."""
    if n < 2:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False
    limit = int(n ** 0.5) + 1
    for divisor in range(3, limit, 2):
        if n % divisor == 0:
            return False
    return True


def primes_up_to(limit: int) -> list[int]:
    """Return all primes up to and including `limit`."""
    return [n for n in range(2, limit + 1) if is_prime(n)]


def main() -> None:
    for n in [0, 1, 2, 3, 17, 18, 29, 97, 100]:
        print(f"{n:4} -> {is_prime(n)}")
    print("primes up to 30:", primes_up_to(30))


if __name__ == "__main__":
    # 自测
    assert is_prime(2) is True
    assert is_prime(3) is True
    assert is_prime(17) is True
    assert is_prime(29) is True
    assert is_prime(97) is True
    assert is_prime(0) is False
    assert is_prime(1) is False
    assert is_prime(-5) is False
    assert is_prime(18) is False
    assert is_prime(100) is False
    assert primes_up_to(10) == [2, 3, 5, 7]
    assert primes_up_to(30) == [2, 3, 5, 7, 11, 13, 17, 19, 23, 29]
    print("All tests passed.")
    main()
