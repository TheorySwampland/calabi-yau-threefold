# A ten-line nef boundary on an actual Fano blowup

Date: 2026-10-16. Status: an actual local example and a complete classification of its normal-orthogonal nef boundary rays. It shows that the boundary remaining in unequal-coefficient gluing cannot be excluded merely from the sequential Fano format, a reduced nonpositive center sum, and restriction injectivity. It is not a normal-matched gluing example or an infinite family of Calabi–Yau smoothings.

## Construction

Choose a smooth quartic surface \(S\subset\mathbf P^3\) containing ten mutually skew lines \(L_0,\ldots,L_9\). Such a choice exists: Schur's quartic contains sixteen mutually skew lines, as proved by Jacqueline Rojas and Dayane Lira, *The maximal number of skew lines on Schur's quartic*, Rend. Sem. Mat. Univ. Padova **142** (2019), 81–91, [Theorem 3.8 and its construction](https://www.numdam.org/item/10.4171/RSMUP/31.pdf). Only the existence of ten disjoint lines is used below.

Let \(h\) be the hyperplane class on \(S\), and set

\[
h^2=4,\qquad hL_j=1,\qquad L_j^2=-2,
\qquad L_iL_j=0\quad(i\ne j).
\tag{1}
\]

Blow up the ten lines in \(\mathbf P^3\), in any order, and write \(X\) for the result, \(P\) for the pullback of the hyperplane class, and \(E_j\) for the exceptional divisor. The strict transform of \(S\) is isomorphic to \(S\), since blowing up a Cartier divisor on a smooth surface does not change that surface. It is anticanonical on \(X\), with

\[
J=4h,\qquad A=\sum_{j=0}^{9}L_j,
\qquad n=S|_S=4h-A.
\tag{2}
\]

In particular,

\[
A^2=-20,\qquad JA=40,\qquad J^2=64,
\qquad n^2=-36,\qquad Jn=24.
\tag{3}
\]

The classes \(h,L_0,\ldots,L_9\) are independent: the line Gram matrix is \(-2I_{10}\), and its Schur complement in their full Gram matrix is

\[
4-(1,\ldots,1)(-2I_{10})^{-1}(1,\ldots,1)^t=9>0.
\tag{4}
\]

Thus the local restriction map is injective and its image has the required Lorentzian signature.

## Actual fibration

The pencil of planes through \(L_0\) becomes a morphism after blowing up \(L_0\). Blowing up the remaining disjoint lines preserves that morphism. Its divisor class on \(X\) is

\[
D=P-E_0.
\tag{5}
\]

It is semiample and nef. Since it is pulled back from \(\mathbf P^1\), it has \(D^2=0\), hence \(D^3=0\) and numerical dimension one. Its K3 restriction is

\[
f=h-L_0,\qquad f^2=0,
\qquad fL_0=3,\qquad fL_j=1\ (j>0).
\tag{6}
\]

Normal orthogonality follows directly:

\[
fn=4fh-fA=12-(3+9)=0.
\tag{7}
\]

A general plane through \(L_0\) meets each of the other nine skew lines in one distinct point. The first blowup leaves that plane unchanged, because \(L_0\) is a Cartier divisor in it. The other blowups replace it by the blowup of \(\mathbf P^2\) at those nine points. Its anticanonical curve is the strict transform of the smooth residual plane cubic in \(S\), and its anticanonical square is zero. This describes the actual threefold fibration; no assertion that its general rational-surface fiber itself has an elliptic pencil is required.

## Boundary classification

Every nef class on \(X\) can be written

\[
T=aP-\sum_{j=0}^{9}b_jE_j,
\qquad b_j\ge0.
\tag{8}
\]

The coefficient inequality follows by intersecting with an exceptional fiber. If its restriction \(z=T|_S\) is nonzero and satisfies \(z^2=zn=0\), then

\[
zn=6\left(a-\sum_jb_j\right)=0,
\qquad
z^2=4a^2-2a\sum_jb_j-2\sum_jb_j^2=0.
\tag{9}
\]

Consequently

\[
\sum_jb_j=a>0,
\qquad \sum_jb_j^2=a^2,
\qquad \sum_{i<j}b_ib_j=0.
\tag{10}
\]

Exactly one exceptional coefficient is positive. Therefore every nonzero normal-orthogonal null restriction of a nef class lies on one of the ten rays

\[
\boxed{\mathbf R_{>0}(P-E_j),\qquad 0\le j\le9.}
\tag{11}
\]

All ten rays occur and are the plane-pencil fibrations just described. In anticanonical coordinates, a representative with Fano coefficient one is \(4P-4E_j\); the unequal exceptional coefficients are essential.

## Consequence for gluing

This example also satisfies

\[
J(A-J)=-24<0.
\tag{12}
\]

Thus \(A-J\) is not pseudoeffective, so the isolated-center argument is consistent with these actual nef boundary rays. Approximating any ray (11) by ample classes produces normalized restrictions with square and normal intersection tending to zero.

An exact common null class of this kind cannot lie in the intersection plane of an actual strict Picard-one gluing. That plane contains the negative normal \(n\) and an ample class. If it also contained a nonzero \(f\) with \(f^2=fn=0\), it would equal \(\langle n,f\rangle\), whose form has no positive vector. The contradiction excludes an exact shared boundary ray on one fixed gluing. It does not exclude a sequence of different common ample planes approaching such a ray, and it does not supply a common Cartier denominator or a bounded integral compatible polarization.

The example therefore makes the remaining issue specific: even when the local residual boundary consists of finitely many rational semiample rays, a finiteness argument must control how the two common restriction planes and their integral lattices approach those rays.
