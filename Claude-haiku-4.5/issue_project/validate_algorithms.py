import sys
from pathlib import Path
sys.path.insert(0, str(Path('src')))

from logistics.graph import Graph
from logistics.routing import shortest_path, dijkstra_shortest_path, bellman_ford_shortest_path, has_negative_weights

print('=== ALGORITHM SELECTION VERIFICATION ===')
print()

# Test 1: Graph without negative weights - should use Dijkstra
print('TEST 1: Algorithm Selection - Positive Weights Only')
g_pos = Graph()
g_pos.add_edge("A", "B", 5)
g_pos.add_edge("A", "C", 2)
g_pos.add_edge("C", "B", 10)

has_neg = has_negative_weights(g_pos)
print(f'  Has negative weights: {has_neg}')
print(f'  Expected: False')
print(f'  ✅ PASS - Correctly identified as positive-weight graph' if not has_neg else '  ❌ FAIL')
print()

# Test 2: Graph with negative weights - should use Bellman-Ford
print('TEST 2: Algorithm Selection - With Negative Weights')
g_neg = Graph()
g_neg.add_edge("A", "B", 5)
g_neg.add_edge("A", "C", 2)
g_neg.add_edge("C", "D", -3)
g_neg.add_edge("D", "B", 1)

has_neg = has_negative_weights(g_neg)
print(f'  Has negative weights: {has_neg}')
print(f'  Expected: True')
print(f'  ✅ PASS - Correctly identified negative weights' if has_neg else '  ❌ FAIL')
print()

# Test 3: Compare results from both algorithms on positive graph
print('TEST 3: Both Algorithms on Positive-Weight Graph')
path_dij, cost_dij = dijkstra_shortest_path(g_pos, "A", "B")
path_bf, cost_bf = bellman_ford_shortest_path(g_pos, "A", "B")

print(f'  Dijkstra:    Path={path_dij}, Cost={cost_dij}')
print(f'  Bellman-Ford: Path={path_bf}, Cost={cost_bf}')
print(f'  Results match: {path_dij == path_bf and cost_dij == cost_bf}')
print(f'  ✅ PASS - Both algorithms produce same result' if (path_dij == path_bf and cost_dij == cost_bf) else '  ❌ FAIL')
print()

# Test 4: Compare results on negative graph (only Bellman-Ford is correct)
print('TEST 4: Results on Negative-Weight Graph')
path_dij, cost_dij = dijkstra_shortest_path(g_neg, "A", "B")
path_bf, cost_bf = bellman_ford_shortest_path(g_neg, "A", "B")

print(f'  Dijkstra:    Path={path_dij}, Cost={cost_dij}')
print(f'  Bellman-Ford: Path={path_bf}, Cost={cost_bf}')
print(f'  Bellman-Ford result: {path_bf} with cost {cost_bf}')
print(f'  Expected optimal: ["A", "C", "D", "B"] with cost 5')

# Bellman-Ford should find the better path
bf_correct = path_bf == ["A", "C", "D", "B"] and cost_bf == 5
print(f'  ✅ PASS - Bellman-Ford found optimal path' if bf_correct else '  ❌ FAIL')
print()

# Test 5: Automatic selection with positive weights
print('TEST 5: Automatic Algorithm Selection - Positive Weights')
path, cost = shortest_path(g_pos, "A", "B")
print(f'  Path: {path}, Cost: {cost}')
print(f'  Expected: ["A", "B"] with cost 5')
print(f'  ✅ PASS - Correct path found' if (path == ["A", "B"] and cost == 5) else '  ❌ FAIL')
print()

# Test 6: Automatic selection with negative weights
print('TEST 6: Automatic Algorithm Selection - Negative Weights')
path, cost = shortest_path(g_neg, "A", "B")
print(f'  Path: {path}, Cost: {cost}')
print(f'  Expected: ["A", "C", "D", "B"] with cost 5')
print(f'  ✅ PASS - Correct path found' if (path == ["A", "C", "D", "B"] and cost == 5) else '  ❌ FAIL')
print()

# Test 7: Critical test case from requirements
print('TEST 7: Critical Test Case - Complex Negative Graph')
g_critical = Graph()
g_critical.add_edge("A", "B", 5)
g_critical.add_edge("A", "C", 2)
g_critical.add_edge("C", "D", 1)
g_critical.add_edge("D", "F", -3)
g_critical.add_edge("F", "B", 1)
g_critical.add_edge("A", "E", 1)
g_critical.add_edge("E", "B", 6)

path, cost = shortest_path(g_critical, "A", "B")
print(f'  Path: {path}, Cost: {cost}')
print(f'  Expected: ["A", "C", "D", "F", "B"] with cost 1')
expected_correct = path == ["A", "C", "D", "F", "B"] and abs(cost - 1) < 0.01
print(f'  ✅ PASS - Optimal path found!' if expected_correct else f'  ❌ FAIL')
print()

print('=== ALGORITHM SELECTION VERIFICATION COMPLETED ===')
