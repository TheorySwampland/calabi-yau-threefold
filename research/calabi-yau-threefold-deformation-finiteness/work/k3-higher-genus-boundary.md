# A higher-genus boundary and a two-center gluing theorem

Date: 2026-10-14. Status: a complete boundary classification when the first block has one higher-genus center and exactly one rational companion; this closes its graph bound against an arbitrary all-rational second block. For any number of rational companions, the parameter-zero boundary is classified and its approach rate is proved. The remaining higher-dimensional boundary problem is stated explicitly below.

## Setup

Use the projective, normal-matched, smooth-total-space Picard-one semistable Fano gluing format of [k3-high-genus-rational-local-bound.md](k3-high-genus-rational-local-bound.md). On the first anticanonical K3 surface put

\[
J=-K_V|_S=iH,\quad h=J^2,\quad C^2=c\ge2,\quad JC=d,
\quad A_j^2=-2,\quad JA_j=r_j,
\]

where \(C,A_1,\ldots,A_l\) are pairwise disjoint smooth centers and \(l\ge1\). Write

\[
R=\sum_jr_j,\qquad n=J-C-\sum_jA_j,\qquad
n^2=-K,\qquad K=2d+2R-h-c+2l.
\tag{1}
\]

The [one-sided collision argument](k3-one-sided-pencil-collision.md) already closes the range \(d+R\ge h\). Its residual range is

\[
d+R<h,\qquad K>0.
\tag{2}
\]

In fact \(K\ge4\). The first ample polarization has \(Jn=h-d-R>0\), so \(-n\) is not effective. On the all-rational second block write \(-n=J_2-\sum R_j\), and put

\[
T=J_2+\frac12\sum_j(J_2R_j)R_j.
\]

This class is nef: it pairs to zero with the listed rational curves and positively with every other irreducible curve. Since \(Tn=-TJ_2<0\), the class \(n\) is not effective either. K3 Riemann–Roch excludes \(n^2=-2\). Evenness of the K3 lattice proves the assertion. Hodge index and (2) also give \(0<c<d\).

Fix one of the finitely many local numerical types supplied by the local bound. Let normalized ample lifts converge, in their fixed intersection tensor, to

\[
D=\widetilde J-b\mathcal C-\sum_ja_j\mathcal A_j,
\qquad f=D|_S=J-bC-\sum_ja_jA_j,
\qquad b,a_j\ge0,
\]

