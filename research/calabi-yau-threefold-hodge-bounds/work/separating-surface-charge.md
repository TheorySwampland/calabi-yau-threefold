# Separating surface and Chern charge

Research date: 2026-10-12. This note combines the real supported-class theorem of [toric-supported-real-lift.md](toric-supported-real-lift.md) with the polarized intersection form of a strict projective Calabi–Yau threefold. It bounds a representation invariant associated with disjoint separating surfaces in the actual toric complement. In particular, it bounds the number of square-knot blocks from [transvection-knot-obstruction.md](transvection-knot-obstruction.md) that could occur as that complement with the specified coefficient system.

This is a necessary condition on actual projective semistable degeneration data. It requires no identification with a standard integral-affine discriminant. It does not bound all knot complements, all their representations, or the Hodge numbers of arbitrary Calabi–Yau threefolds.

## Geometric setting

Let \(\mathcal X\to\Delta\) be a projective semistable degeneration of threefolds with smooth total space, reduced simple normal crossing central fibre \(X\), and strict Calabi–Yau smooth fibre \(X_t\). Let

\[
E=\Omega^1_{\mathcal X/\Delta}(\log X)|_X.
\]

Write \(X=Z\cup P\), where every component of \(Z\), with its full double-surface boundary, is toric. Assume \(P\ne\varnothing\), and let \(I_P\) be its ideal in \(X\). Let \(K\) be the full dual complex, one cell for each connected stratum, and suppose \(K\) is a closed oriented PL three-manifold. Let \(A=K_P\) be the full subcomplex on the components of \(P\), assumed proper. Put

\[
M=K\setminus\operatorname{int}N(A).
\]

The character lattices on the toric components define a real rank-three local system \(L_{\mathbb R}\) on the exterior. Its complexification is denoted \(L\). Relative cellular normalization gives

\[
H^1(X,I_PE)\simeq H^1(M,\partial M;L).
\tag{1}
\]

Here and below disconnected exteriors are treated componentwise. The statement concerns the character local system actually inherited from the degeneration.

The real supported-class theorem supplies a real map whose complexification is the map in logarithmic cohomology

\[
\eta:H^1(M,\partial M;L_{\mathbb R})
\longrightarrow H^2(X_t,\mathbb R).
\tag{2}
\]

The usual common Tate normalization is understood. The theorem also identifies products from the relative cellular exterior algebra with the corresponding logarithmic cup products. In particular, a real subspace whose pairwise products in
\[
H^2(M,\partial M;\textstyle\bigwedge^2L_{\mathbb R})
\]
vanish has pairwise cup-zero image in \(H^4(X_t,\mathbb R)\).

Put

\[
u=h^0(P,E|_P).
\]

Since \(h^0(X,E)=h^{1,0}(X_t)=0\), the restriction exact sequence gives

\[
\boxed{\dim_{\mathbb R}\ker\eta=u.}
\tag{3}
\]

This uses the actual real identification in (2), rather than declaring an arbitrary complex subspace of \(H^{1,1}\) to be real.

## Separator defect

Choose pairwise disjoint compact connected three-dimensional submanifolds
\[
M_1,\ldots,M_s\subset\operatorname{int}M
\]
such that each has one connected boundary \(T_i=\partial M_i\), and the remaining core
\[
C=\overline{M\setminus\bigcup_iM_i}
\]
is connected and contains the nonempty boundary of the exterior component under consideration. Thus the \(T_i\) are disjoint separating surfaces. They need not be tori.

Define

\[
\boxed{
\mathfrak s(M,L;\{M_i\})
=\sum_i\left(
h^0(T_i,L_{\mathbb R})-h^0(M_i,L_{\mathbb R})
\right).
}
\tag{4}
\]

Every summand is nonnegative: restriction of a parallel section from a connected \(M_i\) to its nonempty boundary is injective. This invariant records peripheral parallel sections that do not extend into the piece they enclose.

