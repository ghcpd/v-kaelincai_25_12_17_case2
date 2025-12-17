# Logistics Routing — Fixed Version

## Overview
This is a fixed version of the small logistics routing example. The original project intentionally used Dijkstra's algorithm on a graph that contained a negative-weight edge which produced incorrect (suboptimal) paths.

This repository contains the corrected implementation:
- Negative-weight detection (has_negative_weights)
- Fixed Dijkstra implementation (nodes are finalized when popped from the heap)
- Bellman-Ford implementation for graphs with negative weights
- An intelligent shortest_path() helper that chooses the right algorithm

For the sample graph (see data/graph_negative_weight.json) the optimal
path A -> C -> D -> F -> B with cost 1.0 is returned by the fixed code.

## What was fixed
- Dijkstra now rejects graphs with negative-weight edges and no longer
  marks nodes as visited prematurely.
- Bellman-Ford was added to correctly handle negative weights and to
  detect negative-weight cycles.
- Tests updated to validate algorithm selection and correctness.

## Quickstart (Windows PowerShell)
```powershell
python -m venv .venv; .\.venv\Scripts\activate; pip install -r requirements.txt; pytest -q
```

## Usage example
```python
from logistics.graph import Graph
from logistics.routing import shortest_path

g = Graph.from_json_file('data/graph_negative_weight.json')
path, cost = shortest_path(g, 'A', 'B')
print(f'Path: {path}, Cost: {cost}')  # -> ['A', 'C', 'D', 'F', 'B'], 1.0
```

## Project layout
```
issue_project/
├── README.md
├── requirements.txt
├── pytest.ini
├── data/
│   └── graph_negative_weight.json
├── src/
│   └── logistics/
│       ├── __init__.py
│       ├── graph.py
│       └── routing.py
└── tests/
    └── test_routing_negative_weight.py
```

## Notes
- The fixed project is intentionally provided as a separate copy so the
  original buggy implementation can be used for teaching or comparison.

