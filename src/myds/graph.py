"""그래프(graph) 구현. 인접 리스트 기반.

각 노드를 키로, 이웃 목록을 값으로 하는 dict로 연결 관계를 저장한다.
BFS(너비 우선)는 큐를 써서 가까운 노드부터 퍼지며, 최단 경로(간선 수)를 찾는다.
"""
from collections import deque
from myds.queue import CircularQueue


class Graph:
    """무방향 그래프. 인접 리스트로 저장한다."""

    def __init__(self):
        self._adjacency = {}

    def add_node(self, node):
        if node not in self._adjacency:
            self._adjacency[node] = []

    def add_edge(self, a, b):
        self.add_node(a)
        self.add_node(b)
        self._adjacency[a].append(b)
        self._adjacency[b].append(a)

    def neighbors(self, node):
        return self._adjacency[node]

    def nodes(self):
        return list(self._adjacency.keys())

    def bfs_distance(self, start, goal):
        queue = CircularQueue()
        visited = set()
        # 시작점을 (노드, 거리) 형태로 큐에 넣고 방문 표시
        queue.enqueue((start, 0))
        visited.add(start)

        while not queue.is_empty():
            node, dist = queue.dequeue()
            # 목적지 도달하면 거리 반환
            if node == goal:
                return dist
            # 이웃들을 보고, 아직 방문 안 한 이웃을 큐에 넣기
            for nb in self.neighbors(node):
                if nb not in visited:
                    visited.add(nb)
                    queue.enqueue((nb, dist + 1))
        # 큐가 다 비도록 목적지 못 찾음 = 연결 안 됨
        return -1