# A six-conifold constant side and the remaining crossing gap

Date: 2026-10-16. Batch 33. A fixed braid gives a constant six-conifold side with finite boundary in the actual ten-puncture family. Its group is dense, so the fixed-vector criterion does not remove it. The complementary three-conifold–MUM branch has zero outer energy by the accepted finite-boundary rank argument, but it can separate the finite-boundary root from the MUM point by an infinite-order edge. Thus the six-conifold root need not belong to the MUM finite cluster.

This distinction leaves a concrete alternative to the already solved five-conifold crossing. If the six-conifold root does belong to the MUM finite cluster, a stable-tree count reduces its possible positive energy to a five-conifold branch. Its boundary has only two necessary spectral types, calculated below. Neither the general six-conifold case nor the remaining five-factor orbit and infinite-neck attachment is solved here.

## An actual constant six-conifold cut

Use the exact tuple and notation of the [ten-puncture family](period-mum-content-counterfamily.md):

\[
(T_n,A_n,W,C_n,E_n,D,R,S,U,V).
\]

In particular,

\[
a_n=e_1+ne_2,\quad b_n=e_1-ne_2,\quad
w=e_2+3f_1,\quad d=f_2,\quad r=f_1,\quad s=-3e_1+e_2,
\]

\[
(A_n,W,C_n,E_n,D,R,S,U,V)
=(\tau_{a_n},\tau_w,\tau_{b_n+w},\tau_{2b_n+w},
  \tau_d,\tau_r,\tau_s,\tau_{s+r},\tau_{s+2r}),
\qquad RSUV=I.
\]

For \(H_i:(X,Y)\mapsto(Y,Y^{-1}XY)\), execute the following index blocks chronologically:

\[
(2,1),\quad(5,4,3,2),\quad(6,5,4,3),\quad
(7,6,5,4),\quad(8,7,6,5),\quad(9,8,7,6).
\tag{1}
\]

This stable selection puts all six constant factors first:

\[
\boxed{
(W,D,R,S,U,V;\
K^{-1}T_nK,K^{-1}A_nK,D^{-1}C_nD,D^{-1}E_nD),
\quad K=WD.
}
\tag{2}
\]

The curve around the first six marks is an actual \(6|4\) cut. Its constant side has tuple

\[
(W,D,R,S,U,V,F),\qquad F=(WD)^{-1}.
\tag{3}
\]

