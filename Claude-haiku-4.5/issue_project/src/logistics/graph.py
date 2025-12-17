"""
Graph data structure for representing weighted directed graphs.

This module provides a Graph class that supports nodes and weighted edges,
useful for logistics routing and shortest path computations.
"""

import json
from typing import Dict, List, Tuple, Optional, Set


class Graph:
    """
    Represents a directed weighted graph using an adjacency list.
    
    Attributes:
        nodes: Set of all nodes in the graph
        edges: Dictionary mapping each node to a list of (neighbor, weight) tuples
    """
    
    def __init__(self):
        """Initialize an empty graph."""
        self.nodes: Set[str] = set()
        self.edges: Dict[str, List[Tuple[str, float]]] = {}
    
    def add_node(self, node: str) -> None:
        """
        Add a node to the graph.
        
        Args:
            node: The node identifier to add
        """
        if node not in self.nodes:
            self.nodes.add(node)
            self.edges[node] = []
    
    def add_edge(self, from_node: str, to_node: str, weight: float) -> None:
        """
        Add a weighted edge between two nodes.
        
        Args:
            from_node: Source node
            to_node: Destination node
            weight: Edge weight (can be negative)
        """
        self.add_node(from_node)
        self.add_node(to_node)
        self.edges[from_node].append((to_node, weight))
    
    def get_neighbors(self, node: str) -> List[Tuple[str, float]]:
        """
        Get all neighbors of a node with their edge weights.
        
        Args:
            node: The node to query
            
        Returns:
            List of (neighbor, weight) tuples
        """
        if node not in self.edges:
            return []
        return self.edges[node]
    
    def get_nodes(self) -> Set[str]:
        """
        Get all nodes in the graph.
        
        Returns:
            Set of node identifiers
        """
        return self.nodes.copy()
    
    def get_all_edges(self) -> List[Tuple[str, str, float]]:
        """
        Get all edges in the graph.
        
        Returns:
            List of (from_node, to_node, weight) tuples
        """
        edges = []
        for from_node, neighbors in self.edges.items():
            for to_node, weight in neighbors:
                edges.append((from_node, to_node, weight))
        return edges
    
    @staticmethod
    def from_json_file(filepath: str) -> 'Graph':
        """
        Load a graph from a JSON file.
        
        Expected JSON format:
        {
            "nodes": ["A", "B", "C", ...],
            "edges": [
                {"from": "A", "to": "B", "weight": 5},
                ...
            ]
        }
        
        Args:
            filepath: Path to the JSON file
            
        Returns:
            Graph object constructed from the JSON data
        """
        with open(filepath, 'r') as f:
            data = json.load(f)
        
        graph = Graph()
        
        # Add nodes
        for node in data.get('nodes', []):
            graph.add_node(node)
        
        # Add edges
        for edge in data.get('edges', []):
            graph.add_edge(edge['from'], edge['to'], edge['weight'])
        
        return graph
    
    def to_json_file(self, filepath: str) -> None:
        """
        Save the graph to a JSON file.
        
        Args:
            filepath: Path where the JSON file should be saved
        """
        data = {
            'nodes': sorted(list(self.nodes)),
            'edges': [
                {'from': from_node, 'to': to_node, 'weight': weight}
                for from_node, to_node, weight in self.get_all_edges()
            ]
        }
        with open(filepath, 'w') as f:
            json.dump(data, f, indent=2)
