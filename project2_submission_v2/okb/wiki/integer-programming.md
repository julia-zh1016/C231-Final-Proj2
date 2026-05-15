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
