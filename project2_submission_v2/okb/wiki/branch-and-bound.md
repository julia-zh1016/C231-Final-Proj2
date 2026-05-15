# Branch-and-Bound

**Branch-and-bound (B&B)** is a general-purpose exact algorithm for
[[integer-programming]] and other discrete optimization problems. It builds
a search tree of progressively constrained subproblems, using bounds to
prune branches that cannot contain an optimal solution.

## Algorithm sketch
Maintain:
- **Incumbent**: the best integer-feasible solution found so far (`UB`).
- **Active list**: subproblems still to be processed.

Loop:
1. Pop a subproblem from the active list.
2. Solve its [[linear-programming]] relaxation. Let z_LP be its optimum.
3. If z_LP >= UB, **prune by bound** (no integer solution in this branch
   can beat the incumbent).
4. If the LP solution is integer-feasible, update UB if better, and
   **prune by feasibility**.
5. Otherwise, **branch**: pick a fractional variable x_j with LP value
   x_j* and create two subproblems with x_j <= floor(x_j*) and
   x_j >= ceil(x_j*). Add both to the active list.

Repeat until the active list is empty.

## Key design choices
- **Branching rule** — which fractional variable to branch on. Strong
  branching, pseudocost branching, and reliability branching are standard.
- **Node selection** — best-first (lowest LP bound), depth-first
  (low memory), or hybrid. Best-first minimizes nodes processed; depth-first
  reaches integer solutions faster.
- **Warm-starting** — the LP at a child node differs by one constraint from
  its parent. The [[simplex-method]] handles this very efficiently via the
  dual simplex; [[interior-point-methods]] cannot warm-start as gracefully.

## Branch-and-cut
Augmenting B&B with cutting planes at each node yields **branch-and-cut**,
the algorithmic core of every modern MIP solver (Gurobi, CPLEX, SCIP,
COIN-CBC).

## Beyond IP
The B&B framework generalizes to any problem where a sub-optimality bound
can be computed cheaply on a subproblem: nonlinear discrete problems,
constraint programming, search problems in AI.
