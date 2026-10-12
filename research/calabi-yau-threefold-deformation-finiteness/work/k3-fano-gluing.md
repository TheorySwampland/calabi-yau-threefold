# Finiteness for K3 gluing of rank-one Fano blowups

Date: 2026-10-12. Status: a uniform finiteness theorem for a specified two-component degeneration format. This extends the [two projective-space blowups](k3-blowup-bound.md) to all smooth rank-one Fano threefolds. The positive-normal-square input is proved separately in [k3-fano-positive.md](k3-fano-positive.md). No Hodge-number cutoff is an assumption, and no assertion is made about arbitrary Calabi–Yau threefolds or arbitrary Tyurin degenerations.

## Result

For each \(i=1,2\), let \(V_i\) be a smooth Fano threefold of Picard number one, let \(S_i^{\mathrm{orig}}\in|-K_{V_i}|\) be smooth, and let \(C_i\subset S_i^{\mathrm{orig}}\) be a nonempty smooth connected curve. Put

\[
Y_i=\operatorname{Bl}_{C_i}V_i,
\]

and let \(S_i\subset Y_i\) be the strict transform of the K3 surface. Consider gluings

\[
Z=Y_1\cup_\phi Y_2
\]

along isomorphisms \(\phi:S_1\to S_2\), subject to both projectivity of \(Z\) and matching normal bundles. Suppose \(X\) is a strict projective Calabi–Yau threefold of Picard number one obtained from a semistable smoothing of \(Z\) with smooth total space.

Then the threefolds \(X\) arising in this entire format represent only finitely many smooth projective deformation classes. The Fano varieties, curves, K3 surfaces, and gluing isomorphisms may all vary.

The proof bounds the genera and degrees of the curves and the degrees of the gluing graphs. It then selects finitely many central polarizations that extend to every smoothing. Bounds on all possible ample bundles are not needed.

## Fano datum and restriction rank

Write

\[
\operatorname{Pic}(V_i)=\mathbf Z[P_i],\qquad
-K_{V_i}=r_iP_i,\qquad d_i=P_i^3,\qquad
H_i=P_i|_{S_i},\qquad h_i=H_i^2=r_id_i.
\tag{1}
\]

Use \(\phi\) to regard both boundary polarizations and curve classes as classes on one K3 surface \(S\). The seventeen possible Fano types have

| Index \(r\) | Degree \(d=P^3\) |
| --- | --- |
| \(4\) | \(1\) |
| \(3\) | \(2\) |
| \(2\) | \(1,2,3,4,5\) |
| \(1\) | \(2,4,6,8,10,12,14,16,18,22\) |

