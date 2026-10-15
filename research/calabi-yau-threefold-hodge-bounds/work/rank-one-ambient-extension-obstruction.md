# Rank-one ambient extension obstruction

Status: 2026-10-16. New structural deduction, pending separate independent review. The five remaining Hodge-growing rank-one rows are not excluded here.

## Scope

Let \(X\subset P=\mathbf P^{b+3}\) be the entire smooth expected maximal-minor locus of a bundle map

\[
\varphi:E\longrightarrow F,\qquad
\operatorname{rk}E=p,\qquad \operatorname{rk}F=p+b-1.
\]

Assume \(b\ge3\), \(K_X\simeq\mathcal O_X\), and \(\operatorname{Pic}(X)=\mathbf Z[H]\), where \(H=\mathcal O_X(1)\). The applications retain simple connectivity, strictness, nondegeneracy, and linear normality. They concern the five rows

\[
(m,n)=(1,-1),(1,-2),(2,-1),(2,-2),(2,-3)
\]

from [Rank-one normal Segre endpoint](rank-one-normal-segre-endpoint.md), where \(c_2(X)=mH^2\) and \(e(X)=2nH^3\).

The line factor in the [primitive flat-factor bound](nonsquare-primitive-flat-factor-bound.md) is already flat after determinant normalization. Its discriminant is identically zero, and the conclusion that the smaller residual rank divides four says only \(1\mid4\). Thus that argument supplies no bound \(b<200\).

The ambient maximal-minor presentation does give a precise obstruction to producing a rank-\(b\) vector bundle with a section cutting out \(X\). Its natural kernel-incidence construction also has a definite failure of ampleness.

## Kernel normalization

The map has rank \(p-1\) everywhere on \(X\); a deeper rank drop would make the expected determinantal locus singular. Its kernel line has the form \(\mathcal O_X(-uH)\). Replace both ambient bundles by their twists by \(u\). After this normalization,

\[
K=\ker(\varphi|_X)\simeq\mathcal O_X.
\tag{1}
\]

Put \(T=\operatorname{coker}\varphi\). The map is generically injective and hence injective as a sheaf, so

\[
0\longrightarrow E\longrightarrow F\longrightarrow T\longrightarrow0.
\tag{2}
\]

The sheaf \(T\) has rank \(b-1\) and is locally free away from \(X\). At every point of \(X\), invertible row and column operations remove a rank-\(p-1\) block and leave

\[
0\longrightarrow R
\xrightarrow{(f_1,\ldots,f_b)}
R^b\longrightarrow T_x\longrightarrow0,
\tag{3}
\]

where \(f_1,\ldots,f_b\) is a regular sequence defining \(X\). In particular, \(T\) has local projective dimension at most one, and exactly one along \(X\). Since \(b\ge3\), the depth formula also makes \(T\) reflexive.

Dualizing (2), with (3) and (1), gives

\[
\mathcal E xt^1_P(T,\mathcal O_P)\simeq i_*\mathcal O_X,\qquad
\mathcal E xt^j_P(T,\mathcal O_P)=0\quad(j\ge2),
\tag{4}
\]

and the exact sequence

\[
0\longrightarrow T^*\longrightarrow F^*
\longrightarrow E^*\longrightarrow i_*\mathcal O_X
\longrightarrow0.
\tag{5}
\]

Here the last quotient is the dual of the kernel line along \(X\); (1) identifies it with \(\mathcal O_X\).

The normal formula gives \(N_{X/P}=\operatorname{coker}(\varphi|_X)\), because the normalized kernel is trivial. Consequently

\[
c_1(F)-c_1(E)=(b+4)h=-K_P,
\tag{6}
\]

where \(h=c_1(\mathcal O_P(1))\). Equality follows first after restriction to \(X\), and then on \(P\), since \(H\ne0\).

## Exact obstruction for the fixed cokernel

