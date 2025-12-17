from __future__ import annotations

from typing import Dict, List, Tuple, Optional
import heapq

from .graph import Graph


def has_negative_weights(graph: Graph) -> bool:
    """Return True if graph contains any negative-weight edge."""
    for u in graph.nodes():
        for v, w in graph.neighbors(u).items():
            if w < 0:
                return True
    return False


def dijkstra_shortest_path(graph: Graph, start: str, goal: str) -> Tuple[List[str], float]:
    """Dijkstra's algorithm for non-negative weighted graphs.

    Raises ValueError when graph contains negative-weight edges because Dijkstra
    cannot guarantee correctness in that case.
    """
    if has_negative_weights(graph):
        raise ValueError("Graph contains negative-weight edges; Dijkstra cannot be used")

    dist: Dict[str, float] = {start: 0.0}
    prev: Dict[str, Optional[str]] = {start: None}
    heap: List[Tuple[float, str]] = [(0.0, start)]
    visited = set()

    while heap:
        cost, node = heapq.heappop(heap)

        # Skip stale heap entries
        if cost > dist.get(node, float("inf")):
            continue

        # Only now mark node as finalized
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
    """Bellman-Ford algorithm for graphs that may contain negative-weight edges.

    Will raise ValueError if a negative-weight cycle is detected that is reachable
    from the start node.
    """
    nodes = list(graph.nodes())
    dist: Dict[str, float] = {n: float("inf") for n in nodes}
    prev: Dict[str, Optional[str]] = {n: None for n in nodes}
    dist[start] = 0.0

    # Relax edges |V|-1 times
    for _ in range(len(nodes) - 1):
        updated = False
        for u in nodes:
            if dist[u] == float("inf"):
                continue
            for v, w in graph.neighbors(u).items():
                if dist[u] + w < dist[v]:
                    dist[v] = dist[u] + w
                    prev[v] = u
                    updated = True
        if not updated:
            break

    # Check for negative-weight cycles reachable from start
    for u in nodes:
        if dist[u] == float("inf"):
            continue
        for v, w in graph.neighbors(u).items():
            if dist[u] + w < dist[v]:
                raise ValueError("Graph contains a negative-weight cycle reachable from start")

    if dist[goal] == float("inf"):
        raise ValueError(f"No path found from {start} to {goal}")

    return _reconstruct_path(prev, goal), dist[goal]


def shortest_path(graph: Graph, start: str, goal: str) -> Tuple[List[str], float]:
    """Selects appropriate algorithm based on presence of negative-weight edges.

    Uses Bellman-Ford when negative edges exist; otherwise uses Dijkstra for
    better performance.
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
