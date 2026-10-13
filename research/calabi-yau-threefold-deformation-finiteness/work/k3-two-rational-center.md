# Two rational centers on one gluing block

Date: 2026-10-13. Scope: the projective, normal-matched K3 gluing format of [k3-disjoint-center.md](k3-disjoint-center.md), with one smooth connected center of genus at most one on the first Picard-one Fano block, and two disjoint smooth rational centers on the second. The smoothing is assumed to have Picard number one, as in that note.

## Result

The mixed polarization degree on the common K3 surface is bounded in this format. Consequently the blocks and their gluing graphs lie in finitely many finite-type families, and the gluing and polarization-extension argument of [k3-fano-gluing.md](k3-fano-gluing.md) gives finitely many smoothing deformation classes in this sector.

The proof allows every Picard-one Fano index. It uses an intersection-form limit and a quadratic-field argument; it does not require an enumeration of K3 roots or possible Fano degrees. The exact finite enumeration in [two-rational-escape-check.py](two-rational-escape-check.py) is a supporting calculation, not a premise of the proof.

This is a sector result. It does not settle unrestricted Calabi–Yau threefold deformation finiteness or the gluing problem with more centers.

## Setup

Use the notation

\[
-K_{V_i}=\iota_iP_i,\qquad
H_i=P_i|_S,\qquad
h_i=H_i^2,\qquad
J_i=\iota_iH_i.
\]

Let the first center be \(C\), with \(c=C^2\in\{-2,0\}\), and let the second centers be \(R_1,R_2\), with

\[
R_1^2=R_2^2=-2,\qquad R_1R_2=0.
\]

Normal matching says

\[
n=J_1-C=-J_2+R_1+R_2.
\tag{1}
\]

The center-independence and degree arguments in [k3-disjoint-center.md](k3-disjoint-center.md) give the following facts.

* The combined restriction image has rank three, and the three center classes are independent.
* All individual center degrees are bounded, so the local numerical data belong to a finite list.
* \(n\ne0\) and \(n^2<0\).

Write

\[
K=-n^2,\qquad q=J_2R_1>0,\qquad r=J_2R_2>0,
\qquad B=J_2^2.
\]

Then

\[
B=2(q+r)+4-K,
\tag{2}
\]

and the Gram matrix of \((n,R_1,R_2)\) is

\[
Q=
\begin{pmatrix}
-K&-(q+2)&-(r+2)\\
-(q+2)&-2&0\\
-(r+2)&0&-2
\end{pmatrix}.
\tag{3}
\]

These classes span the combined rational restriction space: they recover \(H_2\) by (1), and that space already has rank three. It contains an ample class, so \(Q\) has signature \((1,2)\).

In fact \(K\ge4\). The K3 intersection form is even. If \(K=2\), Riemann–Roch makes either \(n\) or \(-n\) effective. But

\[
H_2n=\frac{K-4-B}{2\iota_2}<0,
\qquad
H_1n=\frac{\iota_1^2h_1-c-K}{2\iota_1}\ge0
\quad(K=2).
\]

The first inequality excludes effectiveness of \(n\), and the second excludes effectiveness of \(-n\), because \(H_1,H_2\) are ample. Thus \(K=2\) is impossible.

Fix one of the finitely many local numerical data sets for the rest of the proof. Put \(A=H_1n\). Both \(A\) and \(h_1\) are fixed.

## Split perpendicular plane

Set

\[
s=q+2,\qquad t=r+2,\qquad
M=s^2+t^2,\qquad
\Delta=\frac K2(M-2K)>0.
\tag{4}
\]

The inequality follows from the signature of (3). The plane \(n^\perp\) splits over \(\mathbf Q\) exactly when \(\Delta\) is a rational square. Indeed, its null directions can be normalized as

\[
f=-n+uR_1+vR_2,
\]

and are given by

\[
su+tv=K,\qquad u^2+v^2=K/2,
\]

\[
u=\frac{Ks\pm t\sqrt\Delta}{M},\qquad
v=\frac{Kt\mp s\sqrt\Delta}{M}.
\tag{5}
\]

