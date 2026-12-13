"""Day 13: binary tree traversal.

Build a small binary tree and walk it in three orders:
- preorder  (root, left, right)
- inorder   (left, root, right)
- postorder (left, right, root)

Both a recursive version and an iterative inorder version (explicit stack)
are provided, so the two approaches can be compared.
"""

from __future__ import annotations


class TreeNode:
    """A node in a binary tree."""

    def __init__(self, value, left=None, right=None):
        self.value = value
        self.left = left
        self.right = right


def preorder(root):
    """Return values in preorder (root, left, right)."""
    if root is None:
        return []
    return [root.value] + preorder(root.left) + preorder(root.right)


def inorder(root):
    """Return values in inorder (left, root, right)."""
    if root is None:
        return []
    return inorder(root.left) + [root.value] + inorder(root.right)


def postorder(root):
    """Return values in postorder (left, right, root)."""
    if root is None:
        return []
    return postorder(root.left) + postorder(root.right) + [root.value]


def inorder_iterative(root):
    """Return values in inorder using an explicit stack (no recursion)."""
    result = []
    stack = []
    current = root
    while stack or current is not None:
        while current is not None:
            stack.append(current)
            current = current.left
        current = stack.pop()
        result.append(current.value)
        current = current.right
    return result


def build_sample_tree():
    """Build this tree:

            1
           / \\
          2   3
         / \\
        4   5
    """
    return TreeNode(1, TreeNode(2, TreeNode(4), TreeNode(5)), TreeNode(3))


if __name__ == "__main__":
    tree = build_sample_tree()
    print("preorder: ", preorder(tree))
    print("inorder:  ", inorder(tree))
    print("postorder:", postorder(tree))
    print("inorder (iterative):", inorder_iterative(tree))

    # Self-tests.
    assert preorder(tree) == [1, 2, 4, 5, 3]
    assert inorder(tree) == [4, 2, 5, 1, 3]
    assert postorder(tree) == [4, 5, 2, 3, 1]
    assert inorder_iterative(tree) == inorder(tree)
    # Empty tree and single node.
    assert preorder(None) == inorder(None) == postorder(None) == []
    assert inorder_iterative(None) == []
    single = TreeNode(7)
    assert preorder(single) == inorder(single) == postorder(single) == [7]
    assert inorder_iterative(single) == [7]
    print("All tests passed.")
