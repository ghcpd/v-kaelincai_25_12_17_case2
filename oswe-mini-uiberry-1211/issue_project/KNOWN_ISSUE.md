# Known issue (fixed in this fork)

Original project intentionally used Dijkstra's algorithm on a graph that
contained negative-weight edges. Dijkstra's precondition requires non-
negative edge weights; violating that can produce suboptimal results.

Fix summary (this copy):
- Added has_negative_weights check
- Fixed Dijkstra (mark nodes visited when popped from heap)
- Implemented Bellman-Ford for negative-weight graphs
- Tests updated to assert correct behavior and algorithm selection
