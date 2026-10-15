# A local pseudo-effective negative normal example

Date: 2026-10-16. Status: a complete local construction. A smooth Picard-one Fano threefold has an anticanonical K3 containing four independent, pairwise disjoint smooth blowup centers whose reduced sum has square zero, while the negative of the resulting normal class is pseudo-effective. Its effective rational root representative has coefficient sum exactly seven. This disproves the proposed purely local implication from a reduced nonpositive center sum to non-pseudo-effectivity. The construction cannot have an opposite single smooth center in the Picard-one Fano format, as shown below; it supplies no counterexample to gluing or smoothing finiteness.

## Lattice and ample chamber

Let \(R_1,\ldots,R_8\) be orthogonal roots of square \(-2\), and let the Nikulin lattice be

\[
\mathcal N=\left\langle R_1,\ldots,R_8,M\right\rangle,
\qquad M=\frac12\sum_{i=1}^8R_i,
\qquad M^2=-4.
\tag{1}
\]

Its discriminant group is \((\mathbf Z/2)^6\); see [Garbagnati–Sarti, §2](https://sarti.pages.math.cnrs.fr/home/ottonodali1312.pdf). Define the even lattice

\[
L=\mathbf ZP\mathbin\perp\mathcal N,
\qquad P^2=6.
\tag{2}
\]

It has signature \((1,8)\), and its discriminant group is

\[
A_L\cong\mathbf Z/6\oplus(\mathbf Z/2)^6,
\qquad \ell(A_L)=7.
\tag{3}
\]

The sufficient primitive-embedding criterion applies because the complement in the K3 lattice has signature \((2,11)\) and rank \(13\ge\ell(A_L)+2\). By [Nikulin, Theorem 1.14.4](https://www.mathnet.ru/eng/im1677) and the K3 period theorem, there is a projective K3 surface with Néron–Severi lattice exactly \(L\).

Consider the integral positive class

\[
J=P-M,
\qquad J^2=2,\quad JR_i=1.
\tag{4}
\]

We show that no root is perpendicular to \(J\), and then choose the marking so that its chamber is the ample chamber. A root has the form

\[
r=xP+\sum_{i=1}^8a_iR_i,
\quad x\in\mathbf Z,
\quad (a_i)\in\mathbf Z^8\ \text{or}\ (\mathbf Z+\tfrac12)^8.
\tag{5}
\]

Its square condition and degree are

\[
\sum_i a_i^2=3x^2+1,
\qquad Jr=6x+\sum_i a_i.
\tag{6}
\]

For \(x\ge1\), the Cauchy–Schwarz inequality gives

\[
Jr\ge6x-\sqrt8\sqrt{3x^2+1}>0,
\tag{7}
\]

because \(36x^2>8(3x^2+1)\). For \(x\le-1\), the corresponding upper bound is negative. When \(x=0\), half-integral coefficients would have \(\sum a_i^2\ge2\), so the only roots are \(\pm R_i\). Their \(J\)-degrees are nonzero. Thus \(J\) lies strictly inside a root chamber; the usual Weyl-chamber description of the K3 ample cone makes \(J\) ample after choosing the marking.

The same computation makes \(P\) nef. Indeed, every effective root has \(x\ge0\), hence \(Pr=6x\ge0\). Every irreducible curve of nonnegative square belongs to the closure of the positive cone containing \(J\) and also pairs nonnegatively with \(P\).

The classes \(R_i\) are represented by smooth irreducible rational curves: Riemann–Roch and their positive \(J\)-degrees make them effective, and \(JR_i=1\) excludes any decomposition. Their pairwise intersection numbers are zero, so the eight curves are disjoint.

## Smooth positive-genus center

The nef class \(P\) has positive square and

\[
P\cdot L=6\mathbf Z.
\tag{8}
\]

It has no fixed component: the fixed-part alternative for a nef positive-square K3 divisor is \(P=aE+R\), where \(E^2=0\), \(R^2=-2\), and \(ER=1\); this would imply \(PE=1\), contradicting (8). The linear system is therefore basepoint-free, and its general member \(C\) is smooth and irreducible of genus four. These are the standard K3 linear-system results of Saint-Donat, recalled in [Garbagnati–Sarti, the beginning of §3](https://sarti.pages.math.cnrs.fr/home/ottonodali1312.pdf).

Since \(PR_i=0\), the curve \(C\) is disjoint from all eight rational curves. Choose as blowup centers only

\[
C,R_1,R_2,R_3;
\tag{9}
\]

the remaining five rational curves will not be centers. Their reduced sum and its degree satisfy

\[
A=C+R_1+R_2+R_3,
\qquad A^2=0,\quad JA=9.
\tag{10}
\]

The four center classes are independent.

## Realization in a Picard-one Fano block

The ample degree-two polarization \(J\) is basepoint-free. Indeed, its only possible fixed-part form would be \(J=2E+R\), with \(JR=0\), contradicting ampleness. Thus \(|J|\) realizes \(S\) as a finite double cover

\[
S\longrightarrow\mathbf P^2
\tag{11}
\]

branched along a smooth plane sextic \(B\). Extend an equation of \(B\) to a general sextic surface \(\widetilde B\subset\mathbf P^3\). Such an extension is smooth: Bertini applies away from the fixed plane section, and the smoothness of \(B\) supplies a nonzero derivative along that section.

Let \(V\to\mathbf P^3\) be the double cover branched along \(\widetilde B\). It is a smooth sextic double solid, hence a Picard-one Fano threefold of index one and anticanonical volume two; see [Beauville, Introduction](https://math.univ-cotedazur.fr/~beauvill/pubs/DoubleSextic.pdf). The double-cover canonical bundle formula gives

\[
-K_V=\pi^*\mathcal O_{\mathbf P^3}(1),
\quad (-K_V)^3=2,
\quad S\in|-K_V|,
\quad -K_V|_S=J.
\tag{12}
\]

Blow up the four disjoint smooth centers (9), in any order, and write \(X\) for the resulting smooth projective threefold. The strict transform of \(S\) remains isomorphic to \(S\), is anticanonical in \(X\), and has normal class

\[
n=J-A=-M-R_1-R_2-R_3,
\qquad n^2=-16.
\tag{13}
\]

Consequently

\[
N=-n=M+R_1+R_2+R_3
=\frac32\sum_{i=1}^3R_i+\frac12\sum_{i=4}^8R_i
\tag{14}
\]

is an integral pseudo-effective class: \(2N=3\sum_{i=1}^3R_i+\sum_{i=4}^8R_i\) is effective. Its displayed effective rational representative has negative-definite support, and its coefficient sum is \(7\).

This example also has the full local restriction rank used in the larger sequential format. The classes

\[
J,P,R_1,R_2,R_3
\tag{15}
\]

are independent over \(\mathbf Q\): the \(R_4\)-coordinate of \(J\) first forces its coefficient to vanish, and then (2) forces the remaining coefficients to vanish. Thus the five-dimensional \(N^1(X)_{\mathbf Q}\) restricts injectively to \(N^1(S)_{\mathbf Q}\), with nondegenerate Lorentzian image. In particular, the phenomenon is not caused by a restriction kernel.

## Exclusion of an opposite single center

Suppose that the same K3 could be matched to a block obtained by blowing up one smooth connected center \(C'\) in a Picard-one Fano threefold. Let \(H\) be its restricted anticanonical polarization, and let \(i\) be its Fano index. Normal matching would require

\[
C'=H+n=H-N.
\tag{16}
\]

Since \(H=iH_0\) for an integral ample class \(H_0\), each rational curve in (14) has \(H\)-degree at least \(i\), and therefore

\[
HN\ge7i,
\qquad (C')^2=H^2-2HN-16\le H^2-14i-16.
\tag{17}
\]

The Picard-one Fano volume bounds by index, already used in [the all-index one-center calculation](k3-one-arbitrary-to-rational.md), are

| Index \(i\) | Maximum \(H^2\) | Upper bound for \((C')^2\) |
| --- | ---: | ---: |
| \(1\) | \(22\) | \(-8\) |
| \(2\) | \(40\) | \(-4\) |
| \(3\) | \(54\) | \(-4\) |
| \(4\) | \(64\) | \(-8\) |

Every upper bound is smaller than \(-2\), contradicting adjunction for a smooth connected curve on a K3. Thus the local block cannot participate in this opposite-single-center format, regardless of the proposed center genus.

The example isolates why the opposite block matters: reducedness, \(A^2\le0\), and a full restriction map alone do permit pseudo-effective \(-n\), whereas the opposite Fano volume and root-degree budget exclude this particular configuration.
