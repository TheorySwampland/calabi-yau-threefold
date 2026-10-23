# A1 discriminant and the negative-weight local term

Date: 2026-10-23.

Status: proved calculation in the smooth conic-bundle case specified below. The conclusion concerns the local deformation sheaf; lifting its sections to global deformations remains a separate problem.

## Statement

Let $f:X\to Y$ be a primitive type-III contraction from a smooth projective Calabi–Yau threefold, with $\omega_Y\simeq\mathcal O_Y$. Suppose that its exceptional divisor $E$ is smooth and normal, its image $\Gamma$ is a smooth connected curve, and $p=f|_E:E\to\Gamma$ is a conic bundle with smooth general fibre. Work in the local hypersurface presentation in which $f$ is the blowup of the reduced curve $\Gamma$. Write

\[
i:\Gamma\hookrightarrow Y,
\qquad
\Delta=\sum_{j=1}^{N}p_j
\]

for the reduced discriminant divisor of the conic bundle. Smoothness of $E$ implies that each singular fibre is a transverse pair of lines and that its discriminant zero is simple, as verified below. The transverse singularity of $Y$ is $A_1$ away from $\Delta$.

Put

\[
\mathcal T_Y^1=\mathcal Ext_Y^1(\Omega_Y^1,\mathcal O_Y),
\]

and let $\mathcal T\subset\mathcal T_Y^1$ be its maximal subsheaf with zero-dimensional support. Then

\[
\boxed{
0\longrightarrow\mathcal T
\longrightarrow\mathcal T_Y^1
\longrightarrow i_*\bigl(K_\Gamma^{\otimes2}(\Delta)\bigr)
\longrightarrow0,
\qquad
\operatorname{length}(\mathcal T)=N.
}
\tag{1}
\]

There is one length-one torsion stalk at each $p_j$. The quotient in (1) is a line bundle on the reduced curve. The whole sheaf $\mathcal T_Y^1$ need not be an $\mathcal O_\Gamma$-module.

