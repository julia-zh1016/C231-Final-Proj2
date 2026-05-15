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
