import sys
import json
from pathlib import Path
sys.path.insert(0, str(Path('src')))

from logistics.graph import Graph

print('=== JSON FILE LOADING AND SERIALIZATION TESTS ===')
print()

# Test 1: Load graph from JSON
print('TEST 1: Load Graph from JSON File')
try:
    g = Graph.from_json_file('data/graph_negative_weight.json')
    print(f'  Nodes loaded: {sorted(list(g.get_nodes()))}')
    print(f'  Total nodes: {len(g.get_nodes())}')
    edges = g.get_all_edges()
    print(f'  Total edges: {len(edges)}')
    print(f'  ✅ PASS - Graph successfully loaded from JSON')
except Exception as e:
    print(f'  ❌ FAIL - Error: {e}')
print()

# Test 2: Verify edge data
print('TEST 2: Verify Edge Data Integrity')
try:
    with open('data/graph_negative_weight.json', 'r') as f:
        expected = json.load(f)
    
    g = Graph.from_json_file('data/graph_negative_weight.json')
    edges = g.get_all_edges()
    
    print(f'  Expected edges: {len(expected["edges"])}')
    print(f'  Loaded edges: {len(edges)}')
    
    # Verify each edge
    matches = 0
    for e_from, e_to, e_weight in edges:
        for exp_edge in expected['edges']:
            if exp_edge['from'] == e_from and exp_edge['to'] == e_to:
                if exp_edge['weight'] == e_weight:
                    matches += 1
                break
    
    print(f'  Matching edges: {matches}/{len(edges)}')
    if matches == len(edges):
        print(f'  ✅ PASS - All edge data matches')
    else:
        print(f'  ❌ FAIL - {len(edges) - matches} edges mismatch')
except Exception as e:
    print(f'  ❌ FAIL - Error: {e}')
print()

# Test 3: Save and reload (round-trip test)
print('TEST 3: Round-Trip Test (Save and Reload)')
try:
    g1 = Graph.from_json_file('data/graph_negative_weight.json')
    g1.to_json_file('data/graph_test_roundtrip.json')
    g2 = Graph.from_json_file('data/graph_test_roundtrip.json')
    
    # Compare
    nodes_match = g1.get_nodes() == g2.get_nodes()
    edges1 = sorted(g1.get_all_edges())
    edges2 = sorted(g2.get_all_edges())
    edges_match = edges1 == edges2
    
    print(f'  Nodes match: {nodes_match}')
    print(f'  Edges match: {edges_match}')
    if nodes_match and edges_match:
        print(f'  ✅ PASS - Round-trip successful')
    else:
        print(f'  ❌ FAIL - Round-trip mismatch')
except Exception as e:
    print(f'  ❌ FAIL - Error: {e}')
print()

# Test 4: Verify negative weights in loaded graph
print('TEST 4: Negative Weights in Loaded Graph')
try:
    g = Graph.from_json_file('data/graph_negative_weight.json')
    edges = g.get_all_edges()
    negative_edges = [e for e in edges if e[2] < 0]
    print(f'  Total edges: {len(edges)}')
    print(f'  Negative weight edges: {len(negative_edges)}')
    print(f'  Negative edges: {negative_edges}')
    if len(negative_edges) > 0:
        print(f'  ✅ PASS - Negative weights detected')
    else:
        print(f'  ❌ FAIL - No negative weights found')
except Exception as e:
    print(f'  ❌ FAIL - Error: {e}')
print()

print('=== JSON FILE TESTS COMPLETED ===')
