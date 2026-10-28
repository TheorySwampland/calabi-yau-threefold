# The fixed tangent curve closes the smooth residual-free sector

Date: 2026-10-28. Status: new deduction in the retained actual ideal-kernel sector, awaiting independent review. This note completes the negative-square remainder of [source-low-tangent-image.md](source-low-tangent-image.md); it does not settle unrestricted Calabi–Yau threefold deformation finiteness.

## Result

Retain the actual ideal-kernel equivalence and bounded parameter family \((Y,H)\) of [source-point-object.md](source-point-object.md), with ordinary smooth integral transposed curves of class \(\gamma\), degree \(d=H\gamma\le K\), and arithmetic genus \(b+1\), where \(b\ge2\). Suppose an actual noncommon divisorial transposed fiber \(S\subset Y\) is smooth and integral and its residual curve is empty.

**Theorem.** All such support divisors and their actual transposed point objects form a bounded family in the original parameter frame \((Y,H)\). No condition on the dimension of the tangent image, absence of fixed curves, or base points is added.

The retained low-tangent note already treats every case except

\[
S\text{ movable},\qquad r=\dim\operatorname{Ext}^1_Y(Q,T)=1,
\qquad A^2<0.
\tag{F1}
\]

Here

\[
Q=\mathcal O_Y(-S),\quad T=\mathcal O_S(-A),\quad
\lambda=K_S+A,\quad A=M+F,
\tag{F2}
\]

where \(F\) is the full fixed divisor of the actual source tangent subsystem and its moving part \(M\) has no fixed curve. The retained identities are

\[
HA=d,\qquad \lambda A=2b,\qquad
\chi(\mathcal O_A)=-b,\qquad
\lambda^{\otimes2}|_F\simeq\mathcal O_F,
\qquad \lambda^2>0.
\tag{F3}
\]

The new mechanism is:

* Multiple fixed components are bounded by component adjunction and projective Bézout.
* A positive moving square already bounds \(S\) by Hodge index.
* With moving square zero, the moving subsystem is a free pencil. Its vertical fixed components have bounded negative square because a whole fiber has bounded degree.
* A horizontal multiplicity-one fixed component is a smooth rational curve. Its parameter-normal discriminant Hessian cannot vanish identically. A nonzero Hessian bounds its negative square in the bounded ambient threefold.

The last implication uses the source node Hessian and parameter discriminant Hessian as different tensors; their relation is derived below.

## The moving square and the component budget

The actual tangent-limit curve \(A\) is connected: it is the special fiber of a proper flat family over a smooth arc with smooth integral generic fiber. For example, the finite Stein algebra is a torsion-free finite subalgebra of the fraction field of the normal base DVR, hence equals that DVR; Stein factorization gives connected fibers.

Write

\[
F=\sum_i n_iC_i,\qquad e_i=HC_i,\qquad
B_i=M+F-n_iC_i.
\tag{F4}
\]

Every \(C_i\) is an integral curve, \(\lambda C_i=0\), and Hodge index for the nef big class \(\lambda\) gives \(C_i^2<0\). Adjunction gives the exact identity

\[
(n_i-1)(-C_i^2)
=2p_a(C_i)-2+B_iC_i.
\tag{F5}
\]

For \(n_i=1\), this says \(p_a(C_i)\le1\). The genus-one alternative would have \(B_iC_i=0\), disconnecting \(A\) because the nonzero moving part remains. Thus every coefficient-one component \(R\) is smooth rational and

\[
(A-R)R=2.
\tag{F6}
\]

This is total residual intersection; it must not be replaced by \(MR=2\).

For \(n_i\ge2\), the plane-projection genus bound and projective Bézout give

\[
2p_a(C_i)-2\le e_i^2-3e_i,
\qquad B_iC_i\le e_i(d-n_ie_i).
\tag{F7}
\]

Consequently

\[
\sum_{n_i\ge2}n_i^2(-C_i^2)
\le 2d(d-3)_+,
\qquad (t)_+=\max\{t,0\}.
\tag{F8}
\]

Indeed, (F5)–(F7) give \(-C_i^2\le e_i(d-3)/(n_i-1)\); then use \(n_i^2/(n_i-1)\le2n_i\) and \(\sum n_ie_i\le d\). If \(d\le3\), (F5)–(F7) exclude such a component.

If \(M^2>0\), Hodge index directly gives

\[
H^2S\le\frac{(HM)^2}{M^2}\le d^2.
\tag{F9}
\]

