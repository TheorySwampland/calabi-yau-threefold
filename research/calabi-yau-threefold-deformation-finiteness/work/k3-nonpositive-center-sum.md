# A nonpositive total center class

Date: 2026-10-14. Status: a uniform bound for every local numerical datum in a sequential-center subclass. Centers may intersect and may have arbitrary individual genus at the outset. A gluing-graph bound for this entire subclass is not claimed.

Continuation: the [two-center boundary theorem](k3-two-center-nonpositive-gluing.md) now bounds the mixed gluing degree when each block has disjoint centers or at most two intersecting centers. This includes the rational and elliptic–rational pairs compatible with nonpositive total square. Larger intersecting graphs remain open.

## Hypothesis and bound

Use the projective, normal-matched, smooth-total-space Picard-one sequential Fano gluing format of [k3-sequential-center.md](k3-sequential-center.md). On each boundary K3 surface set

\[
A_i=\sum_{j=1}^{m_i}C_{ij},
\qquad J_i=-K_{V_i}|_S,
\qquad h_i=J_i^2\le64,
\qquad D_i=J_iA_i.
\]

Assume only the additional two inequalities

\[
A_1^2\le0,\qquad A_2^2\le0.
\tag{1}
\]

Then every center has genus at most twenty, every pair of centers on the same block has intersection at most twenty, and

\[
\boxed{D_1,D_2\le2547.}
\tag{2}
\]

The constant is deliberately coarse. Thus all local marked building-block data lie in finite-type families. The common nonzero normal has square at most \(-4\).

## The total-square constraint bounds the Gram matrix

The sequential rank theorem gives independence of all center classes and \(m_1+m_2\le20\). In particular the centers on either block are distinct, so their pairwise intersections are nonnegative.

On one block put

\[
G=\sum_jg(C_j),\qquad
I=\sum_{p<q}C_pC_q,\qquad m=m_i.
\]

Adjunction gives

\[
A^2=2G-2m+2I.
\]

Consequently (1) is equivalent to

\[
G+I\le m.
\tag{3}
\]

It follows that \(g(C_j)\le m\le20\), \(0\le C_pC_q\le m\le20\), and \(-2m\le A^2\le0\). These bounds include tangency multiplicities.

The row sums of the center Gram matrix obey

\[
AC_j=2g(C_j)-2+\sum_{q\ne j}C_jC_q
\le 2g(C_j)-2+I
\le m+g(C_j)-2
\le2m-2.
\tag{4}
\]

Write \(M=\max(0,\max_j AC_j)\), taking \(M=0\) when there are no centers. Then \(M\le38\).

## Degree from one normal sign

For an actual common ample restriction on a block write

\[
\ell=aJ-\sum_jb_jC_j,\qquad a,b_j>0,
\qquad d_j=JC_j\ge1.
\]

The positivity of the exceptional coefficients follows from the sequential rank and fiber argument. Positivity against \(J\) gives

\[
\sum_jb_jd_j<ah,
\qquad \sum_jb_j<ah.
\tag{5}
\]

For the normal \(n=J-A\),

\[
n\ell=a(h-D)+\sum_jb_j(AC_j-d_j)
<a\bigl(h(1+M)-D\bigr).
\tag{6}
\]

If the center list is empty, the displayed strict upper bound is replaced by equality in its intermediate estimate; its conclusion \(D<h(1+M)\) remains immediate because \(D=0<h\).

The two normals are opposite, so at least one has \(n\ell\ge0\). For that side, (6) implies

\[
D<h(1+M)\le64\cdot39=2496.
\tag{7}
\]

Normal matching also gives

\[
h_1-2D_1+A_1^2=h_2-2D_2+A_2^2.
\tag{8}
\]

If the bounded side is labeled one, then

\[
D_2
=D_1+\frac{h_2-h_1+A_2^2-A_1^2}{2}
<2496+\frac{64+40}{2}=2548.
\]

Integrality proves (2). Each individual anticanonical degree is positive and at most \(D_i\), so all degrees are uniformly bounded.

More generally, equations (5)–(8) show that any uniform bound on the center Gram matrices on both sides bounds every center degree. The new issue for unrestricted sequential centers is therefore the Gram matrix itself, rather than a further independent degree parameter.

## Normal square

Let \(k=n_i^2\). From (8),

\[
J_in_i=\frac{h_i-A_i^2+k}{2}.
\tag{9}
\]

If \(k\ge0\), both nonzero normals are future causal: (1) and (9) give positive pairing with each ample \(J_i\). This is impossible because they are opposite.

If \(k=-2\), (9) gives \(J_in_i\ge0\). Equality is impossible: K3 Riemann–Roch makes one of \(n_i,-n_i\) effective, and an ample class has positive intersection with every nonzero effective divisor. Thus \(J_in_i>0\), and Riemann–Roch makes \(n_i\) effective on both sides. Opposite nonzero classes cannot both be effective. Evenness of the K3 lattice therefore gives

\[
\boxed{k\le-4.}
\tag{10}
\]

## Scope

Bounded degrees and genera give finite-type spaces of the original Fano threefolds, K3 surfaces, center curves, and their successive blowups. The result permits intersecting chains, cycles, and higher-genus components whenever (1) holds; no disjointness assumption is hidden in the proof.

The remaining step toward smoothing deformation finiteness for this whole subclass is a bound on the mixed K3 polarization degree. The negative normal square in (10) places that question in the noncompact boundary range. The disjoint-center boundary classification cannot simply be reused, because the new cubic includes the positive intersection terms and its exceptional tests are coupled.
