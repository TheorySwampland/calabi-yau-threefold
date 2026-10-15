# The connection of a closed Veronese pencil

Date: 2026-10-16. Status: direct local derivation and explicit smooth counterexample. No global continuation or regularity theorem is asserted.

A smooth closed nondegenerate Veronese pencil has a canonical connection after choosing its complex coframe. Closure does not force that connection to be flat. The example below has nonzero connection curvature already on a complex surface; its product with a complex curve gives a threefold example with holomorphic common null direction. The known flat varying-period example remains in [the continuation note](quotient-null-continuation.md#a-full-support-countermodel). The distinct sufficient condition involving two holomorphic member foliations is proved in [the full-pencil note](quotient-null-full-pencil.md#two-holomorphic-kernel-foliations-give-a-flat-pullback).

## The connection equation

Let \(\alpha,\beta\) be smooth, pointwise independent \((1,0)\)-forms on a complex manifold of dimension at least two. Write
\[
T_{11}=i\alpha\wedge\bar\alpha,\qquad
T_{22}=i\beta\wedge\bar\beta,\qquad
T_{12}=i(\alpha\wedge\bar\beta+\beta\wedge\bar\alpha).
\tag{1}
\]
These span the pencil
\[
T_M=i\begin{pmatrix}\alpha&\beta\end{pmatrix}
 M\wedge\begin{pmatrix}\bar\alpha\\\bar\beta\end{pmatrix},
\qquad M\in\operatorname{Sym}_2(\mathbb R).
\tag{2}
\]

**Theorem.** The three forms in (1) are closed if and only if there are unique one-forms \(\eta,\zeta\), with \(\bar\eta=-\eta\) and \(\zeta\) of type \((1,0)\), such that
\[
d\alpha=\eta\wedge\alpha+\zeta\wedge\bar\alpha,
\qquad
d\beta=\eta\wedge\beta+\zeta\wedge\bar\beta.
\tag{3}
\]

**Proof.** First consider the closure of \(i\alpha\wedge\bar\alpha\). Its \((2,1)\) component is
\[
\partial\alpha\wedge\bar\alpha
-\alpha\wedge\partial\bar\alpha=0.
\tag{4}
\]
Wedging with \(\alpha\) gives \(\alpha\wedge\partial\alpha=0\), so \(\partial\alpha=r\wedge\alpha\) for a \((1,0)\)-form \(r\). Equation (4) then gives
\[
\partial\bar\alpha=-r\wedge\bar\alpha+\alpha\wedge u
\]
for a \((0,1)\)-form \(u\). Consequently
\[
d\alpha=\eta_1\wedge\alpha+\zeta_1\wedge\bar\alpha,
\qquad \eta_1=r-\bar r,\quad \zeta_1=-\bar u.
\tag{5}
\]
There is an analogous expression for \(d\beta\), with \(\eta_2,\zeta_2\). The ambiguity \(r\mapsto r+c\alpha\) changes the pair in (5) by
\[
\eta_1\mapsto\eta_1+c\alpha-\bar c\bar\alpha,
\qquad \zeta_1\mapsto\zeta_1-\bar c\alpha;
\tag{6}
\]
the corresponding ambiguity for the second pair uses \(\beta\).

Put \(\delta=\eta_1-\eta_2\), \(\chi=\zeta_1-\zeta_2\), and
\[
W=\alpha\wedge\bar\beta-\beta\wedge\bar\alpha.
\]
Closure of the cross term in (1) is exactly
\[
\delta\wedge W
+\chi\wedge\bar\alpha\wedge\bar\beta
-\bar\chi\wedge\alpha\wedge\beta=0.
\tag{7}
\]
Its \((1,2)\) component, compared in a coframe extending \((\alpha,\beta)\), says
\[
\delta^{0,1}=d_1\bar\alpha+d_2\bar\beta,
\qquad \chi=d_1\alpha+d_2\beta.
\tag{8}
\]
Indeed, a component of \(\delta^{0,1}\) outside their span produces a term containing that extra barred coframe element in (7), which cannot cancel. Since \(\delta\) is imaginary, its \((1,0)\) part is \(-\bar d_1\alpha-\bar d_2\beta\). Use (6) with \(c=\bar d_1\) for the first pair and \(c=-\bar d_2\) for the second. The resulting \(\eta\)'s coincide, and so do the \(\zeta\)'s. This proves existence in (3).

For uniqueness, the difference of two solutions has \((2,0)\) equations
\[
\delta\eta^{1,0}\wedge\alpha
=\delta\eta^{1,0}\wedge\beta=0.
\]
Independence implies \(\delta\eta^{1,0}=0\); its imaginary reality condition gives \(\delta\eta=0\). Then \(\delta\zeta\wedge\bar\alpha=0\), with \(\delta\zeta\) of type \((1,0)\), gives \(\delta\zeta=0\). Conversely, substituting (3) directly into the derivatives of (1) gives zero. \(\square\)

Under a common phase change \((\alpha,\beta)\mapsto e^{i\theta}(\alpha,\beta)\), the connection transforms by
\[
\eta\mapsto\eta+i\,d\theta,
\qquad \zeta\mapsto e^{2i\theta}\zeta.
\tag{9}
\]

## The flatness criterion

Define
\[
\mathcal B=
\begin{pmatrix}\eta&\zeta\\\bar\zeta&-\eta\end{pmatrix},
\qquad
F=d\eta-\zeta\wedge\bar\zeta,
\qquad
G=d\zeta-2\eta\wedge\zeta.
\tag{10}
\]
Thus
\[
d\mathcal B-\mathcal B\wedge\mathcal B
=\begin{pmatrix}F&G\\\bar G&-F\end{pmatrix}.
\tag{11}
\]

**Proposition.** A common phase makes \(\alpha,\beta\) closed holomorphic one-forms locally if and only if \(\zeta=0\).

**Proof.** Necessity follows from uniqueness and (9). If \(\zeta=0\), applying \(d^2=0\) to (3) gives
\[
d\eta\wedge\alpha=d\eta\wedge\beta=0.
\]
The intersection of these two wedge kernels in degree two is the line spanned by \(\alpha\wedge\beta\). Hence \(d\eta=f\alpha\wedge\beta\). The condition \(\overline{d\eta}=-d\eta\) forces \(f=0\), because the right-hand side has type \((2,0)\). Locally write \(\eta=i\,d\theta\); then \(e^{-i\theta}\alpha,e^{-i\theta}\beta\) are closed. A closed \((1,0)\)-form is holomorphic. \(\square\)

Flatness of the full connection is weaker than this phase condition, but it too is an additional hypothesis.

**Proposition.** The equations \(F=G=0\) hold if and only if locally there are smooth complex-valued functions \(a_1,a_2\), whose joint differential has real rank four, a real function \(\theta\), and a holomorphic function \(\lambda\), with \(|\lambda|<1\), such that
\[
\alpha=\frac{e^{i\theta}(da_1+\lambda\,d\bar a_1)}
 {\sqrt{1-|\lambda|^2}},
\qquad
\beta=\frac{e^{i\theta}(da_2+\lambda\,d\bar a_2)}
 {\sqrt{1-|\lambda|^2}}.
\tag{12}
\]
The forms in this statement are already assumed to have type \((1,0)\).

**Proof.** The matrix \(\mathcal B\) is an \(\mathfrak{su}(1,1)\)-valued real one-form. If (11) vanishes, integrate
\[
dS=\mathcal B S,
\qquad
S=\begin{pmatrix}u&v\\\bar v&\bar u\end{pmatrix}
\in SU(1,1),
\qquad |u|^2-|v|^2=1.
\tag{13}
\]
For each of the columns \((\alpha,\bar\alpha)^{\mathsf T}\) and \((\beta,\bar\beta)^{\mathsf T}\), multiplication by \(S^{-1}\) gives a closed column. Local integration therefore gives
\[
\alpha=u\,da_1+v\,d\bar a_1,
\qquad \beta=u\,da_2+v\,d\bar a_2.
\]
Their real rank is four because the original coframe has that rank and \(S\) is invertible. Put \(\lambda=v/u\). The upper-right entry of \(dS\,S^{-1}=\mathcal B\) is
\[
\zeta=u\,dv-v\,du=u^2d\lambda.
\tag{14}
\]
Since \(\zeta\) has type \((1,0)\), \(\lambda\) is holomorphic. Writing \(u=e^{i\theta}/\sqrt{1-|\lambda|^2}\) proves (12). Conversely, the matrix \(S\) determined by (12) gives the connection \(dS\,S^{-1}\), which is flat. Its off-diagonal entry has type \((1,0)\) by (14), so uniqueness identifies it with (10). \(\square\)

## A nonflat surface example

Take real coordinates \((x,y,z,t)\), with \(z>0\), and set
\[
H=dt+x\,dy,\qquad
p=y+ix,\qquad q=t+\frac i2(z^2-x^2).
\tag{15}
\]
The pair \((p,q)\) defines complex coordinates: the inverse is
\[
x=\operatorname{Im}p,\quad y=\operatorname{Re}p,
\quad t=\operatorname{Re}q,
\quad z=\sqrt{x^2+2\operatorname{Im}q}.
\]
Define independent \((1,0)\)-forms by
\[
\begin{aligned}
\alpha&=\frac{dq+(x+z)\,dp}{\sqrt z}
       =\frac{H+z\,dy}{\sqrt z}+i\sqrt z\,(dx+dz),\\
\beta&=\frac{i[dq+(x-z)\,dp]}{\sqrt z}
       =\sqrt z\,(dx-dz)+\frac{i(H-z\,dy)}{\sqrt z}.
\end{aligned}
\tag{16}
\]
Their independence follows directly from
\[
\alpha\wedge\beta=2i\,dp\wedge dq.
\tag{17}
\]

Put
\[
\begin{aligned}
\Omega_1&=H\wedge dx+z\,dy\wedge dz,\\
\Omega_2&=H\wedge dy+z\,dz\wedge dx,\\
\Omega_3&=H\wedge dz-z\,dx\wedge dy.
\end{aligned}
\tag{18}
\]
Since \(dH=dx\wedge dy\), their derivatives are
\[
\begin{aligned}
d\Omega_1&=(dx\wedge dy)\wedge dx+dz\wedge dy\wedge dz=0,\\
d\Omega_2&=(dx\wedge dy)\wedge dy+dz\wedge dz\wedge dx=0,\\
d\Omega_3&=dx\wedge dy\wedge dz-dz\wedge dx\wedge dy=0.
\end{aligned}
\tag{19}
\]
Expanding (16) gives
\[
\begin{aligned}
i\alpha\wedge\bar\alpha&=2(\Omega_1+\Omega_3),\\
i\beta\wedge\bar\beta&=2(\Omega_3-\Omega_1),\\
i(\alpha\wedge\bar\beta+\beta\wedge\bar\alpha)&=-4\Omega_2.
\end{aligned}
\tag{20}
\]
Thus every member of the pencil is closed, and its future rank-one members are positive rank-one forms.

The connection in (3) is
\[
\eta=-\frac{iH}{2z^2},\qquad
\zeta=\frac{dx-i\,dy}{2z}=-\frac{i\,dp}{2z}.
\tag{21}
\]
For example, direct differentiation of (16) gives
\[
\begin{aligned}
d\alpha&=\frac{H\wedge dz}{2z^{3/2}}
 +\frac{dx\wedge dy}{\sqrt z}
 +\frac{dz\wedge dy+i\,dz\wedge dx}{2\sqrt z},\\
d\beta&=\frac{iH\wedge dz}{2z^{3/2}}
 +\frac{i\,dx\wedge dy}{\sqrt z}
 +\frac{dz\wedge dx-i\,dz\wedge dy}{2\sqrt z}.
\end{aligned}
\tag{22}
\]
These are precisely \(\eta\wedge\alpha+\zeta\wedge\bar\alpha\) and \(\eta\wedge\beta+\zeta\wedge\bar\beta\).

To calculate the curvature, first note
\[
d\eta=-\frac{iH\wedge dz}{z^3}
       -\frac{i\,dx\wedge dy}{2z^2},
\qquad
\zeta\wedge\bar\zeta=\frac{i\,dx\wedge dy}{2z^2}.
\]
Hence
\[
F=-\frac{i(H\wedge dz+z\,dx\wedge dy)}{z^3}.
\tag{23}
\]
Also,
\[
G=\frac{(dx-i\,dy)\wedge dz}{2z^2}
  +\frac{iH\wedge(dx-i\,dy)}{2z^3}.
\tag{24}
\]
Using (16)–(17), these become
\[
\boxed{
F=\frac{i}{4z^3}
 (\alpha\wedge\bar\beta-\beta\wedge\bar\alpha),
\qquad
G=\frac{i}{4z^3}\alpha\wedge\beta.}
\tag{25}
\]
In particular, the connection is not flat. This excludes both the common-phase closed coframe and the flat normal form (12).

The example even has a positive Ricci-flat Kähler form
\[
P=i\alpha\wedge\bar\alpha+i\beta\wedge\bar\beta.
\]
Indeed, (17) gives
\[
P^2=8(i\,dp\wedge d\bar p)\wedge(i\,dq\wedge d\bar q).
\]
Thus its Hermitian coefficient matrix in \((p,q)\) has constant determinant \(4\), and its Ricci form \(-i\partial\bar\partial\log\det P\) vanishes. This is a local calculation on an open surface.

Finally, pull the pencil back to the product with a complex disk. It has rank two, and its common null direction is the holomorphic tangent line of the disk factor. Therefore a holomorphic common null foliation does not force the full pencil to admit a flat Betti structure. This is compatible with the stronger hypothesis of [two holomorphic member kernel foliations](quotient-null-full-pencil.md#two-holomorphic-kernel-foliations-give-a-flat-pullback), which does force a flat pullback.
