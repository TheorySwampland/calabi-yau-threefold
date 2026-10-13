# Exclusion of the negative elliptic interior

Date: 2026-10-14. Status: an exact exclusion of the remaining interior branch for one elliptic and any number of disjoint rational second-block centers. The proof uses only the limiting intersection equations, the negative normal-square bound, and the four Picard-one Fano volume bounds. No case enumeration is needed.

## Result

In the [one-center gluing reduction](k3-many-rational-center.md#reduction-to-a-numerical-boundary), allow the second block to have one elliptic center \(E\) and any number of disjoint rational centers \(R_j\). A normalized escaping limit cannot have elliptic coefficient

\[
c_E=1+s,\qquad 0<s<1.
\tag{1}
\]

This excludes the interior of the negative elliptic branch. The endpoint \(s=1\) is separately excluded by the [common-coefficient argument](k3-three-center-zero-cusp.md#exceptional-coefficient-excludes-the-cusp-from-one-center-gluing).

## Scalar setup

Write \(J=-K_V\), let \(i\) be the Fano index, and put

\[
v=J^3,\qquad q=JE,\qquad r_j=JR_j,\qquad
R=\sum_{j=1}^m r_j.
\]

The positive integers \(q,r_j\) are multiples of \(i\). Orient the common normal as

\[
n=-J+E+\sum_jR_j,\qquad n^2=-K.
\]

The [normal exclusion](k3-low-genus-boundary.md#normal-class-outside-the-effective-cone) gives \(K\in2\mathbb Z\) and \(K\ge4\). The normal-square identity is

\[
v=2q+2R+2m-K.
\tag{2}
\]

Write the boundary restriction as

\[
f=J-(1+s)E-\sum_j(1-u_j)R_j.
\]

The elliptic exceptional diagonal entry in the limiting intersection form is \(qs>0\). Since distinct exceptional divisors are orthogonal and the form has at most one positive direction, every rational center is on its light branch. The [intersection-form equation](k3-elliptic-two-rational-boundary.md#intersection-form-input), which applies separately to every rational center, gives

\[
(r_j-2)u_j^2+2(1+s^2)u_j-(r_j+2)s^2=0,
\qquad s^2\le u_j<s<1.
\tag{3}
\]

The equations \(nf=f^2=0\) imply

\[
-qs+\sum_j(r_j+2)u_j=K,
\qquad
\sum_j u_j^2=\frac K2.
\]

Thus, with \(l=K/2\in\mathbb Z\),

\[
l=\sum_j u_j^2\ge2,
\qquad
q=\sum_j a_{r_j},
\qquad
a_r:=\frac{(r+2-2u)u}{s}.
\tag{4}
\]

These are necessary equations for a numerical limit across varying blocks; the argument does not require a nef divisor on a single fixed threefold.

## The center count and the parameter

Since every \(u_j<1\), one has \(l<m\). From (2),

\[
v=2(q+R)+2(m-l)>2(q+R)\ge2i(m+1).
\tag{5}
\]

For the four possible indices, the Fano volume upper bounds are

\[
\begin{array}{c|rrrr}
i&1&2&3&4\\ \hline
v&\le22&\le40&54&64.
\end{array}
\]

Equation (5) therefore gives \(m\le9\), uniformly in the index. Since \(u_j<s\),

\[
s^2>\frac lm\ge\frac29>\frac19.
\tag{6}
\]

In particular, \(s>1/3\).

## A strict interval for the degree difference

For one light root \(u\), equation (3) gives

\[
r=\frac{2(1-u)(u-s^2)}{s^2-u^2}.
\]

Put \(t=u/s\), so \(0<t<1\). Direct substitution gives the two exact identities

\[
a_r-r
=\frac{2(1-st)\bigl(s(1+t+t^2)-t\bigr)}{s(1+t)},
\tag{7}
\]

\[
1-u^2-(a_r-r)
=\frac{(1-u)^2\bigl((2-s)u-s^2\bigr)}{s(s+u)}.
\tag{8}
\]

The right side of (7) is positive: by (6),

\[
s(1+t+t^2)-t
>\frac{1+t+t^2}{3}-t
=\frac{(1-t)^2}{3}\ge0.
\]

The right side of (8) is also positive, because

\[
(2-s)u-s^2\ge(2-s)s^2-s^2=(1-s)s^2>0.
\]

Consequently

\[
\boxed{0<a_r-r<1-u^2.}
\tag{9}
\]

Summing (9) and using (4) yields

\[
\boxed{0<q-R<m-l.}
\tag{10}
\]

## The volume leaves one numerical case

Set

\[
d=q-R,\qquad k=m-l.
\]

Both are integers, and \(d\) is a positive multiple of \(i\). Equation (10) therefore implies

\[
d\ge i,\qquad k\ge i+1,\qquad
m=k+l\ge i+3,\qquad R\ge im\ge i(i+3).
\]

Substituting in (2) gives

\[
\boxed{
v=4R+2d+2k\ge4i^2+16i+2.
}
\tag{11}
\]

For \(i=2,3,4\), the lower bounds are \(50,86,130\), respectively. Each exceeds the corresponding Fano maximum. For \(i=1\), the lower bound is \(22\), so every inequality must be an equality. The only remaining numerical possibility is

\[
v=22,\quad m=4,\quad l=2,\quad
r_1=r_2=r_3=r_4=1,\quad R=4,\quad q=5.
\tag{12}
\]

## The last equation is irrational

For fixed \(s\), the light root with \(r=1\) is unique. Thus all four \(u_j\) in (12) are equal to a common \(u\), and the norm equation gives

\[
u=\frac1{\sqrt2}.
\]

The root and incidence equations become

\[
s^2=\frac{u(2-u)}{3-2u},
\qquad
q=\frac{4(3-2u)u}{s}.
\]

Eliminating \(s\) and reducing by \(2u^2=1\) gives

\[
q^2
=\frac{16u(3-2u)^3}{2-u}
=\frac{16(122u-71)}7.
\tag{13}
\]

The last expression is irrational, contradicting \(q=5\). This excludes (12) and completes the interior-branch exclusion for every Fano index and every number of rational centers.

The identities (7), (8), and (13) were checked by exact symbolic reduction. The proof uses no numerical root approximation or finite search.
