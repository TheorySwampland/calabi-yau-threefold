# A determinantal model for the departure scroll

Date: 2026-10-16. Status: an explicit polynomial matrix and rational parametrization of its rank-one chart. After using the accepted core and attachment relations, its minors recover the scroll part of the third-order Artin departure. This is a candidate structural model for the unsquared parameters, not an identification with the separately constructed full global polynomial family.

## Matrix

Use the coordinates and parameters of [the Artin departure](flag-coupled-union-cubic-departure.md), and put

\[
U=u-b+\frac v2,\qquad W=A+\frac y2,\qquad L=W-x,
\qquad P=U+s z_1-rs z_0.
\]

The central scroll is given by the minors of the matrix with columns \((U,z_0)\) and \((z_j,z_{j-1})\), in descending order \(18\ge j\ge2\). Replacing its apex \(u\) by \(U\) does not alter the central path equations: both \(b\) and \(v\) annihilate the path variables.

Consider the following matrix over the polynomial parameter ring \(\mathbf Q[r,s,t]\):

\[
M(r,s,t)=
\begin{pmatrix}
P&z_{18}-rstL&z_{17}&z_{16}&\cdots&z_3&z_2-rs z_1\\
z_0&z_{17}+tL&z_{16}&z_{15}&\cdots&z_2&z_1-rz_0
\end{pmatrix}.
\tag{1}
\]

Thus \(\kappa\) changes the last bottom entry, \(\eta\) changes the first top entry, and \(\zeta\) changes the first chain bottom entry. The additional \(rs\) and \(rst\) entries make these changes agree with the chosen Artin companions.

## Relation to the Artin table

Several exact identities from the minors explain the normalization. The first and last columns give

\[
z_0z_2
=Uz_1-rUz_0+s z_1^2-rs z_0z_1+r^2s z_0^2.
\tag{2}
\]

For \(3\le j\le17\), the first-column equations and the last-column equations are

\[
z_0z_j=Pz_{j-1},
\qquad
z_1z_j=z_2z_{j-1}+rUz_{j-1}-r^2s z_0z_{j-1}.
\tag{3}
\]

Modulo \((r^2,s^2,t^2)\), straightening the products in (3) gives the accepted balanced \(s\)-tails, the \(r\)-tails on \(z_1z_j\), and the exceptional companion \(z_0z_3\mapsto-rs,u z_1\). Formula (2) gives the other exceptional companion \(z_0z_2\mapsto-rs,z_0z_1\).

For \(2\le i\le16\), the minors involving the first chain column give

\[
z_i z_{18}
=z_{i+1}z_{17}+tLz_{i+1}+rstLz_i.
\tag{4}
\]

Use the attachment relations from the accepted Artin table,

\[
xz_1=rAz_0,\qquad
xz_j=rsAz_{j-1}\quad(2\le j\le17).
\tag{5}
\]

Then the final two terms in (4), modulo the square ideals, become

\[
tWz_{i+1}+\frac12rst\,yz_i.
\tag{6}
\]

The same expression for \(i=1\) follows by using the last column together with the first-column equation. This recovers the selected \(\zeta_W\)-tail and its cubic companion on every \(z_i z_{18}\), \(1\le i\le16\).

The two first columns give the exact identity

\[
z_0z_{18}=Pz_{17}+tUL+stz_1L.
\tag{7}
\]

The central core relation \(UL=0\) remains unchanged in the Artin departure. After (3) and (5), equation (7) therefore has the additional terms

\[
stWz_1-rstAz_0,
\tag{8}
\]

as in the accepted table. The top-entry shift \(z_{18}\mapsto z_{18}-rstL\) in (1) is essential for these cubic coefficients.

These calculations concern the scroll minors and their reduction using the attachment relations. They do not derive the exceptional cubic equations for \(xz_{18},bz_{18},vz_{18}\) from the matrix alone. The matrix also specifies higher terms, such as the \(r^2s\)-term in (2), that have not been compared with the choices in the full unsquared global family.

## Rational parametrization

On a rank-one chart, write the second row of (1) as \(\lambda\) times its first row. Set

\[
H=z_{18},\qquad d=1+rs\lambda,\qquad
\Delta=d^2-rs\lambda=1+rs\lambda+r^2s^2\lambda^2.
\]

The first chain column and the unchanged middle columns give

\[
z_{17}=\lambda H-tdL,
\qquad
z_i=\lambda^{17-i}z_{17}\quad(2\le i\le17).
\tag{9}
\]

The first and last columns are the two linear equations

\[
d z_0-s\lambda z_1=\lambda U,
\qquad
-r z_0+d z_1=\lambda z_2.
\tag{10}
\]

Consequently, on \(\Delta\ne0\),

\[
z_0=\frac{\lambda(dU+s\lambda z_2)}{\Delta},
\qquad
z_1=\frac{\lambda(rU+d z_2)}{\Delta}.
\tag{11}
\]

Equations (9) and (11) give an explicit rational solution of every rank-one equation, with free chart coordinates \(\lambda,U,H,L\). The denominator is congruent to one modulo \((r,s,t)\), so it is invertible on the corresponding formal chart. At \(r=s=t=0\), the formulas reduce to

\[
z_0=\lambda U,\qquad z_i=\lambda^{18-i}H\quad(1\le i\le18),
\]

the usual scroll parametrization.

The core equation \(UL=0\) and the other attachment equations are additional conditions; they are not consequences of the rank-one parametrization. Establishing an equivalence between this determinantal block and the full polynomial departure family requires a compatible ambient coordinate change and comparison of the unsquared higher coefficients. No such equivalence or independent global flatness claim is made here. The accompanying [core geometry note](flag-coupled-union-departure-geometry.md) treats the attachment identities separately.
