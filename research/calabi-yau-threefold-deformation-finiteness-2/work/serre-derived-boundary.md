# The section obstruction at a singular Serre hull

Date: 2026-10-28. Status: complete arguments at the stated scope, awaiting independent review. No uniform genus bound is proved.

## Result

Let \(X\) be in the [problem class](../input/56-calabi-yau-threefold-deformation-finiteness.md), let \(\rho(X)=1\), and let \(H\) generate the free numerical divisor lattice. The [boundary descent criterion](serre-genus-descent.md#a-genuine-boundary-descent-criterion) gives a lower-genus selector when a stable torsion-free boundary has a locally free reflexive hull. The present note treats the singular hull that arises when a Serre extension is instead supported on a smooth curve.

**Theorem.** Suppose \(R\) is a stable reflexive rank-two sheaf with determinant \(H\), with \(h^0(X,R)=1\), whose nonzero section has exact sequence

\[
0\longrightarrow\mathcal O_X\xrightarrow{s}R
\longrightarrow I_Z(H)\longrightarrow0,
\tag{1}
\]

where \(Z\) is a smooth connected curve. Suppose also that \(c_3(R)>0\). There is no subsheaf \(P\subset R\), with finite-length quotient, that is a flat limit of stable locally free rank-two sheaves of determinant \(H\) having a nonzero section.

This includes every point-supported correction of the singular hull obtained from a nonzero class

\[
n\in H^0\bigl(Z,\mathcal O_Z((2m-1)H)\bigr)
\]

when \(Z\) is the smooth intersection of two members of \(|mH|\), \(m\ge2\). Thus correcting its third Chern class at points cannot turn that hull into a smaller primitive Serre selector. The obstruction applies even when all local numerical parity conditions hold.

The theorem does not exclude a deformation in which sections disappear, a curve-supported correction, or a different hull whose relevant section has singular or reducible support.

## A pure curve cannot acquire an embedded point on a smooth multiplicity-one support

**Lemma.** Let \(\mathcal Y\to\Delta\) be a flat family of curves over a smooth pointed complex curve. Assume its generic fiber is pure and Cohen–Macaulay. Suppose the special fiber, near a point \(p\), has smooth reduced support and generic multiplicity one. Then the special fiber has no embedded point at \(p\).

**Proof.** Work in the completed local ring \(B\) of the total family at \(p\). Let \(t\) be the base parameter, and choose \(z\) lifting a parameter on the smooth reduced special support. The special algebra \(B/tB\) is finite over \(\mathbf C[[z]]\): away from its possible embedded point it is precisely the smooth reduced curve algebra. Hence \(B\) is finite over

\[
A=\mathbf C[[z,t]].
\]

This is the usual finite local projection, or equivalently the complete-local form of Noether normalization using the parameters \(z,t\). Flatness over \(\Delta\) says that multiplication by \(t\) is injective on \(B\).

The finite algebra \(B[1/t]\) is torsion-free as an \(A[1/t]\)-module. Indeed, a torsion submodule would be supported in dimension zero on the generic curve, contrary to purity and the Cohen–Macaulay hypothesis. If an element of \(B\) were \(A\)-torsion, it would therefore vanish after inverting \(t\), and would be killed by a power of \(t\). Thus \(B\) is \(A\)-torsion-free.

Localize at the prime \((t)\subset A\). The special generic multiplicity is one, so

\[
\dim_{\mathbf C((z))}(B/tB)\otimes_{\mathbf C[[z]]}\mathbf C((z))=1.
\]

The finite torsion-free module \(B_{(t)}\) over the discrete valuation ring \(A_{(t)}\) therefore has rank one. Consequently \(B\) is a torsion-free rank-one finite \(A\)-algebra. Its unit embeds \(A\) into \(B\), and the rank-one identification embeds \(B\) into \(\operatorname{Frac}(A)\). Every element of \(B\) is integral over \(A\). Normality of \(A\) now gives \(B=A\). In particular, \(B/tB=\mathbf C[[z]]\), with no embedded point. ∎

The multiplicity-one and smooth-support conditions are essential. The lemma makes no assertion about a singular reduced support or a multiple curve.

## Proof of the section obstruction

Assume first that \(T=R/P\) is nonzero. If \(P\) is a limit of section-bearing bundles, upper semicontinuity gives \(h^0(P)\ge1\). Since \(H^0(P)\subset H^0(R)=\mathbf C s\), the quotient map \(R\to T\) kills \(s\). Passing to the quotient in (1) gives

\[
0\longrightarrow\mathcal O_X\longrightarrow P
\longrightarrow I_Y(H)\longrightarrow0,
\qquad
0\longrightarrow I_Y\longrightarrow I_Z
\longrightarrow T(-H)\longrightarrow0.
\tag{2}
\]

In particular,

\[
0\longrightarrow T(-H)\longrightarrow\mathcal O_Y
\longrightarrow\mathcal O_Z\longrightarrow0.
\tag{3}
\]

Along \(Z\), the scheme \(Y\) has smooth reduced support and generic multiplicity one. A point of \(\operatorname{Supp}T\) on \(Z\) contributes an embedded point; a point of \(\operatorname{Supp}T\) outside \(Z\) is an isolated zero-dimensional component of \(Y\).

To apply the lemma, it remains to retain the section in an alleged smoothing of \(P\). After replacing the base by a pointed smooth curve, write that family as \(\mathcal P\) on \(X\times\Delta\). A generic nonzero section can be multiplied by a power of the base parameter to obtain a primitive relative section \(\sigma\); its central value is nonzero. This follows equally from the finite torsion-free module of relative global sections over the local base. The central value is a nonzero multiple of \(s\).

Every fiber is torsion-free, so \(\mathcal O_X\to\mathcal P_t\) is injective. Its relative cokernel is therefore flat over \(\Delta\). The determinant pairing with \(\sigma\) maps that cokernel to the relative determinant line bundle. On the special fiber it is the injection \(I_Y(H)\hookrightarrow\mathcal O_X(H)\) from (2). On every locally free stable general fiber it is the ideal of the zero scheme of \(\sigma_t\), twisted by \(H\): stability and primitive determinant exclude a divisorial zero. These fiberwise injections make their cokernels flat as well. They give a flat family of zero schemes with special fiber \(Y\).

The general zero scheme is either empty or a pure lci curve; its nonzero second Chern class here excludes the empty case. First exclude a point \(p\in\operatorname{Supp}T\) outside \(Z\). The special fiber is zero dimensional near \(p\), so its completed total local algebra is finite over \(\mathbf C[[t]]\). Flatness makes this a nonzero free module over the discrete valuation ring. After inverting \(t\), it therefore gives a nonzero zero-dimensional generic part, contrary to purity of the generic curve. Hence \(\operatorname{Supp}T\subset Z\). The lemma now contradicts (3) at any point of this nonempty support.

If \(T=0\), then \(P=R\), and \(c_3(R)>0\) directly excludes a flat deformation to rank-two vector bundles, whose third Chern class is zero. This proves the theorem. ∎

The determinant pairing used above is defined on the whole family by \(\bigwedge^2\mathcal P\to(\bigwedge^2\mathcal P)^{**}\). The total space is smooth, so the target is a line bundle. Along each fiber it agrees with the usual determinant pairing away from a set of codimension at least two, which determines the relevant maps uniquely. Thus the argument does not assume that the special sheaf is locally free.

## Application to the complete-intersection hull

Let \(Z\) be a smooth complete intersection of two divisors in \(|mH|\), \(m\ge2\), and put \(d=H^3\). The vanishing of \(H^1(X,-H)\) and \(H^2(X,-H)\) identifies

\[
\operatorname{Ext}^1(I_Z(H),\mathcal O_X)
\simeq H^0(Z,\omega_Z(-H))
=H^0(Z,(2m-1)H).
\tag{4}
\]

A nonzero class \(n\) defines \(R_n\) by (1). Locally, with \(Z=(x=y=0)\), this extension has presentation

\[
R_n=\operatorname{coker}\!\left(
\mathcal O_X\xrightarrow{(x,y,\widetilde n)}\mathcal O_X^{\oplus3}
\right),
\tag{5}
\]

up to signs and a permutation of the generators. The class of the third generator is the Serre section. The presentation is locally free where \(n\) is nonzero on \(Z\), and is reflexive with isolated singularities at its zero divisor.

The Koszul sequence of \(Z\) gives \(H^0(I_Z(H))=0\), so \(h^0(R_n)=1\). For every \(k\ge1\) and torsion line bundle \(U\), twisting (1) gives \(H^0(R_n(-kH)\otimes U)=0\). The usual rank-one saturation argument therefore gives stability. Finally,

\[
c_2(R_n)=m^2H^2,
\qquad
c_3(R_n)=\operatorname{length}(n)_0
=(2m-1)m^2d>0.
\tag{6}
\]

For any finite quotient \(R_n\twoheadrightarrow T\), its kernel has

\[
c_2(P)=m^2H^2,
\qquad
c_3(P)=(2m-1)m^2d-2\operatorname{length}T.
\tag{7}
\]

Thus the numerical condition for a bundle smoothing is

\[
2\operatorname{length}T=(2m-1)m^2d.
\tag{8}
\]

The theorem shows that satisfying (8) still cannot give a smoothing inside the section-bearing locus. This excludes point-only repair of this hull, including nongeneral extension classes with even zero multiplicities.

## The sharper local condition

A local result also separates global Chern balance from actual smoothability. [Chen, *Point Singularities and Bubbling in Degenerations of Rank-Two Bundles on Threefolds*, arXiv:2606.25110v1, Theorem 2.3](https://arxiv.org/html/2606.25110v1) proves that an isolated point limit \(P\) of rank-two bundles satisfies

\[
\operatorname{length}_p(P^{**}/P)
=\frac12\operatorname{length}_p\mathcal E\!xt^1(P^{**},\mathcal O_X).
\tag{9}
\]

The corresponding local third Chern number is deformation invariant by [Chen, arXiv:2607.01402v1, Theorem 2.3](https://arxiv.org/html/2607.01402v1). For (5), the Ext length is the vanishing order of \(n\) at \(p\). A simple zero therefore rules out every point-only smoothable correction at that point, regardless of the total parity in (8).

At a double zero, the local hull is \(\operatorname{coker}(x,y,z^2)\). Chen's [Lemma 3.11](https://arxiv.org/html/2606.25110v1) identifies its only smoothable finite-length modification: the quotient is projection to the third generator modulo the maximal ideal. It is nonzero on the Serre section. Consequently that locally smoothable correction has no global section when the hull is \(R_n\). The global section obstruction above also covers higher multiplicities, without requiring a classification of their local smoothings.

## Derived duality records the defect

There is a direct stable-pair interpretation of what remains at a singular Serre hull. Let \(R\) be any reflexive rank-two sheaf with determinant \(H\) and a section without divisorial zero, with quotient \(I_C(H)\). The curve \(C\) is Cohen–Macaulay: the depth lemma applied to the section sequence gives depth at least two for \(I_C\) at closed points. Dualizing that sequence, and using \(R^*\otimes H\simeq R\), gives

\[
0\longrightarrow\mathcal O_C
\longrightarrow\omega_C(-H)
\longrightarrow\mathcal E\!xt^1(R,\mathcal O_X)
\longrightarrow0.
\tag{10}
\]

The last sheaf is zero dimensional. The map \(\mathcal O_X\to\omega_C(-H)\) is a stable pair in the usual sense: its target is pure of dimension one and its cokernel is zero dimensional. Its cokernel measures the failure of the primitive dualizing identity, with

\[
\operatorname{length}\mathcal E\!xt^1(R,\mathcal O_X)
=c_3(R)=2p_a(C)-2-HC.
\tag{11}
\]

For the normalized derived dual

\[
\mathbb D_H(R)=R\mathcal H\!om(R,\mathcal O_X(H)),
\]

the only cohomology sheaves are

\[
\mathcal H^0(\mathbb D_H(R))=R,
\qquad
\mathcal H^1(\mathbb D_H(R))
=\mathcal E\!xt^1(R,\mathcal O_X)(H).
\tag{12}
\]

In particular, derived duality preserves the second Chern class and reverses the third Chern number of the numerical rank-two class. It leaves the singular hull as degree-zero cohomology and records the defect in degree one. Taking degree-zero cohomology again does not produce a vector bundle.

An ordinary wall crossing keeps the total numerical K-class fixed. To use it for genus descent, one must therefore construct a factor or a new class that both lowers the curve degree and restores a genuine section with zero defect. Equations (10)–(12), numerical Chern cancellation, and the existence of a locally smoothable point correction do not provide that construction. For the smooth complete-intersection hull above, the theorem excludes the whole point-correction route within the required section-bearing locus.

## Remaining direction

The precise obstacle is now geometric: a point correction preserving the unique section forces embedded points on a smooth multiplicity-one zero support, whereas a family of regular sections cannot have that special fiber. A useful next boundary must change this support geometry, use a nonzero curve quotient, or produce a genuinely different section-bearing bundle. No such operation is constructed here.
