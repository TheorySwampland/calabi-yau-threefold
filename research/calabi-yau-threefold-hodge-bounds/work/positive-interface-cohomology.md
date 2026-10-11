# Positive interface cohomology

Research date: 2026-10-12. This note bounds the degree-zero logarithmic cohomology on double interfaces of the toric boundary curve-blowup class, and deduces a global normalization bound when the positive-component dual complex is a forest. The interface and normalization arguments are deductions here, without independent review. They do not establish that the forest hypothesis follows from projectivity or from the strict Calabi–Yau condition.

## Setting

Let \(\mathcal X\to\Delta\) be a projective semistable degeneration of threefolds with smooth total space and reduced simple normal crossing central fiber \(X=\bigcup_iV_i\). Use the relative logarithmic bundle

\[
E=\left.\Omega^1_{\mathcal X/\Delta}(\log X)\right|_X,
\qquad F_p=\bigwedge^pE,\qquad p\in\{1,2\}.
\]

In particular \(E|_{V_i}=\Omega^1_{V_i}(\log B_i)\), where \(B_i\) is the full boundary coming from the other components. Let \(P=\bigcup_{i\in I_+}V_i\). Suppose each \((V_i,B_i)\), for \(i\in I_+\), is obtained from a smooth projective toric threefold with full toric boundary by the disjoint curve blowups specified in [toric-curve-charge.md](toric-curve-charge.md): each smooth center lies in exactly one boundary divisor, meets the other divisors transversely at distinct smooth boundary points, and avoids the intersection of two of those other divisors. The exceptional divisors are excluded from \(B_i\).

Every connected intersection stratum is counted separately. Thus two components that meet in several disjoint surfaces determine several edges of the dual complex \(K_P\). A forest hypothesis below concerns this full graph, including those repeated edges.

## Interface surface

Let \(S\) be a connected component of an intersection \(V_i\cap V_j\), with \(i\in I_+\), and let \(C\subset S\) be its reduced triple-curve boundary. As a log surface, \((S,C)\) is a smooth complete toric surface with its full toric boundary, possibly blown up at distinct smooth points of that boundary, with the new exceptional curves omitted from \(C\).

Indeed, a center lying in the chosen boundary surface is Cartier there, so its strict transform is still that surface. A center lying in another boundary surface meets the chosen surface in transverse points and blows it up at those points. Such a point lies on precisely one of its toric boundary curves. The hypothesis excluding higher boundary intersections ensures that no corner is blown up. Accordingly the induced boundary is exactly the strict transform of the original boundary.

Write \(f:S\to S_0\) for this surface blowdown, and \(C_0\) for the toric boundary of \(S_0\). The formula for a blowup at a smooth point of one boundary component gives

\[
K_S+C=f^*(K_{S_0}+C_0)\sim0.
\]

There is an injection

\[
H^0\bigl(S,\Omega_S^1(\log C)\bigr)
\hookrightarrow
H^0\bigl(S_0,\Omega_{S_0}^1(\log C_0)\bigr).
\]

To see this, restrict a form to the complement of the finitely many blown-up points, where the two log pairs agree. It extends uniquely across those points because \(\Omega_{S_0}^1(\log C_0)\) is locally free on the smooth surface. Its pullback determines the original section on a dense open set, so the map is injective. On the toric surface the bundle is trivial of rank two. Also \(\Omega_S^2(\log C)=\mathcal O_S(K_S+C)\simeq\mathcal O_S\). Hence

\[
h^0\bigl(S,\Omega_S^1(\log C)\bigr)\le2,
\qquad
h^0\bigl(S,\Omega_S^2(\log C)\bigr)=1.
\tag{1}
\]

No bound on the number of boundary curves or on the toric Picard rank is used in (1).

## Relative residue

Restriction of the relative logarithmic bundle to \(S\) has the residue sequence

\[
0\longrightarrow\Omega_S^1(\log C)
\longrightarrow E|_S
\longrightarrow\mathcal O_S
\longrightarrow0.
\tag{2}
\]

Locally, along a general double point the equation of the degeneration is \(xy=t\); the relative logarithmic relation is \(d\log x+d\log y=0\). Taking the residue in one normal direction gives the last map in (2), and leaves the logarithmic differentials tangent to \(S\). At a triple or quadruple point the other boundary coordinates supply precisely the poles along \(C\). This also shows that (2) is global; it does not require a splitting of the normal bundle.

