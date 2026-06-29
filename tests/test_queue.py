from myds import CircularQueue
import pytest


def test_fifo_order():
    q = CircularQueue()
    q.enqueue("a"); q.enqueue("b"); q.enqueue("c")
    assert q.dequeue() == "a"
    assert q.dequeue() == "b"
    assert q.dequeue() == "c"
    assert q.is_empty()