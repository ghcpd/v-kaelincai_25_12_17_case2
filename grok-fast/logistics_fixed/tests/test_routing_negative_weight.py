import pytest
from pathlib import Path

from logistics.graph import Graph
from logistics.routing import has_negative_weights, dijkstra_shortest_path, bellman_ford_shortest_path, shortest_path

FIXTURE_PATH = Path(__file__).resolve().parents[1] / "data" / "graph_negative_weight.json"


@pytest.fixture
def graph():
    return Graph.from_json_file(str(FIXTURE_PATH))


def test_has_negative_weights_detects_negative(graph):
    """Test that has_negative_weights correctly detects negative weights."""
    assert has_negative_weights(graph) == True


def test_has_negative_weights_no_negative():
    """Test that has_negative_weights returns False for non-negative graphs."""
    g = Graph()
    g.add_edge("A", "B", 1)
    g.add_edge("B", "C", 2)
    assert has_negative_weights(g) == False


def test_dijkstra_works_on_non_negative_graph():
    """Test Dijkstra on a graph without negative weights."""
    g = Graph()
    g.add_edge("A", "B", 1)
    g.add_edge("A", "C", 2)
    g.add_edge("B", "D", 1)
    g.add_edge("C", "D", 3)
    path, cost = dijkstra_shortest_path(g, "A", "D")
    assert path == ["A", "B", "D"]
    assert cost == 2.0


def test_bellman_ford_handles_negative_weights(graph):
    """Test Bellman-Ford correctly finds optimal path with negative weights."""
    path, cost = bellman_ford_shortest_path(graph, "A", "B")
    assert path == ["A", "C", "D", "F", "B"]
    assert cost == pytest.approx(1.0)


def test_shortest_path_auto_selects_algorithm(graph):
    """Test that shortest_path automatically selects the correct algorithm."""
    path, cost = shortest_path(graph, "A", "B")
    assert path == ["A", "C", "D", "F", "B"]
    assert cost == pytest.approx(1.0)


def test_shortest_path_uses_dijkstra_when_no_negative():
    """Test that shortest_path uses Dijkstra for non-negative graphs."""
    g = Graph()
    g.add_edge("A", "B", 1)
    g.add_edge("A", "C", 2)
    g.add_edge("B", "D", 1)
    g.add_edge("C", "D", 3)
    path, cost = shortest_path(g, "A", "D")
    assert path == ["A", "B", "D"]
    assert cost == 2.0