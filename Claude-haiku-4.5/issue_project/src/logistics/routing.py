"""
Shortest path routing algorithms for weighted directed graphs.

This module provides implementations of Dijkstra's algorithm (for non-negative weights)
and Bellman-Ford algorithm (for graphs with negative weights). It also provides an
intelligent routing function that automatically selects the appropriate algorithm.
"""

import heapq
from typing import Tuple, List, Dict, Optional, Set
from logistics.graph import Graph


def has_negative_weights(graph: Graph) -> bool:
    """
    Check if the graph contains any negative-weight edges.
    
    Args:
        graph: The graph to check
        
    Returns:
        True if any edge has negative weight, False otherwise
    """
    for _, _, weight in graph.get_all_edges():
        if weight < 0:
            return True
    return False


def dijkstra_shortest_path(
    graph: Graph, start: str, goal: str
) -> Tuple[List[str], float]:
    """
    Find the shortest path using Dijkstra's algorithm (fixed version).
    
    IMPORTANT: This is the FIXED version that correctly handles node visitation.
    Nodes are marked as visited when popped from the heap (when shortest path is
    finalized), NOT when first discovered. This prevents the bug where shorter
    paths cannot be found because nodes are prematurely marked as visited.
    
    This algorithm requires all edge weights to be non-negative.
    
    Args:
        graph: The graph to search
        start: Starting node
        goal: Destination node
        
    Returns:
        Tuple of (path, cost) where path is a list of nodes and cost is the total weight.
        If no path exists, returns ([], float('inf'))
    """
    if start not in graph.get_nodes() or goal not in graph.get_nodes():
        return ([], float('inf'))
    
    # Initialize distances and previous nodes
    distances: Dict[str, float] = {node: float('inf') for node in graph.get_nodes()}
    distances[start] = 0
    previous: Dict[str, Optional[str]] = {node: None for node in graph.get_nodes()}
    
    # Priority queue: (distance, node)
    heap: List[Tuple[float, str]] = [(0, start)]
    visited: Set[str] = set()
    
    while heap:
        current_distance, current_node = heapq.heappop(heap)
        
        # Skip if we've already processed this node
        # (may have multiple entries in heap)
        if current_node in visited:
            continue
        
        # Mark as visited ONLY when popping from heap (shortest path finalized)
        visited.add(current_node)
        
        # If we reached the goal, reconstruct and return the path
        if current_node == goal:
            path = []
            node = goal
            while node is not None:
                path.append(node)
                node = previous[node]
            return (path[::-1], current_distance)
        
        # Skip if this is not the best distance we've seen
        if current_distance > distances[current_node]:
            continue
        
        # Relax all neighbors
        for neighbor, weight in graph.get_neighbors(current_node):
            new_distance = current_distance + weight
            
            # If we found a shorter path to neighbor, update it
            if new_distance < distances[neighbor]:
                distances[neighbor] = new_distance
                previous[neighbor] = current_node
                heapq.heappush(heap, (new_distance, neighbor))
    
    # No path found
    return ([], float('inf'))


def bellman_ford_shortest_path(
    graph: Graph, start: str, goal: str
) -> Tuple[List[str], float]:
    """
    Find the shortest path using Bellman-Ford algorithm.
    
    This algorithm works with graphs containing negative-weight edges.
    Time complexity: O(VE) where V is number of nodes and E is number of edges.
    
    Args:
        graph: The graph to search
        start: Starting node
        goal: Destination node
        
    Returns:
        Tuple of (path, cost) where path is a list of nodes and cost is the total weight.
        If no path exists, returns ([], float('inf'))
    """
    if start not in graph.get_nodes() or goal not in graph.get_nodes():
        return ([], float('inf'))
    
    nodes = graph.get_nodes()
    edges = graph.get_all_edges()
    
    # Initialize distances and previous nodes
    distances: Dict[str, float] = {node: float('inf') for node in nodes}
    distances[start] = 0
    previous: Dict[str, Optional[str]] = {node: None for node in nodes}
    
    # Relax edges |V| - 1 times
    for _ in range(len(nodes) - 1):
        for from_node, to_node, weight in edges:
            if distances[from_node] != float('inf'):
                new_distance = distances[from_node] + weight
                if new_distance < distances[to_node]:
                    distances[to_node] = new_distance
                    previous[to_node] = from_node
    
    # Check for negative-weight cycles (optional but good for robustness)
    for from_node, to_node, weight in edges:
        if distances[from_node] != float('inf'):
            if distances[from_node] + weight < distances[to_node]:
                # Negative cycle detected
                # For this implementation, we'll just continue
                # In production, you might want to raise an exception
                pass
    
    # Reconstruct path if one exists
    if distances[goal] == float('inf'):
        return ([], float('inf'))
    
    path = []
    node = goal
    while node is not None:
        path.append(node)
        node = previous[node]
    
    return (path[::-1], distances[goal])


def shortest_path(graph: Graph, start: str, goal: str) -> Tuple[List[str], float]:
    """
    Find the shortest path, automatically selecting the appropriate algorithm.
    
    This intelligent routing function:
    - Detects if the graph contains negative-weight edges
    - Uses Bellman-Ford for graphs with negative weights
    - Uses Dijkstra's algorithm for graphs without negative weights (better performance)
    
    Args:
        graph: The graph to search
        start: Starting node
        goal: Destination node
        
    Returns:
        Tuple of (path, cost) where path is a list of nodes and cost is the total weight.
        If no path exists, returns ([], float('inf'))
    """
    if has_negative_weights(graph):
        return bellman_ford_shortest_path(graph, start, goal)
    else:
        return dijkstra_shortest_path(graph, start, goal)
