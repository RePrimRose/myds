"""최소 힙(min-heap) 구현. 우선순위 큐의 토대.

부모 ≤ 자식 규칙을 유지하는 완전 이진 트리를, 포인터 없이
배열 인덱스 산수로 표현한다. 최솟값은 항상 뿌리(인덱스 0)에 있다.
push/pop 모두 O(log n) — 트리 높이만큼만 값을 올리거나 내리면 되기 때문.
"""


class MinHeap:
    """최소 힙. 가장 작은 값을 O(1)에 확인하고 O(log n)에 꺼낸다."""

    def __init__(self):
        self._data = []   # 내장 list를 트리로 사용

    def __len__(self):
        return len(self._data)

    def is_empty(self):
        return len(self._data) == 0

    def peek(self):
        """최솟값을 꺼내지 않고 확인. 뿌리(인덱스 0). O(1)."""
        if self.is_empty():
            raise IndexError("peek from empty heap")
        return self._data[0]

    def push(self, value):
        """값을 넣고 힙 규칙을 회복한다. O(log n)."""
        # 1. 일단 배열 맨 끝에 붙인다
        self._data.append(value)
        # 2. 방금 넣은 위치(마지막 인덱스)에서 끌어올리기 시작
        self._sift_up(len(self._data) - 1)

    def _sift_up(self, index):
        """index의 값이 부모보다 작으면 위로 올려보낸다."""
        while index > 0:
            parent = (index - 1) // 2
            # 부모보다 작으면 자리를 바꾸고 계속 올라간다
            if self._data[index] < self._data[parent]:
                self._data[index], self._data[parent] = self._data[parent], self._data[index]
                index = parent
            else:
                # 부모보다 크거나 같으면 제자리 — 멈춤
                break

    def pop(self):
        """최솟값(뿌리)을 꺼내 반환하고 힙을 회복한다. O(log n)."""
        if self.is_empty():
            raise IndexError("pop from empty heap")
        # 최솟값은 뿌리(인덱스 0)
        min_value = self._data[0]
        # 마지막 원소를 뿌리로 옮긴다
        last = self._data.pop()   # 내장 list의 pop(): 마지막 제거하고 반환
        if not self.is_empty():
            self._data[0] = last
            # 뿌리에서 끌어내리기 시작
            self._sift_down(0)
        return min_value

    def _sift_down(self, index):
        """index의 값을 더 작은 자식과 비교하며 아래로 내려보낸다."""
        n = len(self._data)
        while True:
            left = 2 * index + 1
            right = 2 * index + 2
            smallest = index   # 일단 자기 자신이 가장 작다고 가정

            # 왼쪽 자식이 존재하고, 현재 smallest보다 작으면 갱신
            if left < n and self._data[left] < self._data[smallest]:
                smallest = left
            # 오른쪽 자식이 존재하고, 현재 smallest보다 작으면 갱신
            if right < n and self._data[right] < self._data[smallest]:
                smallest = right
            # 자기 자신이 가장 작으면 → 제자리, 멈춤
            if smallest == index:
                break
            # 아니면 더 작은 자식과 바꾸고, 그 자리로 내려가서 계속
            self._data[index], self._data[smallest] = self._data[smallest], self._data[index]
            index = smallest