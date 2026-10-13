# A graph bound opposite an elliptic center

Date: 2026-10-14. Status: a complete graph bound at fixed local numerical data, and consequently a deformation-finiteness theorem using the companion local bound. The first block may have a higher-genus center and rational companions; the second has an elliptic center and rational companions. The new argument combines the existing local boundary classifications and treats zero normal square with the elliptic cubic term.

## Result

Use the projective, normal-matched, smooth-total-space Picard-one semistable Fano gluing format of [k3-disjoint-center.md](k3-disjoint-center.md). Let the first centers be a smooth curve \(C\) of genus at least two and \(l\ge1\) disjoint smooth rational curves \(A_a\). Let the second centers be a smooth elliptic curve \(E\) and \(m\ge0\) disjoint smooth rational curves \(R_j\). On each block, all centers are pairwise disjoint and lie on its smooth anticanonical K3 surface.

Then the K3 gluing graph degree is bounded. Together with [the local genus and degree bound](k3-high-genus-elliptic-local-bound.md), this gives finitely many smooth projective deformation classes of Picard-one Calabi–Yau smoothings in this format. No genus, degree, or Hodge-number cutoff is imposed.

The case \(l=0\) was already settled by [the one-arbitrary-center theorem](k3-one-arbitrary-to-low-genus.md). The argument here also includes \(m=0\).

## Fixed datum and restriction space

The companion local bound permits fixing the two Fano types and every center degree and genus. On the identified K3 surface write

\[
X=-K_{V_1}|_S,\quad J=-K_{V_2}|_S,
\quad h=X^2,\quad v=J^2,
\]

\[
c=C^2\ge2,\quad d=XC,\quad e_a=XA_a,
\quad A=\sum_ae_a,
\]

\[
q=JE,\quad r_j=JR_j,\quad T=q+\sum_jr_j.
\]

Orient the common normal by

\[
s=J-E-\sum_jR_j=C+\sum_aA_a-X,
\qquad k=s^2.
\tag{1}
\]

Thus the first normal is \(n=-s=X-C-\sum A_a\). All of

\[
k=v-2T-2m=h-2(d+A)+c-2l,
\quad Xs=d+A-h,
\quad Js=v-T
\tag{2}
\]

are fixed local numbers. Bounding \(XJ\) is equivalent to bounding the mixed primitive-polarization degree, since the two indices are fixed.

Let

\[
U_1=\langle X,C,A_1,\ldots,A_l\rangle_{\mathbf R},
\qquad
U_2=\langle J,E,R_1,\ldots,R_m\rangle_{\mathbf R}.
\]

The second displayed list is independent: pair a relation successively with \(E\), the rational centers, and \(J\). Hence \(\dim U_2=m+2\). The Picard-one restriction-rank formula gives

\[
\dim(U_1+U_2)=l+m+2.
\tag{3}
\]

If \(k\le0\), the common normal \(s\ne0\) and a common ample restriction \(\ell\) are independent, so \(\dim(U_1\cap U_2)\ge2\). The first rank upper bound and (3) force

\[
\dim U_1=l+2,\qquad
W:=U_1\cap U_2=\langle s,\ell\rangle_{\mathbf R}.
\tag{4}
\]

In particular, the first displayed list is independent too. Both local spaces contain an ample class and are nondegenerate Lorentzian spaces, with fixed integral marked Gram matrices.

## Compact normalization

Normalize a common ample restriction by its first anticanonical coefficient:

\[
\ell=X-bC-\sum_at_aA_a,
\qquad b,t_a>0.
\tag{5}
\]

Positivity against \(X\) bounds every coefficient, since

\[
bd+\sum_at_ae_a<h.
\]

Positivity against \(C\) gives \(bc<d\), hence

\[
0<\ell^2
=h-2bd+b^2c-2\sum_at_ae_a-2\sum_at_a^2<h.
\tag{6}
\]

When \(k\le0\), independence in (4) ensures that every coefficient limit of (5) is nonzero. Such a limit is future causal. On the second block, normalization by its \(J\)-coefficient gives compact coefficient vectors as well, by positivity against \(J\); the fixed \(J\)-coefficient and second independence again exclude a zero limit.

These are coordinate limits of actual ample divisors in fixed intersection tensors. No common nef cone across varying threefolds is assumed.

## Positive normal square

If \(k>0\), the normal \(s\) is future positive. Indeed,

\[
Js=\frac{v+2m+k}{2}>0.
\]

