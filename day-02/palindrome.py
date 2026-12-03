"""Day 2: palindrome check （回文判断）

判断一个字符串在忽略大小写和非字母数字字符后，
正读反读是否相同。

运行方法：
    python3 day-02/palindrome.py
"""


def is_palindrome(text: str) -> bool:
    """Return True if `text` reads the same forwards and backwards,
    ignoring case and non-alphanumeric characters."""
    cleaned = "".join(ch for ch in text.lower() if ch.isalnum())
    return cleaned == cleaned[::-1]


def main() -> None:
    examples = [
        "racecar",
        "A man, a plan, a canal: Panama",
        "No 'x' in Nixon",
        "hello",
        "12321",
        "",
        "a",
    ]
    for example in examples:
        print(f"{example!r:40} -> {is_palindrome(example)}")


if __name__ == "__main__":
    # 自测
    assert is_palindrome("racecar") is True
    assert is_palindrome("RaceCar") is True
    assert is_palindrome("A man, a plan, a canal: Panama") is True
    assert is_palindrome("No 'x' in Nixon") is True
    assert is_palindrome("12321") is True
    assert is_palindrome("") is True
    assert is_palindrome("a") is True
    assert is_palindrome("hello") is False
    assert is_palindrome("python") is False
    assert is_palindrome("12345") is False
    print("All tests passed.")
    main()
