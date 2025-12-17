# Issue Project — Fixed Version

This is the fixed educational version of the logistics routing project.

What's fixed
- Added negative-weight detection (has_negative_weights).
- Implemented Bellman-Ford algorithm to handle negative-weight edges correctly.
- Fixed Dijkstra's premature-finalization bug (nodes marked visited only when popped from heap).
- Added an intelligent routing function shortest_path that selects Bellman-Ford when needed.

Usage

Install deps:

    pip install -r requirements.txt

Run tests:

    pytest -v

Manual verification

    python -c "from logistics.graph import Graph; from logistics.routing import shortest_path; g = Graph.from_json_file('data/graph_negative_weight.json'); path, cost = shortest_path(g, 'A', 'B'); print(f'Path: {path}, Cost: {cost}')"

License: Educational example.