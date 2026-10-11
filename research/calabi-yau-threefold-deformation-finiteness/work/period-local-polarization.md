# Local polarized Hodge data for the fourteen-puncture family

Date: 2026-10-12. This is a new local Hodge-theoretic calculation for the [fourteen-puncture symplectic representations](period-conifold-factorization.md). It does not construct a global variation of Hodge structure.

## Result

For every \(n\ge1\), all fourteen specified local monodromies admit polarized nilpotent orbits of weight three and Hodge numbers \((1,1,1,1)\), using one fixed unimodular alternating form. In the convention below that form is

\[
S=-J,\qquad
J=\begin{pmatrix}0&I_2\\-I_2&0\end{pmatrix}.
\]

The thirteen positive unit transvections have conifold limiting Hodge type. The remaining regular unipotent transformation has a split Hodge–Tate limiting mixed Hodge structure. Their local filtrations can be chosen so that the full rational polarized limiting data at every puncture, and not just the rational monodromy conjugacy class, are independent of \(n\).

Thus local nilpotent-orbit polarization does not eliminate this family or bound its invariant \(\mu(T_n)=4n^2\). The missing condition is the existence of one global horizontal polarized Hodge filtration for the representation over the punctured sphere.

## Convention

Use the pure-Hodge positivity convention

\[
i^{p-q}S(x,\overline x)>0
\quad\text{for }0\ne x\in H^{p,q}.
\tag{1}
\]

For a weight-three nilpotent orbit, let \(W=W(N)[-3]\) be the weight filtration centered at three. On

\[
P_{3+\ell}
=\ker\!\left(N^{\ell+1}:
\operatorname{Gr}^{W}_{3+\ell}
\longrightarrow
\operatorname{Gr}^{W}_{1-\ell}\right),
\]

the primitive polarizing form is

\[
S_\ell(x,y)=S(x,N^\ell y).
\tag{2}
\]

