"""Day 24: trie （字典树）

按字符逐层存单词：共享前缀只存一份，
查单词、查前缀、补全都只跟单词长度有关。

运行方法：
    python3 day-24/trie.py
"""


class Trie:
    def __init__(self):
        self.children = {}
        self.is_word = False

    def insert(self, word: str) -> None:
        node = self
        for ch in word:
            node = node.children.setdefault(ch, Trie())
        node.is_word = True

    def _walk(self, text: str):
        node = self
        for ch in text:
            if ch not in node.children:
                return None
            node = node.children[ch]
        return node

    def search(self, word: str) -> bool:
        node = self._walk(word)
        return node is not None and node.is_word

    def starts_with(self, prefix: str) -> bool:
        return self._walk(prefix) is not None

    def complete(self, prefix: str) -> list:
        """All stored words starting with prefix, sorted."""
        node = self._walk(prefix)
        if node is None:
            return []
        words = []

        def collect(n, path):
            if n.is_word:
                words.append(path)
            for ch in sorted(n.children):
                collect(n.children[ch], path + ch)

        collect(node, prefix)
        return words


def main() -> None:
    trie = Trie()
    for word in ["apple", "app", "apply", "banana", "band"]:
        trie.insert(word)
    print("search('app') =", trie.search("app"))
    print("search('appl') =", trie.search("appl"))
    print("complete('app') =", trie.complete("app"))
    print("complete('ban') =", trie.complete("ban"))


if __name__ == "__main__":
    trie = Trie()
    for word in ["apple", "app", "apply", "banana", "band"]:
        trie.insert(word)
    assert trie.search("apple") and trie.search("app")
    assert not trie.search("appl") and not trie.search("orange")
    assert trie.starts_with("ban") and not trie.starts_with("cat")
    assert trie.complete("app") == ["app", "apple", "apply"]
    assert trie.complete("ban") == ["banana", "band"]
    assert trie.complete("zzz") == []
    print("All tests passed.")
    main()
