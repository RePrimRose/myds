"""미로 최단 경로 — 큐를 활용한 BFS 응용.

격자(0=길, 1=벽)에서 시작점부터 목적지까지 최단 거리를 찾는다.
큐로 가까운 칸부터 파문처럼 퍼지므로, 목적지에 처음 닿은 거리가 곧 최단이다.
"""
from myds import CircularQueue


def bfs_maze(grid, start, goal):
    """grid에서 start부터 goal까지 최단 거리(칸 수)를 반환. 길 없으면 -1."""
    rows, cols = len(grid), len(grid[0])
    queue = CircularQueue()
    visited = set()
    queue.enqueue((start, 0))
    visited.add(start)

    while not queue.is_empty():
        (r, c), dist = queue.dequeue()
        if (r, c) == goal:
            return dist
        for dr, dc in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
            nr, nc = r + dr, c + dc
            if (0 <= nr < rows and 0 <= nc < cols
                    and grid[nr][nc] == 0
                    and (nr, nc) not in visited):
                visited.add((nr, nc))
                queue.enqueue(((nr, nc), dist + 1))
    return -1