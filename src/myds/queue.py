"""큐(queue) 구현. FIFO(선입선출), 원형 버퍼 기반.

head/size 포인터만 옮겨 enqueue/dequeue를 O(1)로 처리한다.
원소를 물리적으로 당기지 않는 게 핵심 — pop(0)의 O(n)을 피한다.
꽉 차면 2배로 확장하며, 흩어진 원소를 논리 순서대로 다시 편다.
"""
import ctypes


class CircularQueue:
    def __init__(self, capacity=8):
        self._capacity = capacity
        self._data = (ctypes.py_object * capacity)()
        self._head = 0      # 맨 앞 원소의 인덱스
        self._size = 0      # 현재 들어있는 원소 수

    def __len__(self):
        return self._size

    def is_empty(self):
        return self._size == 0

    def is_full(self):
        # 박종호님이 말한 구분: size가 capacity와 같으면 꽉 참
        return self._capacity == self._size

    def enqueue(self, item):
        # 꽉 찼으면 raise 대신 → 2배로 늘린다
        if self.is_full():
            self._resize(self._capacity * 2)
        next_index = (self._head + self._size) % self._capacity
        self._data[next_index] = item
        self._size += 1

    def _resize(self, new_capacity):
        # 1. 새 배열 생성
        new_data = (ctypes.py_object * new_capacity)()
        # 2. head부터 원형으로 따라가며 size개를 새 배열 0번부터 복사
        #    i번째 논리 원소의 실제 위치 = (head + i) % capacity
        for i in range(self._size):
            new_data[i] = self._data[(self._head + i) % self._capacity]
        # 3. 배열 교체, capacity 갱신, 그리고 head는?
        self._data = new_data
        self._capacity = new_capacity
        self._head = 0

    def dequeue(self):
        # 1. 비었으면 raise
        # 2. head 위치의 값을 꺼낸다 (당기기 없음! 이게 O(1)의 핵심)
        # 3. head를 한 칸 앞으로: (head + 1) % capacity  ← 원형 이동
        # 4. size를 1 감소하고, 꺼낸 값을 반환
        if self.is_empty():
            raise IndexError("queue is empty")
        value = self._data[self._head]
        self._head = (self._head + 1) % self._capacity
        self._size -= 1
        return value