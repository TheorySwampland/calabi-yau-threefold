# Bound for the subdivided positive interface

Research date: 2026-10-12. This note gives a controlled degree-two semistable modification for the component class in [toric-curve-charge.md](toric-curve-charge.md). It bounds the normalization contribution from interfaces between the resulting non-toric components in terms of the original charge. The construction and bounds are deductions here. They do not bound the twisted degree-two cohomology of the remaining toric region, and do not prove uniform boundedness of Calabi–Yau Hodge numbers.

## Hypothesis

Let \(\mathcal X\to\Delta\) be a projective semistable degeneration of threefolds with smooth total space, reduced simple normal crossing central fibre \(X=\bigcup_iV_i\), and strict projective Calabi–Yau smooth fibre. Let

\[
E=\left.\Omega^1_{\mathcal X/\Delta}(\log X)\right|_X,
\qquad F_p=\bigwedge^pE,
\qquad E|_{V_i}=\Omega^1_{V_i}(\log B_i).
\]

Every component pair is required to be of one of the following forms:

* A smooth projective toric threefold with its full reduced toric boundary.
* The blowup of such a toric pair along pairwise disjoint smooth connected curves, each contained in exactly one boundary divisor, transverse to the other boundary divisors, and avoiding their pairwise intersections. The new boundary consists of the strict transforms of the original toric boundary; the exceptional divisors are excluded.

In the second case retain the notation \(N_i,g_{ij},r_{ij}\) of [toric-curve-charge.md](toric-curve-charge.md). Thus \(r_{ij}\) counts the punctures of the \(j\)-th centre by the other boundary components. Assume that the original relative polarization restricts to a very ample integral \(H_i\) on every \(V_i\), and put

\[
q_i=c_2(E|_{V_i})\cdot H_i,
\qquad c=\sum_iq_i=c_2(X_t)\cdot H_t.
\]

The established component bounds give

\[
\sum_iN_i\le c,\qquad
R:=\sum_{i,j}r_{ij}\le4c,
\tag{1}
\]

and

\[
\sum_i h^1(V_i,F_1|_{V_i})\le c,
\qquad
\sum_i h^1(V_i,F_2|_{V_i})\le\frac{c^2+5c}{2}.
\tag{2}
\]

Use one cell of the dual complex for each connected intersection stratum. In particular, different connected surfaces in the intersection of the same two components are different edges.

## Double surface

Let \(S\) be a connected double surface and let \(C_S\) be its triple-curve boundary. Viewed from either adjacent component, \((S,C_S)\) is a smooth toric surface with full boundary, blown up at finitely many distinct smooth points of that boundary, with exceptional curves excluded from the new boundary. Blowing up a centre contained in \(S\) does not change \(S\), since that centre is Cartier on the surface. The point blowups arise precisely from punctures of centres contained in other boundary divisors.

Write \(a_S\) for the number of these point blowups. The residue sequence is

\[
0\longrightarrow\Omega^1_S(\log C_S)
\longrightarrow E|_S
\longrightarrow\mathcal O_S
\longrightarrow0.
\tag{3}
\]

Consequently

\[
a_S=\int_Sc_2(E|_S)
=c_2\bigl(\Omega^1_S(\log C_S)\bigr)
=e(S\setminus C_S).
\tag{4}
\]

The first expression in (4) is intrinsic to the common restricted bundle. Thus the counts from the two adjacent components agree. Call \(S\) bad when \(a_S>0\), and good when \(a_S=0\). If one adjacent component is toric, then \(E|_S\) is trivial, so \(S\) is good. Every bad edge therefore has two positive-charge endpoints.

Let \(\mathcal B\) be the set of bad edges, \(B=|\mathcal B|\), and \(A=\sum_{S\in\mathcal B}a_S\). Counting punctures on both sides of each surface gives

\[
\boxed{2A=R,\qquad B\le A\le2c.}
\tag{5}
\]

For a good surface, \(\Omega^1_S(\log C_S)\simeq\mathcal O_S^2\), and (3) splits because \(S\) is rational. Hence \(E|_S\simeq\mathcal O_S^3\).

For a bad surface, adding its exceptional curves back to the logarithmic boundary leaves the original two-dimensional torus as complement. The residue sequence, exactly as in the threefold calculation of [toric-curve-charge.md](toric-curve-charge.md), gives

\[
h^0\bigl(S,\Omega^1_S(\log C_S)\bigr)\le2,
\qquad
h^1\bigl(S,\Omega^1_S(\log C_S)\bigr)\le a_S.
\]

Since \(K_S+C_S\sim0\), \(\Omega^2_S(\log C_S)\simeq\mathcal O_S\). Apply (3), its exterior-square sequence, and \(H^1(S,\mathcal O_S)=H^2(S,\mathcal O_S)=0\). For \(p=1,2\),

\[
\boxed{h^0(S,F_p|_S)\le3,\qquad h^1(S,F_p|_S)\le a_S.}
\tag{6}
\]

