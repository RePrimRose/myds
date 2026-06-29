"""해시 테이블(hash table) 구현. 체이닝으로 충돌 처리.

키를 hash() % capacity로 버킷에 매핑해 평균 O(1) 조회를 한다.
같은 버킷에 몰린 키들은 리스트에 체인으로 매단다.
적재율이 0.75를 넘으면 capacity를 2배로 늘리고 전체를 재배치한다.
"""


class HashTable:
    def __init__(self, capacity=8):
        self._capacity = capacity
        self._size = 0
        # 각 칸을 빈 리스트로 초기화 (체이닝용 버킷)
        self._buckets = [[] for _ in range(capacity)]

    def _index(self, key):
        # 키 → 칸 번호. hash()와 % 를 쓴다
        return hash(key) % self._capacity

    def put(self, key, value):
        idx = self._index(key)
        bucket = self._buckets[idx]
        for i in range(len(bucket)):
            if bucket[i][0] == key:
                bucket[i] = (key, value)
                return
        bucket.append((key, value))
        self._size += 1
        # ★ 추가: 적재율이 0.75를 넘으면 2배로 확장
        if self._size / self._capacity > 0.75:
            self._resize(self._capacity * 2)

    def _resize(self, new_capacity):
        # 1. 기존 버킷들을 따로 보관
        old_buckets = self._buckets
        # 2. 새 빈 버킷 배열로 교체하고 capacity 갱신
        self._buckets = [[] for _ in range(new_capacity)]
        self._capacity = new_capacity
        # 3. size는 0으로 리셋 (아래서 put하며 다시 셀 거니까)
        self._size = 0
        # 4. 기존 모든 쌍을 새 테이블에 다시 넣기
        #    바깥 루프: 각 버킷,  안쪽 루프: 버킷 안의 (key, value)
        for bucket in old_buckets:
            for key, value in bucket:
                # 여기서 무엇을 호출하면 "새 위치 계산 + 삽입"이 한 번에 될까?
                self.put(key, value)

    def get(self, key):
        idx = self._index(key)
        bucket = self._buckets[idx]
        # 버킷을 훑어서 key가 있으면 그 value를 반환
        for k, v in bucket:
            if k == key:
                return v
        # 없으면 KeyError
        raise KeyError(key)

    def __len__(self):
        return self._size
    
    def __setitem__(self, key, value):
        # ht[key] = value 문법 → put에 연결
        self.put(key, value)

    def __getitem__(self, key):
        # ht[key] 문법 → get에 연결
        return self.get(key)

    def __contains__(self, key):
        # key in ht 문법
        # 해당 버킷을 훑어서 key가 있으면 True, 없으면 False
        idx = self._index(key)
        for k, v in self._buckets[idx]:
            if k == key:
                return True
        return False

    def delete(self, key):
        idx = self._index(key)
        bucket = self._buckets[idx]
        # 버킷을 훑어서 key를 찾으면: 그 쌍을 제거하고 size 감소
        for i in range(len(bucket)):
            if bucket[i][0] == key:
                bucket.pop(i)      # 내장 list의 pop(i): i번째 제거
                self._size -= 1
                return
        # 끝까지 못 찾으면 (없는 키) → KeyError
        raise KeyError(key)

    def keys(self):
        # 모든 버킷을 돌며 key만 모아서 리스트로 반환
        result = []
        for bucket in self._buckets:
            for k, v in bucket:
                result.append(k)
        return result

    def items(self):
        # 모든 버킷을 돌며 (key, value) 쌍을 모아서 반환
        result = []
        for bucket in self._buckets:
            for k, v in bucket:
                result.append((k, v))
        return result