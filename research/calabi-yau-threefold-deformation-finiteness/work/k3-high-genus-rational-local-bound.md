# Local bound with a higher-genus center and rational companions

Date: 2026-10-14. Status: a genus and degree bound without an imposed Hodge bound. The first block may have one center of genus at least two and any positive number of rational centers; every second-block center is rational. The argument bounds the marked building blocks, but does not by itself bound every gluing graph.

## Result

Use the projective, normal-matched, smooth-total-space Picard-one semistable Fano gluing format of [k3-disjoint-center.md](k3-disjoint-center.md). Let the first centers be a smooth curve \(C\) of genus at least two and pairwise disjoint smooth rational curves \(A_1,\ldots,A_l\), with \(l\ge1\). Let all second centers \(R_1,\ldots,R_m\) be smooth rational curves. Centers on each block are pairwise disjoint and lie on its anticanonical K3 surface.

Then the genus and degrees of all centers are bounded. In particular,

\[
\boxed{\sum_{j=1}^m(-K_{V_2})R_j\le79.}
\tag{1}
\]

Only finitely many local numerical types occur, and the marked blocks lie in finite-type families. The proof of the first-genus bound is by exclusion of every unbounded sequence; no numerical value for that genus bound is asserted.

The extra first-block rational coefficients prevent the normalization used in the [one-center theorem](k3-one-arbitrary-to-rational.md). Their effect is controlled here by the negative-definite intersection form perpendicular to the positive-square curve \(C\).

## Notation and normal identity

On the common K3 surface, write

\[
X=-K_{V_1}|_S,\qquad J=-K_{V_2}|_S,
\qquad h=X^2\le64,\qquad v=J^2\le64,
\]

\[
c=C^2\ge2,\qquad d=XC,\qquad
e_a=XA_a,\qquad E=\sum_ae_a,
\]

\[
r_j=JR_j,\qquad R=\sum_jr_j,
\qquad
s=J-\sum_jR_j=C+\sum_aA_a-X.
\]

Set \(k=s^2\) and \(B=Xs\). Normal matching and disjointness give

\[
k=v-2R-2m=h-2(d+E)+c-2l,
\tag{2}
\]

\[
B=d+E-h,
\qquad
c=h+2B+k+2l.
\tag{3}
\]

The general center-independence bound gives

\[
l+m+1\le20.
\tag{4}
\]

In fact \(m\ge1\). If the second block were unblown, then \(s=J\) would be ample, whereas

\[
sA_a=-e_a-2<0.
\]

This is impossible for an effective curve \(A_a\).

## A bound for the second degree

Let a common ample restriction have first expression

\[
\ell=aX-bC-\sum_at_aA_a,
\qquad a,b,t_a>0.
\]

The first normal is \(-s=X-C-\sum A_a\), so

\[
(-s)\ell
=a(h-d-E)+b(c-d)-\sum_at_a(e_a+2).
\tag{5}
\]

If \(c>d\), positivity of \(\ell C=ad-bc\) gives \(b<ad/c\). The Hodge inequality \(d^2\ge hc\) then implies

\[
(-s)\ell
<a\left(h-E-\frac{d^2}{c}\right)
\le-aE<0.
\tag{6}
\]

If \(c\le d\) and \(d+E\ge h\), every term in (5) is nonpositive and its final sum is strictly negative. Thus \(s\ell>0\) whenever \(d+E\ge h\), and also whenever \(c>d\).

In the second expression \(\ell=\alpha J-\sum_j\beta_jR_j\), all coefficients are positive and

\[
s\ell=\alpha(v-R)-\sum_j\beta_j(r_j+2).
\tag{7}
\]

Consequently these cases have \(R<v\), hence \(R\le63\).

It remains to treat \(d+E<h\). Integrality gives \(d+E\le h-1\), and (2), with \(c\ge2\), gives

\[
k\ge-h+4-2l.
\]

Therefore

\[
R=\frac{v-2m-k}{2}
\le62+l-m\le79,
\tag{8}
\]

