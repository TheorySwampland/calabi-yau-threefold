# Forest degeneration Hodge bound

**Scope correction (2026-10-12).** [Boundary balance forces a cycle](boundary-balance-cycle.md) proves that every non-toric component in the original toric/disjoint boundary-curve blowup class has at least two incident bad double-surface cells. Hence its nonempty positive subcomplex cannot be a forest. The remaining all-toric case is also impossible under the projectivity, strict Calabi–Yau, and finite-fundamental-group assumptions below. **The full stated conjunction of hypotheses is empty; this note does not establish a realized bounded subclass of Calabi–Yau threefolds.**

Research date: 2026-10-12. The conditional calculation below is retained to record the cancellation of degree-zero logarithmic forms and its interaction with the component Chern estimates. The general forest topology and local-system lemma in [toric-dual-forest-bound.md](toric-dual-forest-bound.md) remains valid under its own hypotheses. Neither this scope correction nor the boundary-balance argument changes the separate cancellation for graph-shaped **toric** clusters in [toric-log-hodge-localization.md](toric-log-hodge-localization.md).

## Conditional calculation

Let \(\mathcal X\to\Delta\) be a projective semistable degeneration with smooth total space and connected reduced simple normal crossing central fiber \(X=\bigcup_iV_i\). Suppose:

* A nearby fiber \(X_t\) is a smooth projective threefold with \(K_{X_t}\simeq\mathcal O_{X_t}\), \(h^1(\mathcal O_{X_t})=h^2(\mathcal O_{X_t})=0\), and finite fundamental group.
* Every log pair \((V_i,B_i)\), with its full double-surface boundary, is either a smooth projective toric threefold with its full toric boundary, or one of the disjoint boundary-curve blowups specified in [toric-curve-charge.md](toric-curve-charge.md). The exceptional divisors of these blowups are excluded from \(B_i\).
* A relative very ample integral line bundle \(H\) is given.
* The induced dual subcomplex \(K_P\) of the non-toric components is a forest. Connected strata are counted separately, so parallel double-surface edges already violate this condition.

Write

\[
c=c_2(X_t)\cdot H_t,\qquad
N=\sum_i N_i,\qquad
G_{\log}=\sum_{i,j}(g_{ij}+r_{ij}-1),
\]

where \(N_i\) is the number of curve centers on the \(i\)-th modified component, and \(g_{ij}\), \(r_{ij}\) are their genera and puncture counts as in the component note.

The formal implication is

\[
\boxed{
h^{1,1}(X_t)\le N\le c,\qquad
h^{2,1}(X_t)\le G_{\log}\le\frac{c^2+5c}{2}.
}
\tag{1}
\]

If the full dual complex \(K\) is simply connected, the first inequalities improve to

\[
\boxed{
h^{1,1}(X_t)\le N-3,\qquad
h^{2,1}(X_t)\le G_{\log}-3.
}
\tag{2}
\]

In particular (2) applies when \(X_t\) itself is simply connected. The finite-fundamental-group statement (1) involves no bound on the order of that group.

The all-toric case is impossible: the argument below would identify \(h^{1,1}(X_t)\) with degree-one cohomology of a local system on a closed three-manifold with finite fundamental group, which vanishes. That contradicts projectivity. Boundary balance excludes the other possibility, a nonempty positive forest, so no degeneration satisfies all the displayed assumptions.

Thus (1)–(2) are conditional numerical implications with empty scope in this original component class. Their derivation records a reusable cancellation pattern, but it provides no Hodge bound for any realized smoothing in that class.

## Topology supplied by the component class

Every component boundary dual complex is the two-sphere of its original toric fan. The permitted blowup centers meet only one boundary component generically, meet the other components transversely, and avoid all boundary corners; the strict-boundary operation therefore preserves this dual complex.

These boundary complexes are the vertex links in the full dual complex \(K\). Thus \(K\) is a closed PL three-manifold. All connected intersection strata have vanishing higher structure-sheaf cohomology: the threefold components are blowups of toric varieties, the double surfaces are toric surfaces or point blowups of them, and the triple curves and quadruple points are rational curves and points. Normalization gives

\[
H^q(X,\mathcal O_X)=H^q(K,\mathbf C).
\tag{3}
\]

Semistable Hodge base change and the nearby Calabi–Yau conditions make \(K\) a rational homology three-sphere. In particular it is orientable. The specialization surjection

\[
\pi_1(X_t)\twoheadrightarrow\pi_1(K)
\tag{4}
\]

makes its fundamental group finite. The precise argument and its source, Kollár–Xu §34, are recorded in [toric-dual-forest-bound.md](toric-dual-forest-bound.md).

Thus the topological hypotheses of that note follow here from the component class and finite \(\pi_1(X_t)\); no additional maximal-degeneration assumption is needed. The toric boundaries already give a three-dimensional dual complex.

## Logarithmic cancellation

Put

\[
E=\Omega^1_{\mathcal X/\Delta}(\log X)|_X,\qquad
F_p=\bigwedge^pE,\quad p=1,2.
\]

Let \(P\) be the union of the non-toric components, \(Z\) the union of the toric components, \(s\) the number of components of \(P\), and \(r\) the number of trees in \(K_P\). The forest has \(s-r\) edges.

