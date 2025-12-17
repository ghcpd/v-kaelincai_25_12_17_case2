import math

from logistics.graph import Graph
from logistics.routing import (
    bellman_ford_shortest_path,
    dijkstra_shortest_path,
    has_negative_weights,
    shortest_path,
)


def test_has_negative_weights_detected():
    g = Graph.from_json_file("data/graph_negative_weight.json")
    assert has_negative_weights(g) is True


def test_dijkstra_on_non_negative_graph():
    # Construct a graph with the same structure but no negative edges
    g = Graph()
    g.add_edge("A", "B", 5)
    g.add_edge("A", "C", 2)
    g.add_edge("C", "D", 1)
    g.add_edge("D", "F", 3)  # positive instead of -3
    g.add_edge("F", "B", 1)
    g.add_edge("A", "E", 1)
    g.add_edge("E", "B", 6)

    path, cost = dijkstra_shortest_path(g, "A", "B")
    assert path == ["A", "B"]
    assert math.isclose(cost, 5.0, rel_tol=1e-9)


def test_bellman_ford_on_negative_graph_returns_optimal_path():
    g = Graph.from_json_file("data/graph_negative_weight.json")
    path, cost = bellman_ford_shortest_path(g, "A", "B")
    assert path == ["A", "C", "D", "F", "B"]
    assert math.isclose(cost, 1.0, rel_tol=1e-9)


def test_shortest_path_auto_selects_and_returns_optimal():
    g = Graph.from_json_file("data/graph_negative_weight.json")
    path, cost = shortest_path(g, "A", "B")
    assert path == ["A", "C", "D", "F", "B"]
    assert math.isclose(cost, 1.0, rel_tol=1e-9)
