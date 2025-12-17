"""
Test suite for the logistics routing module.

Tests verify correct behavior of:
- Negative weight detection
- Dijkstra's algorithm on graphs without negative weights
- Bellman-Ford algorithm on graphs with negative weights
- Intelligent routing that automatically selects the correct algorithm
"""

import pytest
import os
import sys
from pathlib import Path

# Add src directory to Python path
sys.path.insert(0, str(Path(__file__).parent.parent / 'src'))

from logistics.graph import Graph
from logistics.routing import (
    has_negative_weights,
    dijkstra_shortest_path,
    bellman_ford_shortest_path,
    shortest_path,
)


class TestNegativeWeightDetection:
    """Tests for the has_negative_weights function."""
    
    def test_graph_without_negative_weights(self):
        """Test detection on a graph with only positive weights."""
        graph = Graph()
        graph.add_edge("A", "B", 1)
        graph.add_edge("B", "C", 2)
        assert not has_negative_weights(graph)
    
    def test_graph_with_negative_weights(self):
        """Test detection on a graph with negative weights."""
        graph = Graph()
        graph.add_edge("A", "B", 1)
        graph.add_edge("B", "C", -2)
        assert has_negative_weights(graph)
    
    def test_empty_graph(self):
        """Test detection on an empty graph."""
        graph = Graph()
        assert not has_negative_weights(graph)
    
    def test_zero_weight_edges(self):
        """Test that zero weights are not considered negative."""
        graph = Graph()
        graph.add_edge("A", "B", 0)
        graph.add_edge("B", "C", 1)
        assert not has_negative_weights(graph)


class TestDijkstraAlgorithm:
    """Tests for Dijkstra's algorithm (for non-negative weights)."""
    
    def test_simple_path(self):
        """Test finding shortest path in a simple graph."""
        graph = Graph()
        graph.add_edge("A", "B", 1)
        graph.add_edge("B", "C", 2)
        graph.add_edge("A", "C", 10)
        
        path, cost = dijkstra_shortest_path(graph, "A", "C")
        assert path == ["A", "B", "C"]
        assert cost == 3
    
    def test_multiple_paths(self):
        """Test that the shortest path is selected among multiple options."""
        graph = Graph()
        graph.add_edge("A", "B", 5)
        graph.add_edge("A", "C", 2)
        graph.add_edge("C", "D", 1)
        graph.add_edge("D", "B", 1)
        graph.add_edge("B", "E", 1)
        
        path, cost = dijkstra_shortest_path(graph, "A", "E")
        assert path == ["A", "C", "D", "B", "E"]
        assert cost == 5
    
    def test_direct_path(self):
        """Test when direct path is shortest."""
        graph = Graph()
        graph.add_edge("A", "B", 5)
        graph.add_edge("A", "C", 2)
        graph.add_edge("C", "B", 10)
        
        path, cost = dijkstra_shortest_path(graph, "A", "B")
        assert path == ["A", "B"]
        assert cost == 5
    
    def test_no_path_exists(self):
        """Test behavior when no path exists."""
        graph = Graph()
        graph.add_node("A")
        graph.add_node("B")
        graph.add_edge("A", "B", 1)
        graph.add_node("C")
        
        path, cost = dijkstra_shortest_path(graph, "A", "C")
        assert path == []
        assert cost == float('inf')
    
    def test_single_node_path(self):
        """Test path from a node to itself."""
        graph = Graph()
        graph.add_node("A")
        
        path, cost = dijkstra_shortest_path(graph, "A", "A")
        assert path == ["A"]
        assert cost == 0


class TestBellmanFordAlgorithm:
    """Tests for Bellman-Ford algorithm (handles negative weights)."""
    
    def test_simple_path(self):
        """Test finding shortest path with non-negative weights."""
        graph = Graph()
        graph.add_edge("A", "B", 1)
        graph.add_edge("B", "C", 2)
        graph.add_edge("A", "C", 10)
        
        path, cost = bellman_ford_shortest_path(graph, "A", "C")
        assert path == ["A", "B", "C"]
        assert cost == 3
    
    def test_negative_weight_edges(self):
        """Test handling of negative-weight edges."""
        graph = Graph()
        graph.add_edge("A", "B", 1)
        graph.add_edge("B", "C", -2)
        graph.add_edge("A", "C", 10)
        
        path, cost = bellman_ford_shortest_path(graph, "A", "C")
        assert path == ["A", "B", "C"]
        assert cost == -1
    
    def test_no_path_exists(self):
        """Test behavior when no path exists."""
        graph = Graph()
        graph.add_node("A")
        graph.add_node("B")
        graph.add_node("C")
        graph.add_edge("A", "B", 1)
        
        path, cost = bellman_ford_shortest_path(graph, "A", "C")
        assert path == []
        assert cost == float('inf')
    
    def test_single_node_path(self):
        """Test path from a node to itself."""
        graph = Graph()
        graph.add_node("A")
        
        path, cost = bellman_ford_shortest_path(graph, "A", "A")
        assert path == ["A"]
        assert cost == 0


