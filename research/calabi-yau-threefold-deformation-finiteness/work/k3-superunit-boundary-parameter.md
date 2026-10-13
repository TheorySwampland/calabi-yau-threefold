# Exclusion of a boundary parameter greater than one

Date: 2026-10-14. Status: a complete structural exclusion for any number \(l\ge2\) of rational companions in the remaining higher-genus gluing sector. No enumeration of local numerical types is used.

## Result

Use the notation and actual-ample-limit hypotheses of [k3-higher-genus-boundary.md](k3-higher-genus-boundary.md). The first block has a smooth center \(C\) of genus at least two and disjoint smooth rational centers \(A_1,\ldots,A_l\). Put

\[
J=-K_V|_S,\quad h=J^2,\quad d=JC,\quad c=C^2>0,
\quad r_j=JA_j,
\quad n=J-C-\sum_jA_j,
\quad n^2=-K<0.
\]

Suppose \(d+\sum r_j<h\), so \(0<c<d\), and let

\[
D=\widetilde J-b\mathcal C-\sum_ja_j\mathcal A_j,
\qquad f=D|_S,
\qquad b,a_j\ge0,
\]

be a normalized limit of actual ample divisors with \(f\ne0\) future isotropic and \(fn=0\). The limiting intersection form gives \(D^3=0\) and \(D^2=\lambda DS\), with \(\lambda\ge0\).

If \(l\ge2\), then

\[
\boxed{\lambda>1\text{ is impossible}.}
\]

Together with the accepted parameter-zero classification and [unit-parameter exclusion](k3-unit-boundary-parameter.md), the still unclassified boundary range becomes strictly \(0<\lambda<1\).

## Coefficient and incidence

Assume \(\lambda>1\). Pairing \(D^2=\lambda DS\) with the high-genus exceptional divisor gives

\[
\lambda=\frac{b\bigl(2d-(d+c)b\bigr)}{d-cb}.
\tag{1}
\]

Its denominator is \(fC>0\), since \(C^2>0\) and \(f\) is nonzero future isotropic. The identities

\[
\lambda-1
=\frac{(1-b)((d+c)b-d)}{d-cb},
\qquad
2-\lambda
=\frac{(d+c)(b-1)^2+d-c}{d-cb}
\]

show that

\[
\frac d{d+c}<b<1,
\qquad 1<\lambda<2.
\]

Set

\[
t=\lambda-1\in(0,1),\qquad p=1-b>0.
\]

For a rational exceptional divisor,

\[
\lambda-1
=\frac{(a_j-1)(r_j-(r_j-2)a_j)}{r_j+2a_j}.
\]

Thus every \(a_j>1\). Put \(x_j=a_j-1>0\). The scalar exceptional equations become

\[
\frac dc=\frac{(1-p)(p+t)}{p^2+t},
\qquad
r_j=\frac{2(1+x_j)(x_j-t)}{x_j^2+t}.
\tag{2}
\]

In particular, \(x_j>t\). Define positive incidences

\[
I_C=p(d-c+cp)
=\frac{cp^2(1-p)^2}{p^2+t},
\]

\[
I_j=x_j(r_j+2+2x_j)
=\frac{2x_j^2(1+x_j)^2}{x_j^2+t}.
\tag{3}
\]

The two equations \(nf=f^2=0\), applied to

\[
f=n+pC-\sum_jx_jA_j,
\]

give

\[
K=(d-c)p-\sum_j(r_j+2)x_j
=2\sum_jx_j^2-cp^2.
\tag{4}
\]

Subtracting these expressions proves the exact incidence balance

\[
\boxed{I_C=\sum_j I_j.}
\tag{5}
\]

## Positive allocation of the volume

The identity \(n^2=-K\) and (4) express the Fano volume as

\[
h=V_C+\sum_jV_j,
\]

\[
V_C=2d-c-(d-c)p,
\qquad
V_j=2(r_j+1)+(r_j+2)x_j.
\]

Using (2)–(3), their incidence ratios are

\[
\frac{V_C}{I_C}=\frac2p+\frac t{p^2},
\qquad
\frac{V_j}{I_j}=\frac2{x_j}-\frac t{x_j^2}.
\]

Distribute the high-genus contribution among the rational centers using (5). This gives an exact sum of positive terms:

\[
\boxed{
h=\sum_j H_j,
\qquad
H_j=I_j\left(\frac2p+\frac t{p^2}
             +\frac2{x_j}-\frac t{x_j^2}\right).
}
\tag{6}
\]

Every term has the useful lower bound

\[
H_j>V_j>2(r_j+1).
\tag{7}
\]

This strict positivity is why a second rational companion will obstruct the last possible Fano volume.

## A forced large summand

Eliminating \(cp^2\) from (4) using (3)–(5) gives

\[
K=\sum_j2x_j^2
\left(1-
\frac{(1+x_j)^2(p^2+t)}{(x_j^2+t)(1-p)^2}\right).
\tag{8}
\]

Since \(K>0\), at least one summand is positive. Fix its index, and abbreviate \(x=x_j\), \(r=r_j\). The numerator of its parenthesis factors as

\[
\begin{aligned}
&(x^2+t)(1-p)^2-(1+x)^2(p^2+t)\\
&\qquad=(x+p)\bigl(x(1-t)-2t-p(2x+1-t)\bigr).
\end{aligned}
\]

All relevant denominators are positive. Consequently

\[
0<p<p_*:=\frac{x(1-t)-2t}{2x+1-t}.
\tag{9}
\]

In particular \(x(1-t)-2t>0\). Equation (2) then gives

\[
r-2=\frac{2(x(1-t)-2t)}{x^2+t}>0.
\]

For fixed \(x,t\), the expression \(2/p+t/p^2\) is strictly decreasing in \(p>0\). Therefore (6) and (9) imply

\[
H_j>
I_j\left(\frac2{p_*}+\frac t{p_*^2}
         +\frac2x-\frac t{x^2}\right)
=\frac{4r^3}{(r-2)^2}.
\tag{10}
\]

The final identity is exact: substitution of (2) and (9) makes both sides equal to

\[
\frac{8(x-t)^3(x+1)^3}
     {(x^2+t)(x(1-t)-2t)^2}.
\]

Thus one positive volume summand exceeds the familiar endpoint volume, despite \(\lambda\) being strictly greater than one.

## Fano-volume contradiction

For every \(r>2\),

\[
\frac{4r^3}{(r-2)^2}\ge54,
\]

with its minimum at \(r=6\). Equations (6) and (10) therefore exclude the index-one, index-two, and quadric Fano cases, whose anticanonical volumes are respectively at most \(22\), \(40\), and \(54\).

For \(\mathbf P^3\), the volume is \(64\) and every \(r_j\) is a positive multiple of four. The strict bound (10) excludes \(r=4\), because its right side is \(64\), and every \(r\ge12\), because the same function is increasing above six and exceeds \(64\) at twelve. The selected degree must therefore be \(r=8\), giving

\[
H_j>\frac{512}{9}.
\]

Since \(l\ge2\), a different rational center exists. It has degree at least four, and (7) gives a further contribution greater than ten. Hence

\[
64=h>\frac{512}{9}+10=\frac{602}{9}>64,
\]

a contradiction. This completes the exclusion.

The argument itself needs only \(K>0\). For \(l=1\), it reduces any hypothetical superunit boundary to projective space and rational degree eight; the accepted exact two-center classification already excludes that case. Thus, combined with that earlier result, no superunit boundary remains for any number of rational companions in this gluing sector.
