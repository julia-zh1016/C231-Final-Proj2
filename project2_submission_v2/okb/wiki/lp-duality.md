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