with \(f\ne0\), \(f^2=nf=0\), and \(f\) future isotropic. The [limiting intersection-form argument](k3-nef-boundary-cube.md#numerical-limit-across-varying-blocks) gives

\[
D^3=0,\qquad Q_D(U,V)=DUV\text{ has at most one positive direction}.
\tag{3}
\]

Moreover,

\[
D^2=\lambda DS,\qquad \lambda\ge0.
\tag{4}
\]

Indeed, \(D,S\) are orthogonal null vectors for \(Q_D\), and \(Q_D(S,\widetilde J)=fJ>0\). Modulo its radical, this form is Lorentzian, so those null vectors are proportional. The proportionality is nonnegative because \(D^2\widetilde J\ge0\), as a limit of the corresponding positive intersections. All these arguments use actual ample sequences and fixed numerical tensors; a common nef cone is unnecessary.

## Parameter-zero classification

Assume \(\lambda=0\). Pairing (4) with each exceptional divisor gives

\[
b\bigl(2d-(d+c)b\bigr)=0,
\qquad
a_j\bigl(2r_j-(r_j-2)a_j\bigr)=0.
\tag{5}
\]

A nonzero coefficient therefore has one of the values

\[
b=\frac{2d}{d+c},\qquad
a_j=\frac{2r_j}{r_j-2}\quad(r_j>2).
\tag{6}
\]

The corresponding exceptional diagonal of \(Q_D\) equals \(d>0\), respectively \(r_j>0\). Distinct exceptional divisors are orthogonal. Thus (3) permits at most one nonzero coefficient. There must be one, since \(J^2>0\).

Suppose first that the nonzero coefficient is \(b\). The equations \(D^2\widetilde J=0\) and \(nf=0\) give

\[
h=\frac{4d^3}{(d+c)^2},\qquad
R=\frac{d(d-c)^2}{(d+c)^2}.
\tag{7}
\]

Write \((d+c)/(2d)=B/A\) in lowest terms. Then \(1/2<B/A<1\), and there is an integer \(t>0\) with

\[
h=A^2t,\qquad d=B^2t,\qquad
c=\frac{B^2t(2B-A)}A.
\]

Integrality of \(c\) forces \(A\mid2t\), hence \(A^3\mid2h\le128\). The strict interval for \(B/A\) excludes \(A\le2\), and \(A=5\) cannot divide the even integer \(2h\le128\) cubically. The Fano volume list therefore leaves only

\[
\begin{array}{c|c|c|c|c}
A&B&h&d&c\\ \hline
3&2&54&24&8\\
4&3&32&18&9\\
4&3&64&36&18
\end{array}
\]

The middle row contradicts evenness of \(c\). In the quadric row, \(R=6\) and \(r_j\ge3\), so \(l\le2\) and \(K=2l-2\le2\). In the projective-space row, \(R=4\) and \(r_j\ge4\), so \(l\le1\) and again \(K=2l-2\le0\). Both contradict \(K\ge4\). Thus the higher-genus coefficient is zero.

If \(A_0\) is the unique center with nonzero coefficient, (4) gives

\[
h=\frac{4r_0^3}{(r_0-2)^2}\ge54.
\tag{8}
\]

The function on the right has its minimum at \(r_0=6\). The Fano volume and index divisibility leave precisely the ordinary rational pencil cases

\[
F=H-A_0,\qquad f=iF,
\qquad
(i,HA_0,H^2)=
\begin{cases}
(3,2,6),&V\text{ is the quadric},\\
(4,1,4),&V=\mathbf P^3.
\end{cases}
\tag{9}
\]

For the volume-64 case, the possible positive degrees divisible by four are checked directly in (8): degree four gives equality, degree eight does not, and every degree at least twelve gives a larger value. The quadric equality is the minimum itself.

Put \(e=HC\), \(k=HA_0\), and \(d_j=HA_j\) for \(j\ne0\). The endpoint equation \(Fn=0\) reads

\[
e+\sum_{j\ne0}d_j=(i-1)(k+2)=
\begin{cases}8,&i=3,\\9,&i=4.\end{cases}
\tag{10}
\]

Equations (9)–(10) classify every parameter-zero boundary, for arbitrary \(l\). They are necessary numerical conditions, without an existence claim for every resulting datum.

## Approach rate with a higher-genus companion

The [low-genus pencil rate](k3-pencil-boundary-rate.md) extends to every endpoint (9)–(10). Normalize the coefficient of \(H\) to one and write the actual ample restrictions as

\[
f_q=H+z_qA_0+y_qC+\sum_{j\ne0}w_{j,q}A_j
\longrightarrow F,
\qquad y_q<0,\quad w_{j,q}<0.
\]

Suppress the index and put

\[
\nu=-n,\quad p=\nu f,\quad
w=f+\frac pK\nu,\quad \delta=w^2=f^2+\frac{p^2}K,
\quad T=1+z,\quad \tau=Ff>0.
\tag{11}
\]

The exact intersection identities are

\[
\tau=(k+2)T+ey+\sum_{j\ne0}d_jw_j,
\tag{12}
\]

\[
p+2\tau
=-\bigl((i-2)e-c\bigr)y
-\sum_{j\ne0}\bigl((i-2)d_j+2\bigr)w_j,
\tag{13}
\]

\[
f^2=2\tau-2T^2+cy^2-2\sum_{j\ne0}w_j^2.
\tag{14}
\]

The new weight in (13) is strictly positive. To prove this, set

\[
\overline H=H+\frac k2A_0,\qquad
\overline H^2=H^2+\frac{k^2}2=:A_*,
\qquad \overline HC=e.
\]

Hodge index and (10) give

\[
c\le\frac{e^2}{A_*}\le(i-2)e.
\tag{15}
\]

If equality holds at the final bound, then equality holds throughout: \(e=8\) or \(9\), all other light rational centers are absent, and \(C\) is proportional to \(\overline H\). This gives \(C=H+A_0\) on the quadric or \(C=2H+A_0\) on projective space. In either case \(n=2F\), contrary to \(n^2=-K<0\). Therefore \((i-2)e-c>0\).

The coefficient signs and (13), followed by (12), now imply

\[
|y|+\sum_{j\ne0}|w_j|+|T|\le C_0(|p|+\tau).
\]

Using (14), discarding its favorable \(-cy^2\) contribution when solving for \(2\tau\), and applying \(f^2\le\delta\), \(p^2\le K\delta\), one obtains

\[
2\tau\le f^2+C_1(p^2+\tau^2)
\le(1+C_1K)\delta+C_1\tau^2.
\]

Since \(\tau\to0\), the last term can be absorbed. Because \(F\nu=0\), this proves

\[
\boxed{0<Fw=Ff\le C\delta.}
\tag{16}
\]

The integral-projection lemma in [k3-one-sided-pencil-collision.md](k3-one-sided-pencil-collision.md#integral-projection-lemma) therefore excludes any escaping gluing subsequence whose first-block normalized projection approaches a parameter-zero boundary. This holds for arbitrary \(l\), without a dimension-two assumption on \(n^\perp\).

## Exact classification with one rational companion

Now assume \(l=1\), and write \(r=r_1\), \(a=a_1\). The local restriction classes \(J,C,A_1\) are independent. Indeed, the Picard-one restriction-rank formula makes the combined rank equal to the total center count, while the common restriction space contains the independent classes \(n\) and an ample class. Comparing the two local rank upper bounds forces equality on each side and a two-dimensional intersection. The first Gram determinant is therefore strictly positive:

\[
2d^2-c(r^2+2h)>0.
\tag{17}
\]

The first Fano index and anticanonical volume range over

\[
\begin{array}{c|l}
i&h\\ \hline
1&2,4,6,8,10,12,14,16,18,22\\
2&8,16,24,32,40\\
3&54\\
4&64.
\end{array}
\]

The [exact arithmetic certificate](k3-high-genus-one-rational-boundary.py) enumerates all positive multiples \(d,r\) of \(i\) and all positive even \(c\) satisfying

\[
d+r<h,\qquad K=2d+2r-h-c+2\ge4,
\qquad 2d^2>c(r^2+2h).
\tag{18}
\]

There are exactly 1,228 such data: 379, 403, 240, and 206 for indices one through four.

For each datum the equation \(nf=0\) gives

\[
b=\frac{h-d-r-(r+2)a}{d-c}.
\tag{19}
\]

The denominator is positive. Substitution into the two necessary equations

\[
f^2=h-2db-2ra+cb^2-2a^2=0,
\]

\[
D^3=h-3db^2+(d+c)b^3-3ra^2+(r-2)a^3=0
\tag{20}
\]

produces a polynomial of degree at most two and one of degree at most three in \(a\), with rational coefficients. Exact polynomial division finds no zero quadratic null polynomial and no quadratic common factor for any datum. Every common root is therefore rational and is recovered from a linear equation. Filtering by \(a,b\ge0\) and \(fC=d-cb>0\) leaves exactly

\[
\begin{array}{c|c|c|c|c|c|c}
i&h&d&r&c&a&b\\ \hline
3&54&24&6&2,4&3&0\\
4&64&36&4&2,4,6,8,10,12,14&4&0.
\end{array}
\tag{21}
\]

All nine rays have \(\lambda=0\). This is an exact exhaustion of the necessary numerical conditions, not a numerical approximation or a claim that every listed configuration is geometrically realized. No additional signature filtering is needed: the weaker equations (18)–(20) already yield this list.

The certificate uses only the Python standard library and exact rational arithmetic. It was run successfully with

```sh
uv run research/calabi-yau-threefold-deformation-finiteness/work/k3-high-genus-one-rational-boundary.py
```

It reports nine surviving rays and zero unresolved cases or quadratic common factors.

## Gluing consequence and remaining case

In the stated semistable Fano format, let the first block have exactly two centers: one smooth curve of genus at least two and one smooth rational curve. Let the second block have any number of pairwise disjoint smooth rational centers. Then the Picard-one smoothings occur in finitely many deformation classes.

The [local bound](k3-high-genus-rational-local-bound.md) leaves finitely many local numerical types. The [earlier graph argument](k3-one-sided-pencil-collision.md#a-closed-higher-genus-subrange) handles \(d+r\ge h\) and every nonnegative normal square. In the residual case, an unbounded mixed polarization degree forces at least one normalized projected square \(\delta_i\) to tend to zero, by the established Lorentzian mixed-degree estimate.

If the second projected square tends to zero, its all-rational boundary is an integral rational pencil and satisfies the existing pencil rate. If the first tends to zero, (21) gives an integral rational pencil and (16) gives the same rate. The one-sided integral-projection lemma in either direction puts that pencil into the common restriction plane. This plane is spanned by the negative-square normal and a positive class, and consequently cannot contain a nonzero isotropic class perpendicular to the normal. Both possible escapes are excluded. Bounded graph degree and the established finite-type gluing and smoothing argument finish the proof.

For \(l\ge2\), the parameter-zero boundary is likewise excluded from every escaping sequence by (16). The independent [unit-parameter exclusion](k3-unit-boundary-parameter.md) also gives \(\lambda\ne1\). What remains is the first-block perpendicular zero-cube boundary with

\[
\boxed{l\ge2,\quad d+R<h,\quad K\ge4,\quad 0<\lambda\ne1.}
\]

Neither this note nor the unit-parameter argument classifies that remaining set. Unrestricted higher-genus graph finiteness is therefore still open in this route.

## General companion continuation

The [final heavy-center theorem](k3-heavy-higher-genus-center.md), together with the [superunit exclusion](k3-superunit-boundary-parameter.md) and [rational-heavy exclusion](k3-higher-genus-positive-boundary.md), closes every remaining positive boundary parameter for any number of rational companions. Combined with the parameter-zero pencil rate here, this proves finite Picard-one smoothing deformation classes in the stated Fano–K3 format whenever one block has only rational centers and the other has arbitrary disjoint smooth centers. Positive-genus centers on both blocks remain outside this conclusion.
