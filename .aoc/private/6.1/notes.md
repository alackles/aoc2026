# Day 6 part 1: private solve notes

## Shape
The input is an undirected graph given as adjacency lists (`ID-n1,n2,...`).
The graph is a square grid graph (an N x N lattice) with node labels shuffled.
Find the label of the centre node. No coordinates are given, so the
grid's geometry has to be recovered from the graph structure alone.

## Technique
Graph structure plus BFS. Nothing exotic.
- Build a symmetric adjacency map. Each edge is listed in only one direction,
  so add both directions.
- Degree tells you the role: corners have degree 2, edges 3, interior 4.
  The 4 degree-2 nodes are the corners.
- BFS from each corner. In a grid, BFS distance is Manhattan distance. The
  centre is the unique node at distance N-1 from all four corners, i.e.
  (N-1)/2 + (N-1)/2. (Equivalent: the node minimising the max distance to the
  corners, i.e. the graph centre.)
Other routes that also work: peel the grid layer by layer, removing degree<4
nodes repeatedly until one node is left (onion peeling). Or rebuild
coordinates by walking from a corner along the boundary.

N = sqrt(node count). It must be odd for an "exact middle" to exist.

## Edge cases
- **Edges listed once, not twice.** In the input, every one of the 3280 edges
  appears in exactly one line. If you build adjacency only from line heads,
  the graph is broken: 107 nodes never appear as a line head at all, so they'd
  be missing entirely or have no neighbours. The example has the same property
  (`2` and `4` never start a line). The text does say "Connections
  aren't directional".
- So you can't count nodes by counting lines (1574 lines, 1681 nodes).
- IDs aren't contiguous. They are 1..1680 plus 2026, so `max(id)` isn't the
  node count and an array sized by max ID has holes. Use a dict.
- Even N would have no single middle. That doesn't occur here (example N=3,
  input N=41).
- N=1 (single node, no corners) is degenerate. It isn't exercised.
- Lines with an empty neighbour list, or self-loops: none in the input.

## Hidden structure in the input (not stated in the text)
- 1681 nodes = 41 x 41. Degree distribution: 4 of degree 2, 156 (= 4*39) of
  degree 3, and 1521 (= 39^2) of degree 4. That's a clean grid with no extra or
  missing wires. 3280 edges = 2*41*40.
- Each edge is listed exactly once (no duplicates). Every node appears
  somewhere, but 107 only on right-hand sides.
- One odd label, 2026, replaces 1681. It's an interior node and *not* the
  centre (distances to corners 45/25/55/35). Probably a year joke, maybe a
  decoy.
- Corners are 950, 530, 1648, 927. The centre is at distance 40 from each.

## Answer
Example: 6 (matches).
Real input: **513**

Solver: `python3 .aoc/private/6.1/solve.py days/06/input.txt`
