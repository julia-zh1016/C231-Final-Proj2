# Network Flow Problems

A **network flow problem** is an optimization problem on a directed graph
G = (V, E) with capacities, costs, and supply/demand at nodes. The two
canonical problems are:

## Max-flow
Given a source s and sink t and arc capacities u_ij, find the maximum flow
from s to t respecting capacities and conservation at internal nodes.

The **max-flow min-cut theorem** (Ford-Fulkerson) states that the maximum
s-t flow equals the minimum-capacity s-t cut. This is a combinatorial
manifestation of [[lp-duality]]: max-flow and min-cut are dual LPs.

Algorithms:
- Ford-Fulkerson (augmenting paths) — pseudo-polynomial.
- Edmonds-Karp (BFS augmentation) — O(V E^2).
- Push-relabel — O(V^2 sqrt(E)) and faster in practice.
- Newer: O(E^{1+o(1)}) via interior-point/IPM techniques (2022).

## Min-cost flow
Given supplies/demands and per-unit-flow costs c_ij plus capacities, find
the cheapest flow that satisfies all supplies and demands. Captures
[[transportation-problem]] (bipartite case), assignment, shortest path
(zero capacities, unit demand) as special cases.

## Why network flow matters
- **Total unimodularity**. The constraint matrix of a network flow LP is
  totally unimodular: every square submatrix has determinant in {-1, 0, 1}.
  This forces vertices of the LP feasible region to be integer-valued, so
  the LP relaxation of any integer-valued network flow problem is *exact*.
  No [[integer-programming]] machinery is needed — the [[simplex-method]]
  (specifically network simplex) returns an integer optimum directly.
- This integrality result is the reason network problems are "easy"
  compared to general [[integer-programming]].

## Generalizations
- **Multi-commodity flow** — multiple source-sink pairs sharing capacities.
  Loses total unimodularity; LP relaxation is no longer integer in general.
- **Generalized flow** — gain/loss factors on arcs.
- **Network design** — choose which arcs to include (integer decisions).
