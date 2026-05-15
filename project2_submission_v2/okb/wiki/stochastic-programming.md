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
