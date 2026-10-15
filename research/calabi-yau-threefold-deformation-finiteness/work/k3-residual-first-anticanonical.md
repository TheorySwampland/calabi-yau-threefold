# First anticanonical class in the residual coefficient chamber

Date: 2026-10-16. Status: a K3 positivity reduction for the remaining two-plus-one coefficient chamber. This note does not assume nefness of the first blowup's anticanonical divisor on the threefold.

## Setup

Use the independent-center, rank-three first restriction format of the [sequential-center construction](k3-sequential-center.md). On the common K3 surface let \(J\) be the integral ample anticanonical restriction from the first original Fano threefold, and let \(C_1,C_2\) be its two smooth centers, blown up in that order. Write

\[
J^2=h,\qquad JC_i=d_i,\qquad C_i^2=c_i,
\qquad k=C_1C_2.
\]

Normalize the actual ample common restriction to

\[
\ell=J-pC_1-qC_2,\qquad p\ge1,\qquad 0<q<p.
\tag{1}
\]

Thus this is the residual coefficient range \(a\le b_1\). The [earlier-center bound](k3-two-plus-one-first-center.md) allows \(h,d_1,c_1\) to be treated as fixed after passing to a subsequence. Put

\[
M=J-C_1,\qquad A=JM=h-d_1,\qquad
m=M^2=h-2d_1+c_1,\qquad B=MC_2=d_2-k.
\tag{2}
\]

Positivity of \(J\ell\) gives \(d_1<h\), so \(A>0\). The useful identity is

\[
pM=\ell+(p-1)J+qC_2.
\tag{3}
\]

## Negative intersection

The class \(M\) is big by (3), since it is the sum of an ample real class and an effective real class. For every irreducible curve \(D\ne C_2\),

\[
pMD=\ell D+(p-1)JD+qC_2D>0.
\tag{4}
\]

Suppose \(B<0\). Pairing (3) with \(C_2\) gives

\[
0<\ell C_2=pB-(p-1)d_2-qc_2.
\tag{5}
\]

Since a smooth irreducible curve on a K3 surface has \(c_2\ge-2\), equation (5) forces \(c_2=-2\). If \(B\le-2\), then \(q<p\) would give

\[
\ell C_2
=pB-(p-1)d_2+2q
<p(B+2)-(p-1)d_2\le0,
\]

a contradiction. As \(B\) is integral,

\[
\boxed{B=-1,\qquad c_2=-2.}
\tag{6}
\]

Equation (5) now also gives \(q>p/2\). Define

\[
P=M-\frac12C_2
=\frac1p\left(\ell+(p-1)J+
\left(q-\frac p2\right)C_2\right).
\tag{7}
\]

This class is big, has \(PC_2=0\), and is positive on every other irreducible curve by the same argument as (4). It is therefore nef and big. In particular \(JP>0\), and hence

\[
\boxed{d_2<2(h-d_1)\le128.}
\tag{8}
\]

Thus the negative-intersection case has bounded second-center degree and genus. Its intersection with the first center is also bounded, since \(k=d_2+1\).

For completeness, \(P^2=m+\tfrac12>0\). Since the K3 lattice is even and \(M\) is integral, this also implies \(m\ge0\).

## Nonnegative intersection

If \(B\ge0\), equations (3)–(4) show that \(M\) is nef and big. Therefore

\[
\boxed{m=M^2>0.}
\tag{9}
\]

In particular \(M\) is future timelike and its square is a positive even integer. Both \(m\) and \(JM=A\) belong to fixed finite sets.

The Lorentzian intersection estimate gives

\[
d_2\le
\frac{AB+\sqrt{A^2-hm}\sqrt{B^2-mc_2}}{m}
\le
\frac{AB+\sqrt{A^2-hm}\sqrt{B^2+2m}}{m}.
\tag{10}
\]

Consequently any sequence with \(d_2\to\infty\) must have \(B=MC_2\to\infty\), after passing to a subsequence. Every such escape therefore lies in the following smaller situation: the first anticanonical restriction \(M=J-C_1\) is nef and big of fixed positive square, its pairing with \(J\) is fixed, and the later center has unbounded degree with respect to both \(J\) and \(M\).

This conclusion concerns the restriction to the K3 surface. A statement about the nef or ample cone of the first blowup threefold requires an additional argument.
