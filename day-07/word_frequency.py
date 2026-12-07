"""Day 7: word frequency （词频统计）

统计一段英文文本里每个单词出现的次数，返回词频字典；
再按次数从高到低取出前 N 个高频词。

运行方法：
    python3 day-07/word_frequency.py
"""

import re


def count_words(text: str) -> dict[str, int]:
    """Return a dict of word -> count, case-insensitive.

    只保留字母和数字，标点去掉，大小写统一成小写；
    空文本返回空字典。
    """
    words = re.findall(r"[a-z0-9]+", text.lower())
    counts: dict[str, int] = {}
    for word in words:
        counts[word] = counts.get(word, 0) + 1
    return counts


def top_words(text: str, n: int) -> list[tuple[str, int]]:
    """Return the top `n` (word, count) pairs.

    按次数从高到低排；次数相同按单词字母顺序排，
    这样结果稳定、可复现。
    """
    counts = count_words(text)
    ranked = sorted(counts.items(), key=lambda item: (-item[1], item[0]))
    return ranked[:n]


def main() -> None:
    sample = (
        "The quick brown fox jumps over the lazy dog. "
        "The dog barks, and the fox runs away."
    )
    print("text:", sample)
    print("counts:", count_words(sample))
    print("top 3:", top_words(sample, 3))


if __name__ == "__main__":
    # 自测
    assert count_words("") == {}
    assert count_words("hello world hello") == {"hello": 2, "world": 1}
    assert count_words("Hello, hello! HELLO?") == {"hello": 3}
    assert count_words("one two, three. four! five?") == {
        "one": 1,
        "two": 1,
        "three": 1,
        "four": 1,
        "five": 1,
    }
    assert count_words("don't stop believin'") == {
        "don": 1,
        "t": 1,
        "stop": 1,
        "believin": 1,
    }
    assert count_words("2026 was good, 2026 was great") == {
        "2026": 2,
        "was": 2,
        "good": 1,
        "great": 1,
    }
    assert top_words("b a b a c", 2) == [("a", 2), ("b", 2)]
    assert top_words("b a b a c", 1) == [("a", 2)]
    assert top_words("one one two", 5) == [("one", 2), ("two", 1)]
    assert top_words("", 3) == []
    assert top_words("x y z", 0) == []
    print("All tests passed.")
    main()
