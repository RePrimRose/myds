"""동적 배열 선형 탐색(O(n)) vs 해시 테이블 조회(O(1)) 성능 비교."""
import time
from myds import DynamicArray, HashTable


def measure(ds, op_fn, repeats=1000):
    """ds에 대해 op_fn을 repeats번 반복 실행하고, 1회당 평균 시간(µs)을 반환."""
    start = time.perf_counter()           # 측정 시작 시각
    for _ in range(repeats):
        op_fn(ds)                          # 재고 싶은 동작만 반복
    elapsed = time.perf_counter() - start  # 걸린 총 시간
    return elapsed / repeats * 1e6         # 총시간 ÷ 횟수 = 1회 평균, ×1e6 = 마이크로초

def make_array(n):
    """0부터 n-1까지 담은 동적 배열을 만든다."""
    arr = DynamicArray()
    for i in range(n):
        arr.append(i)
    return arr


def make_hash(n):
    """0부터 n-1까지 담은 해시 테이블을 만든다."""
    ht = HashTable()
    for i in range(n):
        ht[i] = i        # __setitem__ 으로 넣기
    return ht           # 만든 해시 테이블을 돌려줘야겠죠?

print(f"{'n':>8} | {'동적배열 contains':>18} | {'해시 contains':>14}")
print("-" * 50)

for n in [100, 500, 1000, 5000, 10000, 50000]:
    # 1. 크기 n짜리 두 자료구조를 준비
    arr = make_array(n)
    ht = make_hash(n)

    # 2. 각각에 대해 "없는 값(-1) 찾기"를 측정
    #    동적 배열: contains 메서드를 부르는 함수를 넘긴다
    t_arr = measure(arr, lambda ds: ds.contains(-1))
    #    해시 테이블: in 연산자(__contains__)를 쓰는 함수를 넘긴다
    t_hash = measure(ht, lambda ds: -1 in ds)

    # 3. 표로 출력
    print(f"{n:>8} | {t_arr:>15.2f}µs | {t_hash:>11.3f}µs")