Decompose \(X\) and \(J\) along \(s\) and its negative-definite orthogonal complement. Their squares and pairings with \(s\) are fixed by (2). Cauchy–Schwarz in that complement therefore bounds \(XJ\). This case needs no boundary classification.

## Negative normal square and local boundary

Suppose \(k=-K<0\). The second elliptic center is nef, and

\[
nE=-q<0.
\tag{7}
\]

In particular \(n\) is not pseudoeffective. If \(d+A<h\), then \(Xn=h-d-A>0\), so \(-n\) is not effective either. K3 Riemann–Roch and evenness then give

\[
\boxed{d+A<h\quad\Longrightarrow\quad K\ge4.}
\tag{8}
\]

The first-block perpendicular boundary is therefore governed by the complete classification from [k3-higher-genus-boundary.md](k3-higher-genus-boundary.md) and [k3-heavy-higher-genus-center.md](k3-heavy-higher-genus-center.md). Every nonzero future limit \(f_1\) of normalized actual ample restrictions satisfying

\[
f_1^2=nf_1=0
\tag{9}
\]

is an integral rational-pencil ray and satisfies the higher-genus pencil approach rate. The classification uses only the fixed first intersection tensor, the actual-ample-limit condition, the local rank, the Fano list, and \(K\ge4\). The opposite block need not have only rational centers: in the present application, (7)–(8) supply the normal-square hypothesis, and the center count still gives \(l\le18\).

