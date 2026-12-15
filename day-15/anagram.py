"""Day 15: anagram check （字母异位词判断）

判断两个字符串在忽略大小写和非字母数字字符后，
是不是由完全相同的字符组成、只是顺序不同。

运行方法：
    python3 day-15/anagram.py
"""


def _clean(text: str) -> str:
    return "".join(ch for ch in text.lower() if ch.isalnum())


def is_anagram(first: str, second: str) -> bool:
    """Return True if `first` and `second` are anagrams."""
    cleaned_first = _clean(first)
    cleaned_second = _clean(second)
    if len(cleaned_first) != len(cleaned_second):
        return False
    counts: dict = {}
    for ch in cleaned_first:
        counts[ch] = counts.get(ch, 0) + 1
    for ch in cleaned_second:
        if counts.get(ch, 0) == 0:
            return False
        counts[ch] -= 1
    return all(count == 0 for count in counts.values())


def group_anagrams(words: list) -> list:
    """Group words that are anagrams of each other."""
    groups: dict = {}
    for word in words:
        key = "".join(sorted(_clean(word)))
        groups.setdefault(key, []).append(word)
    return list(groups.values())


def main() -> None:
    pairs = [("listen", "silent"), ("Dormitory", "dirty room"),
             ("hello", "world"), ("aab", "aba")]
    for first, second in pairs:
        print(f"{first!r} / {second!r} -> {is_anagram(first, second)}")
    print("group_anagrams =", group_anagrams(["eat", "tea", "tan", "ate", "nat", "bat"]))


if __name__ == "__main__":
    # 自测
    assert is_anagram("listen", "silent") is True
    assert is_anagram("Dormitory", "dirty room") is True
    assert is_anagram("aab", "aba") is True
    assert is_anagram("", "") is True
    assert is_anagram("a", "a") is True
    assert is_anagram("hello", "world") is False
    assert is_anagram("aab", "abb") is False
    assert is_anagram("abc", "ab") is False
    assert group_anagrams([]) == []
    assert group_anagrams(["eat", "tea", "tan", "ate", "nat", "bat"]) == [
        ["eat", "tea", "ate"], ["tan", "nat"], ["bat"],
    ]
    print("All tests passed.")
    main()
