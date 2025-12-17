# Logistics Routing (Fixed Version)

## Overview
This Python module provides a robust logistics routing system that correctly handles graphs with negative-weight edges. It implements both Dijkstra's algorithm (for non-negative weights) and Bellman-Ford algorithm (for negative weights), automatically selecting the appropriate algorithm based on the graph properties.

## Fixed Issues
The original version had critical algorithmic flaws:
- Used Dijkstra's on graphs with negative weights (incorrect)
- Prematurely marked nodes as visited, preventing optimal path discovery
- No validation for negative weights

This fixed version:
- Detects negative weights and switches to Bellman-Ford when needed
- Correctly implements Dijkstra with proper visitation timing
- Provides an intelligent `shortest_path` function that auto-selects the best algorithm

## Scenario
**Graph (directed):**
- A→B (5)
- A→C (2)
- C→D (1)
- D→F (**-3**)
- F→B (1)
- A→E (1)
- E→B (6)

**Optimal path:** `A→C→D→F→B` with total cost **1**.

## Project Structure
```
src/logistics/          # Core code
  graph.py              # Graph loader & helper
  routing.py            # Fixed routing algorithms
tests/                  # Automated tests
  test_routing_negative_weight.py
data/                   # Sample graph data
  graph_negative_weight.json
README.md               # This file
requirements.txt        # Dependencies (pytest)
pytest.ini              # Pytest config (pythonpath=src)
```

## Quickstart (Windows PowerShell)
```powershell
python -m venv .venv; .\.venv\Scripts\activate; pip install -r requirements.txt; pytest
```

## Sample Usage
```python
from logistics.graph import Graph
from logistics.routing import shortest_path

graph = Graph.from_json_file("data/graph_negative_weight.json")
path, cost = shortest_path(graph, "A", "B")
print(path, cost)  # ['A', 'C', 'D', 'F', 'B'] 1.0
```

## API Reference
- `has_negative_weights(graph)`: Check if graph has negative edges
- `dijkstra_shortest_path(graph, start, goal)`: Dijkstra (non-negative only)
- `bellman_ford_shortest_path(graph, start, goal)`: Bellman-Ford (handles negatives)
- `shortest_path(graph, start, goal)`: Auto-selects algorithm

## Notes
- All tests pass with the fixed implementation
- Handles edge cases like unreachable nodes and negative cycles
- Production-ready for logistics routing applications