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
