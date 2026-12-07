"""Day 7: Linked list reversal.

Reverse a singly linked list both iteratively and recursively.
"""


class ListNode:
    """A node in a singly linked list."""

    def __init__(self, value, next_node=None):
        self.value = value
        self.next = next_node

    def __repr__(self):
        return f"ListNode({self.value!r})"


def build(values):
    """Build a linked list from an iterable; return its head (or None)."""
    head = None
    for value in reversed(list(values)):
        head = ListNode(value, head)
    return head


def to_list(head):
    """Collect a linked list's values into a Python list."""
    values = []
    current = head
    while current is not None:
        values.append(current.value)
        current = current.next
    return values


def reverse_iterative(head):
    """Reverse a linked list in place, iteratively. O(n) time, O(1) space."""
    prev = None
    current = head
    while current is not None:
        nxt = current.next
        current.next = prev
        prev = current
        current = nxt
    return prev


def reverse_recursive(head):
    """Reverse a linked list recursively. O(n) time, O(n) stack space."""
    if head is None or head.next is None:
        return head
    new_head = reverse_recursive(head.next)
    head.next.next = head
    head.next = None
    return new_head


if __name__ == "__main__":
    # Empty list stays empty.
    assert reverse_iterative(None) is None
    assert reverse_recursive(None) is None

    # Single node is unchanged.
    assert to_list(reverse_iterative(build([42]))) == [42]
    assert to_list(reverse_recursive(build([42]))) == [42]

    # Longer lists reverse in order.
    assert to_list(reverse_iterative(build([1, 2, 3, 4, 5]))) == [5, 4, 3, 2, 1]
    assert to_list(reverse_recursive(build([1, 2, 3, 4, 5]))) == [5, 4, 3, 2, 1]
    assert to_list(reverse_iterative(build(["a", "b", "c"]))) == ["c", "b", "a"]

    # Reversing twice restores the original order.
    head = build([1, 2, 3])
    assert to_list(reverse_iterative(reverse_iterative(head))) == [1, 2, 3]

    print("All Day 7 tests passed.")
