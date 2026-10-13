# Exclusion of a heavy higher-genus center

Date: 2026-10-14. Status: a complete exclusion of the last first-block boundary branch. Combined with the companion results, it proves deformation finiteness when one block has only rational centers in the stated Picard-one Fano format.

## Boundary setup

Use [k3-higher-genus-boundary.md](k3-higher-genus-boundary.md). Write
\[
J=-K_V|_S=iH,\quad h=J^2,\quad C^2=c\ge2,\quad JC=d,\quad
A_j^2=-2,\quad JA_j=r_j,\quad R=\sum_jr_j,
\]
\[
n=J-C-\sum_jA_j,\qquad n^2=-K,\qquad d+R<h,\qquad K\ge4.
\]
All centers are smooth and pairwise disjoint. Let
\[
D=\widetilde J-b\mathcal C-\sum_ja_j\mathcal A_j,\qquad f=D|_S
\]
be a normalized limit of actual ample divisors, with \(f\ne0\) future isotropic, \(nf=f^2=D^3=0\), and \(D^2=\lambda DS\).

The parameter-zero case and its integral pencil rate are established. The [unit case](k3-unit-boundary-parameter.md), [superunit case](k3-superunit-boundary-parameter.md), and [rational-heavy case for \(0<\lambda<1\)](k3-higher-genus-positive-boundary.md) are excluded. We treat the remaining branch, where the high-genus exceptional diagonal is the unique positive one.

Put
\[
\sigma=1-\lambda\in(0,1),\qquad y=b-1>0,\qquad u_j=1-a_j.
\]
The exceptional equations give
\[
0<\sigma<u_j<\sqrt{\sigma}<1,\qquad
0<y<\frac{d-c}{d+c},
\tag{1}
\]
\[
\sigma=\frac{y((d+c)y+c)}{d-c-cy}
=\frac{u_j((r_j-2)u_j+2)}{r_j+2-2u_j}.
\tag{2}
\]
Equal rational degrees give equal light roots \(u_j\). The normal and norm equations are
\[
\boxed{K=\sum_j(r_j+2)u_j-(d-c)y
=2\sum_ju_j^2-cy^2.}
\tag{3}
\]
Consequently \(K<2l\), so \(l\le2\) is impossible.

## Twelve possible numerical data

The Picard-one restriction-rank argument makes the first local classes independent. The Schur complement of the Gram matrix on \(C,A_1,\ldots,A_l\) therefore gives
\[
2d^2>c\left(2h+\sum_jr_j^2\right).
\tag{4}
\]
The Fano volumes are \(2,4,\ldots,18,22\) at index one; \(8,16,24,32,40\) at index two; \(54\) at index three; and \(64\) at index four. The degrees \(d,r_j\) are positive multiples of \(i\), \(c\) is positive and even, and
\[
d+R<h,\qquad
4\le K=2d+2R-h-c+2l<2l.
\tag{5}
\]
Also \(3\le l\le18\): the total center count is at most twenty, and the second block has at least one center. If it were unblown, its ample normal would pair negatively with every \(A_j\), a contradiction.

The [exact certificate](k3-high-genus-heavy-center.py) exhausts (4)–(5), leaving exactly twelve rows. Every row has \(c=2\).

| Case | \(i\) | \(h\) | \(d\) | Rational degrees \((r_j)\) | \(K\) |
| --- | --- | --- | --- | --- | --- |
| A | 1 | 22 | 7 | \((1,1,1,1)\) | 6 |
| B | 1 | 22 | 8 | \((1,1,1)\) | 4 |
| C | 2 | 32 | 10 | \((2,2,2)\) | 4 |
| D | 2 | 40 | 12 | \((2,2,2,2)\) | 6 |
| E | 2 | 40 | 12 | \((2,2,4)\) | 4 |
| F | 2 | 40 | 14 | \((2,2,2)\) | 4 |
| G | 3 | 54 | 15 | \((3,3,3,3)\) | 6 |
| H | 3 | 54 | 15 | \((3,3,6)\) | 4 |
| I | 3 | 54 | 18 | \((3,3,3)\) | 4 |
| J | 4 | 64 | 16 | \((4,4,4,4)\) | 6 |
| K | 4 | 64 | 16 | \((4,4,8)\) | 4 |
| L | 4 | 64 | 20 | \((4,4,4)\) | 4 |

The finite calculation only obtains this list. The exclusions below use explicit inequalities or effective K3 classes, without numerical root approximation or a Gröbner-basis assertion.

## Effective divisor at index one

In case A, \(B=J-3C\) has \(B^2=-2\) and \(JB=1\). K3 Riemann–Roch makes \(B\) effective, whereas
\[
fB=1-b-\sum_ja_j=-y-\sum_ja_j<0.
\]
This contradicts the ample limit.

In case B, \(B=J-2C\) has \(B^2=-2\) and \(JB=6\), so it is effective too. The common light root \(u\) satisfies
\[
9u-6y=4,\qquad fB=\frac13-2y.
\]
Hence \(y\le1/6\) and \(u\le5/9\), contradicting
\[
4=6u^2-2y^2\le6(5/9)^2=50/27<4.
\]
These effective classes are obtained separately on every K3 surface in the sequence; no common nef cone is assumed.

## Two uniform degree-two cases

