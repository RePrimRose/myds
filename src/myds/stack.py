"""스택(stack) 구현. LIFO(후입선출).

내부에 DynamicArray를 품어(합성) push/pop을 그 끝에서 처리한다.
배열의 끝은 추가·제거가 O(1)이라, push도 pop도 O(1)이 된다.
"""
from myds.dynamic_array import DynamicArray


class Stack:
    """후입선출 스택. push, pop, peek 모두 O(1)."""

    def __init__(self):
        self._data = DynamicArray()

    def push(self, item):
        self._data.append(item)

    def pop(self):
        if self.is_empty():
            raise IndexError("pop from empty stack")
        return self._data.pop(len(self._data) - 1)

    def peek(self):
        if self.is_empty():
            raise IndexError("peek from empty stack")
        return self._data[len(self._data) - 1]

    def __len__(self):
        return len(self._data)

    def is_empty(self):
        return len(self._data) == 0