# A regular MUM collar with polynomial contraction

Date: 2026-10-16. This constructs polarized horizontal CY-type period maps on annuli of arbitrarily large conformal length. Their exact monodromy can be taken to be the inverse of the actual terminal regular MUM matrix in [the null-radical braid](period-null-radical-braid.md#nested-collar). In one endpoint normalization the monodromy tends to a positive rank-one middle transvection; in another it tends to the identity and the period map becomes constant. The outer Higgs arrow at the collar center is of order \(1/L\), rather than exponentially small.

Consequently the local contact equation, polarization, a nonidentity semisimplified endpoint, and polynomial changes of frame do not exclude a regular MUM collar at the largest scale. This local construction does not include the terminal component's three original infinite conifold cusps. A separate [Eisenstein leaf construction](period-mum-eisenstein-leaf.md) supplies those cusps with the same exact terminal monodromy.

## Horizontal flag

Use a real symplectic basis \((k,l,u,v)\), with

\[
Q(k,l)=Q(u,v)=1,\qquad
J=J_2\oplus J_2,
\qquad S=-J.
\]

For \(\varepsilon>0\), define

\[
N_\varepsilon=
\begin{pmatrix}
0&\varepsilon^2&\varepsilon&0\\
0&0&0&0\\
0&0&0&1\\
0&-\varepsilon&0&0
\end{pmatrix},
\qquad
\Omega_\varepsilon=k+i l+\varepsilon v.
\tag{1}
\]

Then

\[
N_\varepsilon\in\mathfrak{sp}_4(\mathbf R),
\qquad N_\varepsilon^3=-\varepsilon^2N_k,
\qquad N_\varepsilon^4=0,
\qquad N_k=kk^tJ.
\tag{2}
\]

Thus every \(N_\varepsilon\) is regular nilpotent. Its cubic primitive form has the negative sign of the branch-oriented terminal matrix \(C^{-1}\). Define the initial filtration by

\[
F_\varepsilon^3=\mathbf C\Omega_\varepsilon,
\qquad
F_\varepsilon^2=\langle\Omega_\varepsilon,N_\varepsilon\Omega_\varepsilon\rangle,
\qquad
F_\varepsilon^1=(F_\varepsilon^3)^\perp.
\tag{3}
\]

Directly,

\[
Q(\Omega_\varepsilon,N_\varepsilon\Omega_\varepsilon)=0.
\tag{4}
\]

The two-plane in (3) is therefore isotropic. Moreover

\[
Q(\Omega_\varepsilon,N_\varepsilon^2\Omega_\varepsilon)
=-Q(N_\varepsilon\Omega_\varepsilon,N_\varepsilon\Omega_\varepsilon)=0.
\]

Consequently

\[
\Phi_\varepsilon(z)=e^{zN_\varepsilon}F_\varepsilon
\tag{5}
\]

is an exactly horizontal holomorphic map to the compact dual. Its period action is

\[
\Phi_\varepsilon(z+1)=e^{N_\varepsilon}\Phi_\varepsilon(z).
\]

Polarization on a long finite strip is proved below. In particular, (5) is not asserted to be a polarized nilpotent orbit on an entire upper half-plane; its negative cubic sign would prohibit that assertion.

## Exact positivity interval

Because \(e^{xN_\varepsilon}\) is real symplectic, positivity depends only on \(y=\operatorname{Im}z\). Write

\[
\Omega(y)=e^{iyN_\varepsilon}\Omega_\varepsilon,
\qquad V(y)=N_\varepsilon\Omega(y),
\qquad t=1+y.
\]

For the Hermitian form \(H(a,b)=iQ(a,\bar b)\), its matrix on \((\Omega(y),V(y))\) is

\[
\begin{pmatrix}
2\left[1-\dfrac{2\varepsilon^2}{3}(t^3-1)\right]
&-2i\varepsilon^2t^2\\
2i\varepsilon^2t^2&-2\varepsilon^2t
\end{pmatrix}.
\tag{6}
\]

Its determinant is

\[
\det H
=-\frac{4\varepsilon^2t}{3}
\left[\varepsilon^2(t^3+2)+3\right].
\tag{7}
\]

For \(t>0\), (7) is negative. The top line has positive norm precisely when

\[
t^3<1+\frac{3}{2\varepsilon^2}.
\]

A positive top line in an isotropic two-plane on which \(H\) has signature \((1,1)\) determines a polarized CY-type flag: its \((2,1)\) line is the \(H\)-orthogonal complement of the top line inside that plane and has negative \(H\)-norm, equivalently positive \(-iQ\)-norm. The conjugate lines complete the filtration. Thus (5) is an actual polarized horizontal period map for

\[
-1<y<Y_\varepsilon,
\qquad
Y_\varepsilon=\left(1+\frac{3}{2\varepsilon^2}\right)^{1/3}-1.
\tag{8}
\]

For every \(L>0\), choose

\[
\varepsilon_L=(L+1)^{-3/2}.
\tag{9}
\]

The entire strip \(0<y<L\) lies in (8). In fact its top norm is bounded below by \(2/3\). This gives annuli of arbitrarily large conformal length, with

\[
\varepsilon_L^2=(L+1)^{-3},
\qquad N_{\varepsilon_L}^3=-(L+1)^{-3}N_k.
\tag{10}
\]

The collapsing extension is polynomial in the collar length.

## Outer Higgs speed

Measure the outer derivative in the Hodge metric by projecting \(V\) orthogonally to the top line. With the normalization in (6), its squared norm is

\[
\mathcal A_\varepsilon(y)^2
=-\frac{\det H}{H_{00}^2}
=\frac{\varepsilon^2t\left[\varepsilon^2(t^3+2)+3\right]/3}
{\left[1-\dfrac{2\varepsilon^2}{3}(t^3-1)\right]^2}.
\tag{11}
\]

The outer Higgs arrow differs from this expression only by a fixed convention-dependent metric factor. For (9), direct substitution gives

\[
\lim_{L\longrightarrow\infty}
L^2\mathcal A_{\varepsilon_L}(L/2)^2
=\frac{75}{121}.
\tag{12}
\]

Thus no estimate of the form \(\mathcal A(L/2)\le Ce^{-cL}\), with universal positive constants, holds for regular MUM collars. The [rank-one theorem](period-rank-one-collar.md) is not contradicted: every prelimit matrix here has nilpotent rank three and a nonzero cube.

## Endpoint limit

On each fixed compact subset of the lower part of the strip, (1) and (3) give

\[
N_\varepsilon\longrightarrow N_0=N_u,
\qquad
F_\varepsilon^3\longrightarrow\mathbf C(k+i l),
\qquad
F_\varepsilon^2\longrightarrow
\langle k+i l,u-i v\rangle.
\]

Under (5), the limiting middle line is

\[
e^{zN_0}(u-i v)=(1-iz)u-i v.
\tag{13}
\]

It is a nonconstant positive rank-two elliptic period map; the outer line is constant. In particular, the limiting monodromy is the nonidentity positive middle transvection \(e^{N_u}\).

At the opposite endpoint, put \(y_L=L-1\) and use the real symplectic normalization

\[
h_L=\operatorname{diag}(1,1,L^{-1/2},L^{1/2}).
\tag{14}
\]

For \(L\to\infty\), one has

\[
h_L\Omega(y_L)\longrightarrow
\Omega_+=\left(\frac56,i,\frac i2,1\right)^t,
\]

\[
Lh_LV(y_L)\longrightarrow
V_+=\left(\frac i2,0,1,-i\right)^t,
\qquad
h_LN_{\varepsilon_L}h_L^{-1}=O(L^{-1}).
\tag{15}
\]

The limiting flag \((\mathbf C\Omega_+,\langle\Omega_+,V_+\rangle)\) is polarized: its top norm is \(2/3\), and the Hermitian determinant on the displayed vectors is \(-16/3\). On every fixed-size coordinate neighborhood of this endpoint the normalized period maps tend to that constant flag. The normalized monodromy tends to the identity.

The kernel direction \(k\) does not become orthogonal to this constant top line:

\[
Q(k,\Omega_+)=i\ne0.
\tag{16}
\]

Thus replacing a regular MUM logarithm by the rank-one operator given by its cube would also give a false analogue of the rank-one direction-propagation conclusion. Its cube is not the actual annulus monodromy logarithm.

## The exact terminal integral matrix

The model can be put in one fixed integral monodromy frame. Set

\[
g_\varepsilon=\operatorname{diag}(\varepsilon,\varepsilon^{-1},1,1).
\]

Then

\[
N_\varepsilon=g_\varepsilon N_1g_\varepsilon^{-1}.
\tag{17}
\]

Let \(C\) be the actual terminal product

\[
C=\begin{pmatrix}
4&-9&-6&9\\
5&-11&-8&12\\
-3&9&7&-9\\
1&-3&-3&4
\end{pmatrix}
\]

in the split basis \((p,r,w,d)\) of the braid note. The rational matrix

\[
B=\begin{pmatrix}
0&-3/4&-3&-5/2\\
3&0&0&5/12\\
0&5/12&3&5/2\\
3&5/12&3&13/4
\end{pmatrix}
\tag{18}
\]

satisfies

\[
B^tJB=J,
\qquad BN_1B^{-1}=-\log C,
\qquad Bk=3(r+d).
\tag{19}
\]

Therefore

\[
\widehat\Phi_\varepsilon(z)
=B g_\varepsilon^{-1}\Phi_\varepsilon(z)
\tag{20}
\]

is polarized and horizontal, and its period action is exactly

\[
\widehat\Phi_\varepsilon(z+1)
=C^{-1}\widehat\Phi_\varepsilon(z)
\]

for every \(\varepsilon\). The constant target lattice is preserved by this integral matrix. Real symplectic normalization changes the filtration, not the integral monodromy in (20).

## Scope

This is a finite-annulus countermodel to a local exponential or rank-one propagation argument for the remaining exact MUM edge. It realizes a positive rank-one semisimplified endpoint, a constant opposite endpoint, the precise terminal integral monodromy, and collar length tending to infinity. It does not identify those endpoint flags with every neighboring component of the proposed stable tree, or construct a global polarized VHS on the original ten-punctured sphere.

The [new symbolic certificate](period-mum-finite-collar-model.py) checks the contact and nilpotent identities, the Hermitian matrix and determinant, the central-speed limit, both endpoint limits, and the exact rational conjugacy (19). No prior certificate is used or rerun.