The toric normalization gives a rank-three local system \(L\) on \(K_Z\). Removing a regular neighborhood of \(K_P\) removes exactly \(r\) balls from \(K\). Hence \(L\) extends to \(\overline L\) on \(K\), and the finite-cover calculation in [toric-dual-forest-bound.md](toric-dual-forest-bound.md) gives

\[
H^1(K_Z,\bigwedge^{3-p}L)=0,\qquad
h^2(K_Z,\bigwedge^{3-p}L)=3r-a_p,
\]

where

\[
a_p=h^0(K,\bigwedge^{3-p}\overline L)\ge0.
\]

The strict Calabi–Yau vanishings give \(H^0(X,F_p)=0\). They make the connecting map from \(H^0(P,F_p|_P)\) into the toric correction injective. Consequently the localization formula is exact:

\[
h^{p,1}(X_t)
=h^1(P,F_p|_P)-h^0(P,F_p|_P)+3r-a_p.
\tag{5}
\]

The degree-zero term is essential to the bound.

Every connected double surface \(S\) of two components in \(P\) satisfies

\[
h^0(S,F_p|_S)\le3.
\]

The relative residue sequence on \(S\) and the normalization argument are proved in [positive-interface-cohomology.md](positive-interface-cohomology.md). Retaining the degree-zero term in normalization gives

\[
h^1(P,F_p|_P)-h^0(P,F_p|_P)
\le
\sum_{V_i\subset P}
\left(h^1(V_i,F_p|_{V_i})-h^0(V_i,F_p|_{V_i})\right)
+3(s-r).
\tag{6}
\]

For a modified toric component, the residue calculation in the same note gives the exact differences

\[
\begin{aligned}
h^1(V_i,F_1)-h^0(V_i,F_1)&=N_i-3,\\
h^1(V_i,F_2)-h^0(V_i,F_2)
&=\sum_j(g_{ij}+r_{ij}-1)-3.
\end{aligned}
\tag{7}
\]

Substitute (7) into (6), then into (5). The three-dimensional toric section spaces cancel:

\[
\boxed{
h^{1,1}(X_t)\le N-a_1,\qquad
h^{2,1}(X_t)\le G_{\log}-a_2.
}
\tag{8}
\]

If \(K\) is simply connected, both extended local systems are trivial of rank three, so \(a_1=a_2=3\). This proves the first inequalities in (1)–(2).

## Polarization budget

For each curve center there is an actual smooth complementary section \(\Sigma_{ij}\) in its exceptional divisor. The Chern-cycle formula in [toric-curve-charge.md](toric-curve-charge.md) gives

\[
c_2(T_{V_i}(-\log B_i))
=\sum_j[\Sigma_{ij}].
\]

With \(d_{ij}=H_i\cdot\Sigma_{ij}\), the relative Chern specialization identity is

\[
c=\sum_{i,j}d_{ij}.
\tag{9}
\]

Every \(d_{ij}\) is a positive integer, so \(N\le c\). The same component calculation gives

\[
g_{ij}\le\frac{(d_{ij}-1)(d_{ij}-2)}2,\qquad
r_{ij}\le4d_{ij}.
\]

Therefore

\[
G_{\log}
\le\frac12\sum_{i,j}(d_{ij}^2+5d_{ij})
\le\frac{c^2+5c}{2}.
\tag{10}
\]

This completes (1). The very ampleness in the hypotheses is used here on the actual smooth sections. Pulling a polarization to a semistable modification can make it merely nef, which does not supply these inequalities on newly inserted components.

For comparison with the existing global Euler estimate, [fixed-chern.md](fixed-chern.md) records \(e(X_t)+6c>0\) for \(c>0\). Since the Euler characteristic is even, (1) then implies

\[
h^{2,1}(X_t)\le4c-1,\qquad
h^{1,1}(X_t)+h^{2,1}(X_t)\le5c-1.
\tag{11}
\]

If \(K\) is simply connected, the corresponding formal estimates are \(h^{2,1}\le4c-4\) and Hodge sum at most \(5c-7\). At \(c=12\), the formal Hodge-sum bounds would be \(59\) in the finite-fundamental-group case and \(53\) in the simply connected case. They are not bounds established here for an existing degeneration family, because the full hypotheses have no realization. These linear implications use the additional published Euler estimate; (1)–(2) do not.

## Remaining case

In the original component class, [boundary balance](boundary-balance-cycle.md#forest-consequence) forces a cycle in every nonempty connected component of the bad graph. Such a graph is a subgraph of the positive subcomplex. A regular neighborhood of a graph with cycles has positive-genus boundary, and deleting it may introduce new monodromy for the logarithmic local system. The extension to \(K\), the vanishing of degree-one local-system cohomology, and formula (5) then need not hold in this form.

Only finitely many double surfaces in this component class can be non-toric: their logarithmic surface charge counts the boundary-point blowups, and the total charge is at most \(2c\). Nevertheless, many toric interfaces may remain. Subdividing the dual complex does not by itself remove cycles from the actual non-toric subcomplex, nor prove compatibility with a relative very ample polarization.

The unresolved geometric question for this component class is therefore whether its unavoidable cycles and their logarithmic holonomy can contribute arbitrarily many surviving classes at fixed \(c\), or whether projective semistable geometry supplies a further restriction. The present calculation does not resolve a nonempty subclass. Its general forest-localization argument remains available for other geometric settings in which the forest hypothesis and the required component estimates can actually hold.
