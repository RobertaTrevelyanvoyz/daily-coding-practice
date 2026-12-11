# Day 11：链表（linked list）

## 做法

单向链表由一个个节点组成，每个节点存一个值和下一个节点的引用，最后一个节点的下一个引用是空。

- `Node`：一个节点，`value` 是值，`next` 指向下一个节点。
- `LinkedList`：`append` 从尾部追加、`prepend` 从头部插入、`find` 按值查找第一个节点、`remove` 按值删除第一个节点、`to_list` 转成普通列表、`size` 计数、`is_empty` 判空。

`[1, 2, 3]` 追加后头部插入 `0` 得到 `[0, 1, 2, 3]`，删除 `2` 后得到 `[0, 1, 3]`。

## 运行方法

```bash
python3 day-11/linked_list.py
```

先跑少量 `assert` 自测，通过后打印几个示例的计算结果。
