from __future__ import annotations

import heapq
from typing import Dict, List, Optional, Tuple

from .graph import Edge, Graph, Node


def has_negative_weights(graph: Graph) -> bool:
    """Return True if any edge in the graph has a negative weight."""
    for _u, _v, w in graph.edges():
        if w < 0:
            return True
    return False


def _reconstruct_path(prev: Dict[Node, Node], start: Node, goal: Node) -> List[Node]:
    path: List[Node] = []
    node: Optional[Node] = goal
    while node is not None:
        path.append(node)
        if node == start:
            break
        node = prev.get(node)
    path.reverse()
    if not path or path[0] != start:
        return []
    return path


def dijkstra_shortest_path(graph: Graph, start: Node, goal: Node) -> Tuple[List[Node], float]:
    """Compute shortest path using Dijkstra's algorithm (for non-negative weights).

    This implementation fixes the premature visitation bug by marking nodes as
    visited only when they are popped from the priority queue (i.e., when their
    shortest distance is finalized).
    """
    import math

    dist: Dict[Node, float] = {n: math.inf for n in graph.nodes()}
    prev: Dict[Node, Node] = {}
    dist[start] = 0.0

    visited: set = set()
    heap: List[Tuple[float, Node]] = [(0.0, start)]

    while heap:
        cost, node = heapq.heappop(heap)
        # Skip outdated heap entries
        if node in visited:
            continue
        visited.add(node)

        if node == goal:
            return _reconstruct_path(prev, start, goal), cost

        for nbr, w in graph.neighbors(node):
            if nbr in visited:
                # Even if visited, we don't allow updating it as its final distance
                # has already been determined when popped from the heap
                continue
            new_cost = cost + w
            if new_cost < dist.get(nbr, float('inf')):
                dist[nbr] = new_cost
                prev[nbr] = node
                heapq.heappush(heap, (new_cost, nbr))

    # goal not reachable
    return ([], float('inf'))


def bellman_ford_shortest_path(graph: Graph, start: Node, goal: Node) -> Tuple[List[Node], float]:
    """Compute shortest path using Bellman-Ford algorithm.

    Raises:
        ValueError: If a negative-weight cycle is detected reachable from the start.
    """
    import math

    nodes = graph.nodes()
    dist: Dict[Node, float] = {n: math.inf for n in nodes}
    prev: Dict[Node, Node] = {}
    dist[start] = 0.0

    # Relax edges V-1 times
    for _ in range(max(0, len(nodes) - 1)):
        updated = False
        for u, v, w in graph.edges():
            if dist[u] != math.inf and dist[u] + w < dist[v]:
                dist[v] = dist[u] + w
                prev[v] = u
                updated = True
        if not updated:
            break

    # Check for negative-weight cycles reachable from start
    for u, v, w in graph.edges():
        if dist[u] != math.inf and dist[u] + w < dist[v]:
            raise ValueError("Graph contains a negative-weight cycle")

    if dist.get(goal, float('inf')) == float('inf'):
        return ([], float('inf'))

    return _reconstruct_path(prev, start, goal), dist[goal]


def shortest_path(graph: Graph, start: Node, goal: Node) -> Tuple[List[Node], float]:
    """Return shortest path choosing Bellman-Ford if negative weights exist, else Dijkstra."""
    if has_negative_weights(graph):
        return bellman_ford_shortest_path(graph, start, goal)
    else:
        return dijkstra_shortest_path(graph, start, goal)
