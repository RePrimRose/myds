"""동적 배열(dynamic array) 구현.

고정 크기의 연속 메모리(ctypes 배열)를 잡고, 꽉 차면 2배로 늘려 복사한다.
이 2배 확장 전략 덕분에 append는 amortized O(1)이 된다.
"""
import ctypes


class DynamicArray:
    """가변 길이 배열. 끝에서의 추가는 amortized O(1),
    중간 삽입/삭제는 O(n), 인덱스 접근은 O(1)이다."""

    def __init__(self):
        self._length = 0
        self._capacity = 1
        self._array = self._make_array(self._capacity)

    def _make_array(self, capacity):
        return (ctypes.py_object * capacity)()

    def __len__(self):
        return self._length

    def __getitem__(self, index):
        if index < 0:
            index += self._length
        if 0 <= index < self._length:
            return self._array[index]
        raise IndexError("index out of range")

    def append(self, item):
        if self._length == self._capacity:
            self._resize(self._capacity * 2)
        self._array[self._length] = item
        self._length += 1

    def insert(self, index, item):
        if self._length == self._capacity:
            self._resize(self._capacity * 2)
        for i in range(self._length, index, -1):
            self._array[i] = self._array[i - 1]
        self._array[index] = item
        self._length += 1

    def pop(self, index):
        if 0 <= index < self._length:
            value = self._array[index]
            for i in range(index, self._length - 1):
                self._array[i] = self._array[i + 1]
            self._length -= 1
            return value
        raise IndexError("index out of range")

    def _resize(self, new_capacity):
        new_array = self._make_array(new_capacity)
        for i in range(self._length):
            new_array[i] = self._array[i]
        self._array = new_array
        self._capacity = new_capacity

    def contains(self, target):
        """값이 있으면 True. 처음부터 끝까지 훑는다. O(n)."""
        for i in range(self._length):
            if self._array[i] == target:
                return True
        return False