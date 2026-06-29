from myds import Stack
import pytest


def test_lifo_order():
    s = Stack()
    s.push("a"); s.push("b"); s.push("c")
    assert s.pop() == "c"
    assert s.pop() == "b"
    assert s.pop() == "a"
    assert s.is_empty()


def test_peek_does_not_remove():
    s = Stack()
    s.push("x")
    assert s.peek() == "x"
    assert len(s) == 1


def test_empty_pop_raises():
    s = Stack()
    with pytest.raises(IndexError):
        s.pop()


def test_empty_peek_raises():
    s = Stack()
    with pytest.raises(IndexError):
        s.peek()