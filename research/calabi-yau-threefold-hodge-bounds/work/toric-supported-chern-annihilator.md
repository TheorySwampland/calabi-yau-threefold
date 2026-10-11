# Second Chern annihilator of the toric supported image

Research date: 2026-10-12. This note proves an additional condition imposed by an actual projective semistable degeneration: the degree-two image supported in the toric region is annihilated by the second Chern functional of the smooth fibre. In positive charge, this forces a nonzero contribution from the positive-component restriction term in logarithmic localization. The final section explains why this condition and nef-cone positivity still do not bound a large negative-definite supported subspace. These are deductions here; the local system is always the one supplied by the degeneration.

## Statement

Let \(\mathcal X\to\Delta\) be a projective semistable degeneration with smooth total space, reduced simple normal crossing central fibre \(X\), and smooth strict projective Calabi–Yau threefold fibre \(X_t\). Put

\[
\mathcal E=\Omega^1_{\mathcal X/\Delta}(\log X),
\qquad E=\mathcal E|_X.
\]

Let \(Z\) be a union of components whose pairs with their full double-locus boundaries are smooth complete toric pairs. Let \(P\) be the union of the remaining components, \(I=\mathcal I_{P/X}\), and \(U=X\setminus P\). The real lift in [toric-supported-real-lift.md](toric-supported-real-lift.md) identifies

\[
W=\operatorname{im}\bigl(H^1(X,I\otimes E)
\longrightarrow H^1(X,E)\bigr)
\]

with the complexification of a rational subspace \(W_{\mathbb Q}\subset H^2(X_t,\mathbb Q)\).

**Theorem.** Every \(a\in W_{\mathbb Q}\) satisfies

\[
\boxed{\int_{X_t}a\smile c_2(X_t)=0.}
\tag{1}
\]

Equivalently,

\[
W_{\mathbb R}\subset\ker\bigl(c_2(X_t)\cdot-\bigr).
\tag{2}
\]

The result does not require the dual complex to be a three-manifold, or a bound on the charge. It is a statement about the full supported image, including its possible negative-definite part.

## Flat restriction to the toric union

For a toric component \(V\subset Z\) with its full boundary \(B_V\), the established logarithmic restriction formula is

\[
E|_V=\Omega^1_V(\log B_V)
=M_V\otimes_{\mathbb Z}\mathcal O_V,
\tag{3}
\]

where \(M_V\) is the character lattice. On each connected intersection stratum, the transition between two such trivializations is a constant matrix: its entries are global regular functions on a connected complete variety. The transitions satisfy the cocycle identities because they are restrictions of the single bundle \(E\).

These constant gluings define a locally constant complex vector bundle on \(Z^{\mathrm{an}}\) whose associated holomorphic bundle is \(E|_Z\). This assertion can be checked at a crossing point. Shrink to a neighbourhood meeting only its local branches; they share the stratum through the point. Their constant transition matrices permit compatible bases on every branch, and hence a common basis on their union. Changes between such neighbourhoods are locally constant. Thus

\[
\boxed{E|_Z\text{ is a flat complex bundle.}}
\tag{4}
\]

In particular,

\[
c_j(E|_Z)=0\quad\text{in }H^{2j}(Z,\mathbb Q),
\qquad j>0.
\tag{5}
\]

Only ordinary rational topological Chern classes are asserted to vanish. For completeness, the usual Chern–Weil argument also applies to this singular base: triangulate the compact analytic space \(Z\), take a regular neighbourhood of a finite triangulation in a sufficiently large Euclidean space, and extend the local system along its deformation retraction. The resulting flat bundle on a smooth neighbourhood has zero curvature, hence zero positive-degree Chern forms. Restriction gives vanishing in real cohomology on \(Z\), and then in rational cohomology. The characteristic-class and flat-connection formalism is described in [Cheeger–Simons, §2 and §8](https://math.mit.edu/juvitop/pastseminars/notes_2019_Fall/cheeger-simons.pdf). Equation (4) uses the actual constant character gluings; vanishing of the Chern classes on the individual components alone is not used as a substitute for it.

## Specialization and the supported product

The bundle \(\mathcal E\) is locally free on the total semistable family and restricts to \(\Omega^1_{X_t}\) on a smooth fibre. Chern-class naturality therefore identifies the specialization of \(c_2(E)\) with

\[
c_2(\Omega^1_{X_t})=c_2(X_t).
\tag{6}
\]

One may make this identification on the fixed-phase Kato–Nakayama fibre \(Y\), with projection \(\pi:Y\to X\). The pullback of \(\mathcal E\) to the topological semistable family restricts to \(\pi^*E\) on \(Y\) and to the ordinary cotangent bundle on a nearby smooth fibre. Thus the class corresponding to (6) on \(Y\) is \(\pi^*c_2(E)\). This is the bundle version of the nearby-cycle comparison already used for the supported map; equivalently, it follows by restricting the same total-space Chern class before and after specialization.

Let \(Y_U=\pi^{-1}(U)\). Since \(U\subset Z\), equation (5) implies

\[
\left.c_2(X_t)\right|_{Y_U}
=\left.\pi^*c_2(E)\right|_{Y_U}=0.
\tag{7}
\]

The real-lift theorem identifies \(W_{\mathbb Q}\) with the image of

\[
H_c^2(Y_U,\mathbb Q)\longrightarrow H^2(Y,\mathbb Q)
=H^2(X_t,\mathbb Q).
\tag{8}
\]

Here compact supports agree with extension by zero because \(Y\) is compact. For a supported class \(\widetilde a\), the product projection formula gives

\[
\operatorname{ext}(\widetilde a)\smile c_2(X_t)
=\operatorname{ext}\left(
\widetilde a\smile\left.c_2(X_t)\right|_{Y_U}
\right)=0.
\tag{9}
\]

Taking the top trace proves (1). This argument concerns a vanishing restriction of an actual characteristic class, not an assumed positivity or self-duality property of an abstract rank-three representation.

## Localization consequence

Use the notation of [localization-rank-obstruction.md](localization-rank-obstruction.md):

\[
T_1=\dim H^1(X,I\otimes E),\qquad
u_1=h^0(P,E|_P),\qquad
v_1=h^1(P,E|_P),
\qquad r_1=\operatorname{rank}\delta_1.
\]

Then \(\dim W=T_1-u_1\) and

\[
h^{1,1}(X_t)=T_1-u_1+v_1-r_1.
\tag{10}
\]

Suppose an ample class \(H\) has positive charge

\[
c=c_2(X_t)\cdot H>0.
\]

The second Chern functional is nonzero, and by (2) it factors through \(H^2(X_t,\mathbb R)/W_{\mathbb R}\). The class of \(H\) in this quotient is nonzero. Hence

\[
\boxed{
v_1-r_1\ge1,
\qquad h^{1,1}(X_t)\ge T_1-u_1+1.
}
\tag{11}
\]

In particular, the second localization map \(\delta_1\) in degree one cannot be injective, and \(h^1(P,E|_P)\ge1\). Under the controlled-subdivision hypotheses, the sharper boundary-section estimate gives

\[
\boxed{
h^{1,1}(X_t)\ge T'_1-2b_0(P')+1
\ge T'_1-c+1.
}
\tag{12}
\]

