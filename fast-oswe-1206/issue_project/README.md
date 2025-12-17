# Fixed Logistics Routing Project

This is a fixed version of the logistics routing project that originally used Dijkstra's algorithm on graphs with negative-weight edges (which is incorrect). The fixed implementation detects negative-weight edges and uses the Bellman-Ford algorithm when necessary while keeping a corrected Dijkstra implementation for non-negative graphs.

## Features
- Detect negative-weight edges and automatically select the appropriate algorithm.
- Correct Dijkstra implementation: nodes are marked visited only when popped from the priority queue (shortest path finalized).
- Bellman-Ford implementation that handles negative-weight edges.

## Project Structure
```
issue_project/
├── README.md                    # Project documentation
├── requirements.txt             # Dependencies
├── pytest.ini                   # pytest configuration
├── data/
│   └── graph_negative_weight.json  # Test data
├── src/
│   └── logistics/
│       ├── __init__.py
│       ├── graph.py            # Graph data structure
│       └── routing.py          # Routing algorithms
└── tests/
    └── test_routing_negative_weight.py  # Test cases
```

## Quickstart
```powershell
# Install dependencies
pip install -r requirements.txt

# Run tests
pytest -v

# Manual verification example
python -c "from logistics.graph import Graph; from logistics.routing import shortest_path; g = Graph.from_json_file('data/graph_negative_weight.json'); path, cost = shortest_path(g, 'A', 'B'); print(f'Path: {path}, Cost: {cost}'); assert path == ['A', 'C', 'D', 'F', 'B'] and abs(cost - 1.0) < 0.01, 'Test failed!'; print('✅ Verification passed!')"
```

## Notes
- This repo is intended for educational purposes to demonstrate the correct handling of negative edge weights in routing algorithms.
- The implementation avoids modifying the original (buggy) project.

