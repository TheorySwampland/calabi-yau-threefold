# A semidefinite immersed boundary forces the Euler sign

## Result

Work in the numerical-dimension-one residual setting: \(X\) is a smooth simply connected projective threefold with \(K_X\simeq\mathcal O_X\), and \(\mathcal F\) is a canonical, hence nondicritical, codimension-one foliation. Its normal line bundle \(N\) is nef, has numerical dimension one and nef dimension three, and has degree zero on every curve component of \(\operatorname{Sing}(\mathcal F)\).

Let \(A\subset X\) be an algebraic invariant prime. Suppose its normalization

\[
g:T\longrightarrow A\subset X
\]

is a smooth projective surface and is a holomorphic immersion everywhere. The image \(A\) may have several local branches; global embeddedness or normality of \(A\) is not required.

Let \(B\) be a connected component of \(g^{-1}(\operatorname{Sing}(\mathcal F))\). Assume that:

* every irreducible component of the reduced divisor \(B\) has rational normalization;
* its intersection matrix is negative semidefinite;
* one component \(B_s\) maps generically to a saddle-node Kupka curve, and the chosen local branch of \(T\) is its strong separatrix.

Then

\[
\boxed{g^*N\not\equiv0.}
\tag{1}
\]

The effective-prime criterion consequently gives

\[
\boxed{e(X)\ge0,\qquad h^{2,1}(X)\le h^{1,1}(X).}
\tag{2}
\]

Thus such an immersed prime cannot occur in a negative-Euler residual example. The theorem does not assume torsion of a normal line on a weighted genus-one divisor, or normal crossings of \(B\). It is a global consequence of the connected anticanonical divisor on a rational surface and of the absence of genus-one rational fiber configurations on an irrational ruled surface.

This is a new derived statement, pending independent review. The global immersion hypothesis is essential to the proof below. The smooth normalization of a separatrix on a resolution is not automatically an immersion into the original \(X\).

## Exact normal line and cofactor

Because \(g\) is an immersion, there is an exact sequence of vector bundles

\[
0\longrightarrow T_T
\longrightarrow g^*T_X
\longrightarrow M
\longrightarrow0
\]

with \(M\) a line bundle. The Calabi–Yau volume form gives immersed adjunction

\[
M\simeq K_T.
\tag{3}
\]

Set \(L=g^*N\). The defining one-form restricted to each local branch is conormal to that branch. Its conormal coefficient gives a nonzero section of \(L\otimes M^{-1}\), with effective zero divisor \(G\). Hence

\[
\boxed{L\simeq K_T\otimes\mathcal O_T(G).}
\tag{4}
\]

Its support is exactly \(g^{-1}(\operatorname{Sing}(\mathcal F))\). Indeed, in an embedded local chart for the immersed branch, with branch equation \(u=0\), write

\[
\omega=h\,du+u\eta.
\]

At a point of \(T\), the original form vanishes precisely when \(h|_T=0\). Thus no additional isolated singular point on \(T\) lies outside the divisor \(G\).

The normal Bott connection on \(M\) is represented by

\[
\alpha=(\eta/h)|_T.
\]

It is a flat meromorphic line connection whose polar support is contained in \(G\). Write its residue divisor as

\[
R=\sum_i r_iG_i,
\]

including coefficient zero on a component at which the connection is holomorphic. With this convention, the general residue formula is

\[
c_1(K_T)+[R]=0.
\tag{5}
\]

