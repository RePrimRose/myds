"""이진 탐색 트리(BST) 구현.

왼쪽 자식 < 부모 < 오른쪽 자식 규칙을 유지한다.
균형이 잡혀 있으면 삽입·탐색·삭제가 O(log n),
한쪽으로 쏠리면 O(n)으로 퇴화한다.
중위 순회(inorder)는 항상 정렬된 순서로 값을 내놓는다.
"""


class Node:
    def __init__(self, value):
        self.value = value
        self.left = None    # 왼쪽 자식 (없으면 None)
        self.right = None   # 오른쪽 자식 (없으면 None)

class BST:
    def __init__(self):
        self._root = None

    def insert(self, value):
        if self._root is None:
            # 트리가 비어 있으면 새 값이 뿌리가 됨
            self._root = Node(value)
            return
        # 뿌리부터 내려가며 자리를 찾는다
        current = self._root
        while True:
            if value < current.value:
                # 왼쪽으로 가야 함
                if current.left is None:
                    # 왼쪽이 비었으면 여기에 매달기
                    current.left = Node(value)
                    return
                else:
                    # 왼쪽 자식으로 한 칸 내려가기
                    current = current.left
            elif value > current.value:
                # 오른쪽으로 가야 함
                if current.right is None:
                    current.right = Node(value)
                    return
                else:
                    current = current.right
            else:
                # value == current.value (중복) → BST에선 보통 무시
                return
    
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

    def delete(self, value):
        self._root = self._delete_helper(self._root, value)

    def _delete_helper(self, node, value):
        # 기반 조건: 빈 트리에서 찾던 값 없음 → 그대로 None 반환
        if node is None:
            return None

        if value < node.value:
            # 왼쪽 서브트리에서 지우고, 그 결과를 왼쪽 자식으로 다시 연결
            node.left = self._delete_helper(node.left, value)
        elif value > node.value:
            # 오른쪽 서브트리에서 지우고, 결과를 오른쪽 자식으로 연결
            node.right = self._delete_helper(node.right, value)
        else:
            # 찾았다! 이 node를 지워야 함. 세 경우로 분기.

            # 경우 1 & 2 통합: 자식이 없거나 하나인 경우
            # 왼쪽이 없으면 → 오른쪽 자식을 올림 (오른쪽도 None이면 None이 올라감 = 잎 삭제)
            if node.left is None:
                return node.right
            # 오른쪽이 없으면 → 왼쪽 자식을 올림
            if node.right is None:
                return node.left

            # 경우 3: 자식이 둘 다 있음
            # 1) 오른쪽 서브트리의 최솟값(후계자)을 찾는다
            successor = self._find_min(node.right)
            # 2) 이 노드의 값을 후계자 값으로 덮어쓴다
            node.value = successor.value
            # 3) 오른쪽 서브트리에서 그 후계자(이제 중복)를 지운다
            node.right = self._delete_helper(node.right, successor.value)

        # 변경된(혹은 그대로인) 이 노드를 부모에게 돌려줌
        return node

    def _find_min(self, node):
        # 왼쪽으로만 끝까지 내려가면 최솟값
        current = node
        while current.left is not None:
            current = current.left
        return current