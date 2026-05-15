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
