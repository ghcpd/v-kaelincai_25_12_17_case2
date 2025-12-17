from __future__ import annotations

import json
from typing import Dict, List, Tuple


class Graph:
    """Simple weighted directed graph.

    The graph stores a set of nodes and a mapping from nodes to a list of
    `(neighbor, weight)` pairs. Edge weights are floats.

    The class provides helpers for constructing from JSON and querying
    neighbors.
    """

    def __init__(self, nodes: List[str], edges: List[Tuple[str, str, float]]):
        self.nodes: List[str] = list(nodes)
        self._adj: Dict[str, List[Tuple[str, float]]] = {n: [] for n in nodes}
        for u, v, w in edges:
            if u not in self._adj:
                # allow edges from nodes not explicitly listed by creating them
                self._adj[u] = []
                self.nodes.append(u)
            if v not in self._adj:
                self._adj[v] = []
                self.nodes.append(v)
            self._adj[u].append((v, float(w)))

    @classmethod
    def from_json_file(cls, path: str) -> "Graph":
        """Create a :class:`Graph` from a JSON file.

        The JSON file should contain two top-level keys: `nodes` (a list of
        strings) and `edges` (a list of objects with keys `from`, `to`,
        `weight`).
        """
        with open(path, "r", encoding="utf-8") as fh:
            data = json.load(fh)

        nodes = data.get("nodes", [])
        edges = [
            (e["from"], e["to"], e.get("weight", 0.0))
            for e in data.get("edges", [])
        ]
        return cls(nodes, edges)

    def get_neighbors(self, node: str) -> List[Tuple[str, float]]:
        """Return a list of `(neighbor, weight)` pairs for *node*.

        Raises:
            KeyError: If *node* is not in the graph.
        """
        return list(self._adj[node])

    def __contains__(self, node: str) -> bool:
        return node in self._adj

    def __repr__(self) -> str:
        return f"Graph(nodes={self.nodes}, edges={sum(len(v) for v in self._adj.values())})"
