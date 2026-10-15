# The spin index detects the elliptic cap root

Date: 2026-10-16. Batch 36. Status: an APS index congruence for the actual saturated complement, under the additional simple-connectivity and torsion-free fourth-cohomology hypotheses.

## Conclusion

Use the setting of the [cap Chern-torsion note](primitive-elliptic-cap-chern-torsion.md) and the [cap-root note](primitive-elliptic-cap-root.md). In particular, let \(X\) be a compact strict Calabi–Yau threefold with primitive polarization \(H\), and assume

\[
\pi_1(X)=0,\qquad b_2(X)=1,\qquad
\operatorname{Tor}H^4(X;\mathbf Z)=0,\qquad c_2(X)H=12.
\tag{1}
\]

Suppose a sufficiently accurate smooth Kähler exhaustion embedding contains a fixed large core \(K\) of the model

\[
M=(Y_{A_1}\times E)/\mu_2,\qquad H[E]=16.
\tag{2}
\]

Put \(N=\partial K\) with its outward boundary orientation and \(C=\overline{X\setminus K}\); thus \(\partial C=-N\). Write \(d=H^3\).

The retained root argument supplies a line bundle \(A\) on \(C\), with \(A^2\cong H|_C\), and the restrictions

\[
H|_K=16x+t,\qquad
c_1(A)|_N=8x+c\tau+s,\qquad
c\in\{1,3\},\quad s\in(\mathbf Z/2)^2.
\tag{3}
\]

Here \(x\) is the zero-section divisor class, \(t=c_1(K_{Y/\mu_2})\), and \(\tau\) is the order-four character class on the lens-space base of \(N\). The two-torsion summand \(s\) is the elliptic flat character normalized to be trivial on the zero section. In particular \(t|_N=2\tau\).

Then the boundary spin index gives

\[
\boxed{
\begin{array}{ll}
s=0 &\Longrightarrow\ d\equiv0\pmod{48},\\[1mm]
s\ne0 &\Longrightarrow\ d\equiv24\pmod{48}.
\end{array}}
\tag{4}
\]

Thus the elliptic part of the root twist is trivial exactly when \(d/24\) is even. This refines the divisibility \(24\mid d\) in the cap-root note. It does not exclude the remaining cap data, and it gives no positive lower bound for the curvature energy of the complement.

## An auxiliary metric with exact characteristic integrals

The index computation uses an auxiliary smooth metric and unitary connections on the actual decomposition \(X=K\cup_N C\). They need not be Ricci-flat or Kähler.

On the transverse ALE space,

\[
\int_Y p_1(TY)=-2\int_Y c_2(T^{1,0}Y)=-3.
\tag{5}
\]

The last value is the \(A_1\) integral \(c_2=3/2\) from the [closed ALE calculation](primitive-closed-ale-quotient.md). Normalize \(p_1\) to represent the integral first Pontryagin class.

Choose an equivariant ALE end chart and modify the transverse metric so that it is exactly the flat cone metric outside a compact set. The metric can be interpolated invariantly under the finite action. This modification preserves (5). Indeed, the Chern–Simons difference for the two Levi–Civita connections tends to zero at infinity: their connection difference decays as \(O(r^{-5})\), and the curvature of the ALE connection is \(O(r^{-6})\). The transgression integral over the three-dimensional link therefore tends to zero. The new Pontryagin form has compact support, so (5) now holds on every sufficiently large truncation.

Make the outer collar a product by replacing the radial flat cone there with

\[
dr^2+f(r)^2g_{S^3},
\tag{6}
\]

with \(f\) constant near the boundary. This round warped metric is conformally flat. Its four-dimensional Pontryagin form vanishes, so this second modification does not change (5). These constructions descend through the finite action.

Cross the transverse metric with the flat metric on \(E\), and use the descended product metric on \(K\). Its boundary is exactly the round product quotient

\[
N=(S^3_R\times E)/\langle q\rangle,\qquad
q(z_1,z_2,w)=(iz_1,iz_2,-w),\qquad q^4=1.
\tag{7}
\]

The cover \(Y\times E\to M\) has degree two. The order-four group in (7) includes the order-two ALE link group; these are different covering degrees.

Choose a unit-area form \(\omega_0\) on \(E\). The line \(H|_K\) in (3) is represented by the descent of \(\mathcal O_E(16[0])\), tensored with the flat character \(t\). Give it an invariant unitary connection with normalized curvature