These are the standard smooth rank-one Fano families, recalled in [Kuznetsov–Prokhorov, introduction after (1.2)](https://arxiv.org/html/2312.13782v2#S1). In particular the ambient Fano varieties form a bounded collection, and their third Betti numbers are bounded. One can choose a single positive multiple \(MP_i\) giving embeddings throughout these families; this does not assume that \(P_i\) itself is very ample.

Normal matching is

\[
n=r_1H_1-C_1=-r_2H_2+C_2.
\tag{2}
\]

Each block has \(b_2(Y_i)=2\). If \(R\) denotes the rank of the combined restriction image in \(H^2(S,\mathbf Q)\), Mayer–Vietoris gives \(b_2(Z)=4-R\). The rational semistable formula in [Lee, Theorem 3.3](https://arxiv.org/html/math/0604596v4#S3.Thmtheorem3.3) gives \(b_2(X)=b_2(Z)-1\). Thus

\[
R=2.
\tag{3}
\]

In particular \(H_1,H_2,n\) span a hyperbolic plane \(U\). Here and below this means their combined real span; injectivity of each separate restriction map is not assumed.

Choose an ample line bundle on \(Z\). Its restrictions to the blocks have the form

\[
L_i=a_i\pi_i^*P_i-b_iE_i,\qquad b_i>0,
\]

where positivity on an exceptional fiber gives the last inequality. On the common K3 surface their equal ample restrictions satisfy

\[
h=\alpha H_1+b_1n=\beta H_2-b_2n,
\quad \alpha=a_1-r_1b_1,\quad\beta=a_2-r_2b_2.
\tag{4}
\]

The case \(n=0\) cannot occur. Indeed, (4) would make \(H_1,H_2\) proportional, and (2) would then make the combined restriction image have rank one, contrary to (3).

## Nonpositive normal square

Set

\[
k=n^2,\quad A=H_1n,\quad B=H_2n,\quad
c=C_1^2=2g_1-2,\quad e=C_2^2=2g_2-2.
\]

Then

\[
c=r_1^2h_1-2r_1A+k,\qquad
e=r_2^2h_2+2r_2B+k.
\tag{5}
\]

Effectivity of the nonempty curves gives

\[
H_1C_1=r_1h_1-A>0,\qquad
H_2C_2=r_2h_2+B>0.
\tag{6}
\]

Suppose first that \(k<0\). Choose Lorentz coordinates on \(U\) with pairing \(x_0^2-x_1^2\) and \(n=(0,\sqrt{-k})\). All ample classes are future-pointing. Comparing time coordinates in (4) gives \(\alpha,\beta>0\). The spatial/time slope of \(h\) is strictly greater than that of \(H_1\) and strictly less than that of \(H_2\). Normalizing each \(H_i\) to square one shows

\[
\frac{A}{\sqrt{h_1}}>\frac{B}{\sqrt{h_2}}.
\tag{7}
\]

The same conclusion holds when \(k=0\). Interchange the two blocks, replacing \(n\) by \(-n\), if necessary so that the nonzero null class is future-pointing. Write

\[
n=(\lambda,\lambda),\qquad
H_i=\sqrt{h_i}(\cosh\theta_i,\sinh\theta_i),
\quad\lambda>0.
\]

Pairing (4) with \(n\) shows \(\alpha,\beta>0\). Adding a positive multiple of \(n\) increases rapidity, so \(\theta_1<\theta_h<\theta_2\). Since \(H_in/\sqrt{h_i}=\lambda e^{-\theta_i}\), (7) follows. It is unchanged by exchanging the blocks and changing the sign of \(n\).

Combining (6) and (7) bounds the two integers on both sides:

\[
\boxed{
-r_2\sqrt{h_1h_2}<A<r_1h_1,
\qquad
-r_2h_2<B<r_1\sqrt{h_1h_2}.
}
\tag{8}
\]

Thus both curve degrees are uniformly bounded. Also \(c\ge-2\), and (5) gives

\[
k\ge-2-r_1^2h_1+2r_1A.
\tag{9}
\]

The finitely many possibilities for \(A\), together with \(k\le0\), bound \(k\). Equation (5) then bounds both genera. This uses only the finite Fano datum, projectivity, and the restriction rank; no prescribed genus or Hodge bound is involved.

## Positive normal square

If \(k>0\), interchange the blocks so that \(n\) is future-pointing. Then

\[
1\le A\le r_1h_1-1,\qquad
0<k\le A^2/h_1,\qquad
r_1^2h_1-2r_1A+k\ge-2.
\tag{10}
\]

There are only finitely many such tuples \((r_1,d_1,A,k)\), with even \(k\). The [positive-normal argument](k3-fano-positive.md) proves that \(B\) is also uniformly bounded. Its input is the cubic positivity of \(L_1\), together with effective \((-2)\)-classes on the K3 surface. Its complete integer certificate treats every Fano type, including the cases in which the cubic alone fails to separate the ample class from a null endpoint. The split binary-quadratic cases are controlled by an integer factorization, so arbitrary saturation of the restriction lattice causes no gap.

Consequently (5) bounds both genera and (6) bounds both degrees also for \(k>0\).

For reference, if \(v_i=h^{2,1}(V_i)\), the blowup and semistable Euler formulas give

\[
e(X)=-36-2(g_1+g_2+v_1+v_2),\qquad
h^{2,1}(X)=19+g_1+g_2+v_1+v_2.
\tag{11}
\]

The genus bounds thus also give a uniform Hodge bound within this format. Finiteness of deformation classes still needs the graph and polarization arguments below.

## Bound on the gluing graph

Put \(s=H_1H_2\). The rank-two restriction condition gives

\[
\boxed{k(h_1h_2-s^2)-h_2A^2-h_1B^2+2sAB=0.}
\tag{12}
\]

For \(k\ne0\), this is a nonconstant quadratic equation in \(s\). For \(k=0\), the nonzero null class \(n\) pairs nontrivially with each positive class, so \(AB\ne0\) and (12) is a nonconstant linear equation. In all cases the already finite choices of \((h_1,h_2,k,A,B)\) leave only finitely many integer values of \(s\). This also covers proportional boundary polarizations.

Embed each \(V_i\) by \(MP_i\), using the fixed multiple from (1). The graph of the gluing map, viewed in the product of the two ambient projective spaces, has Hilbert polynomial

\[
P_{\Gamma_\phi}(m)
=\frac{M^2(h_1+h_2+2s)}2m^2+2.
\tag{13}
\]

The curves have Hilbert polynomial \(M(H_iC_i)m+1-g_i\). Thus the embedded Fano varieties, incident smooth anticanonical K3 surfaces, curves, and gluing graphs are parameterized by a finite union of finite-type incidence and relative Hilbert schemes. The locus of graphs whose two projections are isomorphisms is open. Relative blowup then gives the two block families.

## Finite family and smoothing

The remainder is the same finite-type argument proved in detail for the projective-space case in [k3-blowup-bound.md](k3-blowup-bound.md#finite-type-gluing-family); none of its steps requires the Fano variety to be projective space. Glue the universal blocks along the graph. The pushout construction gives a proper flat finite-type family, using

\[
0\longrightarrow\mathcal O_{\mathcal Z}
\longrightarrow\mathcal O_{\mathcal Y_1}\oplus\mathcal O_{\mathcal Y_2}
\longrightarrow\mathcal O_{\mathcal S}\longrightarrow0.
\tag{14}
\]

Smooth Fano threefolds, and their smooth curve blowups, have vanishing positive-degree structure-sheaf cohomology. Therefore every central fiber in this gluing family has

\[
H^1(Z,\mathcal O_Z)=H^2(Z,\mathcal O_Z)=0.
\tag{15}
\]

At any projective fiber, a chosen ample bundle extends étale locally over the base because its obstruction group in (15) vanishes. Relative ampleness is open. Hence the locus of projective central fibers is covered by open images of neighborhoods with a relative ample bundle. It is a quasi-compact open subset of a noetherian base, so finitely many such neighborhoods suffice. After choosing quasi-compact neighborhoods, they give only finitely many central polarized Hilbert polynomials.

For every semistable smoothing under consideration, the selected central ample bundle extends over a sufficiently small deformation neighborhood, again by (15), and remains ample. Thus its smooth fibers lie in finitely many polarized Hilbert schemes. Finite stratification of their smooth Calabi–Yau loci gives finitely many smooth projective deformation classes in the precise relation of the original question. Every smooth fiber in the smoothing is equivalent to a sufficiently near one through the connected smooth part of its base.

The pushout, Picard-stack, and infinitesimal extension references are given in the linked [finite-type](k3-blowup-bound.md#finite-type-gluing-family) and [polarization-selection](k3-blowup-bound.md#finite-selection-of-polarization) arguments. The result counts unpolarized classes after selecting adequate polarizations; it does not identify singular transitions with smooth deformations.

## An unblown component

The conclusion also holds if either block is allowed to be its Fano variety without a curve blowup. Indeed, let \(m\in\{0,1,2\}\) be the total number of blown-up curves. The same rank calculation gives \(R=m\). For \(m=0\) this is impossible, since the ample Fano generator has nonzero boundary restriction. For \(m=1\), take the first block to be unblown. The combined image has rank one, so

\[
s=H_1H_2=\sqrt{h_1h_2},\qquad
n=r_1H_1,\qquad C_2=r_2H_2+r_1H_1.
\]

Both the degree and square of \(C_2\) are bounded by the finite Fano data. The graph degree is bounded by the displayed value of \(s\), and the finite-type and polarization arguments apply unchanged. Thus each component may be either a smooth rank-one Fano variety or one such curve blowup.

## Limit

The theorem and its corollary require exactly two components, each a smooth rank-one Fano threefold or its single blowup along a smooth connected curve in a smooth anticanonical K3 surface. They also require a projective central gluing, normal matching, a semistable smoothing with smooth total space, and Picard number one on the smooth fiber. Multiple curve blowups, higher-rank Fano varieties, other non-Fano blocks, nonprojective central fibers, and higher Picard-number smoothings are outside the conclusion. No argument here places every strict projective Calabi–Yau threefold in this format.
