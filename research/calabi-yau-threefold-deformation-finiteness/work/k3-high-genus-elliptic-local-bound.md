# Local bound opposite an elliptic center

Date: 2026-10-14. Status: a new local boundedness theorem in the projective, normal-matched, smooth-total-space Picard-one semistable Fano gluing format. A higher-genus center with rational companions is allowed opposite an elliptic center with rational companions. No imposed genus or Hodge-number bound is used. The graph question is separate from this local statement.

## Result

Use the hypotheses and notation conventions of [the disjoint-center format](k3-disjoint-center.md). Suppose the first centers are a smooth curve \(C\) of genus at least two and \(l\ge1\) disjoint smooth rational curves \(A_a\). Suppose the second centers are a smooth elliptic curve \(E\) and \(m\ge0\) disjoint smooth rational curves \(R_j\). All centers on each block lie on its smooth anticanonical K3 surface and are pairwise disjoint.

Then all center degrees and genera are bounded. In particular, the second total anticanonical degree satisfies

\[
\boxed{(-K_{V_2})E+\sum_j(-K_{V_2})R_j\le\max\{63,80-2m\}\le80.}
\tag{1}
\]

The marked building blocks therefore belong to finite-type families. The first-genus bound is obtained by excluding an unbounded sequence; no explicit value is asserted.

The case \(l=0\) is already covered by [the one-arbitrary-center theorem](k3-one-arbitrary-to-low-genus.md). The proof here extends the multiple-first-center estimate in [the rational opposite-side local bound](k3-high-genus-rational-local-bound.md), using the additional actual elliptic pencil and its cubic estimate.

## Degree on the elliptic side

On the common K3 surface write

\[
X=-K_{V_1}|_S,\quad J=-K_{V_2}|_S,
\quad h=X^2\le64,\quad v=J^2\le64,
\]

\[
c=C^2\ge2,\quad d=XC,\quad
e_a=XA_a,\quad A=\sum_ae_a,
\]

\[
q=JE,\quad r_j=JR_j,\quad R=\sum_jr_j,
\quad T=q+R.
\]

Let

\[
s=J-E-\sum_jR_j=C+\sum_aA_a-X,
\quad k=s^2,
\quad B=Xs=d+A-h.
\]

Normal matching and disjointness give

\[
k=v-2T-2m=h-2(d+A)+c-2l,
\qquad c=h+2B+k+2l.
\tag{2}
\]

The center-independence bound is

\[
l+m+2\le20.
\tag{3}
\]

For a common ample restriction

\[
\ell=aX-bC-\sum_at_aA_a
=\alpha J-\beta_EE-\sum_j\beta_jR_j,
\]

all displayed coefficients are positive. The first expression gives

\[
(-s)\ell=a(h-d-A)+b(c-d)-\sum_at_a(e_a+2).
\tag{4}
\]

If \(c>d\), positivity against \(C\) gives \(b<ad/c\). The Hodge inequality \(d^2\ge hc\) then gives

\[
(-s)\ell<a\left(h-A-\frac{d^2}{c}\right)<0.
\]

If \(c\le d\) and \(d+A\ge h\), equation (4) is also strictly negative. In either case \(s\ell>0\). But the second expression gives

\[
s\ell=\alpha(v-T)-q\beta_E-\sum_j(r_j+2)\beta_j,
\tag{5}
\]

so \(T<v\), hence \(T\le63\).

Otherwise \(d+A<h\). Integrality and \(c\ge2\) imply

\[
k\ge-h+4-2l,
\qquad
T=\frac{v-2m-k}{2}\le62+l-m\le80-2m.
\tag{6}
\]

This proves (1). In particular the elliptic-side Fano type, all its center degrees, its center count, and \(k\) belong to a finite list. The bound includes \(m=0\).

## Consequence of an unbounded first genus

Suppose \(c\to\infty\). Fix the second numerical datum, \(h\), and \(l\) after passing to a subsequence. By (2), \(B\to\infty\). The negative-definite form on \(C^\perp\) gives

\[
\frac12\sum_ae_a^2\le\frac{d^2}{c}-h.
\]

As \(d=h+B-A\le h+B\) and \(c=2B+O(1)\), this yields

\[
A=O(\sqrt B),\qquad d=B+O(\sqrt B),\qquad c=2B+O(1).
\tag{7}
\]

Normalize \(a=1\) in the first expression for \(\ell\). Positivity against \(X\) and \(C\) gives

