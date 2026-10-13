# Disjoint curve centers in K3 gluing

Date: 2026-10-12. Scope: two smooth Picard-one Fano threefolds, each blown up along finitely many pairwise disjoint smooth connected curves on a smooth anticanonical K3 surface. The central gluing is projective and normal matched, and a semistable smoothing with smooth total space has a strict Calabi–Yau fiber of Picard number one. This note gives a new degree bound with unequal exceptional coefficients; it does not assert full finiteness for this larger format.

## Result

Under these hypotheses:

* All center classes from both blocks are linearly independent on the common K3 surface. Their number is at most twenty.
* Each block has at most one center of positive genus. If that center has genus at least two, every other center on the block is rational.
* A bound on the total center genus bounds the degree of every center in its primitive Fano polarization. Equivalently, a bound on the smoothing's \(h^{2,1}\) bounds the individual building blocks in finite-type families.
* If every center has genus at most one, these degree bounds hold without a separate Hodge assumption. The common normal class necessarily has strictly negative square.
* At fixed Hodge bound and positive normal square, the degree of the K3 gluing graph is bounded as well. The finite-type and polarization-extension argument of [k3-fano-gluing.md](k3-fano-gluing.md) therefore gives finitely many smoothing deformation classes in that sector.

For nonpositive normal square, the argument below bounds the blocks at fixed Hodge bound but does not bound their gluing graphs. Bounded individual blocks do not by themselves imply finite smoothing classes when their restriction images have higher rank.

## Center span

Write

\[
-K_{V_i}=\iota_iP_i,\qquad
d_i=P_i^3,\qquad H_i=P_i|_S,\qquad h_i=H_i^2=\iota_i d_i.
\]

Let the centers be \(C_{ij}\), \(1\le j\le m_i\), on the two identified boundary K3 surfaces. Set

\[
C_i=\sum_j C_{ij},\qquad m=m_1+m_2,
\qquad n=\iota_1H_1-C_1=-\iota_2H_2+C_2.
\tag{1}
\]

The same rational semistable Picard formula used in [k3-fano-gluing.md](k3-fano-gluing.md) says that the combined restriction image has rank \(m\): the two blocks have total second Betti number \(2+m\), the double surface has no first cohomology, and the smoothing removes one vertical divisor class.

Choose a common ample boundary restriction \(\ell\), coming from ample line bundles on the two blocks. They can be written

\[
L_i=a_iP_i-\sum_j b_{ij}E_{ij},\qquad
a_i>0,\quad b_{ij}>0.
\]

Positivity on the exceptional fibers gives \(b_{ij}>0\). Positivity on the strict transform of a sufficiently general complete-intersection curve avoiding the centers gives \(a_i>0\). Their boundary restrictions satisfy

\[
\ell=a_1H_1-\sum_j b_{1j}C_{1j}
=a_2H_2-\sum_j b_{2j}C_{2j}.
\tag{2}
\]

Equations (1)–(2) give two linear equations for \(H_1,H_2\) with coefficient determinant

\[
-\bigl(\iota_1a_2+\iota_2a_1\bigr)\ne0.
\]

Thus \(H_1,H_2\) lie in the rational span of the \(m\) center classes. Those classes already generate the rest of the combined restriction image. As this image has rank \(m\), all \(m\) center classes are linearly independent. In particular

\[
m\le\rho(S)\le20.
\tag{3}
\]

This conclusion does not assume that \(n\) and \(\ell\) are independent, or that either individual restriction map is injective.

It also excludes \(n=0\). In that case \(C_i=\iota_iH_i\), so the individual restriction image is the span of its own center classes. Independence of the full center list makes the two spans intersect trivially, contrary to their common nonzero ample class \(\ell\).

## Genus concentration

For each center put

\[
c_{ij}=C_{ij}^2=2g(C_{ij})-2.
\]

Disjointness gives \(C_{ij}C_{ik}=0\) for \(j\ne k\). If one center has positive square, its orthogonal complement is negative definite by Hodge index. Every other center on that block therefore has negative square and hence is rational.

If one center is elliptic, its class is nonzero isotropic. Its orthogonal complement is negative semidefinite, with radical equal to its own line. A second elliptic center disjoint from it would have a proportional class, contradicting (3). Every remaining center is therefore rational.

Consequently each block has at most one positive-genus center. Any unbounded total-genus mechanism is concentrated in at most two individual curves; the number of rational centers cannot grow without bound.

Let

\[
G=\sum_{i,j}g(C_{ij}),\qquad q_i=h^{2,1}(V_i).
\]

The blowup Euler formula and the two-component semistable Euler formula give

\[
e(Y_i)=4-2q_i+2m_i-2\sum_jg(C_{ij}),
\qquad e(X)=e(Y_1)+e(Y_2)-48.
\]

Since \(h^{1,1}(X)=1\),

\[
\boxed{h^{2,1}(X)=21+q_1+q_2-m+G.}
\tag{4}
\]

Together with (3) and the finite Fano list, this makes a Hodge bound equivalent to a total-genus bound for the purpose of boundedness here.

## Degree from a common ample class

Define

\[
e_{ij}=H_iC_{ij}\in\mathbf Z_{>0},\qquad
E_i=\sum_j e_{ij},\qquad
c_i=C_i^2=\sum_j c_{ij},
\]

and

\[
M_i=\max\bigl(0,\max_j c_{ij}\bigr),
\]

with \(M_i=0\) if the block has no centers. Disjointness is essential for the equality defining \(c_i\).

Pairing (2) with \(H_i\) gives

\[
0<H_i\ell=a_i h_i-\sum_j b_{ij}e_{ij}.
\tag{5}
\]

Since every \(e_{ij}\ge1\),