The local-to-global Ext spectral sequence, in the form recorded in [Stacks Project, Section 20.43](https://stacks.math.columbia.edu/tag/0BQP), gives

\[
0\longrightarrow H^1(P,T^*)\longrightarrow
\operatorname{Ext}^1_P(T,\mathcal O_P)
\longrightarrow H^0(X,\mathcal O_X)
\xrightarrow{d_2}H^2(P,T^*).
\tag{7}
\]

Define

\[
\boxed{\operatorname{ob}(\varphi)=d_2(1)\in H^2(P,T^*).}
\tag{8}
\]

Then the following are equivalent:

1. \(\operatorname{ob}(\varphi)=0\).
2. There is an extension
   \[
   0\longrightarrow\mathcal O_P\xrightarrow{s}B
   \longrightarrow T\longrightarrow0
   \tag{9}
   \]
   with \(B\) locally free of rank \(b\).
3. There is such an extension in which \(s\) is a regular section with zero scheme exactly \(X\).

To prove this, an extension class maps under (7) to its local class in \(R/(f_1,\ldots,f_b)\). A representative \(g\in R\) presents the middle module locally as

\[
B_x=
\frac{R^b\oplus R}{R\,(f_1,\ldots,f_b,-g)}.
\tag{10}
\]

At a point of \(X\), this module is free precisely when \(g\) is a unit: if all entries of the displayed column lie in the maximal ideal, its cokernel cannot be free; if \(g\) is a unit, one eliminates the last coordinate. In the unit case the section in (9) is represented, up to a unit, by \((f_1,\ldots,f_b)\), and hence has zero scheme \(X\).

Away from \(X\), \(T\) is already locally free, so every extension is locally split. Since \(X\) is connected and projective, a global local-extension class is a constant. Thus a locally free middle term gives a nonzero constant, which can be rescaled to \(1\). Exactness of (7) proves the equivalence.

This is a criterion for the fixed cokernel \(T\). Nonvanishing of (8) would not exclude another presentation of the same \(X\) with a different cokernel.

A concrete sufficient condition is that the restriction map

\[
H^0(P,E^*)\longrightarrow H^0(X,\mathcal O_X)
\tag{11}
\]

from (5) hits \(1\). For such a functional \(\lambda:E\to\mathcal O_P\), the map

\[
(\varphi,-\lambda):E\longrightarrow F\oplus\mathcal O_P
\]

is injective on every fiber: off \(X\), \(\varphi\) is injective; on \(X\), \(\lambda\) is nonzero on its kernel. Its locally free cokernel is the required \(B\). Condition (11) is sufficient, but (7) allows extension classes not represented by a global functional.

If (8) vanishes, the regular-section normal identity gives

\[
B|_X\simeq N_{X/P},\qquad B(-1)|_X\simeq G=N_{X/P}(-1).
\tag{12}
\]

This produces an actual normal extension, not merely a virtual \(K\)-class. It supplies no global-generation assertion for \(B(-1)\). If that extra positivity holds, the accepted [globally generated normal-extension theorem](globally-generated-normal-extension.md) gives \(N\le7\) and degree at most sixteen, excluding all five growing rows. Neither the vanishing of (8) nor this positivity is proved for arbitrary \(E,F\).

The strict Calabi–Yau vanishings used here concern cohomology on \(X\). No vanishing of the ambient group \(H^2(P,T^*)\) in (8) has been derived from them. Sequence (5) records explicitly where uncontrolled ambient bundle cohomology enters.

## The incidence bundle is not ample

Let

\[
\pi:Y=\mathbf P_{\mathrm{sub}}(E)\longrightarrow P
\]

parametrize lines in \(E\), with tautological subbundle \(\mathcal O_Y(-1)\) and \(\xi=c_1(\mathcal O_Y(1))\). The map \(\varphi\) defines a section of

\[
\mathscr V=\pi^*F\otimes\mathcal O_Y(1).
\tag{13}
\]

Its zero scheme is the kernel incidence. The local form (3) shows scheme-theoretically that it is isomorphic to \(X\): the invertible block forces all projective coordinates except the residual kernel coordinate, and the remaining equations are \(f_1=\cdots=f_b=0\). Moreover

\[
\dim Y=p+b+2,\qquad \operatorname{rk}\mathscr V=p+b-1,
\]

so this is a regular section with smooth three-dimensional zero scheme. By (1),

\[
\mathcal O_Y(1)|_X\simeq\mathcal O_X.
\tag{14}
\]

If \(p>1\), the class \(\xi\) is nonzero in \(H^2(Y,\mathbf Q)\), since it restricts to the hyperplane class on the fiber \(\mathbf P^{p-1}\). But (14) sends it to zero in \(H^2(X,\mathbf Q)\).

If \(\mathscr V\) were ample, [Ottem, Proposition 4.5 and Corollary 5.3](https://arxiv.org/pdf/1105.2500) would make this restriction map an isomorphism: a regular zero scheme of an ample bundle is an ample subvariety, and its rational cohomology agrees with that of the ambient space in degrees below its dimension. The contradiction proves

\[
\boxed{p>1\quad\Longrightarrow\quad
\pi^*F\otimes\mathcal O_Y(1)\text{ is not ample}.}
\tag{15}
\]

In fact this argument only needs the kernel line to extend from the base, so that a nonzero relative hyperplane class becomes trivial after normalization. It does not rely on a numerical comparison of the two Picard ranks.

When \(p=1\), normalization makes \(E=\mathcal O_P\); the original map is already a regular section of \(F\). The nonampleness argument has no relative hyperplane class in that case.

## The natural Cayley hypersurface

The section in (13) defines a smooth Cayley hypersurface

\[
Z\subset\mathbf P_Y(\mathscr V)
\simeq
\mathbf P_{\mathrm{sub}}(E)
\mathbin{\times_P}\mathbf P_{\mathrm{quot}}(F).
\]

Let \(\zeta\) be the tautological quotient hyperplane class from \(\mathbf P_{\mathrm{quot}}(F)\). The hypersurface has class \(\xi+\zeta\). It is smooth because the original incidence section is regular: off its zero scheme one differentiates in the projective fiber, and over its zero scheme its surjective differential pairs nontrivially with each quotient line.

Writing \(f=\operatorname{rk}F=p+b-1\), the projective-bundle canonical formulas and (6) give

\[
K_Y=-p\xi+\pi^*(K_P-c_1(E)),
\]

\[
K_Y+c_1(\mathscr V)=(b-1)\xi,
\]

and hence

\[
\boxed{-K_Z=(p-1)\xi+(p+b-2)\zeta.}
\tag{16}
\]

For \(p>1\), this is relatively ample over \(P\). Global nefness does not follow.

There is an explicit presentation-level obstruction to such a conclusion. Stabilize \(\varphi\) by adjoining the identity map on

\[
\mathcal O_P(M)\oplus\mathcal O_P(-M),\qquad M>0.
\]

This preserves \(X\), the normalized kernel, and the cokernel \(T\), and therefore preserves (8). For the stabilized source rank \(p'=p+2\), choose over any line in \(P\) the new source line \(\mathcal O(M)\) and the other new target quotient \(\mathcal O(-M)\). Their pairing under the stabilized map is zero, so they define a curve \(C\) in the new Cayley hypersurface. On this curve,

\[
\xi\cdot C=-M,\qquad \zeta\cdot C=-M.
\]

Formula (16) therefore gives

\[
(-K_Z)\cdot C=-M(2p'+b-3)<0.
\tag{17}
\]

Thus this natural Cayley construction can fail even nefness while the embedded Calabi–Yau and the extension obstruction remain unchanged. This does not exclude a different host or a suitably reduced presentation.

## Remaining issue

The maximal-minor geometry now isolates two precise questions: whether the class \(d_2(1)\) vanishes, and whether a resulting rank-\(b\) extension can be chosen with \(B(-1)\) globally generated. The direct kernel-incidence bundle cannot supply ampleness when the source rank exceeds one, and the natural Cayley hypersurface has no automatic global Fano positivity.

No degree bound, presentation-rank bound, or nonexistence result for the five rows is established here. Nor is a converse asserted that every integral tangent \(K\)-class comes from such a presentation.
