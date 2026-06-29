"""BST vs AVL 탐색 성능 — 삽입 순서가 미치는 영향.

정렬된 순서로 넣으면 BST는 한쪽으로 쏠려 탐색이 O(n)으로 퇴화하지만,
AVL은 회전으로 균형을 유지해 O(log n)을 지킨다.
무작위 입력에서는 BST도 그럭저럭 균형이 잡혀 차이가 작다.
"""
import time
import random
from myds import BST, AVLTree


def measure(tree, target, repeats=1000):
    """tree에서 target을 repeats번 찾고, 1회당 평균 시간(µs)을 반환."""
    start = time.perf_counter()
    for _ in range(repeats):
        tree.search(target)
    return (time.perf_counter() - start) / repeats * 1e6

def build_tree(tree_class, values):
    """주어진 트리 클래스에 values를 순서대로 넣어 반환."""
    tree = tree_class()
    for v in values:
        tree.insert(v)
    return tree

print("=== 정렬된 순서로 삽입 (BST의 최악 케이스) ===")
print(f"{'n':>6} | {'BST 탐색':>12} | {'AVL 탐색':>12}")
print("-" * 40)
for n in [100, 500, 1000, 2000, 4000]:
    sorted_values = list(range(n))   # 0,1,2,...,n-1 정렬된 입력

    bst = build_tree(BST, sorted_values)
    avl = build_tree(AVLTree, sorted_values)

    # 가장 끝 값(n-1)을 찾기 — BST에선 사슬 끝까지 가야 해서 최악
    target = n - 1
    t_bst = measure(bst, target)
    t_avl = measure(avl, target)        # 같은 target을 avl에서도 측정

    print(f"{n:>6} | {t_bst:>9.2f}µs | {t_avl:>9.2f}µs")

print("\n=== 무작위 순서로 삽입 (BST도 그럭저럭 균형) ===")
print(f"{'n':>6} | {'BST 탐색':>12} | {'AVL 탐색':>12}")
print("-" * 40)
for n in [100, 500, 1000, 2000, 4000]:
    random.seed(42)
    random_values = random.sample(range(n * 10), n)   # 무작위 n개

    bst = build_tree(BST, random_values)
    avl = build_tree(AVLTree, random_values)

    target = random_values[0]        # 아무 값이나 (있는 값)
    t_bst = measure(bst, target)
    t_avl = measure(avl, target)

    print(f"{n:>6} | {t_bst:>9.2f}µs | {t_avl:>9.2f}µs")