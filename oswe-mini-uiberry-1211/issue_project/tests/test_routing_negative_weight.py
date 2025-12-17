import pytest
from pathlib import Path

from logistics.graph import Graph
from logistics import routing

FIXTURE_PATH = Path(__file__).resolve().parents[1] / "data" / "graph_negative_weight.json"


@pytest.fixture
def negative_graph():
    return Graph.from_json_file(str(FIXTURE_PATH))


def test_has_negative_weights_detected(negative_graph):
    assert routing.has_negative_weights(negative_graph) is True


def test_dijkstra_on_non_negative_graph():
    # Simple non-negative graph: A->B (5) and A->C (2), C->B (2) -> best A-C-B cost 4
    edges = [("A", "B", 5.0), ("A", "C", 2.0), ("C", "B", 2.0)]
    g = Graph.from_edge_list(edges)
    path, cost = routing.dijkstra_shortest_path(g, "A", "B")
    assert path == ["A", "C", "B"]
    assert cost == pytest.approx(4.0)


def test_bellman_ford_on_negative_graph(negative_graph):
    path, cost = routing.bellman_ford_shortest_path(negative_graph, "A", "B")
    assert path == ["A", "C", "D", "F", "B"]
    assert cost == pytest.approx(1.0)


def test_shortest_path_chooses_bellman_for_negative_graph(negative_graph):
    path, cost = routing.shortest_path(negative_graph, "A", "B")
    assert path == ["A", "C", "D", "F", "B"]
    assert cost == pytest.approx(1.0)


def test_shortest_path_chooses_dijkstra_for_positive_graph():
    edges = [("A", "B", 5.0), ("A", "C", 2.0), ("C", "B", 2.0)]
    g = Graph.from_edge_list(edges)
    path, cost = routing.shortest_path(g, "A", "B")
    assert path == ["A", "C", "B"]
    assert cost == pytest.approx(4.0)


def test_dijkstra_rejects_negative_graph(negative_graph):
    with pytest.raises(ValueError, match="negative-weight"):
        routing.dijkstra_shortest_path(negative_graph, "A", "B")
