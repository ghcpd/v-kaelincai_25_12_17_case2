from __future__ import annotations

from typing import Dict, List, Tuple, Optional
import heapq

from .graph import Graph


def has_negative_weights(graph: Graph) -> bool:
    """
    Check if the graph contains any negative-weight edges.
    
    Args:
        graph: The graph to check
        
    Returns:
        True if any edge has negative weight, False otherwise
    """
    for node in graph.nodes():
        for weight in graph.neighbors(node).values():
            if weight < 0:
                return True
    return False


def dijkstra_shortest_path(graph: Graph, start: str, goal: str) -> Tuple[List[str], float]:
    """
    Compute shortest path from start to goal using Dijkstra's algorithm.
    
    This implementation correctly marks nodes as visited only when their
    shortest path is finalized (when popped from the heap), allowing for
    proper relaxation of edges.
    
    Note: Assumes non-negative edge weights. Use Bellman-Ford for negative weights.
    
    Args:
        graph: The graph
        start: Starting node
        goal: Goal node
        
    Returns:
        Tuple of (path as list of nodes, total cost)
        
    Raises:
        ValueError: If no path exists
    """
    # Distances and predecessor tracking
    dist: Dict[str, float] = {start: 0.0}
    prev: Dict[str, Optional[str]] = {start: None}

    # Min-heap items: (cost, node)
    heap: List[Tuple[float, str]] = [(0.0, start)]
    visited = set()

    while heap:
        cost, node = heapq.heappop(heap)
        
        if node in visited:
            continue
        visited.add(node)
        
        if node == goal:
            return _reconstruct_path(prev, goal), cost

        for neighbor, weight in graph.neighbors(node).items():
            new_cost = cost + weight
            if new_cost < dist.get(neighbor, float("inf")):
                dist[neighbor] = new_cost
                prev[neighbor] = node
                heapq.heappush(heap, (new_cost, neighbor))

    raise ValueError(f"No path found from {start} to {goal}")


def bellman_ford_shortest_path(graph: Graph, start: str, goal: str) -> Tuple[List[str], float]:
    """
    Compute shortest path from start to goal using Bellman-Ford algorithm.
    
    Can handle negative-weight edges but not negative-weight cycles.
    
    Args:
        graph: The graph
        start: Starting node
        goal: Goal node
        
    Returns:
        Tuple of (path as list of nodes, total cost)
        
    Raises:
        ValueError: If no path exists or negative cycle detected
    """
    # Initialize distances
    dist: Dict[str, float] = {node: float("inf") for node in graph.nodes()}
    dist[start] = 0.0
    prev: Dict[str, Optional[str]] = {node: None for node in graph.nodes()}
    
    # Relax edges V-1 times
    nodes_list = list(graph.nodes())
    for _ in range(len(nodes_list) - 1):
        for source in graph.nodes():
            for target, weight in graph.neighbors(source).items():
                if dist[source] + weight < dist[target]:
                    dist[target] = dist[source] + weight
                    prev[target] = source
    
    # Check for negative cycles (optional)
    for source in graph.nodes():
        for target, weight in graph.neighbors(source).items():
            if dist[source] + weight < dist[target]:
                raise ValueError("Graph contains a negative-weight cycle")
    
    if dist[goal] == float("inf"):
        raise ValueError(f"No path found from {start} to {goal}")
    
    return _reconstruct_path(prev, goal), dist[goal]


def shortest_path(graph: Graph, start: str, goal: str) -> Tuple[List[str], float]:
    """
    Compute shortest path using the appropriate algorithm based on graph properties.
    
    Uses Dijkstra for graphs without negative weights (faster), Bellman-Ford otherwise.
    
    Args:
        graph: The graph
        start: Starting node
        goal: Goal node
        
    Returns:
        Tuple of (path as list of nodes, total cost)
    """
    if has_negative_weights(graph):
        return bellman_ford_shortest_path(graph, start, goal)
    else:
        return dijkstra_shortest_path(graph, start, goal)


def _reconstruct_path(prev: Dict[str, Optional[str]], goal: str) -> List[str]:
    path: List[str] = []
    node = goal
    while node is not None:
        path.append(node)
        node = prev.get(node)
    return list(reversed(path))