Thus it remains only to treat \(M^2=0\). Two general members of the moving subsystem have no common component and have intersection zero. They are disjoint, so that subsystem has no base point. Its morphism has one-dimensional image; Stein factorization gives

\[
f:S\longrightarrow B,\qquad M=f^*L,
\qquad m=\deg L\ge1,
\tag{F10}
\]

where \(B\) is a smooth projective curve and the fibers of \(f\) are connected.

## The vertical component bound

Let \(R\) be a coefficient-one fixed component with \(MR=0\). It is contained in a fiber

\[
G=\sum_j a_jD_j,
\qquad HG=\frac{HM}{m}\le d.
\tag{F11}
\]

If \(a\) is its multiplicity in \(G\) and \(e=HR\), then

\[
0=GR=aR^2+(G-aR)R.
\tag{F12}
\]

Bézout therefore gives

\[
-R^2\le\frac{e(HG-ae)}a
\le\frac{(HG)^2}{4a^2}
\le\frac{d^2}{4}.
\tag{F13}
\]

Summing the weaker estimate \(-R^2\le(HG)e\) over all vertical coefficient-one fixed components gives the useful aggregate bound

\[
\sum_{R\text{ vertical}}(-R^2)
\le\frac{HM}{m}\,H(F_{\mathrm{vert,red}})
\le\frac{d^2}{4}.
\tag{F14}
\]

No reduced-fiber assumption enters this calculation. The detailed component argument is also recorded in [source-fixed-tangent-divisor.md](source-fixed-tangent-divisor.md).

## The intrinsic discriminant Hessian

Fix a smooth coefficient-one fixed component \(R\simeq\mathbf P^1\). Put \(W=T_xX\), a fixed three-dimensional vector space. The residual-free conormal sequence and the source gradient restrict to

\[
0\longrightarrow\mathcal O_R(-A)
\longrightarrow E|_R\longrightarrow\mathcal O_R(-S)
\longrightarrow0,
\qquad E|_R\longrightarrow W^*\otimes\mathcal O_R.
\tag{F15}
\]

The gradient vanishes on the first line and has rank exactly one everywhere on \(R\), because the original curve has a node at \(x\). Thus its image identifies \(\mathcal O_R(-S)\) with a subline of the trivial bundle. Dually there is an exact sequence

\[
0\longrightarrow P\longrightarrow W\otimes\mathcal O_R
\xrightarrow{\alpha}\mathcal O_R(S)\longrightarrow0.
\tag{F16}
\]

The plane bundle \(P\) is the tangent plane of the source node. The source quadratic term is a nondegenerate form

\[
q_X:\operatorname{Sym}^2P\longrightarrow\mathcal O_R(A).
\tag{F17}
\]

There is also a canonical parameter-normal quadratic form

\[
q_Y:\operatorname{Sym}^2N_{R/Y}\longrightarrow\mathcal O_R(A).
\tag{F18}
\]

To construct it, choose incidence generators \(f,g\) with \(f(x,y)=h(y)\), \(g(x,y)=0\), where \(h=0\) defines \(S\). This uses the empty residual curve. Eliminate the source coordinate in which \(d_xf\ne0\). The remaining equation has a nondegenerate node quadratic form in two source coordinates. Its unique nearby critical point is obtained by the formal implicit-function theorem; evaluating there gives a critical-value function \(\Delta(y)\). Along \(R\), both \(\Delta\) and its differential vanish. Its quadratic normal jet is (F18).

