# Logistics Routing (Fixed Version)

This is the fixed version of the logistics routing example project that demonstrates robust shortest-path routing for graphs that may contain negative-weight edges.

## What was fixed

- The original project incorrectly used Dijkstra's algorithm on graphs with negative weights.
- Input validation was added to detect negative-weight edges with `has_negative_weights`.
- Dijkstra's implementation was fixed to avoid prematurely marking nodes as visited (nodes are now marked visited when popped from the heap).
- A Bellman-Ford implementation `bellman_ford_shortest_path` was added to correctly handle negative-weight edges.
- A convenience function `shortest_path` chooses Bellman-Ford when negative edges exist, otherwise it uses the (fixed) Dijkstra implementation.

## Files

- `src/logistics/graph.py` — Graph data structure and helpers
- `src/logistics/routing.py` — `dijkstra_shortest_path`, `bellman_ford_shortest_path`, `has_negative_weights`, `shortest_path`
- `tests/test_routing_negative_weight.py` — Tests validating behavior
- `data/graph_negative_weight.json` — Example graph used in tests

## Quickstart

Install dependencies and run tests:

```powershell
pip install -r requirements.txt
pytest -v
```

Manual verification example:

```powershell
python -c "from logistics.graph import Graph; from logistics.routing import shortest_path; g = Graph.from_json_file('data/graph_negative_weight.json'); path, cost = shortest_path(g, 'A', 'B'); print(f'Path: {path}, Cost: {cost}'); assert path == ['A', 'C', 'D', 'F', 'B'] and abs(cost - 1.0) < 0.01, 'Test failed!'; print('✅ Verification passed!')"
```

## Notes

- Bellman-Ford also detects negative cycles (it will raise `ValueError` if a negative-weight cycle reachable from the start node is present).
- This fixed project is intended for educational purposes and demonstrates correct algorithm selection and implementation.
