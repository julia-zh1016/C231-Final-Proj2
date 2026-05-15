# Demo Q&A #2

## Question

When should I use the simplex method vs an interior-point method to solve an LP?

## Answer (synthesized from the wiki)

Both algorithms solve [[linear-programming]] to global optimality, but they
have different strengths.

**Use the [[simplex-method]] when**:
- The problem is small or medium-sized and the constraint matrix is sparse.
- You need to warm-start from a previous solution. Simplex resumes
  efficiently when one constraint or bound is added — this is the workhorse
  property exploited inside [[branch-and-bound]] for [[integer-programming]],
  where every child node differs from its parent by a single branching
  constraint.
- You want a basic feasible solution (a vertex). Many downstream procedures
  — sensitivity analysis via [[lp-duality]], cutting planes, basis-driven
  reformulations — rely on having a basis.

**Use an [[interior-point-method]] when**:
- The problem is very large and dense, especially if the constraint matrix
  has block structure favorable to factorization.
- You don't need warm-starting (IPMs converge from the interior, so a
  partial solution can't easily be reused).
- You also need to solve a [[convex-optimization]] generalization such as
  QP, SOCP, or SDP — IPMs extend naturally to all of these via
  self-concordant barriers.

Modern commercial solvers (Gurobi, CPLEX, Mosek) include both and choose
automatically based on problem size and structure. For typical MIP work via
branch-and-cut, simplex is overwhelmingly the right choice; for pure LP of
massive scale or for QP/SOCP, IPM is.

Related: [[simplex-method]], [[interior-point-methods]], [[linear-programming]],
[[lp-duality]].
