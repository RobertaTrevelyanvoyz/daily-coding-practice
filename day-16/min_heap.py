"""Day 16: min heap （最小堆）

实现一个简单的最小堆：最小的元素永远在堆顶，
放入和取出时通过上下交换恢复堆的性质。

运行方法：
    python3 day-16/min_heap.py
"""


class MinHeap:
    """A simple min-heap backed by a list."""

    def __init__(self) -> None:
        self._items: list = []

    def push(self, value) -> None:
        self._items.append(value)
        self._bubble_up(len(self._items) - 1)

    def pop(self):
        if self.is_empty():
            raise IndexError("pop from empty heap")
        smallest = self._items[0]
        last = self._items.pop()
        if self._items:
            self._items[0] = last
            self._bubble_down(0)
        return smallest

    def peek(self):
        if self.is_empty():
            raise IndexError("peek at empty heap")
        return self._items[0]

    def is_empty(self) -> bool:
        return not self._items

    def size(self) -> int:
        return len(self._items)

    def _bubble_up(self, index: int) -> None:
        while index > 0:
            parent = (index - 1) // 2
            if self._items[parent] <= self._items[index]:
                break
            self._items[parent], self._items[index] = (
                self._items[index], self._items[parent],
            )
            index = parent

    def _bubble_down(self, index: int) -> None:
        size = len(self._items)
        while True:
            left = 2 * index + 1
            right = 2 * index + 2
            smallest = index
            if left < size and self._items[left] < self._items[smallest]:
                smallest = left
            if right < size and self._items[right] < self._items[smallest]:
                smallest = right
            if smallest == index:
                break
            self._items[index], self._items[smallest] = (
                self._items[smallest], self._items[index],
            )
            index = smallest


def heap_sort(values: list) -> list:
    """Sort `values` by pushing them all into a min-heap."""
    heap = MinHeap()
    for value in values:
        heap.push(value)
    return [heap.pop() for _ in range(heap.size())]


def main() -> None:
    heap = MinHeap()
    for n in (5, 1, 4, 2, 3):
        heap.push(n)
    print("peek =", heap.peek(), "size =", heap.size())
    print("pop =", heap.pop(), "peek now =", heap.peek())
    print("heap_sort([5, 1, 4, 2, 3]) =", heap_sort([5, 1, 4, 2, 3]))


if __name__ == "__main__":
    # 自测
    h = MinHeap()
    assert h.is_empty() is True
    assert h.size() == 0
    h.push(5)
    h.push(1)
    h.push(4)
    assert h.size() == 3
    assert h.peek() == 1
    assert h.pop() == 1
    assert h.peek() == 4
    assert h.pop() == 4
    assert h.pop() == 5
    assert h.is_empty() is True
    try:
        h.pop()
    except IndexError:
        pass
    else:
        raise AssertionError("pop from empty heap should raise IndexError")
    assert heap_sort([]) == []
    assert heap_sort([1]) == [1]
    assert heap_sort([5, 1, 4, 2, 3]) == [1, 2, 3, 4, 5]
    assert heap_sort([3, 3, 1, 2]) == [1, 2, 3, 3]
    print("All tests passed.")
    main()
