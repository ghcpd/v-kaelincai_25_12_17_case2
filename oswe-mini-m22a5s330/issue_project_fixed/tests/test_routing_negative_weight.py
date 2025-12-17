import pytest
from pathlib import Path

from logistics.graph import Graph
from logistics.routing import (
    has_negative_weights,
    dijkstra_shortest_path,
    bellman_ford_shortest_path,
    shortest_path,
)

FIXTURE_PATH = Path(__file__).resolve().parents[1] / "data" / "graph_negative_weight.json"


@pytest.fixture
def negative_graph():
    return Graph.from_json_file(str(FIXTURE_PATH))


def test_has_negative_weights_detects(negative_graph):
    assert has_negative_weights(negative_graph) is True


def test_dijkstra_rejects_negative_weights(negative_graph):
    with pytest.raises(ValueError, match="negative"):
        dijkstra_shortest_path(negative_graph, "A", "B")


def test_dijkstra_on_non_negative_graph():
    # Simple non-negative graph
    edges = [
        ("A", "B", 5.0),
        ("A", "C", 2.0),
        ("C", "D", 1.0),
        ("D", "B", 2.0),
        ("A", "E", 1.0),
        ("E", "B", 6.0),
    ]
    g = Graph.from_edge_list(edges)
    path, cost = dijkstra_shortest_path(g, "A", "B")
    # Multiple shortest paths of equal cost exist; ensure returned path is valid and cost is correct
    assert cost == pytest.approx(5.0)
    assert path[0] == "A" and path[-1] == "B"
    total = 0.0
    for u, v in zip(path, path[1:]):
        assert v in g.neighbors(u)
        total += g.neighbors(u)[v]
    assert total == pytest.approx(cost)


def test_bellman_ford_handles_negative_graph(negative_graph):
    path, cost = bellman_ford_shortest_path(negative_graph, "A", "B")
    assert path == ["A", "C", "D", "F", "B"]
    assert cost == pytest.approx(1.0)


def test_shortest_path_auto_selects(negative_graph):
    path, cost = shortest_path(negative_graph, "A", "B")
    assert path == ["A", "C", "D", "F", "B"]
    assert cost == pytest.approx(1.0)