\[
\sum_j b_{ij}c_{ij}
\le M_i\sum_jb_{ij}e_{ij}
\le a_i h_i M_i.
\]

Pairing (2) with \(C_i\), again using disjointness, therefore yields

\[
C_i\ell
=a_iE_i-\sum_jb_{ij}c_{ij}
\ge a_i(E_i-h_iM_i).
\tag{6}
\]

Now pair normal matching \(C_1+C_2=\iota_1H_1+\iota_2H_2\) with \(\ell\). Equations (5)–(6) imply

\[
\sum_i a_i(E_i-h_iM_i)
<\sum_i a_i\iota_i h_i.
\tag{7}
\]

The inequality is strict because at least one center exists; otherwise the rank formula would contradict the nonzero ample restriction. Thus at least one index \(i\) satisfies

\[
\boxed{E_i<h_i(\iota_i+M_i).}
\tag{8}
\]

This conclusion allows all exceptional coefficients \(b_{ij}\) to differ. No reduction of \(\ell\) to the plane spanned by \(H_i,n\) is used.

Let \(k=n^2\), the common square of the two opposite normal classes. On either block,

\[
\boxed{k=\iota_i^2h_i-2\iota_iE_i+c_i.}
\tag{9}
\]

For the index selected by (8),

\[
k>c_i-\iota_i^2h_i-2\iota_i h_iM_i.
\tag{10}
\]

At fixed total genus, both \(M_i\) and \(c_i\) are bounded, while \(c_i\ge-2m_i\ge-40\). Equation (10) bounds \(k\) below. Equation (9), using \(E_i\ge0\), bounds it above. Finally

\[
E_i=\frac{\iota_i^2h_i+c_i-k}{2\iota_i}
\tag{11}
\]

bounds both total degrees and hence every individual degree. This proves the fixed-genus degree result.

For each bounded degree and genus, the curve has one of finitely many Hilbert polynomials after choosing a fixed sufficiently positive multiple of the primitive Fano polarization. The finite Fano list, the bound (3), the incidence with an anticanonical K3 surface, and the open condition that the centers be smooth and disjoint then place the individual marked blocks in finite-type families. This does not yet parameterize all possible gluing isomorphisms in a bounded family.

## Center of genus at most one

If every center has genus at most one, then \(M_i=0\) and

\[
-2m_i\le c_i\le0.
\]

Equation (8) simplifies to \(E_i<\iota_i h_i\) for at least one block, and (9)–(11) bound all degrees without an imposed genus or Hodge bound. Genus concentration gives \(G\le2\).

Moreover \(k<0\). We already excluded \(n=0\). If \(k\ge0\), orient the nonzero class \(n\) into the closure of the positive component by exchanging the blocks. Then

\[
C_2=\iota_2H_2+n
\]

has strictly positive square, since \(H_2\) is ample and \(n\) is a nonzero positive or isotropic class in that component. This contradicts \(C_2^2=c_2\le0\).

Thus the all-low-genus sector has bounded individual building blocks and strictly negative normal square. Its remaining gluing issue is exactly in the sign where the positive-normal graph argument below is unavailable.

## Positive-square graph bound

Assume the total genus is bounded and \(k>0\). The preceding argument bounds \(k,E_i,c_i\), hence bounds

\[
A=H_1n=\iota_1h_1-E_1,
\qquad
B=H_2n=E_2-\iota_2h_2.
\]

Orient \(n\) into the positive component. Its orthogonal complement in \(\operatorname{NS}(S)_{\mathbf R}\) is negative definite. Write

\[
H_1=\frac Ak n+u_1,
\qquad H_2=\frac Bk n+u_2,
\qquad u_i\perp n.
\]

Cauchy–Schwarz in that negative-definite space gives

\[
\boxed{
\left|H_1H_2-\frac{AB}{k}\right|
\le
\sqrt{\left(\frac{A^2}{k}-h_1\right)
\left(\frac{B^2}{k}-h_2\right)}.
}
\tag{12}
\]

Every quantity on the right belongs to a bounded finite numerical list. Therefore \(s=H_1H_2\) is bounded, without assuming that the combined restriction image has rank two.

After choosing fixed very ample powers of the primitive Fano polarizations, the product polarization on the graph of the gluing restricts to a fixed multiple of \(H_1+H_2\). Its square and its K3 Hilbert polynomial are bounded by (12). Together with the bounded marked blocks, this gives finitely many finite-type graph families. The proper gluing, ample-extension, and finite selection of polarization argument in [k3-fano-gluing.md](k3-fano-gluing.md) applies to them. Hence the positive-normal-square sector has finitely many smoothing deformation classes at fixed Hodge bound.

## Remaining gluing issue

When \(k\le0\), a bound on \(A,B,k,h_1,h_2\) does not supply the upper bound (12). Once the combined restriction rank exceeds two, the three classes \(H_1,H_2,n\) need not have zero Gram determinant. In particular one cannot reuse the binary factorization from the single-center proof.

The common ample class also generally has different exceptional coefficients, so it need not belong to \(\operatorname{span}(H_i,n)\). The plane-ordering argument and its one-variable cubic cutoff therefore require new justification here. Projecting away rational center classes need not preserve either that coefficient condition or ampleness.

The established endpoint is consequently bounded individual blocks at fixed Hodge bound, unconditional bounded blocks when all centers have genus at most one, and fixed-Hodge finiteness when the normal square is positive. Bounding the gluing graph for nonpositive square, or bounding the at-most-two positive genera without a Hodge assumption, remains open in this note.

## Twenty-sixth continuation

The later [full disjoint-center theorem](k3-disjoint-center-finiteness.md) proves deformation finiteness for this entire two-block Picard-one Fano format without a genus or Hodge cutoff, under its projective normal-matched smooth-total-space smoothing hypotheses.
