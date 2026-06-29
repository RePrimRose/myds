from myds import Graph


def test_bfs_shortest_distance():
    g = Graph()
    for a, b in [("A", "B"), ("B", "C"), ("C", "D"), ("A", "D")]:
        g.add_edge(a, b)
    # A→D는 직접 간선이 있으니 1, A→C는 B나 D 거쳐 2
    assert g.bfs_distance("A", "D") == 1
    assert g.bfs_distance("A", "C") == 2