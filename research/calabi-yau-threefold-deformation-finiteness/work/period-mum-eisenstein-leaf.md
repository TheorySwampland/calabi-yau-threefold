# An Eisenstein model for the actual terminal MUM leaf

Date: 2026-10-16. This constructs polarized horizontal CY-type period maps with the exact three-conifold monodromy of the [actual null-radical braid](period-null-radical-braid.md), all three original conifold cusps left infinite, and an arbitrarily long finite collar at the fourth boundary. On compact subsets the normalized maps converge to the prescribed elliptic middle factor and a constant outer plane. Thus the three original cusps do not, by themselves, improve the MUM contraction to an exponential estimate. This is a model for the terminal leaf and its collar; it does not glue the indefinite attachment, the distinguished \(Q\)-root, or the full constant-side representation.

## Exact representation and quotient

Use the split basis \((p,r,w,d)\) and put
\[
k=r+d,\qquad e=d,\qquad f=p-w,\qquad \ell=-p.
\]
The ordered basis \((k,e,f,\ell)\) is integral symplectic, with
\[
Q(k,\ell)=Q(e,f)=1.
\]
Write a vector as \((z,\xi,u)\), where \(\xi\in E=\langle e,f\rangle\), so
\[
Q((z,\xi,u),(z',\xi',u'))
=zu'-uz'+\omega(\xi,\xi').
\tag{1}
\]
Here \(\omega\) is the standard symplectic form on \(E\).

The actual three vanishing vectors are
\[
d=e,\qquad
t=-3k+5e-3f,\qquad
t+r=-2k+4e-3f.
\tag{2}
\]
Let \(M_0,M_1,M_2\) be their positive unit transvections, \(C=M_0M_1M_2\), and \(M_\infty=C^{-1}\). These matrices fix \(k\), and
\[
(C-I)^3=9N_k,\qquad
(M_\infty-I)^3=-9N_k.
\tag{3}
\]
Their quotient on \(k^\perp/\mathbf Rk\) has the four positive peripheral matrices
\[
A_0=\tau_{(1,0)},\quad
A_1=\tau_{(5,-3)},\quad
A_2=\tau_{(4,-3)},\quad
A_\infty=\tau_{3(1,-1)}.
\tag{4}
\]
In particular the first three cusp widths are one and the fourth is nine.

The real matrix
\[
K=\begin{pmatrix}3&5\\0&1\end{pmatrix}
\]
conjugates (4) to
\[
\begin{pmatrix}1&3\\0&1\end{pmatrix},\quad
\begin{pmatrix}1&0\\-3&1\end{pmatrix},\quad
\begin{pmatrix}-2&3\\-3&4\end{pmatrix},\quad
\begin{pmatrix}-5&12\\-3&7\end{pmatrix}.
\tag{5}
\]
This is the level-three elliptic tuple already identified in the [triple-leaf construction](period-constant-zero-outer.md#triple-leaf). Thus the quotient group is
\[
G=\{A\in\operatorname{SL}_2(\mathbf Z):
A_{21}\equiv0\pmod9,\ A_{11}\equiv A_{22}\equiv1\pmod3\},
\]
and is conjugate to \(\Gamma(3)\). In particular
\[
Y=G\backslash\mathbf H
\]
is a sphere with four regular cusps. Its compactification is \(X=\mathbf P^1\); write \(D\) for the four-cusp divisor. The three loops in (2) freely generate \(\pi_1(Y)\).

Every symplectic matrix fixing \(k\) has a unique form
\[
M(z,\xi,u)
=\bigl(z+\omega(b,A\xi)+cu,\ A\xi+bu,\ u\bigr),
\tag{6}
\]
with \(A\in\operatorname{Sp}(E)\), \(b\in E\), and \(c\in\mathbf R\). The exact representation therefore gives a real affine cocycle \(b_\gamma\). For each of the first three peripheral loops it lies in \((A_i-I)E\). Indeed, a real parabolic change of frame sends the vector \(a_i k+v_i\) in (2) to \(v_i\), and changes its monodromy to \(\operatorname{diag}(1,A_i,1)\).

At the fourth cusp that affine class has a nonzero residue. The [extension calculation](period-null-extension-contraction.md) gives its value and the identity
\[
(M_\infty-I)^3=-\mu\delta^2N_k,\qquad \mu=9,\quad\delta=1.
\tag{7}
\]
The construction below matches this exact cocycle, not only the semisimplified character.

## A holomorphic form with the required periods

Let \(\mathcal L\) be the Hodge line of the uniformizing elliptic variation on \(Y\). The Kodaira–Spencer isomorphism is
\[
\mathcal L^2\simeq K_X(D)\simeq\mathcal O(2),
\]
so \(\mathcal L\simeq\mathcal O(1)\). A weight-three modular form is a section of
\[
\mathcal L^3\simeq\mathcal O(3).
\]
Consequently
\[
\dim M_3(G)=4,\qquad
S_3(G)=H^0(\mathcal O(3)(-D))=0.
\tag{8}
\]
Evaluation of a section of \(\mathcal O(3)\) at the four distinct cusps is an isomorphism.

For \(f\in M_3(G)\), the vector-valued differential
\[
d\xi=f(\tau)\binom{\tau}{1}\,d\tau
\tag{9}
\]
is \(G\)-equivariant for the standard rank-two representation. Its primitive on \(\mathbf H\) has an affine period cocycle. At a cusp whose monodromy is \(T^h\), if the constant term of \(f\) is \(a\), the leading primitive is
\[
a\binom{\tau^2/2}{\tau},
\]
and its period, modulo \((T^h-I)E_{\mathbf C}\), is represented by
\[
a\binom{h^2/2}{h}.
\tag{10}
\]
Thus the map from the four constant terms to the four local affine cohomology classes is invertible.

For completeness, these local classes determine the global class here. The irreducible rank-two local system has
\[
\dim H^1(Y,E)=4,\qquad H^1_{\mathrm{par}}(Y,E)=0.
\]
The first identity follows from the free group on three generators; the second follows from the parabolic index
\[
(4-2)\cdot2-\sum_{i=0,1,2,\infty}\dim\ker(A_i-I)
=4-4=0.
\]
The restriction map to the four one-dimensional local cohomology groups is therefore an isomorphism. This also follows from the full Eichler–Shimura isomorphism \(M_3(G)\oplus\overline{S_3(G)}\simeq H^1(G,E_{\mathbf C})\); a reference stating that form, including Eisenstein classes, is [Sahu, *Rationality of the periods of Eisenstein series*, equation (1.2)](https://arxiv.org/html/2410.20385v2).

Choose \(f\) so that the local classes of (9) equal those of the actual real cocycle \(b_\gamma\). Then translate its primitive by one constant vector in \(E_{\mathbf C}\) to obtain
\[
\boxed{\xi(\gamma\tau)=A_\gamma\xi(\tau)+b_\gamma.}
\tag{11}
\]
All affine periods in (11) are exactly the prescribed real periods, although \(\xi\) itself is complex-valued.

The first three local classes vanish and the fourth does not. Therefore \(f\) vanishes at the first three cusps and has a nonzero constant term at the fourth. Its degree is three, so these are simple zeros and
\[
f(\tau)\ne0\qquad(\tau\in\mathbf H).
\tag{12}
\]
This is the relevant degree count: three cusp zeros exhaust degree three; they do not force the form to vanish.

## The central period is forced at the three genuine cusps

Choose a holomorphic primitive \(z\) on \(\mathbf H\) satisfying
\[
dz=\omega(\xi,d\xi).
\tag{13}
\]
Equations (11) and (13) give
\[
z(\gamma\tau)
=z(\tau)+\omega(b_\gamma,A_\gamma\xi(\tau))+c_\gamma
\tag{14}
\]
for some constants \(c_\gamma\in\mathbf C\). At this stage their reality must be proved; it is not imposed by fiat.

Fix one of the first three cusps. Make a real parabolic change of frame which removes its affine translation and makes its actual monodromy \(\operatorname{diag}(1,A_i,1)\). In that frame the modular form is cuspidal at this cusp. Equation (9) decays exponentially times a polynomial in the local upper-half-plane coordinate. Hence \(\xi\) has a finite limit there, and (13) gives a finite limit for \(z\) as well. In the local affine splitting, (14) becomes
\[
z(\tau+h)-z(\tau)=c_i.
\]
Letting the imaginary part tend to infinity proves \(c_i=0\).

Undo the real change of frame. The constants in (14) for these three loops are therefore precisely the real constants of the original three transvections. Equivalently, for fixed \(A_i\) and \(b_i\), the actual lift and the constructed lift differ by a central shear; the zero central period in the local splitting makes that shear trivial.

Since these three peripheral loops freely generate \(\pi_1(Y)\), their equality proves
\[
\boxed{\text{The full monodromy in (11), (14) is exactly }(M_0,M_1,M_2).}
\tag{15}
\]
In particular all central periods are real, and the fourth monodromy is exactly \(C^{-1}\). No separate assumption on an Eisenstein central period is needed.

## Polarization on every finite terminal truncation

For a positive real constant \(R\), set
\[
\Omega_R(\tau)=\bigl(z(\tau)-iR,\ \xi(\tau),\ 1\bigr).
\tag{16}
\]
The addition of \(-iRk\) preserves equivariance because all monodromies fix \(k\). Equations (1) and (13) give
\[
Q(\Omega_R,d\Omega_R)=0.
\]
Define
\[
F_R^3=\mathbf C\Omega_R,\qquad
F_R^2=\langle\Omega_R,\partial_\tau\Omega_R\rangle,\qquad
F_R^1=(F_R^3)^\perp.
\tag{17}
\]
The derivative is nonzero by (12), and the constant last coordinate of \(\Omega_R\) makes the two generators in (17) independent. The contact identity makes \(F_R^2\) isotropic and also implies Griffiths transversality for the full flag.

Use the convention in which the top Hodge line has positive form \(iQ(v,\bar v)\) and the middle line has negative form. Put
\[
h_R=iQ(\Omega_R,\overline{\Omega_R}).
\]
Then
\[
h_R
=2R-2\operatorname{Im}z+i\omega(\xi,\bar\xi)
=2R+h_0.
\tag{18}
\]
The function \(h_0\) descends to \(Y\), because the monodromy in (15) is real symplectic. It has finite limits at all three original cusps, as shown in the preceding section.

Remove only a sufficiently deep open horodisk at the fourth cusp, and denote the resulting surface by \(Y_L\). Its terminal collar has conformal modulus tending to infinity with \(L\); the other three cusps remain complete. The function \(h_0\) is bounded below on \(Y_L\). Choose
\[
2R>-\inf_{Y_L}h_0.
\tag{19}
\]
Thus \(h_R>0\) everywhere on \(Y_L\).

Meanwhile, writing \(\tau=x+iy\), equation (9) gives
\[
iQ(\partial_\tau\Omega_R,
       \overline{\partial_\tau\Omega_R})
=i\omega(\xi',\overline{\xi'})
=-2y\,|f(\tau)|^2<0.
\tag{20}
\]
The Hermitian Gram determinant of the two generators of \(F_R^2\) is
\[
h_R\bigl(-2y|f|^2\bigr)
-\left|iQ(\Omega_R,\overline{\partial_\tau\Omega_R})\right|^2<0.
\tag{21}
\]
Equations (18)–(21) prove the required Hodge–Riemann signs and opposite filtration. Therefore (17) is an actual polarized horizontal period map of Hodge numbers \((1,1,1,1)\) on \(Y_L\), with the exact monodromy (15). The three conifold ends are genuine infinite cusps, not finite boundary segments substituted for them.

## Cubic scale and the zero-outer component limit

At the terminal cusp, \(f\) has a nonzero constant term. In a real cusp coordinate of width \(h\), write that term as \(a\). The affine residue in (10) is real, so \(a\) is real. Up to lower polynomial terms and exponentially small corrections,
\[
\xi(\tau)=a\binom{\tau^2/2}{\tau}+O(\tau),
\qquad
z(\tau)=-\frac{a^2}{6}\tau^3+O(\tau^2).
\tag{22}
\]
On a fundamental strip, substitution in (18) gives \(h_0=-4a^2y^3/3+O(y^2)\). Thus \(R\) in (19) can be chosen with
\[
R=O(1+L^3).
\tag{23}
\]
The terminal collar can be arbitrarily long while this normalizing constant grows only cubically. Conversely, the negative leading term in (22) makes the top metric eventually negative for every fixed \(R\) at the complete fourth cusp. The construction therefore gives finite truncations, not a polarized variation on the complete four-punctured curve.

Let
\[
g_R=\operatorname{diag}(R^{-1/2},I_E,R^{1/2})
\]
in the ordered decomposition \((k,E,\ell)\). On compact subsets of \(Y\),
\[
R^{-1/2}g_R\Omega_R
=\left(-i+\frac zR,\ \frac{\xi}{\sqrt R},\ 1\right)
\longrightarrow(-i,0,1),
\]
while
\[
g_R\partial_\tau\Omega_R
=\left(\frac{z'}{\sqrt R},\xi',0\right)
\longrightarrow(0,\xi',0).
\tag{24}
\]
Thus the limiting top line is constant and polarized, and the middle line is exactly the uniformizing elliptic period line. The exact representation contracts to its semisimplification in these normalized frames. Its cubic extension scales as
\[
\bigl(g_R(M_\infty-I)g_R^{-1}\bigr)^3
=-\frac9R N_k.
\tag{25}
\]
Taking \(R\) comparable to \(L^3\) yields polynomial, not exponential, decay.

The model consequently resolves a specific local question: three genuine conifold cusps, the fixed elliptic middle constituent, exact integral peripheral monodromy, and CY horizontality do permit arbitrarily long terminal regular MUM collars. It does not provide compatible period maps on the adjacent attachment component or on the full constant side. Any exclusion of that remaining tree must use such additional compatibility.

The complementary [explicit finite-annulus model](period-mum-finite-collar-model.md) gives closed formulas for the same polynomial mechanism and its two endpoint limits. The [new algebraic certificate](period-mum-eisenstein-leaf.py) checks the exact matrices, quotient conjugacy, contact primitive, affine cusp periods, cubic metric term, and normalization identity (25). The holomorphic existence and central-period matching are proved in the text above; the certificate does not substitute for those arguments.

~~~sh
uv run --with sympy python research/calabi-yau-threefold-deformation-finiteness/work/period-mum-eisenstein-leaf.py
~~~