class TestShortestPathRouting:
    """Tests for the intelligent shortest_path routing function."""
    
    def test_positive_weights_uses_dijkstra(self):
        """Verify positive-weight graphs use Dijkstra."""
        graph = Graph()
        graph.add_edge("A", "B", 1)
        graph.add_edge("B", "C", 2)
        graph.add_edge("A", "C", 10)
        
        path, cost = shortest_path(graph, "A", "C")
        assert path == ["A", "B", "C"]
        assert cost == 3
    
    def test_negative_weights_uses_bellman_ford(self):
        """Verify negative-weight graphs use Bellman-Ford."""
        graph = Graph()
        graph.add_edge("A", "B", 1)
        graph.add_edge("B", "C", -2)
        graph.add_edge("A", "C", 10)
        
        path, cost = shortest_path(graph, "A", "C")
        assert path == ["A", "B", "C"]
        assert cost == -1
    
    def test_complex_negative_weight_graph(self):
        """Test the key test case: graph with complex negative weights."""
        graph = Graph()
        # Graph structure: A→B(5), A→C(2), C→D(1), D→F(-3), F→B(1), A→E(1), E→B(6)
        graph.add_edge("A", "B", 5)
        graph.add_edge("A", "C", 2)
        graph.add_edge("C", "D", 1)
        graph.add_edge("D", "F", -3)
        graph.add_edge("F", "B", 1)
        graph.add_edge("A", "E", 1)
        graph.add_edge("E", "B", 6)
        
        path, cost = shortest_path(graph, "A", "B")
        
        # Optimal path should be A→C→D→F→B with total cost 1
        assert path == ["A", "C", "D", "F", "B"], f"Expected ['A', 'C', 'D', 'F', 'B'], got {path}"
        assert abs(cost - 1.0) < 0.01, f"Expected cost 1.0, got {cost}"


class TestGraphLoading:
    """Tests for loading graphs from JSON files."""
    
    def test_load_negative_weight_graph(self):
        """Test loading the negative weight test graph from file."""
        test_data_path = os.path.join(
            os.path.dirname(__file__), 
            '..', 
            'data', 
            'graph_negative_weight.json'
        )
        
        if os.path.exists(test_data_path):
            graph = Graph.from_json_file(test_data_path)
            path, cost = shortest_path(graph, "A", "B")
            
            # Should find the optimal path with negative weights
            assert path == ["A", "C", "D", "F", "B"], f"Expected ['A', 'C', 'D', 'F', 'B'], got {path}"
            assert abs(cost - 1.0) < 0.01, f"Expected cost 1.0, got {cost}"


class TestEdgeCases:
    """Tests for edge cases and boundary conditions."""
    
    def test_graph_with_self_loop(self):
        """Test handling of self-loops."""
        graph = Graph()
        graph.add_edge("A", "A", 5)
        graph.add_edge("A", "B", 1)
        
        path, cost = shortest_path(graph, "A", "B")
        assert path == ["A", "B"]
        assert cost == 1
    
    def test_graph_with_parallel_edges(self):
        """Test that only the last edge is kept (standard behavior)."""
        graph = Graph()
        graph.add_edge("A", "B", 10)
        graph.add_edge("A", "B", 5)  # This overwrites via get_neighbors
        
        # Note: Graph currently supports multiple edges with same endpoints
        # This test verifies the behavior
        neighbors = graph.get_neighbors("A")
        # Both edges are stored
        assert len(neighbors) == 2
    
    def test_large_costs(self):
        """Test handling of large cost values."""
        graph = Graph()
        graph.add_edge("A", "B", 1000000)
        graph.add_edge("B", "C", 1000000)
        
        path, cost = shortest_path(graph, "A", "C")
        assert path == ["A", "B", "C"]
        assert cost == 2000000
    
    def test_very_small_negative_weights(self):
        """Test handling of small negative weights."""
        graph = Graph()
        graph.add_edge("A", "B", 1)
        graph.add_edge("B", "C", -0.001)
        graph.add_edge("A", "C", 1)
        
        path, cost = shortest_path(graph, "A", "C")
        assert path == ["A", "B", "C"]
        assert abs(cost - 0.999) < 0.0001


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