where the last inequality uses (4) and \(m\ge1\). This proves (1). The second Fano type, the number and degrees of its centers, and the normal square \(k\) therefore range over finitely many possibilities, independently of \(c\).

## Consequence of a growing first genus

Suppose for contradiction that \(c\) is unbounded. Pass to a subsequence with fixed second-block numerical data, fixed \(h\), and fixed \(l\). By (3), \(B\to\infty\).

The classes \(A_a\) are orthogonal to \(C\), and the intersection form on \(C^\perp\) is negative definite. Projecting \(X\) to that complement and applying its Cauchy–Schwarz inequality gives

\[
\frac12\sum_ae_a^2\le\frac{d^2}{c}-h.
\tag{9}
\]

Since \(d=h+B-E\le h+B\) and \(c=2B+O(1)\), equation (9) implies

\[
E=O(\sqrt B),\qquad d=B+O(\sqrt B),\qquad c=2B+O(1).
\tag{10}
\]

Normalize the common ample restriction by its first anticanonical coefficient:

\[
\ell=X-bC-\sum_at_aA_a,
\qquad b,t_a>0.
\tag{11}
\]

Positivity against \(X\) gives

\[
b<\frac hd=O(B^{-1}),\qquad
\sum_at_ae_a<h,\qquad \sum_at_a<h.
\tag{12}
\]

Also \(\ell C=d-bc>0\), so \(b^2c<bd\). Thus

\[
0<h_\ell:=\ell^2
=h-2bd+b^2c-2\sum_at_ae_a-2\sum_at_a^2<h.
\tag{13}
\]

The normal pairing satisfies

\[
P:=s\ell
=B-b(c-d)+\sum_at_a(e_a+2)
=B+O(1)\longrightarrow\infty.
\tag{14}
\]

The error bound follows from (10)–(12). It does not require the coefficients of the first rational centers to converge.

## A second-block numerical boundary

Write the actual second-block ample divisor and its restriction as

\[
L=\alpha\widetilde J-\sum_j\beta_j\mathcal E_j,
\qquad
\ell=\alpha J-\sum_j\beta_jR_j,
\qquad \alpha,\beta_j>0.
\tag{15}
\]

Equations (7) and (14) force \(R<v\) and \(\alpha\to\infty\). Positivity of \(J\ell\) bounds every \(\beta_j/\alpha\). A subsequence therefore has a nonzero numerical limit

\[
f=J-\sum_jc_jR_j,
\qquad
f^2=0,\qquad sf=\lim\frac P\alpha\ge0.
\tag{16}
\]

It comes from normalized actual ample lifts in the fixed second-block intersection tensor.

