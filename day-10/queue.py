"""Day 10: queue （队列）

实现一个简单的队列（先进先出），再用队列模拟排队处理任务：
先到先处理。

运行方法：
    python3 day-10/queue.py
"""


from collections import deque


class Queue:
    """A simple FIFO queue backed by a deque."""

    def __init__(self) -> None:
        self._items: deque = deque()

    def enqueue(self, item) -> None:
        self._items.append(item)

    def dequeue(self):
        if self.is_empty():
            raise IndexError("dequeue from empty queue")
        return self._items.popleft()

    def peek(self):
        if self.is_empty():
            raise IndexError("peek at empty queue")
        return self._items[0]

    def is_empty(self) -> bool:
        return not self._items

    def size(self) -> int:
        return len(self._items)


def process_in_order(tasks: list) -> list:
    """Return `tasks` in the order a FIFO queue would process them."""
    queue = Queue()
    for task in tasks:
        queue.enqueue(task)
    result = []
    while not queue.is_empty():
        result.append(queue.dequeue())
    return result


def main() -> None:
    queue = Queue()
    for task in ("打印报告", "发送邮件", "备份数据"):
        queue.enqueue(task)
    print("queue size =", queue.size(), "front =", queue.peek())
    print("dequeue =", queue.dequeue(), "size now =", queue.size())
    print("process_in_order(['a', 'b', 'c']) =", process_in_order(["a", "b", "c"]))


if __name__ == "__main__":
    # 自测
    q = Queue()
    assert q.is_empty() is True
    assert q.size() == 0
    q.enqueue(10)
    q.enqueue(20)
    q.enqueue(30)
    assert q.size() == 3
    assert q.peek() == 10
    assert q.dequeue() == 10
    assert q.peek() == 20
    assert q.dequeue() == 20
    assert q.dequeue() == 30
    assert q.is_empty() is True
    try:
        q.dequeue()
    except IndexError:
        pass
    else:
        raise AssertionError("dequeue from empty queue should raise IndexError")
    try:
        q.peek()
    except IndexError:
        pass
    else:
        raise AssertionError("peek at empty queue should raise IndexError")
    assert process_in_order([]) == []
    assert process_in_order(["a"]) == ["a"]
    assert process_in_order(["a", "b", "c"]) == ["a", "b", "c"]
    assert process_in_order([3, 1, 2]) == [3, 1, 2]
    print("All tests passed.")
    main()
