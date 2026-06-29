from myds import WeightedGraph


def test_dijkstra_finds_shorter_detour():
    g = WeightedGraph()
    g.add_edge("A", "B", 5)
    g.add_edge("B", "C", 2)
    g.add_edge("A", "C", 10)
    # A→C 직접은 10, A→B→C는 7. 더 짧은 7을 찾아야
    assert g.dijkstra("A", "C") == 7


def test_dijkstra_direct():
    g = WeightedGraph()
    g.add_edge("A", "B", 3)
    assert g.dijkstra("A", "B") == 3


def test_dijkstra_no_path():
    g = WeightedGraph()
    g.add_edge("A", "B", 1)
    g.add_node("Z")   # Z는 고립
    assert g.dijkstra("A", "Z") == -1

def test_path_simple():
    g = WeightedGraph()
    g.add_edge("A", "B", 3)
    dist, path = g.dijkstra_path("A", "B")
    assert dist == 3
    assert path == ["A", "B"]


def test_path_detour():
    g = WeightedGraph()
    g.add_edge("A", "B", 5)
    g.add_edge("B", "C", 2)
    g.add_edge("A", "C", 10)
    dist, path = g.dijkstra_path("A", "C")
    assert dist == 7
    assert path == ["A", "B", "C"]    # 직접(10)이 아니라 우회(7) 경로


def test_path_no_route():
    g = WeightedGraph()
    g.add_edge("A", "B", 1)
    g.add_node("Z")
    dist, path = g.dijkstra_path("A", "Z")
    assert dist == -1
    assert path is None