The centres avoid all triple boundary points of each original toric threefold. Their blowups preserve the incidence of its boundary divisors. Thus two distinct boundary divisors on any \(V_i\) intersect in at most one connected curve, and three distinct boundary divisors intersect in at most one point. This local simplicity is essential to the edge count below; it is not asserted for arbitrary log Calabi–Yau components.

## Coherent subdivision

Make the base change \(t=s^2\) and normalize. In a local semistable chart, its toroidal cone has height-one slice identified with the dilated simplex \(2\Delta^r\), where \(r\le3\). The only lattice points of these simplices are the original vertices and the midpoints of original edges. There are no new vertices in the relative interior of an original triangle or tetrahedron.

Subdivide each triangular face into its four midpoint triangles. A tetrahedron then consists of four corner tetrahedra and a central octahedron. Triangulate the octahedron along one of its three opposite-vertex diagonals. Every resulting tetrahedron is unimodular.

The following global rational height assignment makes the subdivision coherent and controls its diagonals:

\[
h(v)=0\text{ at original vertices},\qquad
h(m_e)=
\begin{cases}
-1-\varepsilon,&e\text{ good},\\
-1,&e\text{ bad},
\end{cases}
\tag{7}
\]

where \(0<\varepsilon<1/4\), followed by a sufficiently smaller generic rational perturbation of the midpoint heights.

To check that all corner tetrahedra remain lower facets, put \(d_e=-h(m_e)\). The required inequalities are \(d_{jk}<d_{ij}+d_{ik}\); they hold because all \(d_e\) lie sufficiently close to the interval \([1,1+\varepsilon]\). They also preserve the prescribed midpoint subdivision of each triangular face. In the central octahedron, the lower triangulation chooses the opposite pair with smallest sum of heights. A pair containing a good midpoint has sum strictly below \(-2\), whereas a bad–bad pair has sum close to \(-2\). Therefore

\[
\boxed{\text{a bad–bad opposite diagonal occurs only when all six original edges are bad.}}
\tag{8}
\]

