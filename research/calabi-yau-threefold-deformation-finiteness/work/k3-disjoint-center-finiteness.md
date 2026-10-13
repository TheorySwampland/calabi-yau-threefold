# Finiteness for disjoint-center Fano gluing

Date: 2026-10-14. Status: a derived finiteness theorem for the full two-block disjoint-center format below. The final new ingredients are a bound for the second higher-genus center, the normal-square \(-2\) boundary calculation, and the genuine positive-genus del Pezzo pencils. No imposed Hodge-number or center-genus bound is used. This is a theorem within this degeneration format, not a resolution of the general Calabi–Yau threefold finiteness question.

Later development (2026-10-14): the [K3-double-locus topology theorem](k3-component-topology.md) forces two components in the stated broader semistable format. [Sequential intersecting centers](k3-sequential-center.md) retain the rank budget but introduce unbounded weighted intersections and strict ample-chamber inequalities; their finiteness is not established by this theorem.

## Theorem

Let \(V_1,V_2\) be smooth projective Fano threefolds of Picard rank one. On each \(V_i\), choose a smooth anticanonical K3 surface and finitely many pairwise disjoint smooth connected curves on it, and blow up those curves. Glue the strict transforms of the K3 surfaces to form a projective normal-matched two-component central fiber. Assume a projective semistable smoothing with smooth total space exists and has a strict Calabi–Yau threefold fiber of Picard number one.

Then only finitely many smooth projective deformation classes of such smoothing fibers occur.

The numbers, degrees, and genera of all centers and the mixed degree of the K3 gluing graph are bounded. The proof is existential for the genus and graph bounds. It does not provide an effective list of the smoothing families.

The hypotheses are those of [the disjoint-center format](k3-disjoint-center.md). In particular, the proof uses projectivity of the actual central fiber, normal matching, the smooth-total-space semistable Picard formula, and Picard number one of the smoothing. It does not apply merely from an abstract K3 lattice matching.

## Reduction to two positive-square centers

