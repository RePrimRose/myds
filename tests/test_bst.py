from myds import BST


def test_inorder_is_sorted():
    bst = BST()
    for v in [50, 30, 70, 20, 40, 60, 80]:
        bst.insert(v)
    assert bst.inorder() == sorted([50, 30, 70, 20, 40, 60, 80])


def test_delete_keeps_sorted():
    bst = BST()
    for v in [50, 30, 70, 20, 40, 60, 80]:
        bst.insert(v)
    bst.delete(50)              # 자식 둘인 뿌리 삭제
    assert bst.inorder() == [20, 30, 40, 60, 70, 80]
    assert not bst.search(50)