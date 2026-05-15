"""
Seed the wiki with 10 high-quality articles on classical OR / optimization
topics. Used to provide a demo-ready knowledge base for the prototype.

Running this script overwrites wiki/*.md with the curated seed content
and rebuilds wiki/INDEX.md.
"""

from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from okb import WIKI_DIR, rebuild_index


ARTICLES = {

# ------------------------------------------------------------------
"linear-programming": """\
# Linear Programming

A **linear program (LP)** minimizes (or maximizes) a linear objective subject
to linear equality and inequality constraints:

    minimize    c^T x
    subject to  A x = b
                x >= 0

The set of feasible points is a polyhedron, and at least one optimal solution
(when it exists and is bounded) lies at a vertex of this polyhedron.

## Key results
- **Strong duality** holds for LP: see [[lp-duality]] for the dual program
  and the duality theorem.
- The **fundamental theorem of LP**: if an LP has an optimal solution, it
  has an optimal *basic feasible* solution (a vertex of the feasible
  polyhedron). This justifies vertex-search algorithms.
- An LP can be solved in polynomial time by [[interior-point-methods]], and
  in practice extremely well by the [[simplex-method]] (worst-case exponential
  but typically very fast).

## Standard form vs. canonical form
LPs are most commonly written in **standard form** (equality constraints,
non-negativity) for algorithmic analysis, and in **canonical form**
(inequality constraints, free variables) for modeling. Slack and surplus
variables convert between the two.

## Why LP matters
LP is the foundational problem of [[convex-optimization]]: many richer
problems (network flow, [[integer-programming]] relaxations, [[lagrangian-duality]]
subproblems) reduce to or rely on LP. The polyhedral perspective also
underpins much of combinatorial optimization.
""",

# ------------------------------------------------------------------
"simplex-method": """\
# Simplex Method

The **simplex method** (Dantzig, 1947) is an algorithm for solving
[[linear-programming]] problems by traversing vertices of the feasible
polyhedron, moving from one vertex to an adjacent vertex of strictly better
objective value, until no improving neighbor exists.

## Outline
1. **Phase 1.** Find an initial basic feasible solution (vertex). Often
   done via an auxiliary LP that minimizes the sum of artificial variables.
2. **Phase 2.** At the current basis, compute reduced costs c_j - c_B^T B^-1 A_j.
   - If all reduced costs are >= 0, the current vertex is optimal.
   - Otherwise, pick an entering variable with negative reduced cost. The
     **ratio test** chooses the leaving variable so that the new basis is
     feasible.
3. Pivot to the new basis and repeat.

## Complexity
The simplex method is **exponential in the worst case** (Klee-Minty cube),
but typically polynomial in practice. Average-case analyses under various
distributions confirm this empirically observed efficiency.

## Variants
- **Revised simplex** maintains B^-1 in factored form for numerical stability.
- **Dual simplex** maintains dual feasibility instead of primal; useful for
  warm-starting after constraint changes.
- **Network simplex** specializes to network-flow LPs and runs in strongly
  polynomial time.

In modern solvers, simplex is typically the default for small/medium LPs
and is essential for branch-and-bound nodes in
[[integer-programming]]. For very large LPs, [[interior-point-methods]] are
often preferred.
""",

# ------------------------------------------------------------------
"lp-duality": """\
# LP Duality

Every [[linear-programming]] problem has an associated **dual** LP, formed
by transposing the constraint matrix, swapping objective and right-hand
side, and reversing the sense of optimization.

## Primal-dual pair
Primal:
    min  c^T x  s.t.  A x >= b,  x >= 0

Dual:
    max  b^T y  s.t.  A^T y <= c,  y >= 0

## The duality theorems
- **Weak duality**: for any primal-feasible x and dual-feasible y,
  c^T x >= b^T y. The primal objective always upper-bounds the dual.
- **Strong duality**: if the primal has a finite optimum, so does the dual,
  and their optimal values are equal.
- **Complementary slackness**: at optimality, primal slack and dual variable
  cannot both be strictly positive (and vice versa). This yields a
  characterization of optimal solutions and is the bridge to KKT-style
  conditions in [[convex-optimization]].

## Economic interpretation
Dual variables y_i are the **marginal values** (shadow prices) of constraint
slack: y_i tells you how much the optimal objective would change per unit
relaxation of constraint i. This makes LP duality central to
sensitivity analysis and to [[lagrangian-duality]] in nonlinear settings.

## Why it matters
- A dual-feasible solution provides a **certificate** of optimality.
- Dual-based bounds drive **[[branch-and-bound]]** for [[integer-programming]].
- Many algorithms — including the dual simplex, primal-dual interior point,
  and column generation — exploit primal-dual symmetry.
""",

# ------------------------------------------------------------------
"convex-optimization": """\
# Convex Optimization

A **convex optimization problem** minimizes a convex function over a convex
constraint set:

    minimize    f(x)
    subject to  g_i(x) <= 0,   i = 1..m   (each g_i convex)
                A x = b                   (linear equality)

[[linear-programming]] and quadratic programming (with PSD Hessian) are
special cases.

## The defining property
For convex problems, **every local minimum is a global minimum**. This
single fact is what makes convex problems algorithmically tractable: local
search cannot get stuck in a bad local optimum.

## KKT conditions
Under a constraint qualification (e.g., Slater's condition: a strictly
feasible interior point exists), a point x* is optimal iff there exist
multipliers (mu, lambda) such that:
- **Stationarity**: grad f(x*) + sum mu_i grad g_i(x*) + A^T lambda = 0
- **Primal feasibility**: g_i(x*) <= 0, A x* = b
- **Dual feasibility**: mu_i >= 0
- **Complementary slackness**: mu_i g_i(x*) = 0 for all i

The KKT conditions generalize the optimality conditions of [[lp-duality]]
and underpin [[lagrangian-duality]].

## Algorithms
- **First-order**: gradient descent, projected gradient, mirror descent,
  proximal methods. Scale to very large problems; convergence is O(1/k)
  or O(1/k^2) (Nesterov acceleration).
- **Second-order**: Newton's method, [[interior-point-methods]]. Fewer
  iterations, but each iteration is more expensive.
- **Operator-splitting**: ADMM, primal-dual splitting. Effective for
  composite structures.

## Why it matters
Convex problems form the boundary between "easy" and "hard" optimization.
Many classical OR problems are convex; most modern signal processing,
statistics, and ML training problems are either convex or are tackled via
convex relaxations or surrogates.
""",

# ------------------------------------------------------------------
"interior-point-methods": """\
# Interior-Point Methods

**Interior-point methods (IPMs)** solve [[linear-programming]] and more
general [[convex-optimization]] problems by traversing the **interior** of
the feasible region, in contrast to the vertex-traversing
[[simplex-method]].

## Logarithmic-barrier intuition
For an LP `min c^T x s.t. A x = b, x >= 0`, replace the non-negativity
constraints with a logarithmic barrier:

    minimize   c^T x - mu * sum_j log(x_j)
    subject to A x = b

As `mu -> 0+`, the unconstrained minimizer of this penalized problem
approaches the LP optimum. The trajectory {x*(mu)} is called the **central
path**, and IPMs approximately follow it by gradually decreasing mu and
applying Newton's method at each step.

## Polynomial complexity
Karmarkar (1984) showed that LP can be solved in polynomial time by an IPM.
Modern primal-dual IPMs achieve O(sqrt(n) * log(1/eps)) iterations to reach
eps accuracy, with each iteration solving a system of linear equations of
size O(n).

This was a landmark theoretical result and pushed solver design beyond
[[simplex-method]] for very large problems.

## Beyond LP
IPMs extend naturally to:
- **Quadratic programming (QP)** and **second-order cone programming (SOCP)**
- **Semidefinite programming (SDP)** — the relaxation engine behind many
  approximation algorithms in combinatorial optimization
- General self-concordant barriers (Nesterov-Nemirovski theory) for arbitrary
  convex programs

## Practical considerations
- IPMs handle dense problems and very large LPs better than simplex.
- Simplex remains preferred for warm-starting (e.g. inside [[branch-and-bound]])
  because IPM solutions are interior, not vertices.
- Modern solvers (Gurobi, CPLEX, Mosek) include both and pick automatically.
""",

# ------------------------------------------------------------------
"integer-programming": """\
# Integer Programming

An **integer program (IP)** is an optimization problem with the same
linear structure as [[linear-programming]] but with the additional
constraint that some or all variables must take integer values:

    minimize    c^T x
    subject to  A x <= b,  x >= 0,  x_j integer for j in J

When J covers all variables, it is a **pure IP**; otherwise a **mixed-integer
program (MIP)**.

## Why integers make it hard
Dropping the integrality constraint yields the **LP relaxation**. The LP
relaxation's optimum is a lower bound on the IP's optimum (for a min problem),
but the LP optimum may not be integer, and the integer feasible set is
generally non-convex.

IP is **NP-hard** in general. Many classic combinatorial problems —
travelling salesman, knapsack, vertex cover, scheduling — have natural IP
formulations.

## The IP toolbox
- **[[branch-and-bound]]** is the workhorse algorithm. It systematically
  partitions the feasible region and uses LP relaxations to prune subregions
  that cannot contain a better integer solution.
- **Cutting planes** strengthen the LP relaxation by adding valid
  inequalities that exclude fractional LP solutions but not any integer
  solution (Gomory cuts, mixed-integer rounding cuts, lift-and-project).
- **Branch-and-cut** combines branch-and-bound with cuts; this is what
  modern solvers use.
- **Lagrangian relaxation** (see [[lagrangian-duality]]) provides bounds and
  decomposes problems with complicating constraints.

## Formulation matters
For the same problem, different IP formulations can have wildly different
LP relaxation strengths. A *tight* formulation, whose LP relaxation closely
approximates the IP feasible region's convex hull, can change a problem
from intractable to easy. Modeling skill — choosing variables, indicator
constraints, big-M values — is therefore central.
""",

# ------------------------------------------------------------------
"branch-and-bound": """\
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
""",

# ------------------------------------------------------------------
"lagrangian-duality": """\
# Lagrangian Duality

**Lagrangian duality** extends the duality framework of [[lp-duality]] to
general (not necessarily linear) optimization problems by penalizing some
constraints with multipliers.

## The Lagrangian
For

    minimize    f(x)
    subject to  g_i(x) <= 0   (i = 1..m)
                h_j(x)  = 0   (j = 1..p)
                x in X

the Lagrangian is

    L(x, mu, lambda) = f(x) + sum_i mu_i g_i(x) + sum_j lambda_j h_j(x)

with mu_i >= 0. The **dual function** is the (unconstrained-over-X) infimum:

    q(mu, lambda) = inf_{x in X} L(x, mu, lambda)

The **Lagrangian dual problem** maximizes q over (mu >= 0, lambda free).

## Duality theorems
- **Weak duality**: q(mu, lambda) is a lower bound on the primal optimum
  for any feasible dual variables. Always holds.
- **Strong duality**: equals the primal optimum when the primal is
  [[convex-optimization]] and a constraint qualification (e.g., Slater)
  holds. The KKT conditions become necessary and sufficient.
- For non-convex problems, a **duality gap** can exist; the dual still
  provides a useful lower bound.

## Lagrangian relaxation in OR
Drop *complicating* constraints into the Lagrangian, leaving a problem that
decomposes or is easy to solve. The dual function is a lower bound for
[[integer-programming]] (typically tighter than the LP relaxation when the
relaxed problem has the integrality property *failing*). Subgradient methods
maximize q approximately.

This is the engine behind classic decomposition techniques: Dantzig-Wolfe,
Benders, and column generation all rest on Lagrangian/duality ideas.

## Why it matters
- Provides bounds for non-convex and integer problems.
- Underpins primal-dual algorithms across [[convex-optimization]].
- Multipliers carry **economic interpretation** as shadow prices,
  generalizing [[lp-duality]] to nonlinear settings.
""",

# ------------------------------------------------------------------
"network-flow": """\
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
""",

# ------------------------------------------------------------------
"transportation-problem": """\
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
""",

# ------------------------------------------------------------------
"stochastic-programming": """\
# Stochastic Programming

**Stochastic programming** is the framework for optimizing under
uncertainty, where some problem parameters are random and decisions must be
made before (or partially before) the random outcomes are observed.

## Two-stage recourse
The canonical formulation is the **two-stage stochastic program with
recourse**:

    minimize_x   c^T x + E_xi[ Q(x, xi) ]
    subject to   A x = b,  x in X

    where Q(x, xi) = min_y  q(xi)^T y
                    s.t.    W(xi) y = h(xi) - T(xi) x,  y >= 0

The decision x is taken **here-and-now** (before knowing xi); the recourse
y is the **wait-and-see** correction after xi is revealed. The objective
minimizes expected total cost.

## Sample average approximation
The expectation is rarely tractable analytically. The standard practical
approach is **sample average approximation (SAA)**: draw N independent
scenarios xi^1, ..., xi^N and replace the expectation with the empirical
mean. The resulting deterministic problem has N copies of the recourse
constraints and grows linearly with N.

Theory (Shapiro et al.) provides confidence intervals on the SAA solution's
optimality gap vs. the true expected-value problem, with O(1/sqrt(N))
convergence under standard regularity.

## Decomposition algorithms
The block-angular structure of SAA — one recourse block per scenario,
linked only by the first-stage variables — invites decomposition:

- **L-shaped method** (Van Slyke-Wets) is a Benders decomposition tailored
  to two-stage programs. Master problem in x, optimality and feasibility
  cuts added from per-scenario subproblems.
- **Progressive Hedging** (Rockafellar-Wets) uses augmented-Lagrangian
  splitting per scenario; suits non-convex / mixed-integer recourse.

These rely on [[lagrangian-duality]] ideas.

## Multi-stage and risk
- **Multi-stage stochastic programs** generalize to sequential decisions
  interleaved with revealed randomness; scenario trees grow exponentially.
- **Risk-averse formulations** replace E[.] with CVaR, mean-deviation, or
  general coherent risk measures. CVaR has a tractable LP reformulation.

## Relation to other paradigms
- **Robust optimization** optimizes the worst case over an uncertainty set,
  rather than the expectation. Often more tractable; less data-hungry.
- **Markov decision processes** and dynamic programming handle sequential
  uncertainty when state is observable and transitions are Markov.
- **Approximate dynamic programming / reinforcement learning** scale these
  ideas to high-dimensional states via function approximation.
""",
}


def main():
    WIKI_DIR.mkdir(exist_ok=True)
    for slug, body in ARTICLES.items():
        (WIKI_DIR / f"{slug}.md").write_text(body)
    rebuild_index()
    print(f"Seeded {len(ARTICLES)} articles in {WIKI_DIR}")


if __name__ == "__main__":
    main()
