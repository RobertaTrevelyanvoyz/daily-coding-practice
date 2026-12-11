"""Day 11: linked list （链表）

实现一个简单的单向链表：从尾部追加、在头部插入、
按值查找、按值删除，再把它转成普通列表。

运行方法：
    python3 day-11/linked_list.py
"""


class Node:
    """One node in a singly linked list."""

    def __init__(self, value, next_node=None) -> None:
        self.value = value
        self.next = next_node


class LinkedList:
    """A simple singly linked list."""

    def __init__(self) -> None:
        self.head = None
        self._size = 0

    def append(self, value) -> None:
        new_node = Node(value)
        if self.head is None:
            self.head = new_node
        else:
            current = self.head
            while current.next is not None:
                current = current.next
            current.next = new_node
        self._size += 1

    def prepend(self, value) -> None:
        self.head = Node(value, self.head)
        self._size += 1

    def find(self, value):
        """Return the first node holding `value`, or None."""
        current = self.head
        while current is not None:
            if current.value == value:
                return current
            current = current.next
        return None

    def remove(self, value) -> bool:
        """Remove the first node holding `value`; return True if removed."""
        current = self.head
        previous = None
        while current is not None:
            if current.value == value:
                if previous is None:
                    self.head = current.next
                else:
                    previous.next = current.next
                self._size -= 1
                return True
            previous = current
            current = current.next
        return False

    def is_empty(self) -> bool:
        return self.head is None

    def size(self) -> int:
        return self._size

    def to_list(self) -> list:
        result = []
        current = self.head
        while current is not None:
            result.append(current.value)
            current = current.next
        return result


def main() -> None:
    numbers = LinkedList()
    for n in (1, 2, 3):
        numbers.append(n)
    numbers.prepend(0)
    print("to_list =", numbers.to_list(), "size =", numbers.size())
    print("find(2) =", numbers.find(2).value)
    numbers.remove(2)
    print("after remove(2):", numbers.to_list())


if __name__ == "__main__":
    # 自测
    ll = LinkedList()
    assert ll.is_empty() is True
    assert ll.size() == 0
    assert ll.to_list() == []
    assert ll.find(1) is None
    assert ll.remove(1) is False
    ll.append(1)
    ll.append(2)
    ll.append(3)
    assert ll.to_list() == [1, 2, 3]
    assert ll.size() == 3
    assert ll.find(2).value == 2
    assert ll.find(99) is None
    ll.prepend(0)
    assert ll.to_list() == [0, 1, 2, 3]
    assert ll.size() == 4
    assert ll.remove(0) is True
    assert ll.to_list() == [1, 2, 3]
    assert ll.remove(2) is True
    assert ll.to_list() == [1, 3]
    assert ll.remove(3) is True
    assert ll.to_list() == [1]
    assert ll.remove(1) is True
    assert ll.is_empty() is True
    assert ll.size() == 0
    print("All tests passed.")
    main()