On the second block, [the accepted negative-square boundary classification](k3-one-arbitrary-to-low-genus.md#negative-square-interior) applies for every even \(K>0\), including \(K=2\). Its local hypotheses are precisely a nonzero future limit of actual normalized ample restrictions, with square zero and pairing zero against \(s\). It gives either a rational pencil with integral generator \(H-R_0\), or an elliptic pencil with integral generator \(J-2E\). Its proof does not use the number of opposite centers.

The [pencil approach-rate proof](k3-pencil-boundary-rate.md) uses only \(K>0\) and the endpoint incidence identities. Consequently it applies to the second boundary even when \(K=2\). In either block, the relevant conclusion is

\[
F^2=Fn=0,\qquad
0<Fw_i\le C\delta_i,
\quad
w_i=f_i+\frac{(n_if_i)}K n_i,
\quad \delta_i=w_i^2,
\tag{10}
\]

where \(F\) is a fixed integral expression in the local marked classes, and \(n_1=n\), \(n_2=s=-n\). Reversing the normal sign leaves the projection unchanged.

## Large first total degree

For completeness, the range \(d+A\ge h\) has no first-block limit (9), regardless of whether \(K=2\) or \(K\ge4\). Write a coefficient limit as

\[
f_1=X-bC-\sum_at_aA_a,
\quad b,t_a\ge0,
\quad f_1^2=0.
\]

Since \(C\) is future positive, \(f_1C>0\), so \(b<d/c\). The normal pairing is

\[
nf_1=h-d-A+b(c-d)-\sum_at_a(e_a+2).
\tag{11}
\]

If \(c>d\), Hodge index gives

\[
nf_1<h-A-\frac{d^2}{c}\le-A<0.
\]

If \(c\le d\), every term in (11) is nonpositive. Equality would force \(d+A=h\) and all \(t_a=0\). The possibility \(c=d\) is excluded by \(d^2\ge hc\), since \(A>0\) would give \(d<h\). Thus equality also forces \(b=0\), leaving \(f_1=X\), contrary to \(f_1^2=0\).

This excludes (9). Compactness then gives a positive lower bound for \(\delta_1\) throughout this range.

## One-sided collision

An unbounded graph with \(k<0\) forces at least one normalized projected square \(\delta_i\) to tend to zero. Explicitly, the two normalized common restrictions satisfy

\[
\ell=a_1f_1=a_2f_2,
\qquad
w:=\ell+\frac{n\ell}{K}n=a_1w_1=a_2w_2.
\]

Projecting \(X,J\) to \(n^\perp\) and applying Lorentzian Cauchy–Schwarz relative to \(w\) gives the established estimate

\[
XJ\le C_0+\frac{C_1}{\sqrt{\delta_1\delta_2}}.
\tag{12}
\]

The projected squares are bounded above by compact normalization. An unbounded mixed degree therefore admits a subsequence with \(\delta_i\to0\) for one side.

If \(d+A\ge h\), the preceding section forces that side to be the second block. If \(d+A<h\), either side is allowed, and both are classified by (8)–(10). In every case one obtains an integral future null class \(F\) on the side with \(\delta_i\to0\), satisfying

\[
\frac{(Fw)^2}{w^2}
=\frac{(Fw_i)^2}{\delta_i}
\le C^2\delta_i\longrightarrow0.
\tag{13}
\]

Apply the [integral-projection lemma](k3-one-sided-pencil-collision.md#integral-projection-lemma) to the other local space. Its fixed Gram denominator and negative-definite orthogonal complement force \(F\) to belong to that other space for all sufficiently late terms. Thus \(F\in W\).

But \(W=\langle n,\ell\rangle\) is a hyperbolic plane with \(n^2<0\). Its line perpendicular to \(n\) is positive, so it contains no nonzero isotropic vector perpendicular to \(n\). This contradicts \(F^2=Fn=0\), and proves the graph bound for every \(k<0\).

## Zero normal square

Suppose \(k=0\). By (2),

\[
Js=\frac{v+2m}{2}>0,
\]

so \(s\) is nonzero future isotropic. Use the first normalization (5) and set

\[
P=s\ell>0,\qquad h_\ell=\ell^2.
\]

There are fixed constants \(\varepsilon,M>0\) with

\[
\boxed{\varepsilon\le P\le M,\qquad 0<h_\ell<h.}
\tag{14}
\]

Only the lower bound needs explanation. If a sequence had \(P\to0\), compactness would give a nonzero future causal limit \(\ell_0\) with \(s\ell_0=0\). It must be a positive multiple of \(s\). In the independent first basis, however, \(\ell_0\) has \(X\)-coefficient \(+1\), whereas \(s=-X+C+\sum A_a\) has \(X\)-coefficient \(-1\). This is impossible.

Set \(z=\ell+s\). Then \(z^2=h_\ell+2P\ge2\varepsilon\), and \(Xz\) is bounded. The Lorentzian inequality gives

\[
XJ\le\frac{2(Xz)(Jz)}{z^2}
\le C(J\ell+Js).
\tag{15}
\]

Thus an unbounded graph would force \(J\ell\to\infty\). In the second expression

\[
\ell=\alpha J-\beta_EE-\sum_j\beta_jR_j,
\qquad \alpha,\beta_E,\beta_j>0,
\]

one has \(J\ell\le\alpha v\), so \(\alpha\to\infty\).

Introduce the exceptional corrections

\[
u_E=\alpha-\beta_E,
\qquad u_j=\alpha-\beta_j.
\]

The exact normal and norm identities are

\[
\ell=\alpha s+u_EE+\sum_ju_jR_j,
\qquad
P=qu_E+\sum_j(r_j+2)u_j,
\]

\[
\sum_ju_j^2=\alpha P-\frac{h_\ell}{2}\le M\alpha.
\tag{16}
\]

With the fixed number \(W_0=\sum_j(r_j+2)^2\), these give

\[
q^2u_E^2
\le2P^2+2W_0\sum_ju_j^2
\le2M^2+2W_0M\alpha.
\tag{17}
\]

Every correction is therefore \(O(\sqrt\alpha)\). No further boundary extraction is needed.

Let \(S_2\) denote the strict anticanonical divisor on the second block. Its actual ample divisor is

\[
L=\alpha S_2+u_E\mathcal E+\sum_ju_j\mathcal R_j.
\]

Disjointness and the blowup intersection tensor give

\[
\begin{aligned}
L^3
&=-3\alpha^2P+3\alpha h_\ell
-qu_E^3-\sum_j(r_j-2)u_j^3\\
&\le-3\varepsilon\alpha^2+3h\alpha+O(\alpha^{3/2})<0
\end{aligned}
\tag{18}
\]

for sufficiently large \(\alpha\). This contradicts ampleness. The elliptic cube is controlled by (17), exactly as the rational cubic terms are controlled by (16).

The argument includes \(m=0\). In that case the empty square sum in (16) already gives \(\alpha P=h_\ell/2\), directly contradicting \(\alpha\to\infty\) and (14).

## Deformation finiteness and remaining format

The graph degree is now bounded for positive, negative, and zero normal square at every fixed local datum. The companion local theorem leaves finitely many such data. The established bounded-block, bounded-graph, and finite polarization-selection construction therefore gives finitely many smoothing deformation classes, proving the stated theorem.

Combined with the all-low-genus theorem, the one-arbitrary-center theorem, and the one-all-rational-block theorem, this closes every disjoint-center Picard-one Fano gluing configuration in which at least one block has no center of genus at least two. The complementary format with a higher-genus center on each block is treated in [the full disjoint-center theorem](k3-disjoint-center-finiteness.md). No statement here asserts that arbitrary Picard-one Calabi–Yau threefolds admit the prescribed Fano degeneration.
