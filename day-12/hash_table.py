"""Day 12: hash table （哈希表）

实现一个简单的哈希表：用哈希函数算出桶的位置，
同一个桶里用列表存多个键值对（拉链法处理冲突）。

运行方法：
    python3 day-12/hash_table.py
"""


class HashTable:
    """A simple hash table with separate chaining."""

    def __init__(self, capacity: int = 8) -> None:
        if capacity <= 0:
            raise ValueError("capacity must be positive")
        self._capacity = capacity
        self._buckets: list = [[] for _ in range(capacity)]
        self._size = 0

    def _index(self, key: str) -> int:
        total = 0
        for position, ch in enumerate(key):
            total += ord(ch) * (position + 1)
        return total % self._capacity

    def put(self, key: str, value) -> None:
        bucket = self._buckets[self._index(key)]
        for pair in bucket:
            if pair[0] == key:
                pair[1] = value
                return
        bucket.append([key, value])
        self._size += 1

    def get(self, key: str):
        bucket = self._buckets[self._index(key)]
        for stored_key, value in bucket:
            if stored_key == key:
                return value
        raise KeyError(key)

    def remove(self, key: str) -> bool:
        bucket = self._buckets[self._index(key)]
        for position, pair in enumerate(bucket):
            if pair[0] == key:
                del bucket[position]
                self._size -= 1
                return True
        return False

    def contains(self, key: str) -> bool:
        bucket = self._buckets[self._index(key)]
        return any(stored_key == key for stored_key, _ in bucket)

    def size(self) -> int:
        return self._size

    def keys(self) -> list:
        result = []
        for bucket in self._buckets:
            for key, _ in bucket:
                result.append(key)
        return result


def main() -> None:
    table = HashTable()
    table.put("apple", 3)
    table.put("banana", 5)
    table.put("apple", 4)
    print("apple =", table.get("apple"))
    print("banana =", table.get("banana"))
    print("size =", table.size(), "keys =", sorted(table.keys()))
    table.remove("banana")
    print("after remove('banana'): size =", table.size(),
          "contains banana =", table.contains("banana"))


if __name__ == "__main__":
    # 自测
    ht = HashTable()
    assert ht.size() == 0
    assert ht.contains("apple") is False
    assert ht.remove("apple") is False
    ht.put("apple", 3)
    ht.put("banana", 5)
    ht.put("cherry", 7)
    assert ht.size() == 3
    assert ht.get("apple") == 3
    assert ht.get("banana") == 5
    assert ht.get("cherry") == 7
    assert ht.contains("banana") is True
    assert sorted(ht.keys()) == ["apple", "banana", "cherry"]
    ht.put("apple", 4)
    assert ht.get("apple") == 4
    assert ht.size() == 3
    assert ht.remove("banana") is True
    assert ht.contains("banana") is False
    assert ht.size() == 2
    try:
        ht.get("banana")
    except KeyError:
        pass
    else:
        raise AssertionError("get of missing key should raise KeyError")
    small = HashTable(capacity=2)
    for n in range(10):
        small.put(f"key{n}", n)
    assert small.size() == 10
    for n in range(10):
        assert small.get(f"key{n}") == n
    print("All tests passed.")
    main()
