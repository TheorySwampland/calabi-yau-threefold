# Exclusion of the unit boundary parameter

Date: 2026-10-14. Status: a complete local exclusion for the remaining higher-genus gluing sector. It removes the parameter value \(\lambda=1\) from the first-block zero-cube boundary; other parameter values are not excluded by this note.

## Setup

Use the higher-genus first block of [k3-high-genus-rational-local-bound.md](k3-high-genus-rational-local-bound.md). Its anticanonical K3 surface contains one smooth curve \(C\) with \(c=C^2\ge2\), and disjoint smooth rational curves \(A_j\). Put

\[
J=-K_V|_S,\quad h=J^2,\quad d=JC,\quad r_j=JA_j,
\quad n=J-C-\sum_jA_j,\quad n^2=-K<0.
\]

The remaining sector has \(d+\sum r_j<h\). In particular, Hodge index gives \(0<c<d\). Consider a normalized limit of actual ample lifts

\[
D=\widetilde J-b\mathcal C-\sum_ja_j\mathcal A_j,
\qquad b,a_j\ge0,
\]

with nonzero future isotropic restriction \(f=D|_S\), and suppose \(fn=0\). The [limiting intersection-form argument](k3-nef-boundary-cube.md#intersection-form) gives \(D^3=0\), at most one positive direction for \(Q_D(U,V)=DUV\), and

\[
D^2=\lambda DS
\]

as numerical curve classes. We prove that \(\lambda=1\) is impossible.

The proof uses only the fixed intersection tensor and limits of actual ample divisors. It does not assume that the varying blocks share a single nef cone.

## Exceptional diagonal

Write \(p=1-b\) and \(u_j=1-a_j\). For \(\lambda=1\), the exceptional equations are

\[
p\bigl((d+c)p-c\bigr)=0,
\qquad
u_j\bigl((r_j-2)u_j+2\bigr)=0.
\tag{1}
\]

The corresponding diagonal entries of \(Q_D\) are

\[
q_C=c-(d+c)p,
\qquad q_j=-2-(r_j-2)u_j.
\tag{2}
\]

The rational choices are either \(u_j=0\), or

\[
r_j>2,\qquad u_j=-\frac2{r_j-2},\qquad q_j=0.
\tag{3}
\]

Indeed, the other formal root at \(r_j=1\) would have \(u_j=2>1\), contrary to \(a_j\ge0\).

If \(p=0\), then \(q_C=c>0\). Any rational choice (3) would make the restriction of \(Q_D\) to \(\langle\mathcal C,\mathcal A_j,\widetilde J\rangle\) have two positive directions: eliminate the positive \(\mathcal C\)-entry, then the remaining two-by-two matrix has zero \(\mathcal A_j\)-diagonal and nonzero off-diagonal \(D\widetilde J\mathcal A_j=a_jr_j\). This is impossible. Without a choice (3), every \(u_j\) and \(p\) vanishes, so \(f=n\), contradicting \(f^2=0>n^2\).

Consequently

\[
p=\frac c{d+c},\qquad b=\frac d{d+c},\qquad q_C=0.
\tag{4}
\]

Let \(T\) be the nonempty set of rational indices with (3); call the remaining indices \(L\). Because \(D-S\) is in the radical of \(Q_D\), pairing it with \(\widetilde J\) gives

\[
\frac{cd^2}{(d+c)^2}
=\sum_{j\in T}\frac{2r_j^2}{(r_j-2)^2}.
\tag{5}
\]

## Volume and normal square

Set

\[
t=\frac dc>1,\qquad
A_j=\frac{2r_j^2}{(r_j-2)^2},\qquad A=\sum_{j\in T}A_j.
\]

The identities \(fn=0\), \(f^2=0\), and (5) give

\[
\boxed{
h=\sum_{j\in T}A_j(2t+r_j)
 +\sum_{j\in L}2(r_j+1),
\qquad
K=\sum_{j\in T}A_j\left(\frac4{r_j^2}-\frac1{t^2}\right).
}
\tag{6}
\]

For example, the second equality follows immediately from

\[
K=2\sum_j u_j^2-cp^2,
\qquad
cp^2=A/t^2.
\]

For the first, substitute the normal identity

\[
K=(d-c)p+\sum_j(r_j+2)u_j
\]

into \(h=2d+2\sum r_j-c+2\#\{j\}-K\). The light contribution is \(2(r_j+1)\).

Since \(K>0\), the smallest heavy degree \(r=\min_{j\in T}r_j\) satisfies \(r<2t\). Formula (6) therefore gives

\[
h>\frac{4r^3}{(r-2)^2}\ge54.
\tag{7}
\]

The final inequality holds for every real \(r>2\), with its minimum at \(r=6\). Thus the index-one and index-two Fano cases, whose anticanonical volumes are at most \(22\) and \(40\), are impossible. The quadric, with volume \(54\), is impossible too.

## Projective-space case

It remains to consider \(V=\mathbf P^3\), so \(h=64\) and every \(r_j\) is a positive multiple of four. Inequality (7) excludes \(r=4\), whose right side is \(64\), and every \(r\ge12\), because the function is increasing above six and its value at twelve exceeds \(64\). Hence

\[
r=8,\qquad t>4.
\]

Every heavy summand in (6) satisfies

\[
A_j(2t+r_j)>2(8+r_j)\ge32.
\]

Thus there is exactly one heavy rational center, of degree eight. Its contribution is greater than \(512/9\). The remaining volume is less than \(64/9\), whereas even one light rational center contributes at least \(2(4+1)=10\). There are therefore no light centers.

Equation (6) now becomes

\[
64=\frac{32}{9}(2t+8),
\]

so \(t=5\). But (5) gives

\[
c=A\frac{(t+1)^2}{t^2}
=\frac{32}{9}\frac{36}{25}
=\frac{128}{25},
\]

contradicting integrality of \(C^2\). This excludes the final case and proves

\[
\boxed{\lambda\ne1.}
\]

The conclusion is valid for any number of disjoint rational companions and requires only \(K>0\), rather than the stronger \(K\ge4\) available in the matched format. It is an additional boundary restriction, not a proof of unrestricted higher-genus graph finiteness.

## Remaining parameter continuation

The [superunit argument](k3-superunit-boundary-parameter.md) excludes \(\lambda>1\). For \(0<\lambda<1\), the [rational-heavy argument](k3-higher-genus-positive-boundary.md) and [last higher-genus heavy-center exclusion](k3-heavy-higher-genus-center.md) now close the residual graph sector. The resulting theorem allows arbitrary disjoint smooth centers opposite an all-rational block, within the same projective normal-matched Fano–K3 smoothing format.
