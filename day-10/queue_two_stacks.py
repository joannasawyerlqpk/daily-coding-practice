"""Day 10: 用两个栈实现队列。

只用两个栈（Python 列表）实现先进先出队列：
- 入队：直接压入 in_stack。
- 出队 / 取队首：若 out_stack 为空，把 in_stack 全部倒进 out_stack，
  这样最早入队的元素就到了 out_stack 栈顶，弹出即为队首。

均摊时间复杂度：每次元素最多进出栈各两次，enqueue O(1)，
dequeue / peek 均摊 O(1)。
"""


class QueueTwoStacks:
    """FIFO queue built on two stacks."""

    def __init__(self):
        self._in_stack = []   # 只负责入队
        self._out_stack = []  # 只负责出队

    def _transfer(self):
        if not self._out_stack:
            while self._in_stack:
                self._out_stack.append(self._in_stack.pop())

    def enqueue(self, value):
        """把 value 加入队尾。"""
        self._in_stack.append(value)

    def dequeue(self):
        """取出并返回队首元素；空队列时抛 IndexError。"""
        self._transfer()
        if not self._out_stack:
            raise IndexError("dequeue from empty queue")
        return self._out_stack.pop()

    def peek(self):
        """返回队首元素但不取出；空队列时抛 IndexError。"""
        self._transfer()
        if not self._out_stack:
            raise IndexError("peek from empty queue")
        return self._out_stack[-1]

    def is_empty(self):
        return not self._in_stack and not self._out_stack

    def __len__(self):
        return len(self._in_stack) + len(self._out_stack)


if __name__ == "__main__":
    q = QueueTwoStacks()
    assert q.is_empty() and len(q) == 0

    q.enqueue(1)
    q.enqueue(2)
    q.enqueue(3)
    assert len(q) == 3
    assert q.peek() == 1
    assert q.dequeue() == 1
    assert q.dequeue() == 2

    # 入队与出队交错：新入队的元素仍排在后面
    q.enqueue(4)
    q.enqueue(5)
    assert q.dequeue() == 3
    assert q.dequeue() == 4
    assert q.peek() == 5
    assert q.dequeue() == 5
    assert q.is_empty()

    # 空队列出队 / 取队首都应报错
    for method in (q.dequeue, q.peek):
        try:
            method()
        except IndexError:
            pass
        else:
            raise AssertionError("empty queue should raise IndexError")

    # 大量交错操作仍保持 FIFO 顺序
    q2 = QueueTwoStacks()
    expected = []
    for i in range(100):
        q2.enqueue(i)
        expected.append(i)
        if i % 3 == 0:
            assert q2.dequeue() == expected.pop(0)
    while expected:
        assert q2.dequeue() == expected.pop(0)
    assert q2.is_empty()

    print("All Day 10 tests passed.")