**Theorem.** In the geometric setting above,

\[
\boxed{\mathfrak s(M,L;\{M_i\})\le u+1.}
\tag{5}
\]

For the original component and polarization hypotheses of [subdivided-interface-bound.md](subdivided-interface-bound.md), apply the theorem to its controlled modification. If \(c=c_2(X_t)\cdot H_t\) is the original charge, then [boundary-section-rank.md](boundary-section-rank.md) gives \(u\le2b_0(P')\le c\), and hence

\[
\boxed{\mathfrak s(M,L;\{M_i\})\le2b_0(P')+1\le c+1.}
\tag{6}
\]

If \(P'\) is connected, the separator defect is at most three. No fundamental-group finiteness hypothesis is needed for (5) itself. The manifold-exterior and real supported-class hypotheses are the relevant topological and Hodge-theoretic inputs.

## Collar class

Consider the relative Mayer–Vietoris sequence for
\[
(M,\partial M)=(C,\partial M)\cup\coprod_iM_i.
\]
The degree-zero group \(H^0(C,\partial M;L_{\mathbb R})\) is zero: a parallel section on connected \(C\) that vanishes on the nonempty outer boundary is identically zero. The sequence therefore induces an injection

\[
U:=
\bigoplus_i
\frac{H^0(T_i,L_{\mathbb R})}
{\operatorname{res}H^0(M_i,L_{\mathbb R})}
\ \lhook\joinrel\longrightarrow\
H^1(M,\partial M;L_{\mathbb R}).
\tag{7}
\]

Its dimension is precisely (4).

The image in (7) has zero pairwise exterior cup products. To see this directly, take mutually disjoint collars \(T_i\times(-\epsilon,\epsilon)\) and a smooth cutoff function \(\chi_i\) in the normal coordinate. A parallel section \(s\) on \(T_i\), extended along its collar, represents its connecting class by

\[
s\,d\chi_i.
\tag{8}
\]

This is a closed one-form with coefficients in the flat bundle and with compact support in the interior of \(M\). Classes from different collars have disjoint supports. Two representatives from the same collar have wedge product zero because both contain the same scalar one-form \(d\chi_i\). Thus

\[
\alpha\smile\beta=0
\quad\text{in }H^2(M,\partial M;\textstyle\bigwedge^2L_{\mathbb R})
\quad\text{for all }\alpha,\beta\in U.
\tag{9}
\]

This is stronger than a numerical vanishing of one pairing: the coefficient-valued degree-two class itself vanishes. The construction also shows why properly embedded annuli alone would not suffice. Their duals naturally belong to ordinary rather than compactly supported degree-one cohomology. The closed separating surfaces in (7) give the support required by localization.

## Polarization

Let \(H\) be any ample class on the smooth fibre. Since \(H^{2,0}(X_t)=0\), all of \(H^2(X_t,\mathbb R)\) is of real type \((1,1)\). The Hodge index form

\[
Q_H(a,b)=\int_{X_t}a\smile b\smile H
\tag{10}
\]

has signature \((1,h^{1,1}(X_t)-1)\). Indeed \(H\) spans a positive line and the Hodge–Riemann bilinear relations make its primitive complement negative definite.

By (9) and cup compatibility, \(Q_H\) vanishes identically on \(\eta(U)\). A real symmetric form of the signature in (10) has maximal totally isotropic dimension one. Therefore

\[
\dim\eta(U)\le1.
\]

On the other hand, (3) gives

\[
\dim\eta(U)\ge\dim U-u.
\]

Combining these inequalities proves (5). The argument uses the global polarized smooth fibre, so the same bound does not hold for arbitrary representations of a three-manifold group.

## Square-knot application

Let \(J_n\) be the connected sum of \(n\) square knots, and let \(M_n\) be its exterior. The standard connected-sum decomposition has the form

\[
M_n=C_n\cup\bigcup_{i=1}^{n}M_i,
\qquad
C_n=(\text{disk with \(n\) holes})\times S^1,
\tag{11}
\]

where each \(M_i\) is a square-knot exterior and is attached along one of the inner boundary tori. The outer boundary torus belongs to \(C_n\). The circle fibre in the composing space is the common meridian. This standard decomposition is also recorded in [Baker–Motegi, *Noncharacterizing slopes for hyperbolic knots*, pp.1473–1474](https://msp.org/agt/2018/18-3/agt-v18-n3-p06-s.pdf#page=13); it applies to arbitrary chosen connected-sum factors, whether or not those factors are prime.

Use the coefficient system of [transvection-knot-obstruction.md](transvection-knot-obstruction.md),

\[
L_{\mathbb R}=V_2\oplus\mathbb R,
\qquad
A=\begin{pmatrix}1&1\\0&1\end{pmatrix},
\qquad
B=\begin{pmatrix}1&0\\-1&1\end{pmatrix}.
\]

On each square-knot piece, the rank-two representation contains both \(A\) and \(B\), with no common nonzero fixed vector. On its boundary torus, the meridian is \(A\) and the preferred longitude is the identity. Thus

\[
h^0(M_i,L_{\mathbb R})=1,
\qquad
h^0(T_i,L_{\mathbb R})=2.
\tag{12}
\]

The trivial summand contributes equally to both sides. Equations (4) and (12) give \(\mathfrak s=n\).

Consequently, if \(M_n\), with exactly this local system, is the actual toric exterior of a degeneration covered by (5), then

\[
\boxed{n\le h^0(P,E|_P)+1.}
\tag{13}
\]

In the controlled original component class this becomes

\[
\boxed{n\le2b_0(P')+1\le c+1.}
\tag{14}
\]

For a connected positive union, \(n\le3\), independently of the charge. The earlier topological calculation \(h^2(M_n,L)=2n-1\) is unchanged. Equations (13)–(14) show that the corresponding unbounded sequence cannot be realized at fixed charge by the actual projective semistable geometry under consideration. Unlike [affine-cycle-radiance-obstruction.md](affine-cycle-radiance-obstruction.md), this argument does not require the positive circle to be a standard affine edge and does not assert that each individual square-knot representation is impossible.

[Peripheral-residue-polarization.md](peripheral-residue-polarization.md) gives a stronger necessary condition from the natural relative-to-ordinary comparison: \(u\le h^0(\partial M,L)-h^0(M,L)\), so the full relative cup-zero index is at most that peripheral defect plus one. For this reducible family the defect is one, giving \(n\le2\) without a charge bound or a connected-positive-union assumption. For the irreducible prime hyperbolic family below, the defect is two and the corresponding bound is \(n\le3\).

## Remaining scope

The separator defect can vanish for an exterior with large twisted cohomology. A prime knot, or a representation whose peripheral invariant sections all extend into every available piece, need not contribute to (4). Thus (5) gives a genuine geometric restriction on decomposable complement complexity, but it is not a general bound for the Fox nullity or tunnel number.

[domination-cup-obstruction.md](domination-cup-obstruction.md) extends the cup-zero obstruction along nonzero-degree maps of manifold pairs. It produces prime hyperbolic exteriors with irreducible integral rank-three holonomy and an \(n\)-dimensional cup-zero subspace, even though their peripheral invariant defect stays two. Actual realization still forces \(n\le2b_0(P')+1\le c+1\). The proof does not require a standard affine-edge interpretation or a torus decomposition of the source; it does not exclude higher-genus separating representatives.

The remaining case is large twisted cohomology with too few cup-zero classes. The actual polarization-cup operator in [polarized-cup-rank.md](polarized-cup-rank.md) has nullity at most \(u+1\), but its negative index can still be arbitrarily large at the level of the established constraints. Neither the separator bound nor domination controls that residual contribution in general.
