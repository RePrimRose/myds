"""AVL 트리 — 자가 균형 이진 탐색 트리.

모든 노드에서 |왼쪽 높이 - 오른쪽 높이| <= 1 을 유지한다.
삽입 후 균형이 깨지면 회전(rotation)으로 국소적으로 바로잡아,
어떤 삽입 순서에서도 O(log n)을 보장한다.
"""


class Node:
    """AVL 노드. BST 노드에 높이(height)가 추가된다."""
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None
        self.height = 1      # 잎 노드의 높이는 1


class AVLTree:
    def __init__(self):
        self._root = None

    def _height(self, node):
        """노드의 높이. None(빈 자리)은 높이 0으로 친다."""
        if node is None:
            return 0
        return node.height

    def _balance_factor(self, node):
        """균형 인수 = 왼쪽 높이 - 오른쪽 높이.
        양수면 왼쪽 쏠림, 음수면 오른쪽 쏠림."""
        if node is None:
            return 0
        return self._height(node.left) - self._height(node.right)

    def _update_height(self, node):
        """자식들의 높이를 보고 자기 높이를 다시 계산한다.
        내 높이 = 더 높은 자식의 높이 + 1."""
        node.height = 1 + max(self._height(node.left), self._height(node.right))

    def _rotate_right(self, y):
        """왼쪽 쏠림(LL)을 바로잡는 오른쪽 회전. 새 부모(x)를 반환한다."""
        x = y.left          # x가 위로 올라갈 노드
        T2 = x.right        # 사이에 끼인 서브트리 (이사할 덩어리)

        # 회전: x를 위로, y를 x의 오른쪽 자식으로
        x.right = y
        y.left = T2        # T2가 갈 자리는? (위 그림에서 y의 왼쪽)

        # 높이 갱신: 순서가 중요하다! 아래로 내려간 y를 먼저, 올라간 x를 나중에
        self._update_height(y)
        self._update_height(x)

        # 새로운 부모(이 자리의 새 뿌리)를 반환
        return x
    
    def _rotate_left(self, x):
        """오른쪽 쏠림(RR)을 바로잡는 왼쪽 회전. 새 부모(y)를 반환한다."""
        y = x.right         # y가 위로 올라갈 노드
        T2 = y.left         # 사이에 끼인 서브트리

        # 회전: y를 위로, x를 y의 왼쪽 자식으로
        y.left = x
        x.right = T2       # T2가 갈 자리는? (오른쪽 회전과 거울)

        # 높이 갱신: 내려간 x 먼저, 올라간 y 나중
        self._update_height(x)
        self._update_height(y)

        return y
    
    def insert(self, value):
        self._root = self._insert_helper(self._root, value)

    def _insert_helper(self, node, value):
        # 1. BST 표준 삽입 (재귀)
        if node is None:
            return Node(value)
        if value < node.value:
            node.left = self._insert_helper(node.left, value)
        elif value > node.value:
            node.right = self._insert_helper(node.right, value)
        else:
            return node   # 중복은 무시

        # 2. 돌아 나오며 높이 갱신
        self._update_height(node)

        # 3. 균형 인수 검사
        balance = self._balance_factor(node)

        # 4. 네 경우 분기
        # LL: 왼쪽으로 쏠렸고(balance > 1), 왼쪽 자식도 왼쪽으로 (자식 균형 >= 0)
        if balance > 1 and self._balance_factor(node.left) >= 0:
            return self._rotate_right(node)
        # LR: 왼쪽으로 쏠렸는데, 왼쪽 자식은 오른쪽으로 (자식 균형 < 0)
        if balance > 1 and self._balance_factor(node.left) < 0:
            node.left = self._rotate_left(node.left)   # 먼저 자식을 왼쪽 회전 (펴기)
            return self._rotate_right(node)            # 그 다음 오른쪽 회전
        # RR: 오른쪽으로 쏠렸고, 오른쪽 자식도 오른쪽으로
        if balance < -1 and self._balance_factor(node.right) <= 0:
            return self._rotate_left(node)
        # RL: 오른쪽으로 쏠렸는데, 오른쪽 자식은 왼쪽으로
        if balance < -1 and self._balance_factor(node.right) > 0:
            node.right = self._rotate_right(node.right)  # 먼저 자식을 오른쪽 회전 (펴기)
            return self._rotate_left(node)               # 그 다음 왼쪽 회전

        # 균형이 잡혀 있으면(±1 이내) 그대로 반환
        return node
    
    def inorder(self):
        result = []
        self._inorder_helper(self._root, result)
        return result

    def _inorder_helper(self, node, result):
        # 재귀의 기반 조건(base case): 노드가 없으면 그냥 끝
        # (이게 없으면 None의 자식을 찾다가 무한히 내려가서 터짐)
        if node is None:
            return
        # 1. 왼쪽 서브트리를 먼저 (자기 자신을 더 작은 입력으로 호출)
        self._inorder_helper(node.left, result)
        # 2. 자기 자신을 방문 (값을 결과에 추가)
        result.append(node.value)
        # 3. 오른쪽 서브트리를
        self._inorder_helper(node.right, result)

    def search(self, value):
        current = self._root
        while current is not None:
            if value == current.value:
                # 찾았다!
                return True
            elif value < current.value:
                # 작으면 왼쪽으로
                current = current.left
            else:
                # 크면 오른쪽으로
                current = current.right
        # while을 빠져나왔다 = current가 None이 됨 = 끝까지 못 찾음
        return False