# A rational heavy center at a positive boundary parameter

Date: 2026-10-14. Status: a complete exclusion of the rational-heavy branch for \(0<\lambda<1\), with any number of rational companions. The proof combines the local Gram inequality with an effective residual conic on a quartic surface. Together with the [higher-genus-heavy exclusion](k3-heavy-higher-genus-center.md), it closes the positive-parameter boundary and the one-all-rational-block gluing theorem.

## Result and notation

Use the actual-ample-limit setup of [k3-higher-genus-boundary.md](k3-higher-genus-boundary.md). The first Fano block has one smooth higher-genus center \(C\), with \(C^2=c\ge2\), and disjoint smooth rational centers \(A_1,\ldots,A_l\). Put

\[
J=iH,\quad J^2=h,\quad JC=d,\quad JA_j=r_j,
\quad n=J-C-\sum_jA_j,
\quad n^2=-K,\quad K\ge4.
\]

The residual range is \(d+\sum r_j<h\), so \(0<c<d\). Let

\[
D=\widetilde J-b\mathcal C-\sum_ja_j\mathcal A_j,
\quad f=D|_S,
\quad f^2=fn=D^3=0,
\quad D^2=\lambda DS,
\]

where \(b,a_j\ge0\), \(f\ne0\) is future isotropic, and \(D\) is a coordinate limit of actual ample divisors. Assume

\[
0<\lambda<1,\qquad s=\sqrt{1-\lambda}\in(0,1).
\tag{1}
\]

A coefficient is called heavy when its exceptional diagonal for \(Q_D(U,V)=DUV\) is positive. Every such boundary has exactly one heavy center. This note proves that the heavy center cannot be rational.

The argument does not require that the varying blocks share a nef cone. Every effective curve used below exists with the stated numerical class on each member of the ample sequence.

## Branch and incidence

Set

\[
p=1-b,\qquad x_j=a_j-1.
\]

The exceptional scalar equations are

\[
(d+c)p^2-c(1+s^2)p-(d-c)s^2=0,
\]

\[
(r_j-2)x_j^2-2(1+s^2)x_j-(r_j+2)s^2=0.
\tag{2}
\]

The higher-genus light branch has \(s<p<1\), while its heavy branch has \(-s<p<0\). A rational light branch has \(x_j=-u_j\), where

\[
s^2<u_j<s.
\tag{3}
\]

A rational heavy branch requires \(r_j>2\) and has \(x_j>s\). These intervals follow by evaluating the quadratics at their displayed endpoints. For rational degree at most two, the only nonnegative exceptional coefficient lies on the light branch.

The light exceptional diagonals are negative and the heavy ones positive. Since \(Q_D\) has at most one positive direction and distinct exceptional divisors are orthogonal, there is at most one heavy center. There must be one: the equations \(f^2=fn=0\) give

\[
(1-b)fC+\sum_j(1-a_j)fA_j=0,
\tag{4}
\]

where \(fC>0\) and every \(fA_j=r_j+2a_j>0\). If all branches were light, every summand would be positive.

Assume the heavy center is rational, and call it \(A_0\). Thus \(p>s\), \(x_0>s\), and all remaining \(x_j\) satisfy (3). Define signed incidences

\[
I_C=p(d-c+cp)
=\frac{cp^2(1-p)^2}{p^2-s^2}>0,
\]

\[
I_j=x_j(r_j+2+2x_j)
=\frac{2x_j^2(1+x_j)^2}{x_j^2-s^2}.
\tag{5}
\]

Then \(I_0>0\) and every other \(I_j<0\). Equation (4) becomes

\[
A:=I_C=\sum_j I_j>0.
\tag{6}
\]

