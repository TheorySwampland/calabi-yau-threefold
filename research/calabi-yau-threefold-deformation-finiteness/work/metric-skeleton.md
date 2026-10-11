# Metric SYZ and the original degeneration

Date: 2026-10-12. Status: consequence of cited theorems, with a precise remaining comparison problem. This note does not construct a smoothing or extend the affine bound to arbitrary smoothings.

## Consequence for a smoothing

Let \(\pi:\mathcal X\to C\) be an algebraic one-parameter projective smoothing whose central fiber is a Gorenstein Stanley–Reisner scheme associated with a triangulated \(3\)-sphere, and whose nearby fibers are strict Calabi–Yau threefolds. Write \(H_t\) for the extended hyperplane polarization. The [specialization argument](smoothing-topology.md) proves, after finite base change,

\[
N^3\ne0,\qquad N^4=0.
\]

The essential skeleton consequently has dimension three. This follows from [Nicaise–Xu, Theorem 4.1.10 and its complete-DVR version 4.2.4(4)](https://arxiv.org/html/1307.4041): maximal skeleton dimension is equivalent to a monodromy Jordan block of size four. After semistable reduction the skeleton is a closed pseudomanifold with the rational homology of \(S^3\). Its identification with the original triangulated sphere, with the original cells and integral lengths, does not follow from this statement.

Let \(\mu_t\) be the probability measure defined by the holomorphic volume form on \(X_t\). The 2026 valuative-independence and metric-SYZ theorems give the following consequence:

\[
\boxed{
\begin{gathered}
\text{For every }\delta>0,\text{ and all sufficiently small }t\ne0,\\
\text{there is an open }U_t\subset X_t,\quad \mu_t(U_t)\ge1-\delta,\\
\text{carrying a special Lagrangian }T^3\text{-fibration.}
\end{gathered}}
\]

Here the threshold for \(t\) depends on the degeneration and on \(\delta\). The open set is in the usual manifold topology. The statement applies in particular to any hypothetical algebraic smoothing of \(Z_r\).

## The theorem chain

Put \(K=\mathbb C((t))\). [Blum–Liu, Theorem 1.1 and §7](https://arxiv.org/html/2604.27890v1) produces bases of polarized section spaces that are simultaneously adapted to all valuations in the essential skeleton. In the complete-DVR case, the final argument permits replacement of the polarization by \(m_0H\) for a positive integer \(m_0\). Specifically, for every \(l\), a basis \(\{\theta_\alpha\}\) of \(H^0(X_K,lm_0H_K)\) satisfies

\[
v\!\left(\sum_\alpha a_\alpha\theta_\alpha\right)
=\min_{a_\alpha\ne0}
\bigl(v(a_\alpha)+v(\theta_\alpha)\bigr)
\]

for each skeleton valuation \(v\). The local trivialization used to evaluate sections does not affect the identity. This is a theorem about a given degeneration; no uniform bound on \(m_0\), the number of sections, or their multiplication data is supplied.

[Yang Li, Theorems 1.4 and 1.8](https://arxiv.org/html/2605.00516v1) converts these bases into weak comparison for the non-archimedean potential and then metric SYZ. The theorem uses the class \(c_1(H_t)/|\log|t||\). Replacing \(H\) by \(m_0H\), or rescaling back by \(|\log|t||\), multiplies the Ricci-flat form by a positive constant. The special Lagrangian condition and the probability-measure fraction are unchanged.

This real torus fibration does not conflict with the [torus-chart obstruction](toric-chart-obstruction.md). A real \(T^3\)-fibration on a manifold-open set gives no Zariski-open algebraic chart isomorphic to \((\mathbb C^*)^3\), and gives no rational parametrization of \(X_t\).

## The affine comparison problem

There is also a non-archimedean affine structure in a different scope. [Nicaise–Xu–Yu, Theorem 6.1](https://arxiv.org/html/1802.00287v3) gives an affinoid torus fibration over the complement of the codimension-at-least-two faces of the skeleton of a good minimal dlt-model with reduced special fiber. It induces an integral affine structure there. For algebraic curve degenerations, the required model exists after a finite extension. The theorem concerns the dual complex of that model; it does not assert that its strata are the original coordinate projective spaces or that a chosen polarization has unit tetrahedra as its moment cells.

These conclusions leave specific missing implications in applying [the bound \(r\le8\)](smoothing-affine.md):

* One must relate the affine structure to the **original polarized intersection complex** \(K_r\), rather than just to the dual complex of a modified model.
* Every original tetrahedron must remain a lattice unit tetrahedron with the required compatible quotient fans.
* The original triangle coefficients must be nonnegative, and a zero coefficient must give actual affine continuation in the original complex.

The previously proved bound uses all three conditions. A topological identification of skeletons does not preserve these lattice and polarization data. Semistable modifications can change the strata and subdivide cells, and the pullback of \(H\) can have degree zero on newly introduced curves.

Li's [Remark 4.4](https://arxiv.org/html/2605.00516v1#S4.SS1) leaves the topology of its full-measure affine locus uncontrolled, including the metric-compatible codimension-two assertion. Thus identifying it with the preceding non-archimedean affine structure requires another argument.

## Effect on the research direction

Maximal monodromy now has a strong geometric consequence for any successful candidate smoothing: almost all its Calabi–Yau volume lies in a special Lagrangian torus-fibered region near the degeneration. This supplies no algebraic fibration on a smooth projective fiber and therefore does not place the candidate in the known algebraically fibered bounded class.

The remaining useful target is a comparison theorem preserving the original polarization cells and their local monodromy data, or a new invariant insensitive to modifications. General metric SYZ, simultaneous diagonalization of section filtrations, and existence of an affine structure on a modified skeleton already hold in the stated scopes; assuming they provide that stronger comparison would skip the unresolved step.
