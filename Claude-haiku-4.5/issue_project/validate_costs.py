import sys
from pathlib import Path
sys.path.insert(0, str(Path('src')))

from logistics.graph import Graph
from logistics.routing import shortest_path

print('=== DETAILED PATH COST CALCULATION ===')
print()

# Create the test graph
g = Graph()
g.add_edge("A", "B", 5)      # A→B: 5
g.add_edge("A", "C", 2)      # A→C: 2
g.add_edge("C", "D", 1)      # C→D: 1
g.add_edge("D", "F", -3)     # D→F: -3
g.add_edge("F", "B", 1)      # F→B: 1
g.add_edge("A", "E", 1)      # A→E: 1
g.add_edge("E", "B", 6)      # E→B: 6

print("Graph edges:")
print("  A → B: 5")
print("  A → C: 2")
print("  C → D: 1")
print("  D → F: -3")
print("  F → B: 1")
print("  A → E: 1")
print("  E → B: 6")
print()

# Calculate costs for different paths
paths_to_check = [
    (["A", "B"], "Direct"),
    (["A", "C", "D", "B"], "Via C, D (no F)"),
    (["A", "C", "D", "F", "B"], "Via C, D, F"),
    (["A", "E", "B"], "Via E"),
]

print("Path cost analysis:")
for path, description in paths_to_check:
    total = 0
    edge_str = ""
    valid = True
    for i in range(len(path) - 1):
        from_node = path[i]
        to_node = path[i+1]
        # Find edge weight
        found = False
        for neighbor, weight in g.get_neighbors(from_node):
            if neighbor == to_node:
                total += weight
                edge_str += f"{from_node}→{to_node}({weight:+.1f}) + "
                found = True
                break
        if not found:
            valid = False
            edge_str = "INVALID PATH"
            break
    
    if valid:
        edge_str = edge_str[:-3]  # Remove last " + "
    
    print(f"  {path}")
    print(f"    {description}: {edge_str} = {total}")
    print()

# Find shortest path
print("Running shortest_path algorithm:")
path, cost = shortest_path(g, "A", "B")
print(f"  Result: {path} with cost {cost}")
print()

# Verify this is optimal
print("Verification:")
print(f"  ✅ A→C→D→F→B is optimal (cost 1)" if (path == ["A", "C", "D", "F", "B"] and cost == 1) else f"  Result: {path} with cost {cost}")
