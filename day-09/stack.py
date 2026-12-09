"""Day 9: stack （栈）

实现一个简单的栈（后进先出），再用栈检查括号是否配对、
并用栈反转字符串。

运行方法：
    python3 day-09/stack.py
"""


class Stack:
    """A simple LIFO stack backed by a list."""

    def __init__(self) -> None:
        self._items: list = []

    def push(self, item) -> None:
        self._items.append(item)

    def pop(self):
        if self.is_empty():
            raise IndexError("pop from empty stack")
        return self._items.pop()

    def peek(self):
        if self.is_empty():
            raise IndexError("peek at empty stack")
        return self._items[-1]

    def is_empty(self) -> bool:
        return not self._items

    def size(self) -> int:
        return len(self._items)


def is_balanced(text: str) -> bool:
    """Return True if (), [], {} in `text` are correctly paired."""
    pairs = {")": "(", "]": "[", "}": "{"}
    stack = Stack()
    for ch in text:
        if ch in "([{":
            stack.push(ch)
        elif ch in ")]}":
            if stack.is_empty() or stack.pop() != pairs[ch]:
                return False
    return stack.is_empty()


def reverse_string(text: str) -> str:
    """Reverse `text` by pushing every character onto a stack."""
    stack = Stack()
    for ch in text:
        stack.push(ch)
    result = []
    while not stack.is_empty():
        result.append(stack.pop())
    return "".join(result)


def main() -> None:
    stack = Stack()
    for n in (1, 2, 3):
        stack.push(n)
    print("stack size =", stack.size(), "top =", stack.peek())
    print("pop =", stack.pop(), "size now =", stack.size())
    print('is_balanced("([{}])") =', is_balanced("([{}])"))
    print('is_balanced("([)]") =', is_balanced("([)]"))
    print('reverse_string("hello") =', reverse_string("hello"))


if __name__ == "__main__":
    # 自测
    s = Stack()
    assert s.is_empty() is True
    assert s.size() == 0
    s.push(10)
    s.push(20)
    assert s.size() == 2
    assert s.peek() == 20
    assert s.pop() == 20
    assert s.peek() == 10
    assert s.pop() == 10
    assert s.is_empty() is True
    try:
        s.pop()
    except IndexError:
        pass
    else:
        raise AssertionError("pop from empty stack should raise IndexError")
    assert is_balanced("") is True
    assert is_balanced("()") is True
    assert is_balanced("([{}])") is True
    assert is_balanced("([)]") is False
    assert is_balanced("((()") is False
    assert is_balanced("a + (b * [c - {d}])") is True
    assert reverse_string("") == ""
    assert reverse_string("hello") == "olleh"
    assert reverse_string("abc") == "cba"
    print("All tests passed.")
    main()
