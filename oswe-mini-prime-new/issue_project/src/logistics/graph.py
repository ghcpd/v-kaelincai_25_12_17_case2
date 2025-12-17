from __future__ import annotations

import json
from typing import Dict, List, Tuple

Node = str
Edge = Tuple[Node, Node, float]


class Graph:
    """Simple directed weighted graph representation.

    Attributes:
        adjacency: Dict[Node, List[Tuple[Node, float]]]
    """

    def __init__(self) -> None:
        self.adjacency: Dict[Node, List[Tuple[Node, float]]] = {}

    def add_node(self, node: Node) -> None:
        if node not in self.adjacency:
            self.adjacency[node] = []

    def add_edge(self, u: Node, v: Node, weight: float) -> None:
        self.add_node(u)
        self.add_node(v)
        self.adjacency[u].append((v, float(weight)))

    def neighbors(self, node: Node) -> List[Tuple[Node, float]]:
        return list(self.adjacency.get(node, []))

    def nodes(self) -> List[Node]:
        return list(self.adjacency.keys())

    def edges(self) -> List[Edge]:
        result: List[Edge] = []
        for u, nbrs in self.adjacency.items():
            for v, w in nbrs:
                result.append((u, v, w))
        return result

    @staticmethod
    def from_json_file(path: str) -> "Graph":
        """Load a graph from a JSON file with shape {"nodes": [...], "edges": [[u,v,weight], ...]}"""
        g = Graph()
        with open(path, "r", encoding="utf-8") as fh:
            data = json.load(fh)
        for n in data.get("nodes", []):
            g.add_node(n)
        for u, v, w in data.get("edges", []):
            g.add_edge(u, v, w)
        return g
