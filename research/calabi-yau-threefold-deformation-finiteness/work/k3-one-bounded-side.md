# A bounded component without a genus assumption

Date: 2026-10-14. Status: a genus-independent degree bound on at least one component, and a uniform bound on the common normal square, in the general disjoint-center Picard-one Fano gluing format. This does not by itself bound the genera on the other component or the gluing graph.

## Result

Use the projective, normal-matched, smooth-total-space semistable format of [k3-disjoint-center.md](k3-disjoint-center.md), with a Picard-one strict Calabi–Yau smooth fiber. Allow arbitrary genera for the disjoint smooth connected centers on both blocks.

After exchanging the blocks, the total anticanonical degree of the centers on the first block is at most \(63\). Every positive-genus center on that block has genus at most \(32\), and all its marked block data lie in a finite-type family. If \(n\) is the common normal class, then

\[
\boxed{-102\le n^2\le64.}
\tag{1}
\]

These constants are convenient uniform bounds and are not asserted to be sharp. The finite-type conclusion allows the choice of which component is bounded to vary between gluings.

The new observation uses positivity of the common ample class on the positive-genus center itself. It strengthens the earlier degree estimate whose right side depended on the total genus.

## Local notation

On one block write \(J=-K_V|_S\), with

\[
v=J^2=(-K_V)^3\le64.
\]

Center independence and the Hodge index theorem, as proved in [the center-span argument](k3-disjoint-center.md#genus-concentration), imply that at most one center has positive genus. If such a center \(C\) is present, write

\[
c=C^2=2g(C)-2\ge0,\qquad d=JC>0.
\]

Write the other centers as \(R_1,\ldots,R_l\), all rational, and put

\[
r_j=JR_j>0,\qquad R=\sum_jr_j,
\qquad D=d+R.
\tag{2}
\]

The common ample restriction has, on this block, the form

\[
\ell=aJ-bC-\sum_j b_jR_j,
\qquad a,b,b_j>0.
\]

Its normal class is \(n_V=J-C-\sum_jR_j\). Disjointness gives

\[
\boxed{
n_V\ell=a(v-d-R)+b(c-d)-\sum_jb_j(r_j+2).
}
\tag{3}
\]

If no positive-genus center is present, omit \(C\), and the same formula becomes

\[
n_V\ell=a(v-R)-\sum_jb_j(r_j+2).
\tag{4}
\]

The two normal classes are opposite, so at least one block has

\[
n_V\ell\ge0.
\tag{5}
\]

We choose that block for the rest of the proof.

## Degree bound on the chosen component

Suppose first that \(C\) is present and \(c>d\). Positivity on \(C\) gives

\[
0<\ell C=ad-bc,
\qquad \frac ba<\frac dc.
\]

Because \(c-d>0\), equation (3) and the Hodge inequality \(d^2\ge vc\) imply

\[
\begin{aligned}
\frac{n_V\ell}{a}
&<v-d-R+\frac dc(c-d)\\
&=v-R-\frac{d^2}{c}
\le-R\le0.
\end{aligned}
\tag{6}
\]

This contradicts (5). Consequently \(c\le d\).

If also \(D=d+R\ge v\), every term on the right of (3) is nonpositive. Equality can occur only when \(D=v\), there are no rational centers, and \(c=d\). In that exceptional case \(c=d=v\), so equality in Hodge index gives \(C=J\) numerically, and \(n_V=0\). The [general center-independence argument](k3-disjoint-center.md#center-span) excludes zero normal class: it would make the two independent center spans have no common nonzero ample class. Thus the exceptional case cannot occur either. We conclude

\[
D<v.
\tag{7}
\]

If all centers are rational and at least one is present, (4) and (5) directly imply \(R<v\). With no centers, the total degree is zero. Therefore, in every case, the chosen block satisfies

\[
\boxed{D\le v-1\le63,}
\tag{8}
\]

where \(D\) denotes its total anticanonical center degree.

When a positive-genus center exists, Hodge index also gives

\[
c\le\frac{d^2}{v}\le\frac{(v-1)^2}{v}<v-1.
\]

Since \(c\) is an integer, \(c\le v-2\), and hence

\[
\boxed{g(C)=1+c/2\le v/2\le32.}
\tag{9}
\]

The rational centers already have fixed genus zero. Their number is at most twenty by center independence. The finite Fano list and (8)–(9) therefore leave finitely many center degrees and genera, placing this entire marked block in a finite-type family.

## Uniform normal square

Let \(m\le20\) be the chosen block's center count, and let \(c_{\mathrm{tot}}\) be the square of their sum. Disjointness gives

\[
c_{\mathrm{tot}}=\sum_j(2g(C_j)-2)\ge-2m\ge-40.
\]

Thus

\[
n^2=v-2D+c_{\mathrm{tot}}
\ge v-2(v-1)-40
=-v-38\ge-102.
\tag{10}
\]

For the upper bound, suppose there is at least one center. If all are rational, then \(c_{\mathrm{tot}}<0<D\). Otherwise, (7) and Hodge index give \(c<d\), so again \(c_{\mathrm{tot}}<D\). Hence

\[
n^2<v-D<v\le64.
\]

With no centers, \(n^2=v\le64\). This proves (1).

## Consequence and remaining issue

Any putative sequence with unbounded center genus in this format can, after exchanging components and taking a subsequence, be arranged so that one marked block has fixed numerical type and the common normal square is fixed. The unbounded genus must occur on the other component. This is a restriction on possible escape mechanisms, rather than a bound on both genera.

The [all-low-genus theorem](k3-all-low-genus-center.md) already handles both components when every center has genus at most one. The [one-arbitrary-center theorem](k3-one-arbitrary-to-low-genus.md) handles a single arbitrary-genus center against a low-genus component. With several centers on a component containing a higher-genus curve, bounding the remaining gluing graph or the opposite genus requires further information about its ample boundary; finite-type boundedness of one component alone is insufficient.

## Twenty-sixth continuation

The [full disjoint-center theorem](k3-disjoint-center-finiteness.md) now uses this bounded-side selection to bound the opposite genus and the gluing graph as well, including a higher-genus center on each block.