Suppose first that this plane splits. Choose rational null generators \(f_+,f_-\). Every possible \(H_1\) has the form

\[
H_1=-\frac AK n+x f_++y f_-,
\qquad
xy=\frac{h_1+A^2/K}{2f_+f_-}\ne0.
\tag{6}
\]

The denominators of \(x,y\) are uniformly bounded. To see this without fixing the whole Néron–Severi lattice, let \(L_0\) be the fixed integral lattice with matrix (3). An integral class \(H_1\in L_0\otimes\mathbf Q\) pairs integrally with \(L_0\), hence lies in \(L_0^\vee\). Its coordinates therefore have denominators bounded by \(|\det Q|\); the fixed rational change to \(f_+,f_-\) preserves a uniform denominator bound.

After clearing denominators, (6) is a fixed nonzero integer-product equation. It has finitely many solutions. Thus \(H_1H_2\) is bounded in the split case.

## Limit from an unbounded graph

Assume henceforth that \(\Delta\) is not a square, and suppose for contradiction that \(H_1H_2\) is unbounded.

A common ample restriction has the form

\[
\ell=a_1H_1-b_1C
=a_2H_2-b_2R_1-b_3R_2,
\qquad a_i,b_j>0.
\tag{7}
\]

On the first side, \(a_1-\iota_1b_1>0\). Indeed, if \(z=b_1/a_1\), positivity gives

\[
h_1-2(H_1C)z+cz^2>0.
\]

For \(z\ge0\) this expression is strictly decreasing because \(c\le0\); its value at \(z=1/\iota_1\) is \(-K/\iota_1^2<0\). Dividing (7) by \(a_1-\iota_1b_1\), write

\[
\ell'=H_1+\tau n
=\alpha J_2-\beta_1R_1-\beta_2R_2,
\qquad \tau,\alpha,\beta_j>0.
\tag{8}
\]

The inequality

