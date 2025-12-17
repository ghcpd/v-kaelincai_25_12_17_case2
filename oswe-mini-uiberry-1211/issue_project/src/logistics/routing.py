from __future__ import annotations

from typing import Dict, List, Tuple, Optional
import heapq

from .graph import Graph


def has_negative_weights(graph: Graph) -> bool:
    """Return True if any edge in the graph has a negative weight.

    This is a quick precondition check used to decide whether Dijkstra is safe
    to run or whether a negative-weight-capable algorithm (Bellman-Ford)
    should be used instead.
    """
    for node in graph.nodes():
        for _, w in graph.neighbors(node).items():
            if w < 0:
                return True
    return False


def dijkstra_shortest_path(graph: Graph, start: str, goal: str) -> Tuple[List[str], float]:
    """Compute shortest path using Dijkstra's algorithm (fixed).

    Raises ValueError if the graph contains negative-weight edges because
    Dijkstra's algorithm requires non-negative weights.
    """
    if has_negative_weights(graph):
        raise ValueError("Graph contains negative-weight edge(s); Dijkstra cannot be used")

    dist: Dict[str, float] = {start: 0.0}
    prev: Dict[str, Optional[str]] = {start: None}

    heap: List[Tuple[float, str]] = [(0.0, start)]
    visited = set()

    while heap:
        cost, node = heapq.heappop(heap)

        # Skip stale entries (we may have pushed better distances earlier)
        if cost > dist.get(node, float("inf")):
            continue

        # Only mark node as visited when it's popped (finalized)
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
    """Compute shortest path using the Bellman-Ford algorithm.

    This algorithm handles negative-weight edges and detects negative-weight
    cycles (raises ValueError if a negative cycle is found on a reachable path).
    """
    # Initialize distances
    nodes = list(graph.nodes())
    dist: Dict[str, float] = {n: float("inf") for n in nodes}
    prev: Dict[str, Optional[str]] = {n: None for n in nodes}
    if start not in dist:
        raise ValueError(f"Start node {start} not in graph")
    dist[start] = 0.0

    # Build list of directed edges
    edges: List[Tuple[str, str, float]] = []
    for u in nodes:
        for v, w in graph.neighbors(u).items():
            edges.append((u, v, w))

    # Relax edges repeatedly (V-1) times
    for _ in range(max(0, len(nodes) - 1)):
        updated = False
        for u, v, w in edges:
            if dist[u] + w < dist[v]:
                dist[v] = dist[u] + w
                prev[v] = u
                updated = True
        if not updated:
            break

    # Check for negative-weight cycles
    for u, v, w in edges:
        if dist[u] + w < dist[v]:
            raise ValueError("Graph contains a negative-weight cycle")

    if dist.get(goal, float("inf")) == float("inf"):
        raise ValueError(f"No path found from {start} to {goal}")

    return _reconstruct_path(prev, goal), dist[goal]


def shortest_path(graph: Graph, start: str, goal: str) -> Tuple[List[str], float]:
    """Return the shortest path and cost between start and goal.

    Chooses Bellman-Ford automatically when negative weights are present,
    otherwise uses the (fixed) Dijkstra implementation for better performance.
    """
    if has_negative_weights(graph):
        return bellman_ford_shortest_path(graph, start, goal)
    return dijkstra_shortest_path(graph, start, goal)


def _reconstruct_path(prev: Dict[str, Optional[str]], goal: str) -> List[str]:
    path: List[str] = []
    node = goal
    while node is not None:
        path.append(node)
        node = prev.get(node)
    return list(reversed(path))