The exterior square of (2) gives

\[
0\longrightarrow\Omega_S^2(\log C)
\longrightarrow F_2|_S
\longrightarrow\Omega_S^1(\log C)
\longrightarrow0.
\tag{3}
\]

Combining (1)–(3), and using \(h^0(\mathcal O_S)=1\), proves the uniform interface bound

\[
\boxed{h^0(S,F_p|_S)\le3\qquad(p=1,2).}
\tag{4}
\]

The bound concerns the inherited relative logarithmic bundle. In particular the quotient \(\mathcal O_S\) in (2), which remembers the normal direction of the degeneration, must be retained.

The same geometry shows that every triple curve meeting one of the indicated components is an original toric \(\mathbb P^1\), with its two original corner points. Its logarithmic cotangent bundle is \(\mathcal O_{\mathbb P^1}\). The rank-three relative bundle on it has a filtration with three trivial line-bundle quotients, and is therefore trivial because \(H^1(\mathbb P^1,\mathcal O)=0\). This observation is not needed for the forest estimate below.

## Non-toric interface count

The general inequality for total double-surface logarithmic charge was already established in [log-chern-degeneration.md](log-chern-degeneration.md). In the present curve-blowup class it has the following concrete interpretation: zero surface charge means that the interface itself is a toric log surface, while positive charge counts its boundary-point modifications exactly.

Suppose now that every component outside \(P\) is toric with its full boundary. For a double surface \((S,C)\), define its intrinsic logarithmic surface charge by

\[
\kappa(S)=\deg c_2\bigl(T_S(-\log C)\bigr).
\]

If \((S,C)\) is obtained from a toric log surface by \(k\) of the boundary-point blowups above, then \(\kappa(S)=k\). Indeed, the open surface gains one affine line at each blowup, and the logarithmic Chern–Gauss–Bonnet formula gives \(\kappa(S)=e(S\setminus C)\); equivalently the same increment follows directly from the surface Chern formula. In particular \(\kappa(S)=0\) precisely when no such point modification occurs in this presentation.

Each puncture of a curve center in \(V_i\) produces one point blowup on the other boundary surface through that puncture. Therefore

\[
\sum_{S\subset B_i}\kappa(S)=\sum_jr_{ij}.
\tag{4a}
\]

The left side is intrinsic, even if the same interface has different toric presentations from its two adjacent components. Formula (2) gives another explanation: \(c_2(E|_S)=c_2(\Omega_S^1(\log C))\), so intersecting the component logarithmic second Chern class with its total boundary gives the same sum.

A surface with \(\kappa(S)>0\) cannot meet a toric component, whose boundary surfaces are toric log surfaces. Consequently every such surface has both adjacent components in \(P\). Summing (4a) over all components counts each interface twice. With the very ample charge budget of the component theorem,

\[
\boxed{
2\sum_{\text{double }S}\kappa(S)
=\sum_{i,j}r_{ij}\le4c,
\qquad
\#\{S:\kappa(S)>0\}\le2c.
}
\tag{4b}
\]

Thus the number of non-toric double interfaces is controlled even without a forest assumption. This does not count the zero-charge toric interfaces, which can still occur in the normalization complex. It also does not bound the cohomology of a local system on their complement merely by counting the omitted non-toric interfaces.

## Normalization bound

Let \(s=|I_+|\), let \(e\) be the number of connected double surfaces with both component indices in \(I_+\), and put

\[
a_p=\sum_{i\in I_+}h^1(V_i,F_p|_{V_i}).
\]

The normalization resolution of \(F_p|_P\) is obtained by tensoring the usual alternating intersection resolution of \(\mathcal O_P\) by the locally free bundle \(F_p|_P\). Its cohomology spectral sequence has

\[
E_1^{a,b}=
\bigoplus_{i_0<\cdots<i_a\in I_+}
H^b(V_{i_0}\cap\cdots\cap V_{i_a},F_p),
\]

with disconnected intersections split into their connected components. Total degree one receives contributions only from \((a,b)=(0,1)\) and \((1,0)\). The latter is a subquotient of the direct sum of the interface section spaces. Thus (4) gives, without a forest assumption,

