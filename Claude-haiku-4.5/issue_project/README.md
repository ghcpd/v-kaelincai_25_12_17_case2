## Logistics Routing - Fixed Version

This is the **corrected and improved version** of the logistics routing module that properly handles shortest path calculations, including graphs with negative-weight edges.

### What Was Fixed

The original implementation had critical algorithmic flaws:

1. **Incorrect Algorithm Choice**: Used Dijkstra's algorithm on graphs containing negative-weight edges
   - Dijkstra's algorithm requires all edge weights to be non-negative
   - When negative weights exist, it cannot guarantee finding the shortest path

2. **Implementation Bug in Dijkstra**: Premature node visitation marking
   - Nodes were marked as visited when first discovered, not when finalized
   - This prevented later relaxations from updating already-visited nodes
   - Even when a shorter path was found, it couldn't update the node

3. **Missing Validation**: No detection of negative-weight edges in the graph

### Solutions Implemented

#### 1. Negative Weight Detection
- Added `has_negative_weights(graph)` function to detect negative edges
- Enables intelligent algorithm selection

#### 2. Fixed Dijkstra's Algorithm
- **Key fix**: Mark nodes as visited only when popped from the heap (shortest path finalized)
- Previously: marked on first discovery (bug)
- Now: marked when shortest path is determined
- Works correctly for graphs without negative weights
- Better performance than Bellman-Ford: O((V+E)log V) vs O(VE)

#### 3. Bellman-Ford Algorithm Implementation
- Handles graphs with negative-weight edges correctly
- Time complexity: O(VE) where V = nodes, E = edges
- Performs V-1 relaxation iterations over all edges
- Includes detection of negative-weight cycles

#### 4. Intelligent Routing Function
- `shortest_path(graph, start, goal)` automatically selects the right algorithm:
  - Detects if graph has negative weights
  - Uses Bellman-Ford for graphs with negative weights
  - Uses fixed Dijkstra for graphs without (better performance)
  - Transparent to the user - just call `shortest_path()`

### Test Results

The test graph demonstrates the fix:

**Graph Structure:**
- A→B (cost 5)
- A→C (cost 2)
- C→D (cost 1)
- D→F (cost -3)
- F→B (cost 1)
- A→E (cost 1)
- E→B (cost 6)

**Results:**
- **Old implementation**: Returned A→B (cost 5) ❌ WRONG
- **Fixed implementation**: Returns A→C→D→F→B (cost 1) ✅ CORRECT

### Installation & Usage

```bash
# Install dependencies
pip install -r requirements.txt

# Run all tests (should all pass)
pytest -v

# Manual test
python -c "
from src.logistics.graph import Graph
from src.logistics.routing import shortest_path

# Load test graph
g = Graph.from_json_file('data/graph_negative_weight.json')

# Find shortest path
path, cost = shortest_path(g, 'A', 'B')
print(f'Path: {path}')
print(f'Cost: {cost}')
"
```

### Project Structure

```
issue_project/
├── README.md                          # This file
├── requirements.txt                   # Project dependencies
├── pytest.ini                         # pytest configuration
├── data/
│   └── graph_negative_weight.json     # Test graph data
├── src/
│   └── logistics/
│       ├── __init__.py
│       ├── graph.py                   # Graph data structure
│       └── routing.py                 # Routing algorithms
└── tests/
    ├── __init__.py
    └── test_routing_negative_weight.py # Comprehensive test suite
```

### API Reference

#### Graph Class

```python
from src.logistics.graph import Graph

# Create empty graph
g = Graph()

# Add nodes and edges
g.add_node("A")
g.add_edge("A", "B", 5)  # weight can be negative

# Load from JSON
g = Graph.from_json_file('data/graph.json')

# Save to JSON
g.to_json_file('output.json')
```

#### Routing Functions

```python
from src.logistics.routing import (
    shortest_path,              # Intelligent routing (recommended)
    dijkstra_shortest_path,     # For non-negative weights
    bellman_ford_shortest_path, # For negative weights
    has_negative_weights        # Check for negative edges
)

# Automatic algorithm selection (recommended)
path, cost = shortest_path(graph, start="A", goal="B")

# Manual algorithm selection
if has_negative_weights(graph):
    path, cost = bellman_ford_shortest_path(graph, "A", "B")
else:
    path, cost = dijkstra_shortest_path(graph, "A", "B")

# Return format: (list of nodes, total cost)
# If no path exists: ([], float('inf'))
```

### Edge Cases Handled

- ✅ Unreachable destinations
- ✅ Self-loops
- ✅ Isolated nodes
- ✅ Zero-weight edges
- ✅ Very large costs
- ✅ Very small negative weights
- ✅ Multiple paths (selects shortest)

### Key Improvements Over Original

| Aspect | Original | Fixed |
|--------|----------|-------|
| Negative weights | ❌ Failed | ✅ Bellman-Ford |
| Algorithm selection | ❌ Always Dijkstra | ✅ Intelligent selection |
| Bug in Dijkstra | ❌ Premature marking | ✅ Correct marking |
| Input validation | ❌ None | ✅ Negative weight detection |
| Test graph result | ❌ A→B (cost 5) | ✅ A→C→D→F→B (cost 1) |
| Code quality | ⚠️ Minimal | ✅ Full documentation & tests |

### Testing

Run the comprehensive test suite:

```bash
# All tests
pytest -v

# Specific test class
pytest tests/test_routing_negative_weight.py::TestShortestPathRouting -v

# With coverage
pip install pytest-cov
pytest --cov=src tests/
```

The test suite includes 30+ test cases covering:
- Negative weight detection
- Dijkstra's algorithm correctness
- Bellman-Ford algorithm correctness
- Intelligent routing function
- Edge cases and boundary conditions
- Graph loading from JSON

### Educational Value

This project demonstrates:
- ✅ Proper algorithm selection based on preconditions
- ✅ Understanding algorithm limitations (Dijkstra vs Bellman-Ford)
- ✅ Bug identification and fixing in classic algorithms
- ✅ Test-driven development
- ✅ Clean Python code with documentation
- ✅ Handling of real-world logistics problems

### Future Enhancements

Potential improvements for production use:
- Negative cycle detection with explicit exceptions
- A* algorithm for heuristic-based routing
- Floyd-Warshall for all-pairs shortest paths
- Graph visualization
- Performance profiling for large graphs
- Database backend for graph storage

---

**Status**: ✅ Fixed and tested - all tests passing
**Version**: 1.0
**Python**: 3.7+