This improves the lower side of the existing comparison when the charge is positive. It does not reduce the possible size of \(T'_1\). If the second Chern functional is zero, the argument for (11) does not apply.

## Nef face and the negative subspace

The second Chern functional is nonnegative on the nef cone of a smooth projective Calabi–Yau threefold, by the minimal-variety Chern inequality of [Miyaoka, Theorem 1.1](https://doi.org/10.2969/aspm/01010449), extended from ample classes by continuity. Consequently

\[
F_{c_2}=\operatorname{Nef}(X_t)\cap c_2(X_t)^\perp
\tag{13}
\]

is a face of the nef cone, and \(W_{\mathbb R}\cap\operatorname{Nef}(X_t)\subset F_{c_2}\). If \(c>0\), this face contains no ample class: a nonzero nonnegative functional is strictly positive on the interior of a full-dimensional cone.

There is a separate, elementary obstruction to using nef positivity on the large negative block. Let \(W_-\subset W_{\mathbb R}\) be any subspace on which the ample intersection form

\[
Q_H(a,b)=\int_{X_t}a\smile b\smile H
\]

is negative definite. Then

\[
\boxed{W_-\cap\operatorname{Nef}(X_t)=\{0\}.}
\tag{14}
\]

Indeed, any nef class \(D\) satisfies \(D^2\cdot H\ge0\), whereas every nonzero class in \(W_-\) has negative square. Thus a large negative-definite supported subspace does not produce a nef ray; it excludes such rays within that subspace. Miyaoka positivity cannot be evaluated on its nonzero classes as if they were nef.

If a nonzero rational nef class is independently found in \(W\), it lies in the special zero-Chern face (13). If that class is semiample, it defines a \(c_2\)-contraction in the sense of [Oguiso–Sakurai, §0 and §3](https://arxiv.org/html/math/9909175). For a contraction to a curve, the general fibre is an abelian surface. Neither the existence of such a nef class nor its semiampleness follows from (2). In particular, results in the zero-Chern case have additional hypotheses, as illustrated by [Liu–Svaldi, Theorem 1.7](https://arxiv.org/html/2010.12233); this note does not apply a nef semiampleness assertion to arbitrary supported classes.

## Arithmetic consequence and remaining gap

Since the smooth fibre has \(H^{2,0}=0\), integral degree-two classes are divisor classes. If an integral divisor class \(D\) belongs to \(W_{\mathbb Q}\), Hirzebruch–Riemann–Roch and (1) give

\[
\chi(X_t,\mathcal O_{X_t}(D))=
\frac{D^3}{6}+\frac{c_2(X_t)\cdot D}{12}
=\frac{D^3}{6}\in\mathbb Z.
\tag{15}
\]

Thus \(D^3\) is divisible by six. This integrality condition also supplies no rank estimate for a negative-definite subspace. In particular, a positive Euler characteristic of a non-nef divisor cannot be converted into a section count using Kodaira vanishing.

The new geometric information is the annihilator (2) and the nonzero interface remainder (11). A bound on the dimension of the negative block would still require additional information about the cubic form, the effective or nef cone, or the actual degeneration's divisor gluing. The formal arbitrary-rank construction in [monodromy-weight-plateau.md](monodromy-weight-plateau.md) separates this remaining issue from consequences of monodromy, polarized Hodge linear algebra, and Riemann–Roch integrality alone; it is not a geometric counterexample.