Changes of node coordinates multiply the critical value by the transition function of the kernel incidence equation, which is \(\mathcal O_R(A)\); changes involving higher-order terms do not affect the quadratic jet because the value and differential vanish. Thus (F18) glues even when the quadratic jet is zero. Equivalently, the nodal discriminant branch has local equation \(\Delta\) and its first nonzero normal jet is valued in the node smoothing line. The standard completed nodal form is [Stacks, Lemma 53.20.11](https://stacks.math.columbia.edu/tag/0C58).

The source and parameter forms are not assumed to have equal rank.

## Vanishing discriminant Hessian forces verticality

**Lemma.** If the moving tangent subsystem is basepoint-free and \(q_Y=0\) identically on \(R\), then \(MR=0\).

**Proof.** Divide the actual tangent sections by the local equation of \(R\) and restrict to \(R\). This gives a nonzero bundle map

\[
\beta:W\otimes\mathcal O_R\longrightarrow\mathcal O_R(A-R).
\tag{F19}
\]

The map is nonzero because \(R\) occurs in the full fixed divisor with multiplicity exactly one. Divide its coefficients by their common zero divisor \(D_0\). The resulting map

\[
\ell:W\otimes\mathcal O_R\twoheadrightarrow J,
\qquad J=\mathcal O_R(A-R-D_0),
\tag{F20}
\]

is everywhere surjective. Since the moving subsystem is free,

\[
D_0=(F-R)|_R,\qquad J\simeq\mathcal O_R(M).
\tag{F21}
\]

We claim that \(q_Y=0\) makes \(\ell|_P\) everywhere surjective and makes its kernel an isotropic line for \(q_X\). This includes the points of \(D_0\).

Here is the local calculation. Choose source coordinates \((u,v,w)\), parameter normals \((h,t)\), and normalize \(f=u-h\), with \(R=(h,t)\) and \(P=(u=0)\). Let \(z=(v,w)^t\). Up to quadratic order in \((u,z,h,t)\), the second equation can be written

\[
g=\tfrac12z^tQz+u\eta^tz+c u^2
+t(au+\beta_0^tz)+h(du+\epsilon^tz)
+\text{terms of order at least three},
\tag{F22}
\]

where \(Q\) is invertible. Substitute \(u=h\), put \(\eta_1=\eta+\epsilon\), and evaluate at the critical point in \(z\). The quadratic critical value is

\[
\Delta_2=(c+d)h^2+aht
-\tfrac12(t\beta_0+h\eta_1)^tQ^{-1}
(t\beta_0+h\eta_1).
\tag{F23}
\]

If it vanishes, its \(t^2\) and \(ht\) coefficients give

\[
\beta_0^tQ^{-1}\beta_0=0,
\qquad a=\beta_0^tQ^{-1}\eta_1.
\tag{F24}
\]

The covector \((a,\beta_0)\) is the local expression of (F19). Write it as \(s(\bar a,\bar\beta_0)\), where \(s\) cuts out its full common divisor. Cancel \(s^2\) and \(s\), respectively, in (F24). If \(\bar\beta_0\) vanished at any point, the second identity would force \(\bar a=0\), contrary to the nonvanishing of the normalized covector. Therefore \(\ell|_P\) is everywhere surjective. The first identity says its kernel is isotropic. Cancellation is valid in the local ring of the smooth integral curve \(R\), including the zeros of \(s\).

Let \(U=\ker(\ell|_P)\). A nondegenerate rank-two quadratic bundle with an isotropic line has a unique other isotropic line \(U'\), and

\[
P=U\oplus U',\qquad U'\simeq P/U\simeq J.
\tag{F25}
\]

The line \(U'\) is a subbundle of \(W\otimes\mathcal O_R\), so \(\deg J\le0\). Conversely (F20) makes \(J\) globally generated, so \(\deg J\ge0\). Thus \(\deg J=MR=0\), proving the lemma. \(\square\)

In particular, every horizontal coefficient-one fixed component has \(q_Y\ne0\). The detailed local derivation and rank discussion are also recorded in [source-fixed-tangent-hessian.md](source-fixed-tangent-hessian.md).

## A nonzero Hessian gives a bounded negative square

By (F6) and adjunction,

\[
\deg\mathcal O_R(A)=R^2+2,
\qquad \det N_{R/Y}\simeq\omega_R\simeq\mathcal O_{\mathbf P^1}(-2).
\tag{F26}
\]

Write

\[
N_{R/Y}\simeq\mathcal O(a)\oplus\mathcal O(-2-a),
\qquad a\ge-1.
\tag{F27}
\]

A nonzero map (F18) requires

\[
R^2+2\ge-4-2a,
\qquad -R^2\le6+2a=4+2h^0(R,N_{R/Y}).
\tag{F28}
\]

The last equality includes \(a=-1\), when both sides use \(h^0(N)=0\). The smooth rational curves of degree at most \(K\) in the bounded parameter family have finitely many Hilbert polynomials \(en+1\). Their relative Hilbert schemes are of finite type, so their tangent dimensions \(h^0(N_{R/Y})\) have a uniform upper bound \(T_0\). Set

\[
C_0=4+2T_0.
\tag{F29}
\]

Every horizontal coefficient-one fixed component therefore satisfies \(-R^2\le C_0\).

If \(q_Y\) has generic rank two, its determinant gives the sharper bound

\[
0\le\deg\bigl((\det N_{R/Y})^{-2}
\otimes\mathcal O_R(2A)\bigr)=8+2R^2,
\qquad R^2\ge-4.
\tag{F30}
\]

Rank one is sufficient for (F28); no rank-two claim is necessary for the theorem.

There is also an explicit estimate using a common ambient embedding \(Y\subset\mathbf P^N\) induced by \(H\). The bundle \(N_{R/\mathbf P^N}\) is globally generated and has degree \((N+1)e-2\), where \(e=HR\). Its largest splitting degree is at most this degree. The normal-bundle injection \(N_{R/Y}\hookrightarrow N_{R/\mathbf P^N}\) therefore gives \(a\le(N+1)e-2\), and (F28) improves to

\[
-R^2\le2(N+1)e+2.
\tag{F30a}
\]

The parameter family admits one uniform \(N\); unused projective coordinates may be added to the smaller embeddings.

## The resulting degree bound

All pairwise intersections of distinct fixed components are nonnegative. The horizontal estimate (F30a) sums to

\[
\sum_{R\text{ horizontal}}(-R^2)
\le2(N+1)\sum_R HR+2\#\{R\}
\le2(N+2)d.
\tag{F30b}
\]

Combining (F8), (F14), and (F30b) gives

\[
F^2\ge-B(d),
\qquad B(d)=2d(d-3)_++\frac{d^2}{4}+2(N+2)d.
\tag{F31}
\]

One may alternatively replace the last term by \(C_0d\), using the intrinsic Hilbert-tangent bound (F29).

Since \(M^2=0\) and \(MF\ge0\), this implies \(A^2\ge-B(d)\). Thus

\[
S\gamma=K_SA=2b-A^2\le2b+B(d).
\tag{F32}
\]

The movable-divisor comparison from [source-pencil-movability.md](source-pencil-movability.md) now gives

\[
\boxed{\qquad
H^2S\le18d^2\bigl(2b+B(d)\bigr).
\qquad}
\tag{F33}
\]

Together with (F9) and the branches already closed in the low-tangent note, this proves the theorem. Bounded degree of \(S\), together with the actual bounded tangent-limit curves \(A\), bounds \(\mathcal O_Y(-S)\), \(\mathcal O_S(-A)\), and all extension middle sheaves by the retained support-degree criterion.

## A local model delimiting the argument

It would be incorrect to infer a nonzero parameter Hessian solely from a nondegenerate source node Hessian, or to infer that a rank-one parameter Hessian preserves the fixed curve under every source arc. For any \(N\ge2\), take source coordinates \((u,v,w)\), parameter coordinates \((h,t,z)\), and incidence equations

\[
f=u-h,\qquad g=vw+tv+h^{N-1}u.
\tag{F34}
\]

At the source origin, the fiber is the residual-free surface \(S=(h)\), the fixed tangent curve is \(R=(h,t)\), and the source node form is \(vw\). Eliminating \(u\) gives \(v(w+t)+h^N\), whose critical value is \(h^N\). Thus \(N=2\) gives a rank-one parameter Hessian, while \(N\ge3\) gives a zero parameter Hessian. Along the source arc

\[
(u,v,w)=(\tau,\tau^N,0),
\tag{F35}
\]

the transposed equations reduce, after flat closure, to \(h=\tau\), \(t=-1\); their limit omits \(R\). Equivalently the flat-limit germ at \(R\) is empty.

This is an explicit local comparison, not an actual global ideal-kernel example: it has no projective component \(R\), no free moving pencil on a complete support surface, and no Fourier–Mukai universality assertion. The proof uses precisely those global degrees to handle the zero-Hessian case, instead of trying to exclude the local model by nodality or by an unsupported higher-arc persistence claim. Nodal families with higher-order smoothing parameter are also illustrated by [Stacks, Example 55.14.1](https://stacks.math.columbia.edu/tag/0CDC).

## Remaining scope

The smooth integral residual-free noncommon sector is now bounded for \(b\ge2\), including fixed tangent divisors and tangent pencils with base points. The parameter-Hessian lemma itself does not use \(b\ge2\); the present theorem uses the stated \(b\ge2\) range of the retained low-tangent surface reduction. It does not enlarge that reduction to \(b=1\).

Singular, reducible, nonreduced, or residual-bearing support fibers require a compatible normal-sequence mechanism. The genus-two value \(b=1\) remains outside the surface-closure theorem proved here; this does not deny the newer two-step and common-point estimates in [kernel-genus-two-exclusion.md](kernel-genus-two-exclusion.md). Universal existence of the retained ideal-kernel presentation, and unrestricted smooth projective Calabi–Yau threefold deformation finiteness, remain unresolved. No counterexample to the unrestricted proposition is supplied.