\[
b<\frac hd=O(B^{-1}),\qquad
\sum_at_ae_a<h,\qquad \sum_at_a<h,
\]

\[
0<h_\ell:=\ell^2
=h-2bd+b^2c-2\sum_at_ae_a-2\sum_at_a^2<h.
\tag{8}
\]

Moreover

\[
P:=s\ell=B-b(c-d)+\sum_at_a(e_a+2)=B+O(1)\longrightarrow\infty.
\tag{9}
\]

By (5), \(T<v\) and \(\alpha\to\infty\). Positivity of \(J\ell\) bounds \(\beta_E/\alpha\) and every \(\beta_j/\alpha\). Therefore a subsequence of the actual second ample divisors has normalized numerical limit

\[
D=\widetilde J-c_E\mathcal E-\sum_jc_j\mathcal R_j,
\qquad
f=D|_S=J-c_EE-\sum_jc_jR_j,
\]

\[
c_E,c_j\ge0,\qquad f\ne0,\qquad f^2=0,
\qquad sf=\lim\frac P\alpha\ge0.
\tag{10}
\]

The coefficients refer to the fixed second intersection tensor; no common nef cone on different threefolds is required.

## Actual boundary pencil

The [elliptic-side candidate-boundary argument](k3-one-arbitrary-to-low-genus.md#candidate-boundary) uses exactly (10), the Hodge index property of the limiting trilinear form, and the local elliptic degree inequality. It does not use a one-center hypothesis on the opposite block. In particular its negative-square argument treats every even \(-k=K>0\), including \(K=2\).

It leaves the following possibilities.

* On \(\mathbf P^3\), a rational-heavy ray \(f=4F\), where \(F=H-R_0\) for a line center.
* On a smooth quadric threefold, a rational-heavy ray \(f=3F\), where \(F=H-R_0\) for a plane-conic center.
* An elliptic-heavy ray \(f_0=J-2E\), with \(v=4q\).
* If \(k=0\), the anticanonical ray \(f=s\).

The first two are actual pencils, with integral nef restriction \(F\). The elliptic-heavy ray is also an actual pencil, by [the elliptic-pencil geometry](k3-one-arbitrary-to-low-genus.md#elliptic-pencil-geometry). More explicitly, the index-one bound \(4HE\ge H^3+4\) excludes index one. At index two the equality gives \(HE=H^3\) and makes \(E\) the complete intersection of two \(H\)-divisors, so \(f_0=2(H-E)\). On \(\mathbf P^3\), it makes \(E\) an elliptic quartic cut out by two quadrics, so \(f_0=2(2H-E)\). The quadric case is excluded by \(v=54\notin4\mathbf Z\). The elliptic pencil has smooth general del Pezzo or quadric fiber, respectively. In particular \(f_0\) itself is integral and nef on every marked K3 surface.

## Lower bound for a transferred pencil

Let \(F\) denote any of these integral nef pencil classes, taking \(F=f_0\) in the elliptic-heavy case. Set

\[
z=FX\in\mathbf Z_{>0},\qquad
\kappa=sF\ge0,\qquad \tau=F\ell>0.
\]

The fixed second numerical datum fixes \(\kappa\). On \(C^\perp\), negative-definite Cauchy–Schwarz gives

\[
0\le FA_a\le\sqrt{\frac2c}\,FC.
\]

Normal matching yields \(FC=z+\kappa-\sum_aFA_a\le z+\kappa\). Thus

\[
\tau=z-bFC-\sum_at_aFA_a
\ge(1-\varepsilon)z-\varepsilon\kappa,
\qquad
\varepsilon=\frac hd+h\sqrt{\frac2c}\longrightarrow0.
\tag{11}
\]

Because \(z\ge1\), eventually

\[
\boxed{\tau\ge\frac12.}
\tag{12}
\]

This is the useful replacement for integrality of \(\ell\), which is absent after the first-block normalization.

## Elliptic-heavy limit

Use \(F=f_0=J-2E\), and write

\[
\ell=\alpha f_0+yE-\sum_j\beta_jR_j,
\qquad y=2\alpha-\beta_E.
\]

Then

\[
\tau=qy-\sum_jr_j\beta_j,
\quad
h_\ell=2\alpha\tau-2\sum_j\beta_j^2,
\quad
\kappa=sf_0=q-R\ge0.
\tag{13}
\]

If \(\kappa>0\), restrict the actual ample divisor to a general fiber of the elliptic pencil. The elliptic exceptional class on that fiber is ample with square \(q/2\); each rational center contributes \(r_j/2\) blown-up points. Consequently

\[
y>0,\qquad qy^2>\sum_jr_j\beta_j^2,
\qquad
\tau>(q-\sqrt{qR})y.
\tag{14}
\]

Since \(q-\sqrt{qR}>0\), this gives \(y,\beta_j=O(\tau)\).

If \(\kappa=0\), the exact critical identity is

\[
P=s\ell=\tau-2\sum_j\beta_j>0.
\tag{15}
\]

It again gives \(\beta_j=O(\tau)\), and the first equation of (13) bounds \(y\).

By (8), (12), and the norm identity in (13), \(\alpha/\tau\) is bounded. But the proposed normalized limit gives \(\tau/\alpha=f_0(\ell/\alpha)\to f_0^2=0\), a contradiction. This includes \(m=0\): then \(\kappa=q>0\), and the empty rational sum causes no exception.

## Rational-heavy limit

For a line or conic center \(R_0\), put \(F=H-R_0\), \(J=iH\), and write

\[
\ell=i\alpha F+yR_0-\beta_EE-\sum_{j\ne0}\beta_jR_j.
\]

Let \(d_E=HE\), \(d_j=HR_j\), and \(M=d_E+\sum_{j\ne0}d_j\). With \((a_0,\eta)=(3,1)\) in projective space and \((4,2)\) on the quadric,

\[
\tau=a_0y-d_E\beta_E-\sum_{j\ne0}d_j\beta_j,
\qquad
h_\ell=2i\alpha\tau-2y^2-2\sum_{j\ne0}\beta_j^2.
\tag{16}
\]

For \(sF>0\), the actual pencil fiber gives

\[
\eta y^2>d_E\beta_E^2+\sum_{j\ne0}d_j\beta_j^2,
\qquad
\tau>(a_0-\sqrt{\eta M})y>0.
\]

Here the elliptic center contributes \(d_E\) distinct points on a general fiber. Thus all the displayed coefficients are \(O(\tau)\). For \(sF=0\), use instead

\[
P=2\tau-(i-2)d_E\beta_E
-\sum_{j\ne0}\bigl((i-2)d_j+2\bigr)\beta_j>0.
\tag{17}
\]

Every subtracted weight is strictly positive. The same coefficient bounds follow. Equations (8), (12), and (16) again bound \(\alpha/\tau\), contradicting \(F(\ell/\alpha)\to0\).

## Isotropic normal limit

Finally suppose \(k=0\), \(f=s\). Put \(u=\alpha-\beta_E\) and \(u_j=\alpha-\beta_j\). On the second threefold,

\[
L=\alpha S+u\mathcal E+\sum_ju_j\mathcal R_j,
\qquad \frac{|u|+\max_j|u_j|}{\alpha}\longrightarrow0,
\qquad \frac P\alpha\longrightarrow0.
\]

The fixed quadratic and cubic identities are

\[
P=qu+\sum_j(r_j+2)u_j,
\qquad
\sum_ju_j^2=\alpha P-\frac{h_\ell}{2},
\]

\[
L^3=-3\alpha^2P+3\alpha h_\ell-qu^3-\sum_j(r_j-2)u_j^3.
\tag{18}
\]

With the fixed number \(W=\sum_j(r_j+2)^2\),

\[
q^2u^2\le2P^2+2W\sum_ju_j^2
\le2P^2+2W\alpha P=O(\alpha P).
\]

Hence the elliptic term and the rational cubic sum in (18) are both \(o(\alpha^2P)\). By (8)–(9), also \(\alpha h_\ell=o(\alpha^2P)\). Thus \(L^3<0\) for sufficiently late terms, contradicting ampleness. The equations also cover \(m=0\); indeed the empty rational square sum makes that case even more immediate.

## Local finiteness and limitation

All limits of a proposed first-genus escape have been excluded. Therefore \(c\) is bounded. The finite second data and (2) bound \(B\), and consequently \(d+A=h+B\). Every first-center degree is a positive integer, so they are individually bounded. Standard bounded marked-block parameter spaces then give finite type.

This theorem bounds the local geometry on both sides. A bounded mixed K3-polarization degree still requires a gluing argument. The new feature relevant for further work is that the transferred-pencil estimate (11) works for an actual elliptic-heavy pencil as well as a rational-heavy pencil. It does not classify positive-square-center boundary rays on a second higher-genus block, so no two-higher-genus-block conclusion follows from this note alone.
