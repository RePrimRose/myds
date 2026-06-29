from myds import MinHeap
import random


def test_peek_returns_minimum():
    h = MinHeap()
    for v in [5, 3, 8, 1, 9, 2]:
        h.push(v)
    assert h.peek() == 1     # 어떤 순서로 넣었든 최솟값이 위에


def test_len():
    h = MinHeap()
    h.push(10); h.push(20)
    assert len(h) == 2

def test_pop_returns_sorted_order():
    h = MinHeap()
    for v in [5, 3, 8, 1, 9, 2, 7]:
        h.push(v)
    result = [h.pop() for _ in range(len(h))]
    assert result == [1, 2, 3, 5, 7, 8, 9]   # 오름차순


def test_against_sorted_random():
    for seed in range(20):
        random.seed(seed)
        nums = [random.randrange(1000) for _ in range(100)]
        h = MinHeap()
        for n in nums:
            h.push(n)
        popped = [h.pop() for _ in range(len(h))]
        assert popped == sorted(nums)   # 참조 오라클: sorted()와 대조


def test_empty_pop_raises():
    h = MinHeap()
    import pytest
    with pytest.raises(IndexError):
        h.pop()