\[
\boxed{h^1(P,F_p|_P)\le a_p+3e.}
\tag{5}
\]

Higher intersections impose compatibility relations and can reduce this upper bound; they do not create an additional total-degree-one term.

There is a stronger form that retains the degree-zero cancellation. Put \(u_p=\sum_i h^0(V_i,F_p|_{V_i})\). In the row of section spaces, the first differential has rank \(u_p-h^0(P,F_p|_P)\). Therefore

\[
\boxed{
h^1(P,F_p|_P)-h^0(P,F_p|_P)
\le
\sum_i\bigl(h^1(V_i,F_p|_{V_i})-h^0(V_i,F_p|_{V_i})\bigr)+3e.
}
\tag{5a}
\]

This remains true when there are higher intersections: replacing the kernel of the next differential by the whole degree-one section space only enlarges the right-hand side.

If \(K_P\) is a forest with \(r\) connected components, then \(e=s-r\), and there are no triple intersections involving only components of \(P\). Formula (5) becomes

\[
\boxed{h^1(P,F_p|_P)\le a_p+3(s-r).}
\tag{6}
\]

Equivalently, the short normalization resolution in this case yields an exact sequence

\[
0\longrightarrow
\operatorname{coker}\!\left(
\bigoplus_iH^0(V_i,F_p|_{V_i})
\longrightarrow\bigoplus_SH^0(S,F_p|_S)
\right)
\longrightarrow H^1(P,F_p|_P)
\longrightarrow
\ker\!\left(
\bigoplus_iH^1(V_i,F_p|_{V_i})
\longrightarrow\bigoplus_SH^1(S,F_p|_S)
\right)
\longrightarrow0.
\]

This identifies exactly the normalization cokernel that prevents one from replacing the cohomology of the union by the sum of component cohomologies.

## Charge and scope

When a common relative very ample integral polarization restricts to \(H_i\), let \(q_i=c_2(T_{V_i}(-\log B_i))\cdot H_i>0\) for the components in \(P\), and assume \(\sum_iq_i\le c\). The component theorem in [toric-curve-charge.md](toric-curve-charge.md) gives

\[
s\le c,\qquad a_1\le c-s,\qquad
a_2\le\frac{c^2+5c}{2}.
\]

These can be substituted in (6). A bound for a Calabi–Yau smoothing additionally needs the toric-cluster contribution and the connecting maps of [toric-log-hodge-localization.md](toric-log-hodge-localization.md). This note establishes the interface input to that step, rather than identifying \(H^1(P,F_p|_P)\) with the nearby Hodge group.

For use with (5a), the residue sequences in the component calculation give exact differences, not merely upper bounds. If \(N_i\) is the number of curve centers on \(V_i\), and \(g_{ij},r_{ij}\) are their genera and puncture counts, then

\[
\begin{aligned}
h^1(V_i,F_1|_{V_i})-h^0(V_i,F_1|_{V_i})&=N_i-3,\\
h^1(V_i,F_2|_{V_i})-h^0(V_i,F_2|_{V_i})&=
\sum_j(g_{ij}+r_{ij}-1)-3.
\end{aligned}
\tag{7}
\]

Indeed, in each case the residue sequence has a middle source of dimension three, an intervening residue space of dimension \(N_i\) or \(\sum_j(g_{ij}+r_{ij}-1)\), and zero subsequent degree-one cohomology for the full-boundary toric complement. The residue-map rank cancels in the difference.

If the nearby fiber is strict Calabi–Yau, logarithmic Hodge comparison gives \(H^0(X,F_p)=0\) for \(p=1,2\). In the localization sequence, the connecting map from \(H^0(P,F_p|_P)\) to the degree-two toric-cluster term is then injective. Consequently it is precisely the left-hand side of (5a), rather than \(h^1(P,F_p|_P)\) alone, that enters the resulting upper bound after this injection is used. This is the global cancellation that makes (7) useful; controlling the residual toric term still requires its own topological hypotheses.

Neither the positive charge budget nor the strict Calabi–Yau vanishings alone have been shown here to bound \(e\), or to force \(K_P\) to be a forest. A proof using this note must retain the stated graph hypothesis, supply a bound on the relevant normalization cokernel, or justify a semistable modification that controls it.
