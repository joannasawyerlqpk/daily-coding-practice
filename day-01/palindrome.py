"""Day 1: Palindrome check.

判断一个字符串是否为回文：忽略大小写和非字母数字字符后，
正读和反读相同即为回文。
"""


def is_palindrome(text: str) -> bool:
    cleaned = [ch.lower() for ch in text if ch.isalnum()]
    return cleaned == cleaned[::-1]


if __name__ == "__main__":
    assert is_palindrome("racecar")
    assert is_palindrome("A man a plan a canal Panama")
    assert is_palindrome("No 'x' in Nixon")
    assert is_palindrome("12321")
    assert is_palindrome("")
    assert not is_palindrome("hello")
    assert not is_palindrome("Python")
    print("All palindrome checks passed.")
