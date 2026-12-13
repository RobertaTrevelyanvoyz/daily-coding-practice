"""Day 13: binary tree （二叉树）

实现一个简单的二叉树节点，再写前序、中序、后序三种遍历。

运行方法：
    python3 day-13/binary_tree.py
"""


class TreeNode:
    """One node in a binary tree."""

    def __init__(self, value, left=None, right=None) -> None:
        self.value = value
        self.left = left
        self.right = right


def preorder(root) -> list:
    """Root, then left subtree, then right subtree."""
    if root is None:
        return []
    return [root.value] + preorder(root.left) + preorder(root.right)


def inorder(root) -> list:
    """Left subtree, then root, then right subtree."""
    if root is None:
        return []
    return inorder(root.left) + [root.value] + inorder(root.right)


def postorder(root) -> list:
    """Left subtree, then right subtree, then root."""
    if root is None:
        return []
    return postorder(root.left) + postorder(root.right) + [root.value]


def height(root) -> int:
    """Number of nodes on the longest path from root to a leaf."""
    if root is None:
        return 0
    return 1 + max(height(root.left), height(root.right))


def build_example() -> TreeNode:
    #        1
    #       / \
    #      2   3
    #     / \
    #    4   5
    return TreeNode(
        1,
        TreeNode(2, TreeNode(4), TreeNode(5)),
        TreeNode(3),
    )


def main() -> None:
    root = build_example()
    print("preorder =", preorder(root))
    print("inorder =", inorder(root))
    print("postorder =", postorder(root))
    print("height =", height(root))


if __name__ == "__main__":
    # 自测
    assert preorder(None) == []
    assert inorder(None) == []
    assert postorder(None) == []
    assert height(None) == 0
    single = TreeNode(7)
    assert preorder(single) == [7]
    assert inorder(single) == [7]
    assert postorder(single) == [7]
    assert height(single) == 1
    root = build_example()
    assert preorder(root) == [1, 2, 4, 5, 3]
    assert inorder(root) == [4, 2, 5, 1, 3]
    assert postorder(root) == [4, 5, 2, 3, 1]
    assert height(root) == 3
    chain = TreeNode(1, TreeNode(2, TreeNode(3)))
    assert inorder(chain) == [3, 2, 1]
    assert height(chain) == 3
    print("All tests passed.")
    main()