\[
\mathcal H|_K=16\omega_0.
\tag{8}
\]

The curvature is entirely elliptic. For the product metric and this connection,

\[
\int_K\mathcal H^3=0,\qquad
\int_Kp_1\,\mathcal H
=\frac{16}{2}\int_Yp_1=-24.
\tag{9}
\]

On \(N\), choose the root connection on \(A\) whose square is this connection on \(H\). Its flat factors are precisely \(c\tau+s\) in (3). Extend the root connection over \(C\), and use its square as the connection on \(H|_C\). This glues to (8). Extend the metric on \(K\) smoothly over \(C\), maintaining the product collar. Denote the normalized curvature of \(A\) by \(\mathcal A\), so \(\mathcal H|_C=2\mathcal A\).

The global identities \(H^3=d\) and \(p_1(TX)=-2c_2(X)\), together with (1) and (9), now give the exact bulk integrals

\[
\boxed{
\int_C\mathcal A^3=\frac d8,\qquad
\int_Cp_1\,\mathcal A=0.}
\tag{10}
\]

No limiting passage on the complement is used. In particular, the second identity in (10) concerns the chosen connection and metric; it is not a pointwise curvature assertion.

## The boundary spin lift

Use the spin structure induced by the Calabi–Yau \(SU(3)\) structure. The flat spin structure on the elliptic factor is the periodic one. To identify the cyclic lift in (7), split the ambient tangent space as \(\mathbf C^2\oplus\mathbf C\).

Let \(\widetilde q_4\in\operatorname{Spin}(4)\) be the lift of simultaneous rotations by \(\pi/2\) in the two complex transverse planes. On the positive half-spin space its eigenvalues are \(i,-i\), and on the negative half-spin space both eigenvalues are \(1\). Choose the elliptic spin lift to act by \(-i\) on its positive spinor line and by \(i\) on its negative line. The product lift then has eigenvalues

\[
1,-1,i,i
\tag{11}
\]

on the positive six-dimensional half-spin space. It fixes the canonical parallel spinor and is the lift coming from \(SU(3)\). In particular, this specifies the spin structure rather than choosing either spin structure on the lens-space base arbitrarily.

Represent the root on the cover of \(N\) by

\[
L_s=\mathcal O_E(8[0])\otimes P_s,
\tag{12}
\]

where \(P_s\) is the unitary flat two-torsion elliptic line associated with \(s\). Normalize its inversion linearization to be the identity at \(0\). The generator \(q\) acts on (12) by its inversion linearization multiplied by \(i^c\).

On positive elliptic spinors twisted by \(L_s\), the combined scalar factor is therefore

\[
(-i)i^c=
\begin{cases}
1,&c=1,\\
-1,&c=3.
\end{cases}
\tag{13}
\]

Consequently the inversion eigenspaces of \(H^0(E,L_s)\) descend to the two spin structures on \(S^3/\mu_4=L(4,1)\), interchanged when \(c\) changes from \(1\) to \(3\).

## The elliptic zero mode

The degree-eight line in (12) has

\[
\dim H^0(E,L_s)=8,\qquad H^1(E,L_s)=0.
\tag{14}
\]

Let \(n_+(s),n_-(s)\) be the dimensions of its inversion eigenspaces. The natural linearization on \(\mathcal O_E([0])\) has eigenvalue \(-1\) at \(0\) and \(+1\) at the other three two-torsion points. Its eighth power therefore has eigenvalue \(+1\) at all four points.

For \(P_s\), the normalized fixed-point eigenvalues form the character of \(E[2]\) corresponding to \(s\). Their sum is four for \(s=0\) and zero for \(s\ne0\). The holomorphic fixed-point formula, with denominator \(1-(-1)=2\), gives

\[
n_+(s)-n_-(s)=
\begin{cases}
2,&s=0,\\
0,&s\ne0.
\end{cases}
\qquad
(n_+,n_-)=
\begin{cases}
(5,3),&s=0,\\
(4,4),&s\ne0.
\end{cases}
\tag{15}
\]

