from myds import HashTable
import pytest


def test_put_get_and_overwrite():
    ht = HashTable()
    ht["apple"] = 100
    assert ht["apple"] == 100
    ht["apple"] = 999          # 같은 키 덮어쓰기
    assert ht["apple"] == 999
    assert len(ht) == 1        # 새 키가 아니므로 크기 그대로


def test_missing_key_raises():
    ht = HashTable()
    with pytest.raises(KeyError):
        ht["nonexistent"]