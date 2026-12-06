"""Day 6: balanced parentheses checker.

Use a stack to check whether the brackets in a string are balanced.
Supported pairs: (), [], {}.
"""

PAIRS = {")": "(", "]": "[", "}": "{"}


def is_balanced(text: str) -> bool:
    """Return True if every opening bracket is closed in the right order."""
    stack: list[str] = []
    for ch in text:
        if ch in "([{":
            stack.append(ch)
        elif ch in ")]}":
            if not stack or stack.pop() != PAIRS[ch]:
                return False
    return not stack


def first_mismatch(text: str) -> int:
    """Return the index of the first mismatched bracket, or -1 if balanced."""
    stack: list[tuple[str, int]] = []
    for i, ch in enumerate(text):
        if ch in "([{":
            stack.append((ch, i))
        elif ch in ")]}":
            if not stack or stack[-1][0] != PAIRS[ch]:
                return i
            stack.pop()
    if stack:
        return stack[-1][1]
    return -1


if __name__ == "__main__":
    assert is_balanced("") is True
    assert is_balanced("()") is True
    assert is_balanced("([]{})") is True
    assert is_balanced("a + (b * [c - {d}])") is True
    assert is_balanced("(") is False
    assert is_balanced(")") is False
    assert is_balanced("([)]") is False
    assert is_balanced("((())") is False
    assert is_balanced("{[}]") is False
    assert first_mismatch("([)]") == 2
    assert first_mismatch("((())") == 0
    assert first_mismatch("([]{})") == -1
    print("All Day 6 tests passed.")