For the untwisted line, the same count follows from the even elliptic functions \(1,\wp,\wp^2,\wp^3,\wp^4\) and the odd functions \(\wp',\wp\wp',\wp^2\wp'\).

For the product Dirac operator use the convention

\[
D_N=D_{S^3_R}\otimes\Gamma_E+1\otimes D_{E,L_s}.
\tag{16}
\]

Every nonzero elliptic Dirac mode occurs in a pair with opposite elliptic chirality. The corresponding product block has eigenvalues
\(\pm\sqrt{\lambda^2+\mu^2}\), with the same cyclic equivariance, so it contributes zero to the eta function. Only the eight positive elliptic zero modes in (14) contribute.

Also \(D_N\) has no kernel. Indeed, its square on the product cover is \(D_{S^3_R}^2+D_{E,L_s}^2\), and the round three-sphere has Dirac eigenvalues \(\pm(k+3/2)/R\). Passing to invariant eigenspaces cannot introduce a zero eigenvalue.

## The lens-space eta sum

Use the unreduced eta invariant \(\eta(D)=\eta_D(0)\), where
\(\eta_D(z)=\sum_{\lambda\ne0}\operatorname{sign}(\lambda)|\lambda|^{-z}\).
With the outward sphere orientation and the lift \(\widetilde q_4\) above, the two lens-space values are

\[
\begin{aligned}
\eta_0
&=\frac18\sum_{r=1}^{3}
\csc^2\!\left(\frac{\pi r}{4}\right)
=\frac58,\\
\eta_2
&=\frac18\sum_{r=1}^{3}
(-1)^r\csc^2\!\left(\frac{\pi r}{4}\right)
=-\frac38.
\end{aligned}
\tag{17}
\]

This is [Bär–Schopka, *The Dirac Determinant of Spherical Space Forms*, Theorem 3.2 and Corollary 3.4](https://www.math.uni-potsdam.de/fileadmin/user_upload/Prof-Geometrie/Dokumente/Publikationen/determinante.pdf#page=11), specialized to the two lifts on \(L(4,1)\). Equivalently, insert the half-spin characters of \(\widetilde q_4\) into their formula
\(2|\mu_4|^{-1}\sum_{g\ne1}(\chi^--\chi^+)(g)/\det(1-g)\).

Equations (13), (15), and (16) give

\[
\eta(N,A)=
\begin{cases}
n_+\eta_0+n_-\eta_2,&c=1,\\
n_-\eta_0+n_+\eta_2,&c=3.
\end{cases}
\tag{18}
\]

Thus the explicit table is

| Elliptic character | \(c=1\) | \(c=3\) | Reduced eta invariant modulo \(\mathbf Z\) |
| --- | --- | --- | --- |
| \(s=0\) | \(2\) | \(0\) | \(0\) |
| \(s\ne0\) | \(1\) | \(1\) | \(1/2\) |

The reduced invariant is \(\bar\eta=(\eta+\dim\ker D_N)/2=\eta/2\). Reversing the boundary orientation negates \(\eta\); the last column is unchanged modulo integers.

## The cap index

The twisted spin Dirac index density in real dimension six is

\[
\bigl[\widehat A(TC)\operatorname{ch}(A)\bigr]_6
=\frac{\mathcal A^3}{6}-\frac{p_1\,\mathcal A}{24}.
\tag{19}
\]

Apply the [Atiyah–Patodi–Singer index theorem](https://doi.org/10.1017/S0305004100049410) with the auxiliary product collar above. Since \(\partial C=-N\) and the boundary kernel vanishes,

\[
\begin{aligned}
\operatorname{ind}D^+_{C,A}
&=\int_C\left(\frac{\mathcal A^3}{6}
-\frac{p_1\,\mathcal A}{24}\right)
-\bar\eta(-N,A)\\
&=\frac d{48}+\bar\eta(N,A)\in\mathbf Z.
\end{aligned}
\tag{20}
\]

Combining (20) with the table proves (4).

The cap-root note writes \(H^4(C)=\mathbf Z/32\,y\oplus(\mathbf Z/2)^2\), with \(\beta|_C=2y\), and \(c_1(A)^2=4a y\). Its cup-square relation gives \(a\equiv d/24\pmod2\). Therefore the present result may also be recorded as

\[
a\equiv
\begin{cases}
0\pmod2,&s=0,\\
1\pmod2,&s\ne0.
\end{cases}
\tag{21}
\]

This is a compatibility condition involving the actual canonical spin structure and the root on the boundary. Both alternatives in (4) still allow the required relative Chern pairing \(c_2(C,\text{core frame})\,c_1(A)=6\) and the absolute class \(c_2|_C=24y\). No Ricci-flat Kähler filling is constructed, and no curvature estimate or obstruction excluding all saturated caps follows from the index congruence.