The geometric inputs are recorded in [Gross, *Primitive Calabi–Yau Threefolds*, Theorem 1.1, printed p. 5](https://arxiv.org/pdf/alg-geom/9512002#page=5), for the smooth centre and conic-bundle description. The local hypersurface embedding and reduced-centre blowup used here are explicit in the [proof of Theorem 1.4(b), printed p. 8](https://arxiv.org/pdf/alg-geom/9512002#page=8). That theorem is stated for a rational centre and a general source; the calculation below uses only the displayed local presentation, smoothness of $E$ and $\Gamma$, and the trivial dualizing bundle, rather than those additional global assumptions. It therefore also applies whenever this presentation is supplied directly.

## Local model

Locally along $\Gamma$, choose coordinates $(x,y,z,t)$ in a smooth fourfold with $\Gamma=\{x=y=z=0\}$, and write $Y=\{F=0\}$. Since $Y$ is singular along $\Gamma$,

\[
F\in(x,y,z)^2.
\]

The initial quadratic form of $F$ in $(x,y,z)$ cuts out the exceptional conic in the blowup. A double-line fibre would have rank-one quadratic form. After choosing a local trivialization, such a form at $t=0$ is $x^2$. Along the projective line $x=0$, all derivatives in the fibre directions vanish; the derivative in $t$ is a binary quadratic form and has a zero over $\mathbf C$. At that point the total conic surface is singular. Thus a smooth $E$ has no double-line fibre.

At a singular fibre, the quadratic form consequently has rank two. The convergent Morse lemma with parameter splits off its two nondegenerate variables. Because the critical section contains $\Gamma$, this change of variables preserves $\Gamma$ and gives

\[
F=xy+z^2b(z,t).
\]

The exceptional conic family has equation $xy+z^2b(0,t)=0$ in $\mathbf P^2\times\Gamma$. At its node, in the chart $z\ne0$, the equation is $XY+b(0,t)=0$. Smoothness of $E$ implies $b_t(0,0)\ne0$. Hence $t'=-b(z,t)$ is an analytic coordinate, and the exact local equation becomes

\[
\boxed{Y=\{xy-tz^2=0\}.}
\tag{2}
\]

In particular, the determinant of the quadratic form has a simple zero at this point. At a smooth conic fibre, the same parameterized Morse argument gives the uniform $A_1$ product equation.

The Jacobian quotient for (2) is

\[
\mathcal T_{Y,p_j}^1
\simeq
\frac{\mathbf C\{x,y,z,t\}}{(F,F_x,F_y,F_z,F_t)}
\simeq
\frac{\mathbf C\{t,z\}}{(tz,z^2)}.
\tag{3}
\]

Its maximal zero-dimensional submodule is $\mathbf C\cdot z$, annihilated by the maximal ideal. The quotient is $\mathbf C\{t\}$. Moreover,

\[
I_\Gamma\mathcal T_{Y,p_j}^1=\mathbf C\cdot z,
\qquad
I_\Gamma^2\mathcal T_{Y,p_j}^1=0.
\tag{4}
\]

Thus multiplication by a normal coordinate sends the free generator to the nonzero torsion generator. Away from $\Delta$, the local $A_1$ Jacobian quotient is already a free rank-one module on $\Gamma$. This proves the asserted torsion support and length, and shows that

\[
\mathcal T_Y^1/\mathcal T
\simeq\mathcal T_Y^1\otimes\mathcal O_\Gamma.
\tag{5}
\]

## Intrinsic gluing

Let

\[
\mathcal V=I_\Gamma/I_\Gamma^2,
\qquad
\mathcal R=\ker\bigl(\operatorname{Sym}^2\mathcal V
\longrightarrow I_\Gamma^2/I_\Gamma^3\bigr).
\]

Here $\mathcal V$ is a rank-three vector bundle and $\mathcal R$ is the line of initial quadratic relations. These bundles are intrinsic; a global smooth ambient fourfold is unnecessary. In a local hypersurface embedding, $\mathcal V$ is the conormal bundle of $\Gamma$ in the ambient space, and $\mathcal R$ is the restriction of the hypersurface equation line. Adjunction and $\omega_Y\simeq\mathcal O_Y$ give

\[
\mathcal R\simeq K_\Gamma\otimes\det\mathcal V.
\tag{6}
\]

The local hypersurface deformation presentation, restricted to $\Gamma$, gives

\[
\mathcal T_Y^1\otimes\mathcal O_\Gamma
\simeq\mathcal R^{-1}.
\tag{7}
\]

Indeed, all first derivatives of the equation vanish on $\Gamma$, so the restricted Jacobian map is zero; changing the defining equation transforms the remaining generator by the dual equation line.

The quadratic form is a section of

\[
\operatorname{Sym}^2\mathcal V\otimes\mathcal R^{-1}.
\]

Its determinant is therefore a section of

\[
(\det\mathcal V)^2\otimes\mathcal R^{-3}
\simeq\mathcal R^{-1}\otimes K_\Gamma^{-2}.
\tag{8}
\]

Its zero divisor is precisely $\Delta$, with multiplicity one by (2). Consequently

\[
\boxed{\mathcal R^{-1}\simeq K_\Gamma^{\otimes2}(\Delta).}
\tag{9}
\]

Equations (3), (5), (7), and (9) prove (1). In particular, the discriminant contributes $+\Delta$ to the free quotient, with neither a minus sign nor a factor of two.

This agrees with the $A_1$ specialization (their $N=2$) of [Anderson–Heckman–Katz, *T-branes and geometry*, §4.4, equations (4.41), (4.46), and (4.47)](https://vtechworks.lib.vt.edu/server/api/core/bitstreams/9cb4d2fa-1629-4c58-876a-9edf32428560/content#page=22): their local equation $xy=z^3+wz^2$ becomes (2) after setting $t=w+z$, and their torsion-free quotient is $K_\Gamma^{\otimes2}(\Delta)$.

## Twisted cohomology

Let $A$ be an ample Cartier divisor on $Y$, let $A_\Gamma=A|_\Gamma$, and put

\[
a=\deg A_\Gamma>0,
\qquad
g=g(\Gamma).
\]

For every integer $m$, tensoring (1) by $\mathcal O_Y(-mA)$ gives

\[
0\longrightarrow\mathcal T(-mA)
\longrightarrow\mathcal T_Y^1(-mA)
\longrightarrow i_*\bigl(K_\Gamma^{\otimes2}(\Delta)\otimes A_\Gamma^{-m}\bigr)
\longrightarrow0.
\tag{10}
\]

An invertible twist preserves the length of a zero-dimensional sheaf. Hence

\[
h^0\bigl(\mathcal T(-mA)\bigr)=N,
\qquad
H^1\bigl(\mathcal T(-mA)\bigr)=0.
\]

The long exact sequence proves, for every integer $m$,

\[
\boxed{
h^0\bigl(Y,\mathcal T_Y^1(-mA)\bigr)
=N+h^0\bigl(\Gamma,K_\Gamma^{\otimes2}(\Delta)\otimes A_\Gamma^{-m}\bigr),
}
\tag{11}
\]

\[
\boxed{
H^1\bigl(Y,\mathcal T_Y^1(-mA)\bigr)
\simeq H^1\bigl(\Gamma,K_\Gamma^{\otimes2}(\Delta)\otimes A_\Gamma^{-m}\bigr).
}
\tag{12}
\]

The line bundle in these formulas has degree

\[
4g-4+N-ma.
\tag{13}
\]

Therefore, whenever $ma>4g-4+N$,

\[
\boxed{h^0\bigl(Y,\mathcal T_Y^1(-mA)\bigr)=N.}
\tag{14}
\]

Thus the eventual local deformation dimension is the discriminant degree. It vanishes eventually exactly when $\Delta=0$ in this restricted setting.

For $\Gamma\simeq\mathbf P^1$ and $N=1$, the quotient is $\mathcal O_{\mathbf P^1}(-3)$. At $m=0$, formulas (11)–(12) give $h^0(\mathcal T_Y^1)=1$ and $h^1(\mathcal T_Y^1)=2$, agreeing with the earlier [degree-seven type-III calculation](degree-seven-type-iii-obstruction.md) and its [local-model proof](rational-conic-one-fibre-local-model.md).

## Numerical check

For completeness, put $H=f^*A$ and $r=\chi(X,\mathcal O_X(H))$. Since $H$ is nef and big, Kawamata–Viehweg vanishing also gives $r=h^0(X,H)$. Contracting one $(-1)$-component of each of the $N$ nodal conic fibres turns $E$ into a smooth ruled surface over $\Gamma$. Consequently

\[
E^3=K_E^2=8(1-g)-N,
\qquad
e(E)=4(1-g)+N.
\]

Adjunction and the tangent sequence of $E\subset X$ yield

\[
c_2(X)\cdot E=e(E)-K_E^2=4(g-1)+2N.
\]

Moreover, $H^2E=0$ and $HE^2=-2a$. Threefold Riemann–Roch therefore gives

\[
\boxed{
\begin{aligned}
\chi(X,\mathcal O_X(H-E))
&=r-a-\frac{E^3}{6}-\frac{c_2(X)\cdot E}{12}
=r-a+g-1,\\
\chi(X,\mathcal O_X(H+E))
&=r-a+\frac{E^3}{6}+\frac{c_2(X)\cdot E}{12}
=r-a+1-g.
\end{aligned}
}
\]

The discriminant degree cancels from both expressions. Thus these two Euler-characteristic identities also do not supply the missing estimate on $N$.

## Scope of the negative-weight conclusion

The discriminant affects two different terms. Its length gives persistent sections of $\mathcal T(-mA)$ for every $m$, and its divisor increases the degree of the torsion-free quotient by $N$. Removing zero-dimensional torsion therefore does not recover the uniform-curve line $K_\Gamma^{\otimes2}$ when $\Delta\ne0$.

For $H=f^*A$, a general surface section avoids the finitely many discriminant points. The generic $A_1$ charge inequality used in the [exceptional-curve rank calculation](minimum-selector-exceptional-curve-rank.md),

\[
\frac32a\le c_2(X)\cdot H,
\]

contains no discriminant degree. Consequently generic ADE rank and this charge inequality, even accompanied by a genus bound, do not by themselves bound (13). An additional estimate involving $\Delta$ would be required. This identifies a missing numerical input; it does not assert the existence of actual minimum-selector examples with arbitrarily large $N$ and fixed other invariants.

Finally, (11) computes local deformation sections, not global deformations of $Y$ or negative-weight deformations of its section-ring cone. The local-to-global sequence includes

\[
0\longrightarrow H^1(Y,T_Y(-mA))
\longrightarrow\operatorname{Ext}_Y^1(\Omega_Y^1,\mathcal O_Y(-mA))
\longrightarrow H^0(Y,\mathcal T_Y^1(-mA))
\xrightarrow{\delta_m} H^2(Y,T_Y(-mA)).
\tag{15}
\]

Only $\ker\delta_m$ lifts. In particular, a known vanishing of $H^1(Y,T_Y(-mA))$ does not make the third arrow surjective. A comparison with the cone deformation module must also be supplied before any conclusion about its negative weights. The persistent dimension $N$ in (14) is therefore not a lower bound for global cone $T^1$.

The subsequent [weighted quadratic-obstruction calculation](a1-weighted-torsion-quadratic-obstruction.md) addresses what happens after a local torsion direction actually lifts. When $\Gamma\simeq\mathbf P^1$ and the discriminant is simple, a weight-$-m$ torsion vector $(\tau_j)$ has free primary obstruction represented by the principal parts $\tau_j^2/(4t_j)$ in $H^1(K_\Gamma^{\otimes2}(\Delta)\otimes A^{-2m}|_\Gamma)$. In particular, $N\le ma+1$ makes every lifted tangent class with nonzero local component quadratically obstructed; a potentially integrable such class requires $N\ge ma+2$. This is a necessary condition and leaves the lifting map $\delta_m$ and higher obstructions separate. The [cotangent-complex cone comparison](semismall-cone-tangent-source-injection.md) supplies the missing identification with actual cone tangents, while the [section-ring degree bound](section-ring-negative-cotangent-degree-bound.md) independently truncates the full negative cone tangent and obstruction modules.

The calculation does not cover singular or nonnormal exceptional divisors, nonprimitive contractions, intersecting singular curves, or general semismall models. Those cases may have additional torsion and different extensions across special points.