These are the conventions of [Cattani–Kaplan, *Degenerating variations of Hodge structure*, p. 68, equation (1.3), and p. 72, Definition 1.16](https://www.numdam.org/item/AST_1989__179-180__67_0.pdf). Their primitive-polarization criterion is equivalent to the nilpotent-orbit condition by Theorem 2.3 on p. 74.

Here the orbit is written \(F(z)=e^{zN}F_\infty\), with \(\operatorname{Im}z>0\) and \(F(z+1)=e^NF(z)\). This fixes the sign of the period-map action. The cited paper explicitly fixes its loop convention in (1.8); a convention identifying flat parallel transport with the inverse period-map action replaces all \(N\) by \(-N\). Replacing \(S\) by \(-S\) at the same time gives the corresponding statements below. This simultaneous change does not affect compatibility of the fourteen punctures.

In particular, do not add a weight-dependent cup-product sign to (2) while keeping (1). If a raw weight-three cup-product form \(Q_{\mathrm{cup}}\) is normalized by

\[
(-1)^{3(3-1)/2}i^{p-q}
Q_{\mathrm{cup}}(x,\overline x)>0,
\]

then \(S=-Q_{\mathrm{cup}}\). Our choice \(S=-J\) is expressed as \(Q_{\mathrm{cup}}=J\) in that alternative notation.

## The primitive sign

Write \(S_\varepsilon(x,y)=\varepsilon x^tJy\), where \(\varepsilon=\pm1\). For the transvection logarithm

\[
N_v=vv^tJ
\]

and a real vector \(u\),

\[
S_\varepsilon(u,N_vu)
=-\varepsilon(v^tJu)^2.
\tag{3}
\]

A rank-one conifold limiting mixed Hodge structure has primitive weight-four type \((2,2)\), so (1)–(2) require this real square to be positive.

For \(T_n=P_n^{-1}\), put \(N=\log T_n\) and \(\kappa=4n^2\). The earlier calculation gives \(N^3=\kappa E_{13}\); the equality with \((T_n-I)^3\) follows because \(N^4=0\). Thus

\[
S_\varepsilon(u,N^3u)
=-\varepsilon\kappa u_3^2.
\tag{4}
\]

The regular MUM limiting mixed Hodge structure has primitive weight-six type \((3,3)\), so this square must also be positive. Both conditions select \(\varepsilon=-1\). They have the same sign, since \(i^{2-2}=i^{3-3}=1\).

## A conifold filtration

Choose real vectors \(v,u,r,s\) with

\[
v^tJu=r^tJs=1,
\]

and all cross-pairings between \(\langle v,u\rangle\) and \(\langle r,s\rangle\) zero. Then \(N_vu=v\), while \(N_v\) kills \(v,r,s\). Put \(\omega=r+is\), and define the split bigrading

\[
I^{2,2}=\mathbf Cu,\qquad
I^{1,1}=\mathbf Cv,\qquad
I^{3,0}=\mathbf C\omega,\qquad
I^{0,3}=\mathbf C\overline\omega.
\tag{5}
\]

All other \(I^{p,q}\) vanish. Equivalently,

\[
\begin{aligned}
F_\infty^3&=\langle\omega\rangle,\\
F_\infty^2&=\langle\omega,u\rangle,\\
F_\infty^1&=\langle\omega,u,v\rangle,\\
F_\infty^0&=V_{\mathbf C},
\end{aligned}
\qquad
\begin{aligned}
W_2&=\langle v\rangle,\\
W_3&=\langle v,r,s\rangle,\\
W_4&=V_{\mathbf R}.
\end{aligned}
\tag{6}
\]

Here \(W_1=0\). The primitive weight-four form has \(S_1(u,u)=S(u,v)=1\). The primitive weight-three part is \(\langle r,s\rangle\), with

\[
-iS(\omega,\overline\omega)=2>0.
\]

For \(z=x+iy\), \(y>0\), the resulting pure Hodge lines are

\[
\begin{aligned}
H^{3,0}(z)&=\mathbf C\omega,&
H^{2,1}(z)&=\mathbf C(u+zv),\\
H^{1,2}(z)&=\mathbf C(u+\overline zv),&
H^{0,3}(z)&=\mathbf C\overline\omega.
\end{aligned}
\tag{7}
\]

They are a direct sum, have the required orthogonality, and satisfy

\[
-iS(\omega,\overline\omega)=2,
\qquad
iS(u+zv,u+\overline zv)=2y.
\tag{8}
\]

Consequently \(e^{zN_v}F_\infty\) belongs to the period domain for every \(y>0\), not only asymptotically. The lowering relation \(N_vF_\infty^p\subset F_\infty^{p-1}\) makes the orbit horizontal.

For the four vectors used in the factorization, the following integral choices make (5)–(8) fully explicit.

| \(v\) | \(u\) | \(r\) | \(s\) |
|---|---|---|---|
| \(a=e_1+ne_2\) | \(f_1\) | \(e_2\) | \(f_2-nf_1\) |
| \(b=e_1-ne_2\) | \(f_1\) | \(e_2\) | \(f_2+nf_1\) |
| \(c=f_1\) | \(-e_1\) | \(e_2\) | \(f_2\) |
| \(d=f_2\) | \(-e_2\) | \(e_1\) | \(f_1\) |

The columns \((v,r,u,s)\) in each row form an integral symplectic basis. Therefore every local polarized conifold model in the thirteen-factor word is integrally isomorphic to the same reference model \(v=e_1,u=f_1,r=e_2,s=f_2\).

## A MUM filtration

For the matrix \(P_n\) in the earlier construction, the logarithm of its inverse is

\[
N=
\begin{pmatrix}
0&n&-\frac23n^2&-2n\\
0&0&-2n&0\\
0&0&0&0\\
0&1&-n&0
\end{pmatrix}.
\tag{9}
\]

The vector \(f_1\) alone would give \(S(f_1,Nf_1)=-2n^2/3\), so its unmodified cyclic flag would fail the compact-dual isotropy condition. Correct that flag by taking

\[
w=f_1+\frac1{12}N^2f_1=f_1-\frac n6f_2.
\tag{10}
\]

Then

\[
S(w,Nw)=S(w,N^2w)=0,\qquad
S(w,N^3w)=\kappa=4n^2>0.
\tag{11}
\]

Moreover \(w,Nw,N^2w,N^3w\) are a basis. Define

\[
I^{3-j,3-j}=\mathbf C N^jw
\quad(0\le j\le3),
\tag{12}
\]

with every other summand zero. The associated filtrations are

\[
F_\infty^p
=\langle w,Nw,\ldots,N^{3-p}w\rangle
\quad(0\le p\le3),
\tag{13}
\]

and

\[
W_{2j}
=\langle N^3w,N^2w,\ldots,N^{3-j}w\rangle
\quad(0\le j\le3),
\qquad W_{2j+1}=W_{2j}.
\tag{14}
\]

These are a real split Hodge–Tate mixed Hodge structure with weight filtration centered at three. The only nonzero primitive part is \(P_6=I^{3,3}\), and its form has value \(S_3(w,w)=\kappa>0\). The identities in (11), together with the infinitesimal symplectic identity for \(N\), give \(S(F_\infty^p,F_\infty^{4-p})=0\). Hence this is a polarized mixed Hodge structure.

There is also a direct positivity calculation. It suffices to take \(z=iy\), because \(e^{xN}\) is a real symplectic isometry. Set

\[
\Omega=e^{iyN}w,\qquad
\eta=e^{iyN}\left(Nw+\frac{3i}{2y}w\right).
\tag{15}
\]

The lines \(\mathbf C\Omega,\mathbf C\eta,\mathbf C\overline\eta,\mathbf C\overline\Omega\) give the pure Hodge decomposition in types \((3,0),(2,1),(1,2),(0,3)\). In fact,

\[
S(\Omega,\eta)=S(\eta,\overline\Omega)=0,
\qquad
-iS(\Omega,\overline\Omega)=\frac43\kappa y^3,
\qquad
iS(\eta,\overline\eta)=\kappa y.
\tag{16}
\]

Both displayed metric entries are positive for every \(y>0\). Thus (13) gives an actual horizontal nilpotent orbit throughout the upper half-plane with period-map action \(e^N=T_n\).

The rational symplectic conjugacy

\[
D_n=\operatorname{diag}(n,1,n^{-1},1),\qquad
N_n=D_nN_1D_n^{-1},\qquad
w_n=nD_nw_1
\]

also gives \(F_{\infty,n}=D_nF_{\infty,1}\) and \(W_n=D_nW_1\). This establishes constancy of the full rational polarized MUM limiting data. The map \(D_n\) does not preserve the fixed integral lattice in general; \(\mu(T_n)=4n^2\) remains unbounded.

## Verification and limitation

An exact symbolic calculation with real positive symbols \(n,y\) checks (9), (11), the two cross-pairings in (16), and the four metric entries in (8) and (16). The outputs are respectively \(2,2y,16n^2y^3/3,4n^2y\); no numerical sampling or sign inference from floating-point values is involved. The displayed derivations establish the result for all \(n\ge1\) and all \(y>0\).

Each puncture now has a concrete admissible local polarized Hodge model. Those separate local filtrations need not extend to one holomorphic horizontal filtration on the given global local system. In particular, neither existence of a global polarized integral variation nor realization by a family of Calabi–Yau threefolds has been established.
