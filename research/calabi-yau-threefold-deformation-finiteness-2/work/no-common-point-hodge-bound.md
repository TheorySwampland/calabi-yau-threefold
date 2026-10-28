# The degree in a transformed spherical pair

Date: 2026-10-28. Status: an exact degree identity, a full-support adjoint triangle, and an actual obstruction to a proposed Hodge-theoretic inference. The new deductions await independent review. No unbounded eligible curve-ideal family is constructed.

## Result and setting

Let \(X,Y\) be smooth strict projective Calabi–Yau threefolds with an actual equivalence

\[
\Theta=\Phi_{I_{\mathcal Z}}^{X\to Y}:D^b(X)\xrightarrow{\sim}D^b(Y),
\qquad
p:\mathcal Z\to X,\quad e:\mathcal Z\to Y.
\tag{1}
\]

Assume \(e\) is flat with connected reduced nodal curve fibers and smooth general fiber, and the generic transposed fiber of \(p\) is smooth and geometrically integral. Retain the original incidence and all its special fibers. The application is the no-common-point branch; the identities below do not require a common point.

Choose a very ample \(H\) in the bounded parameter frame on \(Y\). For an ordinary smooth transposed curve \(D_x\subset Y\), put

\[
d=H D_x,\qquad g=g(D_x),\qquad b=g-1,\qquad
h=h^0(Y,\mathcal O_Y(H))=\chi(Y,\mathcal O_Y(H)).
\]

Define the actual inverse images

\[
G_0=\Theta^{-1}(\mathcal O_Y),\qquad
G_H=\Theta^{-1}(\mathcal O_Y(H)).
\]

**Theorem.** With rank interpreted as the alternating rank of a perfect complex,

\[
\boxed{\operatorname{rk}G_0=b,\qquad
\operatorname{rk}G_H=b+d-h,\qquad
d=h+\operatorname{rk}G_H-\operatorname{rk}G_0.}
\tag{2}
\]

Moreover, with the original full incidence,

\[
V_H=p_*(\omega_{\mathcal Z}\otimes e^*\mathcal O_Y(H)),
\]

there is a distinguished triangle

\[
\boxed{
\mathcal O_X^{\oplus h}[3]\longrightarrow G_H
\longrightarrow V_H[2]\longrightarrow\mathcal O_X^{\oplus h}[4].
}
\tag{3}
\]

No local-freeness of \(V_H\), flatness of \(p\), or bound on the nonflat fibers is assumed. A consequence valid at every source point is

\[
H^j\bigl(Y,\Theta(\mathcal O_x)\otimes\mathcal O_Y(-H)\bigr)=0
\qquad(j=0,1).
\tag{4}
\]

Both \(G_0\) and \(G_H\) are spherical, and their mutual derived Hom spaces equal those of \((\mathcal O_Y,\mathcal O_Y(H))\). However, even on one fixed \(Y\), those intrinsic categorical data together with the action on \(H^3\) do not bound the rank difference in (2). The actual twist sequence below proves this narrower obstruction.

## The full-support triangle