\[
(\ell')^2=h_1+2A\tau-K\tau^2>0
\]

bounds \(\tau\) uniformly. Pairing (8) with \(H_2\) shows that \(\alpha\to\infty\) along any sequence with \(H_1H_2\to\infty\).

Let \(F_1,F_2\) denote the exceptional divisors on the second threefold block. Normalize its actual ample divisor to have coefficient one on \(\iota_2P_2\):

\[
D_j=\iota_2P_2-z_{1j}F_1-z_{2j}F_2,
\qquad
D_j|_S=J_2-z_{1j}R_1-z_{2j}R_2
=\frac{H_1+\tau n}{\alpha}.
\tag{9}
\]

Here \(z_{ij}>0\). The positive boundary square

\[
B-2qz_{1j}-2rz_{2j}-2z_{1j}^2-2z_{2j}^2>0
\]

bounds both coefficients. Pass to a convergent subsequence with limits \(z_1,z_2\ge0\), and put

\[
u=1-z_1\le1,\qquad v=1-z_2\le1,
\qquad f=-n+uR_1+vR_2.
\]

Equation (9), the bound on \(\tau\), and \(\alpha\to\infty\) give

\[
f^2=0,\qquad nf=0.
\tag{10}
\]

Thus \((u,v)\) is one of the two points in (5), with the additional inequalities \(u,v\le1\). The vector \(f\) is nonzero, since \(n,R_1,R_2\) are independent. Moreover,

\[
fH_2=\frac{B-qz_1-rz_2}{\iota_2}
\ge\frac{B}{2\iota_2}>0.
\tag{11}
\]

The inequality follows directly from the limiting boundary-square equation.

## Zero cubic condition

The following observation uses the actual ample divisors in (9), rather than just their ample restrictions to \(S\).

At the fixed local numerical data, all second blocks have the same triple-intersection form in the marked basis \((P_2,F_1,F_2)\). The forms

\[
Q_{D_j}(U,V)=D_jUV
\]

have at most one positive eigenvalue. This follows by restricting to a smooth sufficiently divisible ample surface representing a positive multiple of \(D_j\) and applying the surface Hodge index theorem. Their limit \(Q_D\), where formally

\[
D=\iota_2P_2-z_1F_1-z_2F_2,
\]

also has at most one positive eigenvalue. Also \(D^3\ge0\), as a limit of positive ample cubes. No identification of the varying blocks, or assertion about a nef cone on one fixed block, is needed here.

The second boundary has normal class \(-n\). Hence (10) gives

\[
D^2S=0,\qquad DS^2=0.
\tag{12}
\]

If \(D^3>0\), the form \(Q_D\) is negative semidefinite on the perpendicular space to \(D\). By (12), \(S\) is a null vector in that space. A null vector for a negative semidefinite form is in its radical, so

\[
Q_D(S,U)=0\quad\text{for every }U.
\]

Taking \(U=P_2\) contradicts \(DSP_2=fH_2>0\) from (11). Therefore every escaping sequence must satisfy

\[
\boxed{D^3=0.}
\tag{13}
\]

This limit argument is useful beyond this particular center format: positive boundary square tending to zero and vanishing normal pairing impose a zero threefold cubic, provided the boundary restriction retains positive degree against a fixed marked divisor.

## Cubic obstruction

The blowup intersection formula gives

\[
D^3=B-3qz_1^2+(q-2)z_1^3
       -3rz_2^2+(r-2)z_2^3.
\]

Using (2), (5), and \(z_1=1-u,z_2=1-v\), this simplifies to

\[
\boxed{D^3=-K-(q-2)u^3-(r-2)v^3.}
\tag{14}
\]

Suppose first that \(q,r\ge2\). The two values of \(u\) in (5) are Galois conjugate in \(\mathbf Q(\sqrt\Delta)\), and likewise for \(v\). Write

\[
u=\mu_u+\eta_u\sqrt\Delta,\qquad
v=\mu_v+\eta_v\sqrt\Delta,
\qquad
\mu_u=Ks/M>0,\quad\mu_v=Kt/M>0.
\]

The rational part of each cube is strictly positive:

\[
\operatorname{Rat}(u^3)=\mu_u^3+3\mu_u\eta_u^2\Delta>0,
\qquad
\operatorname{Rat}(v^3)>0.
\]

Consequently the rational part of (14) is strictly negative. Since \(\Delta\) is not a square, (14) cannot vanish, contradicting (13).

It remains to consider degree one. If \(q=1\) and \(r\ge2\), then

\[
3u+(r+2)v=K\ge4,\qquad u\le1
\]

imply \(v>0\). Therefore

\[
D^3=-K+u^3-(r-2)v^3
\le-K+u^2\le-K/2<0,
\]

where \(u^3\le u^2\) follows from \(u\le1\). The case \(r=1,q\ge2\) is symmetric. If \(q=r=1\), then

\[
D^3=-K+u^3+v^3
\le-K+u^2+v^2=-K/2<0.
\]

Every nonsplit escape is thus impossible. Together with the split argument, this proves the mixed-degree bound.

## Arithmetic record

For comparison, the independent exact calculation [two-rational-escape-check.py](two-rational-escape-check.py) enumerates the finite Picard-one Fano list and a safe range \(4\le K\le66\). It finds 38 possible limiting numerical rows, of which 10 have split perpendicular plane and 28 do not. The cubic vanishes only at

\[
(\iota_2,B,K,q,r)=(3,54,10,24,6),\qquad
(4,64,20,36,4),
\]

with \(\Delta=3600\) and \(14400\), respectively. Both are already covered by the split factorization argument. The structural proof above explains why a nonsplit zero cannot occur and removes dependence on this enumeration.

## Source

The center-rank, local-degree, and finite-type block results are recorded in [k3-disjoint-center.md](k3-disjoint-center.md); the graph-family and smoothing argument is in [k3-fano-gluing.md](k3-fano-gluing.md). The new proof here consists of the zero-cubic limit argument and the rational-part obstruction in (14). K3 Riemann–Roch and the signature statement used above are standard; a primary reference for the former is Daniel Huybrechts, [Lectures on K3 surfaces](https://www.math.uni-bonn.de/people/huybrech/K3Global.pdf), Chapter 1.
