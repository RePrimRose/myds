from myds import DynamicArray
import pytest
import random


def test_append_and_index():
    arr = DynamicArray()
    arr.append("a")
    arr.append("b")
    assert arr[0] == "a"
    assert arr[1] == "b"
    assert len(arr) == 2


def test_insert_at_front():
    arr = DynamicArray()
    for v in ["a", "b", "c"]:
        arr.append(v)
    arr.insert(0, "front")
    assert arr[0] == "front"
    assert arr[1] == "a"
    assert len(arr) == 4


def test_pop_returns_and_shrinks():
    arr = DynamicArray()
    for v in ["a", "b", "c"]:
        arr.append(v)
    assert arr.pop(0) == "a"
    assert len(arr) == 2
    assert arr[0] == "b"


def test_out_of_range_raises():
    arr = DynamicArray()
    arr.append("only")
    with pytest.raises(IndexError):
        arr[5]


@pytest.mark.parametrize("seed", [0, 1, 42, 99])
def test_against_list(seed):
    random.seed(seed)
    mine = DynamicArray()
    ref = []
    for _ in range(2000):
        op = random.choice(["append", "insert", "pop"])
        if op == "append":
            v = random.randrange(100)
            mine.append(v); ref.append(v)
        elif op == "insert":
            v = random.randrange(100)
            idx = random.randrange(len(ref) + 1)
            mine.insert(idx, v); ref.insert(idx, v)
        elif op == "pop":
            if not ref:
                continue
            idx = random.randrange(len(ref))
            assert mine.pop(idx) == ref.pop(idx)
        assert len(mine) == len(ref)
        for i in range(len(ref)):
            assert mine[i] == ref[i]