The same direct intersection calculation as in the [superunit-parameter argument](k3-superunit-boundary-parameter.md#positive-allocation-of-the-volume), now with \(t=-s^2\), gives

\[
h=\sum_j H_j,
\qquad
H_j=I_j\left(
\frac{2p-s^2}{p^2}
+\frac{2x_j+s^2}{x_j^2}
\right).
\tag{7}
\]

This is an algebraic identity, so its validity does not depend on the sign of \(t\). Every term here is positive. It is immediate for the heavy center. For a light center \(x_j=-u_j\), the bracket is \(g(p)-g(u_j)<0\), where

\[
g(v)=\frac{2v-s^2}{v^2}
\]

is strictly decreasing for \(v>s^2\), and \(s^2<u_j<s<p\). Since \(I_j<0\), one has \(H_j>0\).

## Gram inequality and volume

The local restriction classes have maximal rank in the Picard-one gluing format, as explained in [the previous boundary note](k3-higher-genus-boundary.md#exact-classification-with-one-rational-companion). Projecting \(J\) off the negative-definite rational-center span therefore gives the strict Hodge inequality

\[
d^2>c\left(h+\frac12\sum_jr_j^2\right).
\tag{8}
\]

Using \(f^2=0\), this is equivalently

\[
\frac{(fC)^2}{c}>\frac12\sum_j(fA_j)^2.
\]

By (5), the latter says

\[
A\frac{(1-p)^2}{p^2-s^2}
>B:=\sum_j\frac{I_j^2}{2x_j^2}.
\tag{9}
\]

Since the light incidences are negative, \(A\le I_0\), whereas \(B\ge I_0^2/(2x_0^2)\). Hence

\[
\frac{p^2-s^2}{(1-p)^2}
<\frac AB
\le\frac{x_0^2-s^2}{(1+x_0)^2}.
\tag{10}
\]

Abbreviate \(x=x_0\) and \(r=r_0\). Factoring the difference between the two sides of (10) gives

\[
p<p_*:=\frac{x(1+s^2)+2s^2}{2x+1+s^2}.
\tag{11}
\]

Since \(g\) is strictly decreasing,

\[
H_0>
I_0\left(g(p_*)+\frac{2x+s^2}{x^2}\right)
=\frac{4r^3}{(r-2)^2}.
\tag{12}
\]

The final identity is checked by substituting

\[
r=\frac{2(1+x)(x+s^2)}{x^2-s^2},
\qquad
r-2=\frac{2\bigl(x(1+s^2)+2s^2\bigr)}{x^2-s^2}
\]

and (11). It is the same rational identity used for the positive parameter \(t\) in the superunit argument.

For \(r>2\), the right side of (12) is at least \(54\). Positivity of every summand in (7) therefore gives \(h>54\). The Fano volume list forces

\[
V=\mathbf P^3,\qquad i=4,\qquad h=64.
\]

Every rational degree is divisible by four. Degree four makes (12) strictly greater than \(64\); degrees at least twelve do so as well. Thus the only remaining heavy degree is

\[
\boxed{r_0=8,\qquad HA_0=2.}
\tag{13}
\]

The heavy center would have to be a smooth plane conic.

## Residual conic obstruction

The plane containing \(A_0\) cuts the smooth quartic K3 surface in \(A_0\) and an effective residual divisor of class

\[
B_0=H-A_0.
\tag{14}
\]

No irreducibility assumption on the residual divisor is needed. Each actual ample restriction pairs positively with it, so the limiting restriction satisfies \(fB_0\ge0\). Since every other center is disjoint from \(A_0\), this requires

\[
4fB_0=32-db-16a_0-\sum_{j\ne0}r_ja_j\ge0.
\tag{15}
\]

We show that already \(db+16a_0>32\).

From (8), (13), and \(c\ge2\),

\[
c<\frac{d^2}{96},\qquad d^2>192.
\]

The degree \(d\) is divisible by four, hence \(d\ge16\). Put \(q=1-s>0\). Rationalizing the light root of the higher-genus coefficient equation gives

\[
b=\frac{2\lambda d}
{2d+\lambda c+\sqrt{4d^2s^2+\lambda^2c^2}}
\ge\frac{q}{1+q c/d}.
\tag{16}
\]

Here the inequality uses \(\sqrt{4d^2s^2+\lambda^2c^2}\le2ds+\lambda c\) and \(\lambda=(1-s)(1+s)\). Consequently

\[
db\ge\frac{dq}{1+qd/96}
\ge\frac{96(1-s)}{7-s},
\tag{17}
\]

because the middle expression is increasing in \(d>0\).

The full heavy coefficient at degree eight is

\[
a_0=
\frac{7+s^2+\sqrt{(1-s^2)^2+64s^2}}6
\ge\frac{7+s^2+8s}6.
\tag{18}
\]

Combining (17) and (18),

\[
\begin{aligned}
db+16a_0-32
&\ge\frac{96(1-s)}{7-s}
+\frac83(7+s^2+8s)-32\\
&=\frac{8(1+25s-s^2-s^3)}{3(7-s)}>0.
\end{aligned}
\tag{19}
\]

The last inequality holds for every \(0<s<1\). This contradicts (15), and excludes the last rational-heavy case. Thus no rational-heavy boundary with \(0<\lambda<1\) exists, for any \(l\ge1\).

## Gluing consequence

If the higher-genus center is heavy, then \(-s<p<0\) and every rational center is light. The normal-square identity is

\[
K=2\sum_j u_j^2-cp^2<2l,
\qquad 0<u_j<1.
\tag{20}
\]

For \(l=2\), this contradicts \(K\ge4\). The rational-heavy branch has just been excluded. Therefore \(0<\lambda<1\) is impossible for \(l=2\).

Together with the [parameter-zero classification and rate](k3-higher-genus-boundary.md), the [unit-parameter exclusion](k3-unit-boundary-parameter.md), and the [superunit exclusion](k3-superunit-boundary-parameter.md), every first-block perpendicular boundary is now controlled when the first centers are one higher-genus curve and exactly two rational curves. The same one-sided integral-projection argument used for one rational companion then proves a bounded gluing graph degree. The established local bound and finite-type gluing and smoothing argument give finitely many Picard-one smoothing deformation classes in this format against an arbitrary all-rational second block.

For larger \(l\), the complementary branch has the higher-genus center itself heavy, with \(0<\lambda<1\), \(l\ge3\), and \(4\le K<2l\). It is excluded in [k3-heavy-higher-genus-center.md](k3-heavy-higher-genus-center.md), whose final section states the resulting full one-all-rational-block theorem.

An independent exact elimination for the intermediate two-rational projective-space sector is preserved in [k3-high-genus-two-rational-boundary.py](k3-high-genus-two-rational-boundary.py). It checks all 92 necessary local data using conic–cubic tangency and rational polynomial arithmetic. The stronger residual-conic proof above does not depend on that computation.