In case C, the normal equation gives \(u=(1+2y)/3\), and
\[
0=6u^2-2y^2-4=\frac23(y-1)(y+5).
\]
In case D, \(u=(3+5y)/8\), and
\[
0=8u^2-2y^2-6=\frac38(y-1)(3y+13).
\]
Since \(y>0\), both force \(y=u=1\), contrary to (1).

## Comparison of the scalar roots

Put \(q=(d-2)/(d+2)\), and define
\[
\Phi_C(v)=\frac{v((d+2)v+2)}{d-2-2v},\qquad
\Phi_r(u)=\frac{u((r-2)u+2)}{r+2-2u}.
\]
The first function is strictly increasing on \(0<v<q\). Direct subtraction gives
\[
\Phi_r(u)-\Phi_C(qu)
=\frac{u(2d-2r)(1-u)^2}
{(r+2-2u)(d+2-2u)}.
\tag{6}
\]
Thus \(d>r\) and (2) imply \(y>qu\).

Cases F, I, and L have three equal rational degrees, so (3) gives
\[
K<
\left(3(r+2)-\frac{(d-2)^2}{d+2}\right)u.
\]
The coefficients in parentheses are respectively \(3\), \(11/5\), and \(36/11\). Each is positive and less than four. Since \(u<1\), each contradicts \(K=4\).

For completeness, F and L also have direct effective-root exclusions. In F, \(H-C\) has square \(-2\) and positive \(H\)-degree; the normal equation gives \(f(H-C)=-1-2y<0\). In L, \(2H-C\) has square \(-2\) and positive \(H\)-degree, while \(f(2H-C)=-2/3-2y<0\). K3 Riemann–Roch makes these classes effective, so both are impossible.

## Two uniform four-center cases

In case G, \(y=(20u-6)/13\), so
\[
6=8u^2-2y^2
=\frac{552u^2+480u-72}{169}
<\frac{960}{169}<6.
\]
In case J, \(y=(12u-3)/7\), so
\[
6=8u^2-2y^2
=\frac{104u^2+144u-18}{49}
<\frac{230}{49}<6.
\]
Both strict inequalities use \(0<u<1\) and increasing numerators.

## Three mixed-degree cases

Cases E, H, and K have three rational centers and \(K=4\). Equations (1) and (3) imply \(4<6\sigma\), hence \(\sigma>2/3\). For fixed \(\sigma\), the positive light root increases with \(r\): indeed,
\[
\frac{\partial\Phi_r(u)}{\partial r}
=-\frac{2u(1-u)^2}{(r+2-2u)^2}<0,
\]
and \(\Phi_r\) increases along the positive light branch. All relevant \(r_j\ge2\), so
\[
u_j\ge u_2(\sigma)=\frac{2\sigma}{1+\sigma}>\frac45.
\]
Since \(y<(d-2)/(d+2)\), the normal equation yields
\[
K>\frac45\sum_j(r_j+2)-\frac{(d-2)^2}{d+2}.
\]
The right sides in E, H, and K are respectively \(142/35\), \(379/85\), and \(302/45\), all greater than four. This excludes the final three rows.

## Certificate

The certificate uses only Python's standard library and exact rational arithmetic. It enumerates admissible degrees and nondecreasing rational-degree partitions under (4)–(5), obtains the twelve rows, and records the exact constants for their exclusions. It was run successfully once with

    uv run research/calabi-yau-threefold-deformation-finiteness/work/k3-high-genus-heavy-center.py

It reports zero remaining rows after the stated geometric and scalar arguments. The older 1,228-case certificate is not rerun for these new exclusions.

## Gluing consequence

In the projective, normal-matched, smooth-total-space Picard-one semistable Fano gluing format, suppose one block has only disjoint smooth rational centers and the other has arbitrary disjoint smooth connected centers. Then only finitely many smooth projective deformation classes of Picard-one Calabi–Yau smoothings occur.

Center independence allows at most one positive-genus center on the other block. The all-low-genus and single-arbitrary-center cases are already settled. With a higher-genus curve and rational companions, [the local bound](k3-high-genus-rational-local-bound.md) bounds all center degrees and genera. The graph range \(d+R\ge h\) and nonnegative normal square are also bounded. In the residual range, every first-block perpendicular zero-cube boundary either has \(\lambda=0\), hence is an integral rational pencil with the established approach rate, or is excluded by this note and the companion parameter arguments. The all-rational second boundary has the same integral pencil rate.

An unbounded mixed-polarization degree forces at least one normalized projected square to tend to zero. The [one-sided integral-projection lemma](k3-one-sided-pencil-collision.md#one-classified-boundary-is-enough) then puts that integral pencil into the common hyperbolic restriction plane, perpendicular to its negative-square normal, which is impossible. The graph degree is bounded. The established finite-type gluing and smoothing argument gives the stated deformation finiteness.

This concludes the one-all-rational-block format without an imposed genus or Hodge-number bound. It does not settle the general Calabi–Yau finiteness problem or all formats with positive-genus centers on both blocks, including a higher-genus center with rational companions opposite an elliptic center with rational companions.

## Twenty-sixth continuation

The later [full disjoint-center theorem](k3-disjoint-center-finiteness.md) also treats positive-genus centers on both blocks. It uses the new normal-square-minus-two exclusion, positive-genus pencils and isotropic estimate; the all-rational-opposite proof here remains an input.
