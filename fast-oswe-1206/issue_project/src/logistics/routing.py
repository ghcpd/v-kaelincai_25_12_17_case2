from __future__ import annotations

import heapq
from typing import Dict, List, Tuple, Optional

from .graph import Graph


def has_negative_weights(graph: Graph) -> bool:
    """Return True if any edge in *graph* has a negative weight.

    This is a fast O(V + E) check which inspects the adjacency lists.
    """
    for u in graph.nodes:
        for _, w in graph.get_neighbors(u):
            if w < 0:
                return True
    return False


def _reconstruct_path(prev: Dict[str, Optional[str]], goal: str) -> List[str]:
    """Reconstruct the path from start to *goal* given the predecessor map.

    The caller guarantees that *goal* is reachable.
    """
    path: List[str] = []
    cur: Optional[str] = goal
    while cur is not None:
        path.append(cur)
        cur = prev[cur]
    path.reverse()
    return path


def dijkstra_shortest_path(graph: Graph, start: str, goal: str) -> Tuple[List[str], float]:
    """Dijkstra's algorithm (fixed version).

    - Uses a min-heap priority queue.
    - Marks a node as visited **when popped from the heap** (shortest path finalized).
    - Only when popped do we relax outgoing edges.

    Returns (path, cost) where `path` is the list of node ids from *start* to *goal*.
    If the goal is unreachable, returns ([], float('inf')).
    """
    if start not in graph or goal not in graph:
        return [], float('inf')

    # Min-heap of (cumulative cost, node)
    heap: List[Tuple[float, str]] = [(0.0, start)]
    # The best cost found so far for each node
    dist: Dict[str, float] = {start: 0.0}
    # Predecessor map for path reconstruction
    prev: Dict[str, Optional[str]] = {start: None}
    # Visited set: nodes whose shortest distance is finalized
    visited: set[str] = set()

    while heap:
        cost, node = heapq.heappop(heap)

        # Skip obsolete heap entries
        if node in visited:
            continue

        visited.add(node)

        if node == goal:
            return _reconstruct_path(prev, goal), cost

        for nei, w in graph.get_neighbors(node):
            if nei in visited:
                # Node already finalized; no need to consider relaxations
                continue
            new_cost = cost + w
            if nei not in dist or new_cost < dist[nei]:
                dist[nei] = new_cost
                prev[nei] = node
                heapq.heappush(heap, (new_cost, nei))

    return [], float('inf')


def bellman_ford_shortest_path(graph: Graph, start: str, goal: str) -> Tuple[List[str], float]:
    """Bellman-Ford algorithm for graphs that may contain negative weights.

    Returns (path, cost) or ([], float('inf')) if *goal* is unreachable.
    Detects negative-weight cycles reachable from the start and raises
    a ValueError in that case.
    """
    if start not in graph or goal not in graph:
        return [], float('inf')

    # Initialize distances
    dist: Dict[str, float] = {node: float('inf') for node in graph.nodes}
    prev: Dict[str, Optional[str]] = {node: None for node in graph.nodes}
    dist[start] = 0.0

    # Relax edges |V|-1 times
    for _ in range(len(graph.nodes) - 1):
        updated = False
        for u in graph.nodes:
            for v, w in graph.get_neighbors(u):
                if dist[u] + w < dist[v]:
                    dist[v] = dist[u] + w
                    prev[v] = u
                    updated = True
        if not updated:
            break

    # Check for negative cycles reachable from start
    for u in graph.nodes:
        for v, w in graph.get_neighbors(u):
            if dist[u] + w < dist[v]:
                # Negative cycle detected
                raise ValueError("Graph contains a negative-weight cycle reachable from the start node")

    if dist[goal] == float('inf'):
        return [], float('inf')

    return _reconstruct_path(prev, goal), dist[goal]


def shortest_path(graph: Graph, start: str, goal: str) -> Tuple[List[str], float]:
    """Choose the right algorithm based on presence of negative-weight edges.

    - If the graph has any negative-weight edges, use Bellman-Ford.
    - Otherwise, use Dijkstra.
    """
    try:
        if has_negative_weights(graph):
            return bellman_ford_shortest_path(graph, start, goal)
        else:
            return dijkstra_shortest_path(graph, start, goal)
    except ValueError:
        # Negative cycle detected: best effort is to report unreachable
        return [], float('inf')
