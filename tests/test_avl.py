from myds.avl import AVLTree

def height(tree):
    return tree._height(tree._root)

def test_stays_balanced_when_sorted_input():
    tree = AVLTree()
    # BST라면 한쪽으로 쏠려 높이 7이 될 입력
    for v in [1, 2, 3, 4, 5, 6, 7]:
        tree.insert(v)
    # AVL은 균형을 유지하므로 높이가 3 (log2(7)≈2.8)
    assert height(tree) == 3

def test_inorder_still_sorted():
    tree = AVLTree()
    for v in [5, 3, 8, 1, 9, 2, 7, 4, 6]:
        tree.insert(v)
    # 중위 순회는 여전히 정렬 (BST 규칙 보존 확인)
    assert tree.inorder() == sorted([5, 3, 8, 1, 9, 2, 7, 4, 6])