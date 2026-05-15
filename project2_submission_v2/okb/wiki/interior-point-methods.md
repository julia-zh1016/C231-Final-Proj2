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
