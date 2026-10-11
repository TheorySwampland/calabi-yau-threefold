# Boundary section rank

Research date: 2026-10-12. This note sharpens the section term in [localization-rank-obstruction.md](localization-rank-obstruction.md) for the original toric boundary-curve blowup class and its controlled subdivision. The proof uses injective evaluation at boundary corners, including the residue extension on every bad midpoint component. It gives a bound by the number of connected positive pieces, and then by the original Chern charge.

The statements are deductions here. They retain all original component and very ample polarization hypotheses of [subdivided-interface-bound.md](subdivided-interface-bound.md); they do not apply to arbitrary logarithmic Calabi–Yau components.

## Result

Use the original degeneration, controlled degree-two modification, and notation of [subdivided-interface-bound.md](subdivided-interface-bound.md). Thus
\[
X' = Z'\cup P',\qquad
E'=\Omega^1_{\mathcal X'/\Delta'}(\log X')|_{X'},
\qquad F'_p=\bigwedge^pE',
\]
where \(Z'\) consists of the toric components and \(P'\) consists of the strict transforms of the original non-toric components and the bad double-surface midpoint components.

Let \(s\) be the number of original non-toric components, let \(r=b_0(P')\), and let \(c=c_2(X_t)\cdot H_t\) be the original charge. If \(P'\ne\varnothing\), then for \(p=1,2\),
\[
\boxed{
h^0(P',F'_p|_{P'})
\le 2r\le s\le c.
}
\tag{1}
\]
The zero group satisfies the same bound when \(P'=\varnothing\).

The first inequality also holds on the original positive union \(P\):
\[
h^0(P,F_p|_P)\le2b_0(P).
\tag{2}
\]
The comparison \(2b_0(P)\le s\) follows from the same bad-graph argument. The controlled subdivision is needed for the established bound on \(h^1(P',F'_p)\), but not for the original corner-evaluation observation.

In particular, if \(P'\) is connected, then
\[
\boxed{h^0(P',F'_p|_{P'})\le2.}
\tag{3}
\]

## Original component

Let \(V\) be obtained from a toric pair \((\overline V,\overline B)\) by the nonempty collection of disjoint curve blowups in the original hypotheses. Write \(B\) for the strict-transform boundary and \(Q\) for the sum of exceptional divisors.

The pair \((V,B+Q)\) is a smooth normal crossing compactification of the original three-dimensional torus. Its global logarithmic forms are the toric character forms:
\[
H^0(V,\Omega_V^p(\log(B+Q)))
=\bigwedge^p(M_{\overline V}\otimes\mathbb C),
\qquad p=1,2.
\tag{4}
\]
This is the logarithmic Hodge calculation used in [toric-curve-charge.md](toric-curve-charge.md). The inclusion which discards poles on \(Q\) places \(H^0(V,F_p)\) inside the three-dimensional space in (4).

Choose one centre \(\Gamma\subset\overline D_0\), with host boundary ray \(v_0\). At the generic point of its exceptional divisor, the residue of \(d\log\chi^m\) is
\[
\langle m,v_0\rangle.
\]
The ray is primitive, so this residue is a nonzero linear functional on the space of logarithmic one-forms. Hence \(h^0(V,F_1)\le2\).

The residue map is also nonzero on the logarithmic two-forms in (4). Choose \(m\) with \(\langle m,v_0\rangle=1\). The open centre is a positive-dimensional curve in the two-dimensional torus of \(\overline D_0\). Therefore some character \(n\in v_0^\perp\) is nonconstant on it. At the generic exceptional point,
\[
\operatorname{res}_Q
(d\log\chi^m\wedge d\log\chi^n)
=
d\log(\chi^n|_\Gamma),
\]
pulled back from \(\Gamma\), and this is nonzero. Thus
\[
\boxed{h^0(V,F_p)\le2\qquad(p=1,2).}
\tag{5}
\]

Every corner of \((V,B)\) is an original toric fixed point. The centres avoid those points. At each such corner \(x\), evaluation of the character forms identifies the full space in (4) with the fibre of \(\bigwedge^p\Omega^1_{\overline V}(\log\overline B)\). Its restriction gives an injection
\[
\boxed{H^0(V,F_p)\hookrightarrow(F_p)_x.}
\tag{6}
\]
In particular restriction to any boundary divisor is injective, because that divisor contains a boundary corner.

## Bad surface

Let \((S,C)\) be a bad double surface. It is a smooth complete toric surface blown up at a nonempty collection of distinct points on the smooth toric boundary, with exceptional curves excluded. Set
\[
A=\Omega_S^1(\log C).
\]
Adding the exceptional curves back gives a logarithmic compactification of a two-dimensional torus, with two-dimensional space of global logarithmic one-forms. At least one nonzero exceptional residue must vanish to obtain a section of \(A\). Therefore
\[
h^0(S,A)\le1.
\tag{7}
\]
All boundary corners are unchanged original toric fixed points, so
\[
H^0(S,A)\longrightarrow A_x
\quad\text{is injective at every boundary corner }x.
\tag{8}
\]

For the ambient inherited logarithmic bundle \(E_S=E|_S\), the normal-residue sequence is
\[
0\longrightarrow A\longrightarrow E_S
\longrightarrow\mathcal O_S\longrightarrow0.
\tag{9}
\]
It need not split. Since \(\det A=K_S+C\simeq\mathcal O_S\), its exterior-square sequence is
\[
0\longrightarrow\mathcal O_S
\longrightarrow\bigwedge^2E_S
\longrightarrow A\longrightarrow0.
\tag{10}
\]
Equations (7), (9), and (10) give
\[
h^0(S,\textstyle\bigwedge^pE_S)\le2
\qquad(p=1,2).
\tag{11}
\]

They also prove injective corner evaluation. For \(p=1\), a section vanishing at a corner has zero constant normal residue; it consequently comes from \(H^0(S,A)\), and is zero by (8). For \(p=2\), its image in \(H^0(S,A)\) vanishes at the corner and is zero by (8); the section then comes from the constant subbundle in (10), where vanishing at one point forces it to be zero. Thus
\[
\boxed{
H^0(S,\textstyle\bigwedge^pE_S)
\hookrightarrow(\textstyle\bigwedge^pE_S)_x
\quad(p=1,2).
}
\tag{12}
\]
This argument does not replace \(E_S\) by \(A\oplus\mathcal O_S\); the possibly nonsplit extension is retained throughout.

## Modified component

For a strict transform \(V'\) of an original component, logarithmic pullback and \(R f_*\mathcal O_{V'}=\mathcal O_V\) preserve the global sections in (5). Every quadruple point on \(V'\) maps to an original quadruple point: a top-dimensional simplex in the controlled subdivision lies in an original top-dimensional simplex. At that point the pullback fibre is the original fibre. Thus (6) gives injective evaluation on \(V'\).

For a bad midpoint component \(W_S\to S\), the controlled-subdivision calculation gives
\[
R g_*\mathcal O_{W_S}=\mathcal O_S,
\qquad
E'|_{W_S}=g^*E_S.
\]
Hence
\[
H^0(W_S,F'_p|_{W_S})
=H^0(S,\textstyle\bigwedge^pE_S).
\]
Every quadruple point on \(W_S\) maps to an original quadruple point on \(S\), which is a boundary corner of \((S,C)\). Equations (11)–(12) therefore prove the same two conclusions on every positive modified component:
\[
\boxed{
h^0(V',F'_p|_{V'})\le2,\qquad
H^0(V',F'_p|_{V'})\hookrightarrow(F'_p)_x
\text{ at every quadruple point }x\in V'.
}
\tag{13}
\]

Every connected double surface in the modified central fibre contains a quadruple point. Combinatorially its dual edge belongs to a top-dimensional tetrahedron, because the original boundary fans give a closed PL three-manifold dual complex and subdivision preserves that property. Therefore restriction of global sections from either adjacent positive component to that double surface is injective.

This remains true when the two global components meet in several disconnected double surfaces: choose a quadruple point on the particular surface under consideration. Distinct surface cells and parallel dual edges are not identified.

## Connected positive union

Fix one connected component of \(P'\) and one of its irreducible components \(V'\). A section on the union that restricts to zero on \(V'\) restricts to zero on every adjacent component: its restriction to their common surface is zero, and the preceding injectivity applies. Propagating along the connected component graph proves
\[
H^0(P'_{\mathrm{conn}},F'_p)\hookrightarrow
H^0(V',F'_p|_{V'}).
\]
Equation (13) bounds this dimension by two. Summing over connected pieces proves the first inequality of (1). The same proof using (6) gives (2).

For the remaining inequalities, [boundary-balance-cycle.md](boundary-balance-cycle.md) proves that the original bad-edge graph has minimum degree at least two, counting distinct connected surface cells. It has no loop edges, so each of its connected components has at least two original positive vertices.

The positive modified graph contains the subdivision of every bad edge:
\[
v\ -\ m_e\ -\ w.
\]
These paths cover all vertices of \(P'\): each bad midpoint is on such a path, and every original positive vertex has bad incident edges. Additional positive–positive edges can only merge the resulting connected pieces. Thus every connected component of \(P'\) contains at least two original positive vertices, and \(2r\le s\). Finally each original positive component has at least one centre, and the original charge estimate gives
\[
s\le\sum_iN_i\le c.
\]
This proves (1), including parallel-edge configurations.

## Consequence

The exact localization identity now gives, with \(T'_p\) the toric degree-two term and \(C_p(c)\) the established positive-interface bound,
\[
\boxed{
T'_p-c\le h^{p,1}(X_t)\le T'_p+C_p(c)
\qquad(p=1,2).
}
\tag{14}
\]
The more precise lower bound is \(T'_p-2b_0(P')\).

Likewise the real cup-zero supported-class bound becomes
\[
\boxed{\dim U_{\mathrm{cell}}\le2b_0(P')+1\le c+1.}
\tag{15}
\]
This applies to the separator defect of [separating-surface-charge.md](separating-surface-charge.md). For the connected sum of \(n\) square knots with its specified coefficient system, an actual realization satisfies
\[
n\le2b_0(P')+1\le c+1.
\]
If \(P'\) is connected, then \(n\le3\), independently of the charge. These are necessary geometric restrictions, not a bound for the entire twisted-cohomology group.