The heights are assigned to global edge cells, so they agree on every shared face, including when the dual complex has multiple cells with the same vertex labels. Their lower hulls give a coherent subdivision of the toroidal cone complex. The associated projective toroidal modification is smooth and semistable because the subdivision is unimodular and all ray generators have height one. Denote the resulting family by \(\mathcal X'\to\Delta_s\), its central fibre by \(X'\), and its relative logarithmic bundle by \(E'\).

This modification preserves the smooth fibres up to base change. Logarithmic étaleness gives \(E'\simeq f^*E\) on the central fibre, with the base change understood. The local logarithmic differential calculation is the standard one for toroidal blowups; see [Illusie, *Logarithmic spaces (according to K. Kato)*, p.190](https://mathweb.ucsd.edu/~ssahai/Logarithmic_geometry_illusie.pdf).

## New component

The strict transforms of original components map birationally to those components. Their logarithmic cohomology is unchanged by pullback and the vanishing of higher direct images of the structure sheaf for proper birational morphisms between smooth varieties.

Each new component \(W_S\) corresponds to the midpoint of a double surface \(S\), and has a proper map \(g:W_S\to S\). Its generic fibre is a split \(\mathbb P^1\), with the two endpoint sections visible in the local resolution of \(xy=s^2\). It is birational over \(S\) to a smooth \(\mathbb P^1\)-bundle \(p:Q\to S\), for example the normal-bundle compactification \(Q=\mathbb P_S(\mathcal O_S\oplus N_{S/V_i})\).

The assertion

\[
Rg_*\mathcal O_{W_S}\simeq\mathcal O_S
\tag{9}
\]

does not require flatness of \(g\). Resolve the graph over \(S\), obtaining proper birational maps \(\mu:R\to W_S\) and \(\nu:R\to Q\) between smooth projective varieties. Smooth varieties have rational singularities, so \(R\mu_*\mathcal O_R=\mathcal O_{W_S}\) and \(R\nu_*\mathcal O_R=\mathcal O_Q\). Hence

\[
Rg_*\mathcal O_{W_S}
=R(g\mu)_*\mathcal O_R
=Rp_*R\nu_*\mathcal O_R
=Rp_*\mathcal O_Q
=\mathcal O_S.
\]

For the birational vanishing used here, see also [Popa, *Hodge theory and singularities*, Exercise 1.2.5](https://people.math.harvard.edu/~mpopa/265/Math265-notes.pdf).

Since \(E'|_{W_S}=g^*(E|_S)\), projection formula now gives, for every \(q\),

\[
H^q(W_S,\bigwedge^pE'|_{W_S})
\simeq H^q(S,F_p|_S).
\tag{10}
\]

For good \(S\), the logarithmic bundle on \(W_S\) is trivial, and \(W_S\) is rational by its birational \(\mathbb P^1\)-bundle description. The equality classification recorded in [log-chern-degeneration.md](log-chern-degeneration.md#equality-component) expresses the pair as a toric bundle over a finite étale quotient of an abelian variety. Since \(W_S\) is rationally connected and such a quotient has no rational curves, the base is a point. Thus \(W_S\), with its full boundary, is toric. For bad \(S\), (4) and (9) give a nonzero effective logarithmic second Chern class, and (6) bounds each relevant \(h^1\) by \(a_S\).

Let \(P'\) consist of the strict transforms of the original positive components together with the \(B\) bad midpoint components. All remaining components are toric. The old positive vertices no longer meet one another. Equations (2), (5), and (10) yield

\[
\sum_{V\subset P'}h^1(V,\bigwedge^1E'|_V)\le3c,
\qquad
\sum_{V\subset P'}h^1(V,\bigwedge^2E'|_V)
\le\frac{c^2+9c}{2}.
\tag{11}
\]

## Interface count

For each original vertex \(v\), let \(d_v\) be its number of incident bad edges. Then \(\sum_vd_v=2B\). Let \(T_{\mathrm{bad}}\) count original tetrahedra whose six edges are bad. The incidence property established after (6) gives

\[
T_{\mathrm{bad}}\le\frac14\sum_v\binom{d_v}{3}.
\tag{12}
\]

Indeed, at each original vertex, a choice of three incident bad boundary divisors determines at most one quadruple point; every all-bad tetrahedron contributes four such choices.

There are only three types of edges with both endpoints in \(P'\):

* An old positive vertex joined to a bad midpoint: at most \(2B\).
* Two bad midpoints joined within an original triangular face: at most \(\sum_v\binom{d_v}{2}\), because their shared original vertex sees at most one connected intersection curve.
* An opposite bad–bad midpoint diagonal in an original tetrahedron: at most \(T_{\mathrm{bad}}\), by (8).

Thus the number \(e(P')\) of connected positive–positive double surfaces satisfies

\[
\boxed{
e(P')\le 2B+\sum_v\binom{d_v}{2}
+\frac14\sum_v\binom{d_v}{3}
\le 2B+\binom{2B}{2}+\frac14\binom{2B}{3}.
}
\tag{13}
\]

In particular, define the deliberately coarse polynomial bound

\[
M(c)=4c+\binom{4c}{2}+\frac14\binom{4c}{3}.
\tag{14}
\]

Then \(e(P')\le M(c)\). The count remains valid for multiple cells in the original dual complex; it uses simplicity of each component's toric boundary incidence, rather than an unsupported global simpliciality assumption.

Every double interface in \(P'\) has at most three sections of \(\bigwedge^pE'\), for \(p=1,2\). An old–midpoint interface maps birationally to a bad surface, so this follows from (6). A midpoint–midpoint interface maps either to an original triple curve or to a quadruple point. Each original triple curve is \(\mathbb P^1\) with its two toric boundary points. Its iterated residue sequence expresses \(E\) as an extension of \(\Omega^1_{\mathbb P^1}(\log\{0,\infty\})\simeq\mathcal O\) by \(\mathcal O^2\), which splits. Hence its restricted \(E\) is trivial of rank three; the same is immediate at a point. Pullback to a connected projective interface again has three sections.

The normalization spectral sequence, retaining only its total-degree-one terms for an upper bound, now gives

\[
h^1(P',\bigwedge^pE'|_{P'})
\le\sum_{V\subset P'}h^1(V,\bigwedge^pE'|_V)+3e(P').
\]

Together with (11)–(14), this proves

\[
\boxed{
\begin{aligned}
h^1(P',E'|_{P'})&\le3c+3M(c),\\
h^1(P',\bigwedge^2E'|_{P'})&\le\frac{c^2+9c}{2}+3M(c).
\end{aligned}}
\tag{15}
\]

Higher intersections impose additional compatibility relations and cannot invalidate this upper bound. No forest assumption on the positive dual complex was used.

## Scope

The construction is projective and preserves the original polarized smooth fibre after base change. However, the pullback of the original relative polarization is generally only nef on the modified central fibre. It has degree zero on the new vertical fibres. A relatively ample polarization on the modified family may require changing or multiplying its restriction to the smooth fibre. Accordingly, this proof does not reapply the original charge budget to such a new polarization: all bounds in (15) are derived from the original very ample component data, (1)–(6), and cohomological pullback.

The bounds control the positive-union interface term after one specified modification. They do not bound the cohomology of the original positive union before modification, and they do not assert that arbitrary refinements preserve that cohomology.

Finally, [toric-log-hodge-localization.md](toric-log-hodge-localization.md) still contains the correction

\[
H^2(K_{Z'},L')\quad\text{or}\quad
H^2(K_{Z'},\bigwedge^2L'),
\]

for the remaining toric union \(Z'\). A bounded positive-interface graph does not by itself control these twisted groups: cycles, their embedding in the full dual complex, and local-system monodromy remain. Thus (15) removes the unbounded normalization-interface count in this restricted component class, but leaves the toric twisted-cohomology obstruction unresolved.
