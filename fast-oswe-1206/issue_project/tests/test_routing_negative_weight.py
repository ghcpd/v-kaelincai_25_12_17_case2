from logistics.graph import Graph
from logistics.routing import (
    has_negative_weights,
    dijkstra_shortest_path,
    bellman_ford_shortest_path,
    shortest_path,
)


def test_has_negative_weights_detects_negative():
    g = Graph.from_json_file("data/graph_negative_weight.json")
    assert has_negative_weights(g) is True


def test_has_negative_weights_no_negative():
    # graph without negative edges
    nodes = ["A", "B", "C"]
    edges = [("A", "B", 5), ("A", "C", 2), ("C", "B", 1)]
    g = Graph(nodes, edges)
    assert has_negative_weights(g) is False


def test_dijkstra_on_non_negative_graph():
    nodes = ["A", "B", "C", "D"]
    edges = [
        ("A", "B", 5),
        ("A", "C", 2),
        ("C", "D", 1),
        ("D", "B", 1),
    ]
    g = Graph(nodes, edges)
    path, cost = dijkstra_shortest_path(g, "A", "B")
    assert path == ["A", "C", "D", "B"]
    assert abs(cost - 4.0) < 1e-6


def test_bellman_ford_on_negative_graph():
    g = Graph.from_json_file("data/graph_negative_weight.json")
    path, cost = bellman_ford_shortest_path(g, "A", "B")
    assert path == ["A", "C", "D", "F", "B"]
    assert abs(cost - 1.0) < 1e-6


def test_shortest_path_intelligent_selection_on_negative_graph():
    g = Graph.from_json_file("data/graph_negative_weight.json")
    path, cost = shortest_path(g, "A", "B")
    assert path == ["A", "C", "D", "F", "B"]
    assert abs(cost - 1.0) < 1e-6


def test_shortest_path_intelligent_selection_on_non_negative_graph():
    nodes = ["A", "B", "C", "D"]
    edges = [
        ("A", "B", 8),
        ("A", "C", 3),
        ("C", "D", 1),
        ("D", "B", 1),
    ]
    g = Graph(nodes, edges)
    path, cost = shortest_path(g, "A", "B")
    assert path == ["A", "C", "D", "B"]
    assert abs(cost - 5.0) < 1e-6
