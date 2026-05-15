# Demo Q&A #1

## Question

Why is the LP relaxation of a network flow problem always integer-valued, but the LP relaxation of a general integer program isn't?

## Answer (synthesized from the wiki)

This comes down to a structural property of the constraint matrix called
**total unimodularity**.

A network flow LP — including the [[transportation-problem]] as a special
case — has as its constraint matrix the node-arc incidence matrix of the
underlying graph. As discussed in [[network-flow]], this matrix is totally
unimodular: every square submatrix has determinant in {-1, 0, 1}. A standard
result of polyhedral theory says that when the constraint matrix is totally
unimodular and the right-hand side b is integer, every vertex of the
feasible polyhedron has integer coordinates. Since the [[simplex-method]]
returns a vertex solution, the LP relaxation automatically delivers an
integer optimum — no [[integer-programming]] machinery needed.

In a general [[integer-programming]] problem, the constraint matrix has no
such structural guarantee. Its LP relaxation can have fractional vertex
optima, and bridging the gap to an integer solution requires
[[branch-and-bound]] (or branch-and-cut), with its potentially exponential
worst-case behavior.

This is the deep reason network problems are "easy" in a sense that general
IPs are not: the polyhedron of feasible flows is already the integer hull.

Related reading: [[network-flow]], [[transportation-problem]],
[[integer-programming]], [[branch-and-bound]].