The primary input is [Pereira, *Closed meromorphic 1-forms*, Theorem 3.3](https://arxiv.org/html/2206.09745#S3.SS2); logarithmic poles are not required for (5).

Equations (3)–(5) concern the normal line of the individual immersed branch. Replacing it by \(g^*\mathcal O_X(A)\) would insert a conductor divisor when the image returns along another local branch. That replacement is not made here.

## The positive kernel

Assume for contradiction that

\[
L\equiv0.
\tag{6}
\]

Write the selected connected component as \(B=\bigcup_{i=1}^rB_i\), let \(Q=(B_i\cdot B_j)\), and write \(g_i,r_i\) for the cofactor and residue coefficients along \(B_i\). Other connected components of \(G\) are disjoint from \(B\). Pairing (4)–(5) with the \(B_i\) gives

\[
Q(g-r)=0.
\tag{7}
\]

At the generic strong saddle-node branch, the cofactor multiplicity is one and the normal Bott residue is zero. For example the transverse strong branch \(y=0\) in

\[
\omega=y^{k+1}\,dx-x\,dy
\]

has conormal coefficient \(-x\), while its normal connection restricts to zero. The same coefficient and residue hold for the general saddle-node orbital normal form. Thus

\[
g_s-r_s=1.
\tag{8}
\]

In particular \(Q\) is not negative definite. Since it is negative semidefinite, connected, and has nonnegative off-diagonal entries, its kernel has dimension one and is spanned by a strictly positive vector. An elementary proof is to add a large scalar multiple of the identity and apply the irreducible nonnegative-matrix argument to the largest eigenvalue. As \(Q\) is integral, its kernel has a primitive positive integral generator

\[
m=(m_1,\ldots,m_r),\qquad
Z=\sum_i m_iB_i.
\]

Equations (7)–(8) give

\[
(G-R)|_B=\frac1{m_s}Z.
\tag{9}
\]

Moreover \(Z^2=0\). Equation (4), the degree-zero assumption (6), and disjointness of the other components of \(G\) give

\[
K_T\cdot Z=0.
\tag{10}
\]

Thus \(p_a(Z)=1\). This reproduces the kernel geometry from [Strong boundary kernel](strong-boundary-kernel.md) in the original Calabi–Yau threefold, where there is no ambient canonical discrepancy term.

## Irrational ruled exclusion

The established [invariant-surface theorem](singular-invariant-surface.md) shows that \(T\) is uniruled: a non-uniruled normalization would force \(n(N)\le2\). The classification of smooth projective uniruled surfaces therefore leaves a rational surface or an irrational ruled surface.

Suppose \(T\) is irrational ruled. Its ruling is a morphism

\[
f:T\longrightarrow C_0,\qquad g(C_0)>0,
\]

obtained by composing blowdowns to its geometrically ruled minimal model with the ruling. Every curve with rational normalization maps to a point of \(C_0\). Since \(B\) is connected, it lies in one fiber. The components of such a fiber are smooth rational curves, even though that was not assumed for the initial boundary.

The full fiber intersection matrix is negative semidefinite, has one-dimensional kernel generated by the fiber multiplicities, and every proper subset of its components has negative definite intersection matrix. These assertions follow directly from the corresponding statement for a single square-zero fiber of a \(\mathbf P^1\)-bundle: a blowup replaces the matrix by a matrix congruent to the old one plus \((-1)\), and its full-fiber kernel remains strictly positive. A proper principal submatrix then cannot retain a kernel vector.

Consequently \(B\) must be the full fiber, and \(Z\) is proportional to that fiber. But

\[
K_T\cdot f^{-1}(c)=-2,
\]

whereas (10) gives \(K_T\cdot Z=0\). This contradiction excludes irrational ruled \(T\).

This argument permits nonminimal ruled surfaces and weighted reducible fibers. It does not identify a genus-one weighted rational configuration with a genus-zero ruling fiber merely because their reduced supports are trees; the intersection kernel is used to force the entire fiber first.

## Rational connectedness of the cofactor

It remains that \(T\) is rational. A numerically trivial line bundle on a smooth projective rational surface is trivial, so (6) and (4) give

\[
L\simeq\mathcal O_T,
\qquad
\mathcal O_T(-G)\simeq K_T.
\tag{11}
\]

The effective divisor \(G\) is nonempty because it contains \(B_s\). Apply cohomology to

\[
0\longrightarrow K_T
\longrightarrow\mathcal O_T
\longrightarrow\mathcal O_G
\longrightarrow0.
\]

Rationality gives \(H^0(T,K_T)=0\) and \(H^1(T,K_T)=H^1(T,\mathcal O_T)^*=0\). Therefore

\[
H^0(G,\mathcal O_G)=\mathbb C.
\tag{12}
\]

In particular the support of \(G\) is connected. Since \(B\) was a full connected component of that support, it is now the whole support.

Equation (9) therefore holds globally:

\[
G-R=\frac1{m_s}Z.
\]

On the other hand, (5) and (11) give \([G-R]=0\) in \(H^2(T,\mathbb C)\). Thus

\[
[Z]=0.
\tag{13}
\]

This is impossible: \(Z\) is a nonzero effective divisor on a projective surface, so its intersection with an ample divisor is strictly positive. The rational case is excluded as well. This proves (1).

The contradiction does not require that \(G\) itself equal \(Z\), that \(Z\) be a fiber of an established pencil, or that \(\mathcal O_Z(Z)\) be torsion. Connectedness of the full cofactor is the global step.

## Euler consequence and weighted-star application

There is a direct application to the rational normalized Kupka curve with one or two exceptional preimages. If its strong algebraic closure has a globally smooth immersed normalization and the chosen full connected singular boundary consists of just that one irreducible curve, the matrix hypothesis is automatic: (7)–(8) reduce to \(B^2=0\). The theorem therefore yields (2). The support curve may itself be singular; no smoothness or everywhere-Kupka assumption is made in this corollary. The hypotheses do require absence of another boundary component attached to it on the normalized strong surface.

Once (1) holds, \(L\) is nef and numerically nonzero. Thus \(N\cdot A\cdot H>0\) for an ample \(H\). For completeness, let \(\Gamma\) be the conductor divisor on the smooth normalization. Normalization adjunction gives \(g^*\mathcal O_X(A)=K_T(\Gamma)\), while (4) gives \(K_T=L(-G)\). Both \(G\) and \(\Gamma\) are supported over foliation singular curves, on which \(N\) has degree zero; the assertion for \(\Gamma\) follows because two distinct invariant local branches cannot intersect at a regular foliation point. Consequently

\[
N\cdot A^2
=L\cdot(K_T+\Gamma)
=L^2-L\cdot G+L\cdot\Gamma
=0.
\]

All hypotheses of [Effective prime numerical dimension two](effective-prime-numerical-dimension-two.md) are now available. Its finite directed-flop construction and numerical-dimension-two Euler consequence prove (2). No claim about termination of arbitrary flop sequences is used.

The new [weighted-star algebraization theorem](weighted-star-separatrix-algebraization.md) produces an actual algebraic invariant prime from the rational genus-one stars specified there, including affine \(D_4\). Combining it with the present theorem closes the Euler sign when, additionally, the resulting prime has a globally smooth immersed normalization on the original \(X\), and the selected full semidefinite rational boundary is realized there.

That last qualification cannot be discarded. The weighted-star theorem is naturally applied on a projective simple model \(Y\), where its normalized surface is immersed into \(Y\). Composing with \(Y\to X\) can lose immersion, contract boundary components, or alter their intersection matrix. On \(Y\), the exact adjunction is

\[
K_V=L+g^*K_Y-G-g^*P,
\]

with \(P\) the saturation divisor of the pulled-back defining form. The difference \(g^*K_Y-g^*P\) changes the anticanonical-cofactor argument. Canonicity gives an effective foliation discrepancy upstairs, but does not make its restriction nonnegative on each boundary component and does not restore (11). Extending the present global contradiction through that discrepancy is the remaining step for an arbitrary algebraized star closure.
