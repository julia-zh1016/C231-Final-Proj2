# Transportation Problem

The **transportation problem** is the simplest and historically earliest
[[network-flow]] problem: ship goods from m supply nodes to n demand nodes
at minimum total cost.

## Formulation
Let s_i be the supply at source i, d_j the demand at destination j, and
c_ij the cost per unit shipped on arc (i,j). The LP is:

    minimize    sum_i sum_j c_ij x_ij
    subject to  sum_j x_ij = s_i     for all i      (supply)
                sum_i x_ij = d_j     for all j      (demand)
                x_ij >= 0

Feasibility requires sum_i s_i = sum_j d_j (balanced); excess supply or
demand is handled by adding a dummy node.

## Why it is easy
The constraint matrix is the node-arc incidence matrix of a bipartite
graph, which is **totally unimodular** (see [[network-flow]]). Therefore,
when supplies and demands are integer, every basic feasible solution of the
LP is integer-valued. The [[simplex-method]] — or its specialization, the
**transportation simplex** — finds an integer optimum.

## Specialized algorithms
- **Northwest-corner rule** / **least-cost rule** / **Vogel's approximation
  method** generate initial basic feasible solutions.
- **Transportation simplex** with the MODI method maintains potentials
  (dual variables) and pivots in O(mn) per iteration on average.
- For the **assignment problem** (m = n, all supplies/demands = 1) the
  Hungarian algorithm (Kuhn, 1955) runs in O(n^3).

## Historical role
The transportation problem was one of the first concrete applications of
[[linear-programming]] — Hitchcock (1941) and Kantorovich (1939) studied
it before the [[simplex-method]] existed. Its tractability suggested that
broader LPs might also be solvable in practice, motivating Dantzig.

## Generalizations
- **Min-cost flow** with capacities — still totally unimodular, still easy.
- **Capacitated facility location** — adds discrete open/close decisions
  and becomes [[integer-programming]].
- **Multi-stage transportation / transshipment** — extends naturally on
  graphs with intermediate nodes.