It contains the entire identity tail, so its partition is compatible with \(\kappa\). It is outside the ten proper-tail constant blocks classified in the [original crossing construction](period-crossing-building.md#a-finite-classification-of-constant-peripheral-blocks).

The subgroup in (3) is exactly

\[
H=\langle W,D,S,U,V\rangle,
\]

because \(R=(SUV)^{-1}\). It is the already established absolutely irreducible dense constant subgroup. On \(\langle w,d\rangle\), \(WD\) has matrix \(\left(\begin{smallmatrix}0&1\\-1&1\end{smallmatrix}\right)\), and it fixes the complementary symplectic plane. Consequently

\[
F^6=I,\qquad
\chi_F(X)=(X-1)^2\Phi_6(X),\qquad
\operatorname{rank}(F-I)=2.
\tag{4}
\]

The standard parabolic Euler count is \(6+2-8=0\). This is a restriction on Hodge realization, not its construction.

## The full image group already repeats with period three

There is an additional exact limitation on a group-only reduction. Write \(\Gamma_n\) for the full image of the ten-puncture representation. Then

\[
\boxed{\Gamma_{n+3}=\Gamma_n}
\tag{5}
\]

as literal subgroups of \(\operatorname{Sp}_4(\mathbf Z)\).

Indeed, \(R\) and \(W\) commute, and the fixed element

\[
g=R^9W^{-1}=(SUV)^{-9}W^{-1}\in H
\tag{6}
\]

satisfies

\[
g a_n=a_{n+3},\qquad
g^{-1}(b_n+w)=b_{n+3}+w,\qquad
g^{-1}(2b_n+w)=2b_{n+3}+w.
\tag{7}
\]

Thus \(A_{n+3}=gA_ng^{-1}\), while \(C_{n+3}=g^{-1}C_ng\) and \(E_{n+3}=g^{-1}E_ng\). Every other conifold generator is constant, and the MUM generator is the inverse product of those nine. These inclusions work in both directions because \(g\) belongs to the same constant subgroup of both images.

There are therefore at most three image subgroups in the entire family. Nevertheless the marked representations remain distinct up to integral conjugacy and mapping class because the unique original MUM has cubic content \(4n^2\). Equations (6)–(7) are group conjugations of different generators by different elements. They are not a Hurwitz equivalence of the whole tuple and do not supply an embedded curve or an independent transport of those generators.

## What the finite-boundary argument does and does not give

The complementary side of (3) has one original MUM and three conifold marks, with finite boundary of displacement rank two. The accepted rank and finite-cluster argument gives zero outer energy on that entire complementary branch, including its further subdivisions. Its top character at \(F^{-1}\) is therefore one.

This does not put the root of (3) in the [MUM finite cluster](period-finite-cluster-escape.md). If an infinite-order edge inside the complementary side separates its MUM point from its finite-boundary root, the finite edge carrying \(F\) only joins the two roots on the other side of that infinite edge. Vanishing of the outer arrow on one component does not by itself force it to vanish on the component across a finite edge.

Accordingly, an unsplit seven-punctured carrier (3) remains an actual algebraic possibility. The fixed-vector argument does not apply to its dense group. The fact that its group equals that of the solved five-conifold crossing also does not identify the two peripheral tuples: the six-side has an additional \(R\) puncture and a finite boundary instead of the mixed unipotent boundary.

If this unsplit side carries all outer energy, its necessary Hodge degrees are particularly specific. Let \(a,b\) be its top and middle parabolic degrees. The complementary side has zero outer energy, so \(a=1\); the finite boundary has top weight zero. Its nontrivial finite eigenpair must then occupy the middle lines, with weight \(v\in\{1/6,5/6\}\). With seven punctures, \(\deg K_{\log}=5\). Six conifold zeros imply \(b\ge2+v\), while the general middle-arrow bound is \(b\le5/2\); hence \(v=5/6\) is impossible and \(v=1/6\). The precise local finite-point orders then give

\[
b-a+5\ge6+v,\qquad
5-2b\ge1-2v.
\]

Hence

\[
\boxed{a=1,\qquad b=2+v=\frac{13}{6}.}
\tag{8}
\]

The complementary middle degree is then \(3-13/6=5/6\). Both inequalities are equalities. The local logarithmic orders at \(F\) are \(1/6\) for the outer arrow and \(2/3\) for the middle arrow. On the sixth-root cover, the middle arrow therefore has ordinary vanishing order three at the filled finite point. It is not an everywhere invertible middle arrow after removing the finite monodromy. In particular the previous five-conifold kernel argument cannot be transferred by ignoring this zero. These degree data are necessary conditions, not a realization.

## A conditional reduction to five conifolds

Suppose, in addition, that the root of the six-conifold side lies in the zero-outer MUM finite cluster. This holds, for example, when the complementary three-conifold–MUM side is unsplit. Then all outer energy one must occur in branches detached from that root.

Use the accepted small-branch bounds: a positive branch needs at least four original conifolds, and a four-conifold branch has outer energy at most \(1/2\). These bounds also follow from the new [generic four-conifold filter](period-four-conifold-generic-filter.md#exact-profile-of-the-unsplit-carrier).

With six original conifolds, there can be at most one positive branch. It cannot contain only four conifolds because it must carry all outer energy one. It cannot contain all six: the component outside that branch would have only the finite boundary and one node, contrary to stability, unless another branch contained an original mark. Hence it contains exactly five conifolds. The remaining conifold lies on the three-punctured root, whose boundary relation can be normalized as

\[
(F,\tau_a,Q^{-1}),\qquad Q=F\tau_a.
\tag{9}
\]

Here \(a\) is the primitive vector of an actually transported conifold. This proves a reduction to five marks under the additional finite-cluster hypothesis. It does not identify the resulting five-factor tuple with \((W,D,S,U,V,Q)\).

For clarity, an independent four-conifold subblock inside this constant side is excluded even before its Hodge profile is considered. All transported vectors lie in the invariant lattice

\[
\Lambda=3\mathbf Zp+\mathbf Zr+\mathbf Zw+\mathbf Zd,
\qquad p=e_1+3d.
\]

Thus its nonzero vanishing determinant is divisible by three. The quasi-unipotent square-determinant bound forces determinant three and characteristic polynomial \(\Phi_3^2\). The full family's quadratic refinement excludes that polynomial, by the [new generic filter](period-four-conifold-generic-filter.md#filter-for-the-full-ten-puncture-family). Abstract integral positive factorizations without that refinement are insufficient here.

## The exact boundary of the five-conifold branch

Use the integral symplectic basis

\[
(p,r,w,d)=(e_1+3f_2,f_1,e_2+3f_1,f_2),
\qquad J=\operatorname{diag}(J_2,J_2).
\]

Then

\[
F=I_2\oplus
\begin{pmatrix}1&-1\\1&0\end{pmatrix}.
\]

Write the retained vector as \(a=(x,z,y,h)^t\), and put

\[
a_E=(x,z,0,0)^t,\qquad
E=y^2-yh+h^2.
\]

A direct calculation in (9) gives

\[
\boxed{
\chi_Q(X)=(X-1)^2\bigl(X^2-(1+E)X+1\bigr).
}
\tag{10}
\]

All roots can lie on the unit circle only if \(0\le E\le1\). Since \(E\) is an integral positive-definite norm, exactly two cases remain.

* If \(E=0\), then \(y=h=0\), and
    \[
    \chi_Q=(X-1)^2\Phi_6,\qquad Q^6=I+6a_Ea_E^tJ.
    \tag{11}
    \]
    The vector \(a_E=a\) is primitive. An integral symplectic transformation on the first plane, extended by the identity on the second, sends it to \(r\). It centralizes \(F\), so it normalizes this boundary matrix to the familiar \(Q=FR\). This does not normalize the five individual factors or prove their Hurwitz equivalence.

* If \(E=1\), the six possibilities for \((y,h)\) are
    \[
    (1,0),(0,1),(1,1),(-1,0),(0,-1),(-1,-1).
    \]
    For each, if \(N=Q-I\), then
    \[
    N^4=0,\qquad N^3=a_Ea_E^tJ.
    \tag{12}
    \]
    Thus \(a_E\ne0\) gives a regular MUM boundary. Its cubic content is \(\gcd(x,z)^2\). If \(a_E=0\), the boundary is instead a negative rank-one transvection.

Equations (10)–(12) are exact necessary classes for the actual retained-root pattern. They do not assert that an arbitrary vector satisfying them is reached by the six-factor Hurwitz orbit. They also do not show that the infinite-order boundary retains its nilpotent part on the positive component in every further subdivision.

## Remaining criterion and certificate

The [other actual cuts](period-stabilizer-curve-obstruction.md) show that nonpinching of \(\kappa\), bounded component characters, and even an infinite-order quasi-unipotent node do not force the original \(5|5\) curve by topology alone. Those particular alternatives are removed by fixed-vector or complementary-character restrictions. The constant six-side in (3) has a different status: it is dense, and its finite boundary does not automatically put its root in the original MUM finite cluster.

A complete reduction must control that possible infinite edge on the complementary side. Under the additional finite-cluster hypothesis, it must still identify the actual five-factor orbit or prove a uniform period-attachment obstruction for the mixed and MUM boundary alternatives. Neither periodicity of the image group nor equality of the constant image \(H\) supplies either step.

The fresh [symbolic certificate](period-six-constant-carrier.py) checks the fixed braid, the six-side product and finite boundary, the conjugations proving (5), and the complete boundary identities (10)–(12). It passed with

    uv run --no-project --with sympy python research/calabi-yau-threefold-deformation-finiteness/work/period-six-constant-carrier.py

No prior certificate is rerun. The stable-tree and Hodge statements above are deductions from the indicated accepted component results; the certificate does not assert existence of a polarized degeneration.