The [center-independence argument](k3-disjoint-center.md#center-span) gives at most twenty centers in total, with independent classes on the common K3 surface. Each block has at most one positive-genus center; if it has one, all its other centers are rational. The common normal class is nonzero.

The case in which one block has only rational centers is settled by [the one-all-rational-block theorem](k3-heavy-higher-genus-center.md#gluing-consequence). Both blocks with centers of genus at most one are covered by the low-genus arguments. A higher-genus center opposite an elliptic center is covered by the new [local bound](k3-high-genus-elliptic-local-bound.md) and [graph bound](k3-high-genus-elliptic-graph.md).

It remains to treat one curve of genus at least two on each block, with any number of rational companions. This note proves the remaining local and graph bounds.

For either block write \(J=-K_V|_S\), \(h=J^2\le64\), \(C^2=c>0\), \(JC=d\), and \(JR_j=r_j\). Its normal is

\[
s=J-C-\sum_jR_j,
\qquad
s^2=h-2\left(d+\sum_jr_j\right)+c-2m.
\tag{1}
\]

The two normals are opposite under the gluing identification.

## One bounded side

Choose a common ample restriction \(\ell\), and label the sides so that the second normal satisfies \(s\ell\ge0\). The [one-bounded-side theorem](k3-one-bounded-side.md) gives

\[
d+\sum_jr_j<h\le64,
\qquad c\le h-2,
\qquad g(C)\le32
\tag{2}
\]

on that side. Thus it belongs to a finite list of local numerical data and to finite-type marked families. In particular \(k=s^2\) is fixed after passing to a subsequence.

This selection is made separately for each proposed unbounded sequence. Since there are only two labels and finitely many bounded-side data, a subsequence fixes the label, all its numerical data, and the first Fano type and center count.

## A growing opposite genus

Use \(X=-K_{V_1}|_S\), \(h_1=X^2\), and denote the first higher-genus center by \(C_1\) and its rational companions by \(A_a\). Put

\[
c_1=C_1^2,\quad d_1=XC_1,\quad
e_a=XA_a,\quad A=\sum_ae_a,
\quad B=Xs=d_1+A-h_1.
\]

Normal matching gives

\[
s=C_1+\sum_aA_a-X,
\qquad c_1=h_1+2B+k+2l.
\tag{3}
\]

Suppose \(c_1\to\infty\), so \(B\to\infty\). Negative-definite Cauchy–Schwarz on \(C_1^\perp\) gives

\[
\frac12\sum_ae_a^2\le\frac{d_1^2}{c_1}-h_1,
\qquad
A=O(\sqrt B),\quad d_1=B+O(\sqrt B),\quad c_1=2B+O(1).
\tag{4}
\]

Normalize the first anticanonical coefficient of the common ample restriction to one:

\[
\ell=X-bC_1-\sum_at_aA_a,
\qquad b,t_a>0.
\]

The same estimates as in [the new elliptic-opposite local proof](k3-high-genus-elliptic-local-bound.md#consequence-of-an-unbounded-first-genus) give

\[
b<\frac{h_1}{d_1}=O(B^{-1}),\qquad
\sum_at_a<h_1,
\qquad 0<\ell^2<h_1,
\]

\[
P=s\ell=B+O(1)\longrightarrow\infty.
\tag{5}
\]

These equations also hold with no rational first companions.

If the second anticanonical class lies in the span of its own center classes, center independence and the common-polarization equation force \(\ell\) to be proportional to \(s\). Then \(P^2=k\ell^2\) is bounded, contradicting (5). Otherwise its anticanonical class and centers form a nondegenerate local basis containing an ample class.

Write the actual ample second lift as

\[
L=\alpha\widetilde J-\beta\mathcal C-\sum_j\gamma_j\mathcal R_j,
\qquad
\ell=\alpha J-\beta C-\sum_j\gamma_jR_j.
\]

All coefficients are positive. By (2), \(c<d\), and hence

\[
P=\alpha\left(h-d-\sum_jr_j\right)-\beta(d-c)-\sum_j(r_j+2)\gamma_j
\le\alpha\left(h-d-\sum_jr_j\right).
\]

Thus \(\alpha\to\infty\). Positivity of \(J\ell\) bounds \(\beta/\alpha\) and \(\gamma_j/\alpha\). A subsequence has a nonzero normalized numerical limit

\[
D=\widetilde J-b_0\mathcal C-\sum_ja_j\mathcal R_j,
\qquad f=D|_S,
\qquad f^2=0,
\qquad sf\ge0.
\tag{6}
\]

It is a limit of actual ample divisors in the fixed second intersection tensor. The limiting intersection-form argument gives \(D^3=0\).

## Complete boundary list needed for the genus bound

If \(sf>0\), the radical argument gives \(D^2=0\). At most one exceptional coefficient is nonzero, so the limit is one of the following actual pencils:

* A line pencil in \(\mathbf P^3\), with integral nef class \(F=H-R_0\).
* A plane-conic pencil on the quadric, again with \(F=H-R_0\).
* A positive-genus del Pezzo pencil: \(F=2H-C\) on the quadric, with \(C\) the complete intersection of two \(2H\)-divisors; or \(F=3H-C\) on \(\mathbf P^3\), with \(C\) the complete intersection of two cubic surfaces.

The last two center genera are five and ten. Their numerical classification, actual geometry, and fiber estimates are proved in [the positive-genus pencil note](k3-positive-genus-pencil.md).

If \(sf=0\) and \(k>0\), the future-cone pairing excludes the limit. If \(sf=0\) and \(k=0\), then \(f=s\) and \(D=S\).

If \(sf=0\) and \(k=-K<0\), a block with no rational companion has a two-dimensional hyperbolic restriction space; its line perpendicular to \(s\) is positive, so it has no such null limit. Otherwise the full-form equations give \(D^2=\lambda DS\), \(\lambda\ge0\). The previous boundary arguments exclude \(\lambda>0\) for every even \(K\ge4\). The new [normal-square-minus-two classification](k3-negative-two-boundary.md) excludes it also for \(K=2\). Its new higher-genus-heavy calculation uses twenty-five coarse data and exact polynomial elimination; it leaves only the quadric genus-five pencil at \(\lambda=0\). Thus every negative-square boundary is again one of the actual pencils above.

This uses the local classification only on the side satisfying (2). No assertion about arbitrary positive-square-center boundary classes outside that degree range is needed.

## Transferring a pencil

For any surviving pencil, its integral nef class \(F\) has fixed \(\kappa=sF\ge0\). Put \(z=FX\in\mathbf Z_{>0}\) and \(\tau=F\ell\). The estimate on \(C_1^\perp\) gives

\[
0\le FA_a\le\sqrt{\frac2{c_1}}\,FC_1,
\qquad
FC_1=z+\kappa-\sum_aFA_a\le z+\kappa.
\]

It follows that

\[
\tau\ge(1-\varepsilon)z-\varepsilon\kappa,
\qquad
\varepsilon=\frac{h_1}{d_1}+h_1\sqrt{\frac2{c_1}}\longrightarrow0.
\]

Since \(z\ge1\), eventually

\[
\tau\ge\frac12.
\tag{7}
\]

For a positive-genus-heavy pencil, [the new fiber and critical estimates](k3-positive-genus-pencil.md#fiber-estimate) give all exceptional correction coefficients as \(O(\tau)\) when \(\kappa>0\), and also when \(\kappa=0\), using \(P>0\). The positive-square term in the norm only strengthens the upper bound for the large pencil coefficient divided by \(\tau\).

For a rational-heavy pencil, the fiber argument also includes the higher-genus light center, which contributes \(HC\) blown-up points to a general fiber. At \(\kappa=0\), its coefficient is controlled by the weight

\[
w_C=(i-2)HC-C^2>0
\tag{8}
\]

in the identity

\[
P=2\tau-w_C\beta
-\sum_{j\ne0}\bigl((i-2)HR_j+2\bigr)\gamma_j.
\]

For completeness, positivity of (8) does not require \(K\ge4\). Set \(e=HC\), and let the heavy rational center have \(H\)-degree \(k_0\). Its orthogonality to \(C\) and center independence give the strict Hodge inequality

\[
C^2<\frac{e^2}{H^2+k_0^2/2}.
\]

Criticality gives \(e\le8\) on the quadric, where the denominator is eight, or \(e\le9\) in projective space, where it is \(9/2\). Therefore \(C^2<(i-2)e\), as claimed.

In every pencil case, the actual fiber or critical identity bounds the correction coefficients by \(O(\tau)\). The norm equation, \(\ell^2<h_1\), and (7) then bound the large pencil coefficient divided by \(\tau\). This contradicts the normalized pencil limit, which requires that ratio to tend to infinity. Thus no pencil occurs in a proposed genus-escape sequence.

## The isotropic normal limit

It remains to exclude \(k=0\), \(D=S\). Write

\[
L=\alpha S+u\mathcal C+\sum_ju_j\mathcal R_j,
\qquad
\frac{|u|+\max_j|u_j|}{\alpha}\longrightarrow0,
\qquad \frac P\alpha\longrightarrow0.
\]

The [positive-center isotropic estimate](k3-positive-center-isotropic-boundary.md) gives

\[
|u|^2+\sum_j|u_j|^2=O(\alpha P+P^2)=O(\alpha P).
\tag{9}
\]

Its key input is that the center span has signature \((1,m)\), and the orthogonal projection of the future null class \(s\) to that span is timelike. The condition \(s\ell=P\) therefore controls its positive direction; the norm controls the negative complement.

The cubic identity is

\[
L^3=-3\alpha^2P+3\alpha\ell^2
-(d+c)u^3-\sum_j(r_j-2)u_j^3.
\tag{10}
\]

By (5), (9), and the coefficient convergence, the cubic correction is \(o(\alpha^2P)\), as is \(\alpha\ell^2\). Thus \(L^3<0\) eventually, contradicting ampleness.

Every limit of a proposed unbounded first genus has been excluded. The first genus is bounded. Equations (3) and the finite second data now bound \(B\), hence \(d_1+A=h_1+B\). All first center degrees are positive integers and therefore individually bounded. This proves boundedness of all local numerical data on both sides.

## The gluing graph

Fix the local numerical data. Let \(U_i\) be the restriction space of block \(i\), and let \(n\) denote either common normal orientation. If \(n^2\le0\), the anticanonical class cannot lie in the span of its own centers: as above, that would make the common ample class proportional to \(n\). Thus the individual local restriction spaces have their full ranks. Center independence and the Picard-one rank formula give

\[
\dim(U_1\cap U_2)=2.
\]

Their intersection is hyperbolic because it contains the common ample class, and it contains \(n\).

For \(n^2<0\), unbounded mixed polarization degree forces at least one normalized common projection to \(n^\perp\) to approach a future null ray. A side with total center degree at least its anticanonical volume cannot have such a perpendicular boundary, by [the one-sided sign argument](k3-one-sided-pencil-collision.md). The same sign argument covers no rational companions: if \(c>d\), strict positivity against the positive-square center makes \(nf<0\); if \(c\le d\), equality with total degree at least \(h\) either leaves \(f=J\), or forces \(c=d=h\) and \(C=J\), contrary to the nonzero normal. Every other higher-genus side has total degree smaller than its volume, so the complete negative-square classification above applies. The ray is an actual integral nef pencil with rate

\[
Fw=O(w^2).
\]

For the ordinary line and conic pencils this is the earlier positive-square-companion rate; its proof only needs \(-n^2>0\). For the new critical genus-five pencil it is [the new rate](k3-positive-genus-pencil.md#perpendicular-approach-rate).

The [one-sided integral-projection lemma](k3-one-sided-pencil-collision.md#one-classified-boundary-is-enough) then forces the integral pencil into \(U_1\cap U_2\), perpendicular to its negative-square normal. A hyperbolic plane has no nonzero null vector perpendicular to a negative-square vector. This contradiction bounds the graph degree.

For \(n^2=0\), orient \(s=n\) future. Normalize the common ample class by the first anticanonical coefficient. Its local coefficients lie in a compact set, and the first expression for \(s\) has anticanonical coefficient \(-1\). A limit of the normalized ample classes therefore cannot be a positive multiple of \(s\). It follows that

\[
0<\varepsilon\le P=s\ell\le M<\infty.
\]

The standard positive-class comparison with \(z=\ell+s\) shows that unbounded graph degree would force the second anticanonical coefficient \(\alpha\to\infty\). The second normalized limit is then \(s\). Formula (9) gives all correction coefficients \(O(\sqrt\alpha)\), and (10) becomes

\[
L^3\le-3\varepsilon\alpha^2+O(\alpha^{3/2})<0,
\]

again impossible. The details of this graph application are included in [the isotropic estimate](k3-positive-center-isotropic-boundary.md).

For \(n^2>0\), fixed norms and fixed pairings with the timelike normal give the usual Lorentzian bound for the mixed polarization degree, as in the positive-normal part of [the disjoint-center argument](k3-disjoint-center.md). This completes the graph bound in every normal-square range.

## From bounded graph to deformation finiteness

Bounded local degrees and genera give finite-type marked block families. The bounded mixed K3 polarization degree bounds the gluing graphs. The established [finite-type graph and polarization-selection argument](k3-fano-gluing.md#bound-on-the-gluing-graph) then gives finitely many deformation classes of the projective semistable smoothing fibers. This proves the theorem.

The new exact certificate is [k3-high-genus-k2-heavy-center.py](k3-high-genus-k2-heavy-center.py). It treats only the newly needed normal-square-minus-two sector; the earlier twelve-, ninety-two-, and 1,228-case certificates are not rerun for this theorem.

The conclusion does not assert that every projective Calabi–Yau threefold admits this two-Fano-block degeneration, nor that such a degeneration can be produced after a bounded operation. Those remain separate requirements for any application to the unrestricted Calabi–Yau finiteness question.
