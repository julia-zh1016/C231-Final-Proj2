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
