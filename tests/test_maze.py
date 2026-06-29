from myds.applications.maze import bfs_maze


def test_simple_maze():
    grid = [
        [0, 0, 0],
        [1, 1, 0],
        [0, 0, 0],
    ]
    # (0,0)에서 (2,0)까지: 오른쪽으로 돌아가야 함
    assert bfs_maze(grid, (0, 0), (2, 0)) == 6


def test_no_path():
    grid = [
        [0, 1, 0],
        [1, 1, 0],
        [0, 1, 0],
    ]
    # (0,0)이 벽으로 완전히 막힘
    assert bfs_maze(grid, (0, 0), (2, 0)) == -1


def test_start_is_goal():
    grid = [[0, 0], [0, 0]]
    assert bfs_maze(grid, (0, 0), (0, 0)) == 0