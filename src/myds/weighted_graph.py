"""가중치 그래프와 다익스트라 최단경로.

각 간선에 가중치(거리/비용)를 부여하고, 최소 힙(우선순위 큐)으로
'현재 누적 거리가 가장 짧은 노드'를 먼저 처리해 최단 거리를 구한다.
BFS와 뼈대는 같으나, 큐 대신 힙을 쓰는 것이 핵심 차이다.
"""
from myds import MinHeap


class WeightedGraph:
    """무방향 가중치 그래프. 이웃을 (노드, 가중치) 쌍으로 저장한다."""

    def __init__(self):
        self._adjacency = {}

    def add_node(self, node):
        if node not in self._adjacency:
            self._adjacency[node] = []

    def add_edge(self, a, b, weight):
        self.add_node(a)
        self.add_node(b)
        self._adjacency[a].append((b, weight))
        self._adjacency[b].append((a, weight))   # 무방향이라 양쪽

    def neighbors(self, node):
        """(이웃 노드, 간선 가중치) 쌍들의 리스트."""
        return self._adjacency[node]

    def dijkstra(self, start, goal):
        """start에서 goal까지 최단 거리. 도달 불가면 -1."""
        heap = MinHeap()
        heap.push((0, start))        # (누적거리, 노드)
        visited = set()

        while not heap.is_empty():
            dist, node = heap.pop()  # 누적거리가 가장 작은 노드를 꺼냄
            # 이미 확정된 노드면 건너뜀 (힙에 중복으로 들어갈 수 있어서)
            if node in visited:
                continue
            visited.add(node)
            # 목적지에 처음 도달 = 그게 최단 거리
            if node == goal:
                return dist
            # 이웃들의 거리를 갱신해 힙에 넣기
            for neighbor, weight in self.neighbors(node):
                if neighbor not in visited:
                    heap.push((dist + weight, neighbor))
        return -1
    
    def dijkstra_path(self, start, goal):
        """start에서 goal까지 (최단거리, 경로) 를 반환. 도달 불가면 (-1, None)."""
        heap = MinHeap()
        heap.push((0, start))
        distances = {start: 0}      # 각 노드까지 알려진 최단 거리
        parent = {start: None}      # 각 노드를 누구를 거쳐 도달했는지
        visited = set()

        while not heap.is_empty():
            dist, node = heap.pop()
            if node in visited:
                continue
            visited.add(node)

            if node == goal:
                # 경로 복원: goal에서 parent를 거꾸로 따라간다
                path = []
                current = goal
                while current is not None:
                    path.append(current)
                    current = parent[current]
                return dist, path[::-1]    # 뒤집어서 start→goal 순서로

            for neighbor, weight in self.neighbors(node):
                if neighbor in visited:
                    continue
                new_dist = dist + weight
                # 이 이웃까지 더 짧은 경로를 찾았으면 갱신
                if neighbor not in distances or new_dist < distances[neighbor]:
                    distances[neighbor] = new_dist
                    parent[neighbor] = node        # 이 이웃은 누구를 거쳐 왔나?
                    heap.push((new_dist, neighbor))
        return -1, None