The [retained incidence argument](source-divided-hom.md#rationality-of-the-incidence-fourfold) proves that \(\mathcal Z\) is normal Gorenstein with rational singularities. In particular it is canonical. Because \(\mathcal Z\subset X\times Y\), the line bundle \(e^*\mathcal O_Y(H)\) is ample relative to \(p\).

Relative Kawamata–Viehweg vanishing therefore gives

\[
R^ip_*(\omega_{\mathcal Z}\otimes e^*\mathcal O_Y(H))=0
\qquad(i>0).
\tag{5}
\]

An exact applicable formulation is [Fujino, *Minimal model program for projective morphisms between complex analytic spaces*, manuscript version 6, Theorem 5.2](https://www.math.kyoto-u.ac.jp/~fujino/analytic-bchm-ver6.pdf#page=37), with the klt pair \((\mathcal Z,0)\) and Cartier divisor \(K_{\mathcal Z}+e^*H\). It imposes no equidimensionality hypothesis.

Write \(\pi_X,\pi_Y\) for the ambient projections and set

\[
E_H=R\pi_{X*}
\bigl(I_{\mathcal Z}\otimes\pi_Y^*\mathcal O_Y(-H)\bigr).
\]

The ideal sequence gives

\[
E_H\longrightarrow\mathcal O_X^{\oplus h}[-3]
\longrightarrow Rp_*e^*\mathcal O_Y(-H)
\longrightarrow E_H[1],
\tag{6}
\]

where Kodaira vanishing and duality identify the middle term. The Fourier–Mukai adjoint formula and relative duality identify

\[
G_H\simeq R\mathcal Hom_X(E_H,\mathcal O_X).
\tag{7}
\]

Since \(\mathcal Z\) is Gorenstein of dimension four and \(X\) is smooth of dimension three with trivial canonical bundle, duality for \(p\) and (5) give

\[
R\mathcal Hom_X
\bigl(Rp_*e^*\mathcal O_Y(-H),\mathcal O_X\bigr)
\simeq Rp_*(\omega_{\mathcal Z}\otimes e^*\mathcal O_Y(H))[1]
\simeq V_H[1].
\tag{8}
\]

Dualizing (6) and rotating proves (3). Applying \(\operatorname{Hom}(-,\mathcal O_x[j])\) for \(j=0,1\), the two outside terms contribute only negative Ext groups. Transport through \(\Theta\) proves (4).

The [untwisted retained triangle](source-divided-hom.md#cancellation-and-point-cohomology) is

\[
\mathcal O_X[3]\longrightarrow G_0
\longrightarrow V_0[2]\longrightarrow\mathcal O_X[4],
\qquad V_0=p_*\omega_{\mathcal Z}.
\tag{9}
\]

On the smooth generic transposed fiber, \(\operatorname{rk}V_0=g\), while curve Riemann–Roch and \(H^0(D_x,\mathcal O_{D_x}(-H))=0\) give

\[
\operatorname{rk}V_H
=h^0(D_x,\omega_{D_x}(H))
=d+g-1.
\tag{10}
\]

Taking ranks in (3) and (9) proves (2).

There is also a direct numerical check that does not use (3). For every perfect complex \(G\) on a smooth threefold, \(\chi(G,\mathcal O_x)=\operatorname{rk}G\). At an ordinary point, \(\Theta(\mathcal O_x)=I_{D_x}\), so

\[
\begin{aligned}
\operatorname{rk}G_0
&=\chi(Y,I_{D_x})=b,\\
\operatorname{rk}G_H
&=\chi(Y,I_{D_x}(-H))
=-h+d+b.
\end{aligned}
\tag{11}
\]

This agrees with the full-support calculation and fixes the signs.

## An actual unbounded spherical pair

Fix one smooth strict projective Calabi–Yau \(Y\) and one ample \(H\), and let \(T=T_{\mathcal O_Y}\) be the spherical twist. These are actual autoequivalences by [Seidel–Thomas, *Braid group actions on derived categories of coherent sheaves*, Proposition 2.10 and Lemma 3.2](https://arxiv.org/pdf/math/0001043v2).

For \(n\ge0\), set

\[
A_n=T^{-n}(\mathcal O_Y),\qquad
B_n=T^{-n}(\mathcal O_Y(H)).
\tag{12}
\]

Both are spherical. Applying the same autoequivalence to both entries preserves their full derived Hom algebra, including all mutual Ext spaces. In particular

\[
\operatorname{RHom}(A_n,B_n)
\simeq R\Gamma(Y,\mathcal O_Y(H))
\simeq\mathbf C^h.
\tag{13}
\]

The twist triangle gives

\[
[T(F)]=[F]-\chi(\mathcal O_Y,F)[\mathcal O_Y].
\]

Since \(\chi(\mathcal O_Y,\mathcal O_Y)=0\), iteration of its inverse yields

\[
[B_n]=[\mathcal O_Y(H)]+nh[\mathcal O_Y],
\qquad
A_n\simeq\mathcal O_Y[2n].
\]

Consequently

\[
\boxed{\operatorname{rk}A_n=1,\qquad
\operatorname{rk}B_n=1+nh.}
\tag{14}
\]

The cohomological action of \(T\) on \(H^3(Y,\mathbf Q)\) is the identity. Indeed, its kernel is the cone of \(\mathcal O_{Y\times Y}\to\mathcal O_\Delta\). The first term induces zero on \(H^3\): integration of a degree-three class against the even Todd factors has no degree-six contribution on the source. The diagonal term induces the identity. Thus every iterate in (12) has the same third-cohomology action as well.

This proves that a bounded target, fixed sphericality, fixed mutual Ext data, and fixed \(H^3\) action do not control the rank gap by themselves.

**The sequence is not an eligible curve-ideal counterexample.** If \(T^{-n}\) were used as the inverse transform, its forward transform would send a point to a class

\[
[T^n(\mathcal O_y)]=[\mathcal O_y]-n[\mathcal O_Y].
\tag{15}
\]

For \(n\ge2\), its rank has absolute value \(n\), incompatible with a shifted rank-one ideal. For \(n=1\), it is a shifted point ideal, not an ideal with a curve defect. The sequence also does not satisfy the special incidence triangles merely because its pair is spherical. It therefore refutes only the proposed inference from those categorical and Hodge invariants, not a possible degree bound under all hypotheses of (1).

## What the third cohomology records

The ordinary curve embedding itself supplies no inclusion \(H^1(D_x)\hookrightarrow H^3(Y)\). Its codimension-two Gysin map has target \(H^5(Y)=0\).

For the actual regular codimension-two immersion \(i:\mathcal Z\hookrightarrow X\times Y\), put \(k=c_1(\omega_{\mathcal Z})\). Adjunction and Grothendieck–Riemann–Roch give

\[
\operatorname{ch}_2(I_{\mathcal Z})=-[\mathcal Z],
\qquad
\operatorname{ch}_3(I_{\mathcal Z})=\frac12i_*k.
\tag{16}
\]

In the Todd-corrected cohomological transform, the component acting from \(H^3(X)\) to \(H^3(Y)\) is therefore

\[
\alpha\longmapsto
\frac12e_*\bigl(p^*\alpha\cup k\bigr).
\tag{17}
\]

The pushforward here is equivalently the correspondence defined by \(i_*k\) in the smooth product. No Todd correction contributes to this codimension-three term because both canonical classes and \(\operatorname{ch}_1(I_{\mathcal Z})\) vanish. The conventions are those of [Căldăraru, *The Mukai pairing—II*, §2](https://people.math.wisc.edu/~caldararu/publications/Mukai2.pdf).

Thus the equivalence controls a mixed canonical correspondence. The genus is the different fiber integral \(\deg(k|_{D_x})=2g-2\). Formula (17) supplies no direct injection of the individual curve's first cohomology into the bounded third cohomology of \(Y\).

## The remaining numerical input

In a bounded polarized parameter frame, \(h\) ranges over a finite set. Formula (2) therefore reduces the ordinary degree bound to controlling the indicated rank difference for the actual incidence inverse images. Equivalently, by (10),

\[
d=1+\operatorname{rk}V_H-\operatorname{rk}V_0.
\tag{18}
\]

The extra incidence and relative-dualizing geometry in (3), (9), and (10) is precisely what the twist example does not retain. No bound for (18) has been obtained from it.

A uniform degree bound would already bound the genus of the general smooth integral \(D_x\), for example by the coarse plane-projection bound \(g\le(d-1)(d-2)/2\). There is no need for a separate genus bound after degree is controlled. Conversely, the existence of a Hilbert polynomial \(dm+1-g\) does not bound its coefficients.

No universal bounded partner, ideal-kernel presentation, or actual sequence of eligible high-degree families is supplied. The remaining question is a degree bound using the original curve incidence and full orthogonality, beyond the Hodge and spherical-pair data isolated here.
