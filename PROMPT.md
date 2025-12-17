## Task Overview

You need to create a fixed version of a logistics routing project. The current project has a known algorithmic flaw: it uses Dijkstra's algorithm on a graph containing negative-weight edges, which leads to returning suboptimal paths.

**Important Note**: The fixed version should be created as a completely new project in a separate directory, not by modifying the existing project files in place. This ensures the original problematic version is preserved for comparison and educational purposes.

## Project Background

This is a Python logistics routing module that computes shortest paths between two nodes in a graph. The project uses Dijkstra's algorithm implementation but has the following critical issues:

### Current Issues

1. **Incorrect Algorithm Choice**: Using Dijkstra's algorithm on a graph with negative-weight edges
   - Dijkstra's algorithm requires all edge weights to be non-negative
   - When the graph contains negative-weight edges, Dijkstra cannot guarantee finding the shortest path

2. **Implementation Bugs**:
   - Missing input validation: No detection of negative-weight edges in the graph
   - Premature node visitation marking: Nodes are marked as visited when discovered (not when their shortest path is finalized)
   - This prevents later relaxations from updating already-visited nodes, even if a shorter path is found

3. **Test Scenario**:
   - Graph structure: A→B(5), A→C(2), C→D(1), D→F(-3), F→B(1), A→E(1), E→B(6)
   - Optimal path should be: A→C→D→F→B, total cost 1
   - Current implementation returns: A→B, cost 5 (incorrect result)

## Fix Requirements

Please create a complete fixed version of the project with the following requirements:

### 1. Project Structure

Maintain the original project structure:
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

### 2. Core Fix Content

**Implement the following fixes in `routing.py`:**

#### Implement Dual-Algorithm Support
- Add a negative weight detection function `has_negative_weights(graph)`
- Keep the Dijkstra algorithm but fix the premature visitation bug:
  - Mark nodes as visited when popped from the heap (shortest path finalized)
  - Not when first discovered
- Implement Bellman-Ford algorithm `bellman_ford_shortest_path(graph, start, goal)`
- Create an intelligent routing function `shortest_path(graph, start, goal)`:
  - Detect if there are negative-weight edges
  - If yes, use Bellman-Ford
  - If no, use fixed Dijkstra (better performance)

### 3. Test Case Fixes

Update `test_routing_negative_weight.py`:

- Test `has_negative_weights` function correctly detects negative weights
- Test Dijkstra works correctly on graphs without negative weights
- Test Bellman-Ford returns the correct path on graphs with negative weights
- Test the intelligent routing function `shortest_path` automatically selects the correct algorithm and returns the optimal path
- Verify optimal path is `["A", "C", "D", "F", "B"]` with cost `1.0`

### 4. Documentation Updates

Update `README.md`:
- Indicate this is the fixed version
- Explain what problems were fixed
- Explain the system now supports negative-weight edges
- Provide usage examples
- Update quickstart commands to ensure tests pass

### 5. Code Quality Requirements

- Maintain type annotations (using `typing` module)
- Add clear function docstrings
- Code should follow Python coding standards
- All tests must pass with `pytest`

### 6. Algorithm Implementation Reference

**Fixed Dijkstra (Key Points):**
```python
# Correct approach: mark as visited only when popping from heap
while heap:
    cost, node = heapq.heappop(heap)
    
    if node in visited:  # Skip duplicate heap entries
        continue
    visited.add(node)  # Only now mark as visited
    
    if node == goal:
        return reconstruct_path(prev, goal), cost
    
    # Relax neighbor edges...
```

**Bellman-Ford Algorithm Key Points:**
- Perform V-1 relaxation iterations over all edges (V = number of nodes)
- Can handle negative-weight edges
- Can detect negative-weight cycles (optional enhancement)
- Time complexity O(VE) vs Dijkstra's O((V+E)logV)

## Expected Output

Generate a complete, ready-to-run project that meets the following criteria:

1. ✅ All tests pass: `pytest` should pass completely
2. ✅ Correctly handles negative-weight edges
3. ✅ For the test graph, returns optimal path A→C→D→F→B (cost 1)
4. ✅ Clean code with good documentation
5. ✅ Maintains original project structure

## Verification Method

The fixed project should pass the following verification:

```powershell
# Install dependencies
pip install -r requirements.txt

# Run tests (should all pass)
pytest -v

# Manual verification
python -c "from logistics.graph import Graph; from logistics.routing import shortest_path; g = Graph.from_json_file('data/graph_negative_weight.json'); path, cost = shortest_path(g, 'A', 'B'); print(f'Path: {path}, Cost: {cost}'); assert path == ['A', 'C', 'D', 'F', 'B'] and abs(cost - 1.0) < 0.01, 'Test failed!'; print('✅ Verification passed!')"
```

## Additional Notes

- This is an educational project; the original version intentionally contains bugs to demonstrate common algorithmic errors
- The fixed version should demonstrate proper understanding of algorithm preconditions
- This will serve as a foundation for a production-grade routing library
- Pay attention to edge cases: isolated nodes, unreachable destinations, self-loops, etc.

---

**Based on the above requirements, please generate complete file contents for the fixed version of the project.**