The [boundary classification](k3-one-arbitrary-to-rational.md#boundary-classification) requires precisely these local conditions. Its proof does not use the number of first centers. It leaves only:

* A line-pencil limit in \(\mathbb P^3\), with \(f=4F\) and \(F=H-R_0\) for a line \(R_0\).
* A plane-conic-pencil limit in a smooth quadric threefold, with \(f=3F\) and \(F=H-R_0\) for a plane conic \(R_0\).
* The isotropic normal case \(k=0\), \(f=s\), and \(c_j=1\) for every \(j\).

In either pencil case, \(F\) is an integral nef class on every marked K3 surface in the sequence, and \(\kappa=sF\ge0\) is fixed.

## A uniform lower bound for the pencil pairing

The new point needed for multiple first centers is that \(\ell\) need not be integral. Set

\[
z=FX\in\mathbb Z_{>0},\qquad \tau=F\ell>0.
\]

The negative-definite inequality on \(C^\perp\), now applied to \(F\) and \(A_a\), gives

\[
(FA_a)^2\le\frac{2(FC)^2}{c}.
\tag{17}
\]

Nefness of \(F\) gives \(FA_a\ge0\). Normal matching implies

\[
FC=z+\kappa-\sum_aFA_a\le z+\kappa.
\]

Consequently (11)–(12) and (17) give

\[
\begin{aligned}
\tau
&=z-bFC-\sum_at_aFA_a\\
&\ge z-\varepsilon FC\\
&\ge(1-\varepsilon)z-\varepsilon\kappa,
\qquad
\varepsilon=\frac hd+h\sqrt{\frac2c}\longrightarrow0.
\end{aligned}
\tag{18}
\]

Since \(z\ge1\) and \(\kappa\) is fixed and nonnegative, eventually

\[
\boxed{\tau=F\ell\ge\frac12.}
\tag{19}
\]

This replaces the integral-pairing lower bound used for a single first center.

## Exclusion of the pencil limit

Put \(J=iH\), \(d_j=HR_j\) for \(j\ne0\), and \(M=\sum_{j\ne0}d_j\). Write

\[
\ell=i\alpha F+yR_0-\sum_{j\ne0}\beta_jR_j,
\qquad y=i\alpha-\beta_0.
\]

With \(a_0=FR_0\), direct intersection gives

\[
\tau=a_0y-\sum_{j\ne0}d_j\beta_j,
\qquad
h_\ell=2i\alpha\tau-2y^2-2\sum_{j\ne0}\beta_j^2.
\tag{20}
\]

The constants \((a_0,\eta,\kappa)\), where \(\eta\) is the square of the hyperplane class on a general pencil fiber before blowing up the other centers, are

\[
(3,1,9-M)\quad\text{for }\mathbb P^3,
\qquad
(4,2,8-M)\quad\text{for the quadric}.
\]

If \(\kappa>0\), restricting the actual ample divisor \(L\) to a general pencil fiber gives

\[
y>0,\qquad
\eta y^2>\sum_{j\ne0}d_j\beta_j^2,
\qquad
\tau>(a_0-\sqrt{\eta M})y.
\tag{21}
\]

The final coefficient is positive precisely when \(\kappa>0\). Therefore \(y\) and every \(\beta_j\) are \(O(\tau)\).

If \(\kappa=0\), the critical normal identity gives

\[
P=s\ell
=2\tau-\sum_{j\ne0}\bigl((i-2)d_j+2\bigr)\beta_j>0.
\tag{22}
\]

Again every \(\beta_j=O(\tau)\), and the first equation of (20) gives \(y=O(\tau)\).

In both cases, (13), (19), and the norm equation in (20) bound \(\alpha/\tau\). But (16) gives

\[
\frac\tau\alpha=F\frac\ell\alpha\longrightarrow F(iF)=0,
\]

a contradiction. Thus neither pencil limit can occur in the proposed genus escape.

## Exclusion of the isotropic normal limit

Suppose \(k=0\) and \(f=s\). Put \(u_j=\alpha-\beta_j\), and let \(S\) denote the anticanonical K3 divisor on the blown-up second block. Then

\[
L=\alpha S+\sum_ju_j\mathcal E_j,
\qquad
\frac{\max_j|u_j|}{\alpha}\longrightarrow0.
\]

The boundary norm and the fixed cubic tensor give

\[
\sum_ju_j^2=\alpha P-\frac{h_\ell}{2},
\]

\[
L^3=-3\alpha^2P+3\alpha h_\ell
-\sum_j(r_j-2)u_j^3.
\tag{23}
\]

For the fixed constant \(C_0=\max_j|r_j-2|\), it follows that

\[
L^3
\le\alpha^2P\left(
-3+\frac{3h}{\alpha P}
+C_0\frac{\max_j|u_j|}{\alpha}
\right)<0
\]

for all sufficiently late terms, because \(P\to\infty\), \(\alpha\to\infty\), and (13) holds. This contradicts ampleness of \(L\).

## Bounded local datum

Every possible limit of a genus-escape sequence has been excluded. Therefore \(c\), hence the genus of \(C\), is bounded. Equations (2)–(3) and the already finite second-block data now bound \(B\) and

\[
d+E=h+B.
\]

All first-center degrees are positive integers, so they are bounded individually. Together with (1) and the center-count bound, this leaves finitely many local numerical types. The [bounded marked-block argument](k3-disjoint-center.md#degree-from-a-common-ample-class) applies.

This is a local boundedness result. It does not identify bounded local data with a bound on the mixed K3 polarization degree, and it leaves the remaining graph problem explicit.
