# Integral fiber degree and boundary Chern cost

Date: 2026-10-16. Status: exact restrictions for the retained closed ALE elliptic model inside an actual smooth polarized exhaustion.

Let

\[
M=(Y_{A_{m-1}}\times E)/\mu_m,\qquad
m\in\{2,3,4,6\},
\tag{1}
\]

with the free transverse action and elliptic rotation of the [closed quotient classification](primitive-closed-ale-quotient.md). Assume the actual integral-polarization metrics on compact threefolds with \(c_2(X_j)H_j=12\) converge smoothly to this model on a pointed exhaustion, including the limiting Kähler structures. The retained period and Chern-budget argument gives

\[
h=\int_E\omega_E\in\mathbf Z_{>0},
\qquad
\mu=\int_Mc_2(g_M)\wedge\omega_M
=\left(1-\frac1{m^2}\right)h\le12.
\tag{2}
\]

The quotient permits every positive integral fiber degree. Its ordinary integral second Chern class is zero, although the noncompact Chern–Weil integral in (2) is positive. The sharp arithmetic consequence of the budget is the finite table below, including a unique pair that uses the whole cost.

## Degree one descends

Write \(B=Y_{A_{m-1}}/\mu_m\) and let \(p:M\to B\) be the elliptic bundle. Choose the fixed origin of the elliptic rotation. The invariant subset \(Y\times\{0\}\) descends to a smooth Cartier divisor

\[
D_0=(Y\times\{0\})/\mu_m\subset M.
\tag{3}
\]

For every elliptic fiber \(E_b\) of \(p\),

\[
\mathcal O_M(D_0)|_{E_b}\cong\mathcal O_E([0]),
\qquad
\deg\bigl(\mathcal O_M(hD_0)|_{E_b}\bigr)=h.
\tag{4}
\]

The invariant divisor supplies the equivariant structure directly. Equivalently, the rotation acts on \(\mathcal O_E([0])\), and this linearized bundle descends through the free diagonal action. No triviality condition on a stabilizer acting at \(0\in E\) is imposed: the total action on \(Y\times E\) has no stabilizer.

This also allows the required positive curvature on the model, rather than just an abstract line bundle of degree \(h\). The transverse form is exact; average a primitive \(\theta\) over the cyclic group so that \(d\theta=\omega_Y\) and \(\theta\) is invariant. The connection \(d-2\pi i\theta\) on the trivial Hermitian line over \(Y\) is equivariant and has curvature \(-2\pi i\omega_Y\). On \(\mathcal O_E(h[0])\), choose an invariant Hermitian metric with curvature \(-2\pi i\omega_E\), where \(\int_E\omega_E=h\). Their product descends, and its \((0,1)\)-part defines a holomorphic line bundle because the curvature is of type \((1,1)\).

Thus quotient descent and positivity of the model polarization do not impose \(m\mid h\) or \(m^2\mid h\). The construction concerns line bundles on \(M\); it does not construct compact strict Calabi–Yau approximants for each degree.

## The ordinary Chern class vanishes

The product connection gives a holomorphic horizontal splitting of the elliptic bundle. Its vertical tangent line is the pullback of the character line \(\mathcal L\) on \(B\):

\[
T^{1,0}M\cong
p^*\bigl(T^{1,0}B\oplus\mathcal L\bigr).
\tag{5}
\]

The descended parallel volume form trivializes the determinant of the bundle in parentheses. This can also be checked by restricting the volume form to the zero section (3). Consequently

\[
\mathcal L\cong K_B,\qquad
V:=T^{1,0}B\oplus K_B,\qquad
\det V\cong\mathcal O_B.
\tag{6}
\]

The connected noncompact oriented four-manifold \(B\) has

\[
H^4(B;\mathbf Z)=0.
\tag{7}
\]

For example, integral Poincaré duality identifies this group with \(H^{\mathrm{BM}}_0(B;\mathbf Z)=0\), using locally finite homology. This is an integral statement, including torsion. Therefore

\[
\boxed{c_2(T^{1,0}M)=p^*c_2(V)=0
\quad\text{in }H^4(M;\mathbf Z).}
\tag{8}
\]

In fact \(V\) is topologically trivial as an \(SU(3)\) bundle. A four-manifold has the homotopy type of a CW complex of dimension at most four; \(BSU(3)\) is \(3\)-connected and its degree-four obstruction is \(c_2\). Equation (7) removes that last obstruction. Pullback gives a smooth \(SU(3)\) trivialization of \(T^{1,0}M\). This is a topological trivialization, not a parallel frame for the nonflat metric.

For every fixed truncation \(M_R\), the transported complex structures from \(X_j\) are eventually homotopic to the limiting complex structure. Hence \(T^{1,0}X_j|_{\Phi_j(M_R)}\) is topologically trivial as a complex bundle for all sufficiently large \(j\); in particular its ordinary integral \(c_2\) restricts to zero on that domain.

Thus ordinary integral Chern-class divisibility on a compact approximant does not impose a nonzero ordinary \(c_2\) class on this model. A relative class with a prescribed boundary framing is different data.

## The cost is a boundary transgression

In a global smooth \(SU(3)\) frame of \(V\), let \(\operatorname{CS}_3(\nabla)\) be the Chern–Simons form normalized by

\[
d\operatorname{CS}_3(\nabla)=c_2(\nabla).
\tag{9}
\]

The tangent connection of \(M\) is the pullback of the connection of \(V\). Since \(d\omega_M=0\), every compact smooth truncation \(M_R\) satisfies

\[
\int_{M_R}c_2(g_M)\wedge\omega_M
=\int_{\partial M_R}
p^*\operatorname{CS}_3(\nabla)\wedge\omega_M.
\tag{10}
\]

The limit of (10) is the positive number in (2). Its nonintegral part is compatible with (8): this is an integral over a noncompact manifold, with a nonzero contribution at its end.

For the actual compact sequence, positivity of the Chern–Weil density and smooth convergence on each fixed truncation give the exact unaccounted mass

\[
\begin{aligned}
r
&:=\lim_{R\to\infty}\lim_{j\to\infty}
\int_{X_j\setminus\Phi_j(M_R)}
c_2(g_j)\wedge\omega_j\\
&=12-\left(1-\frac1{m^2}\right)h
\ge0.
\end{aligned}
\tag{11}
\]

For fixed \(R\), the inner limit exists because the total integral is exactly twelve and the integral over \(\Phi_j(M_R)\) converges. Formula (11) does not require a geometric limit of the complement.

There is no separate integer-valued characteristic number for that complement without boundary data. In particular, the arithmetic identity

\[
r=12-h+\frac{h}{m^2}
\tag{12}
\]

does not assert \(r\in\mathbf Z\). The boundary transgression is precisely the term that must be retained before imposing a characteristic-number integrality condition on either piece.

## Sharp budget table

Equation (2) gives exactly these possibilities for the integer degree:

| \(m\) | Allowed \(h\) from the budget | Smallest residual \(r\) | Degree attaining it |
| --- | --- | --- | --- |
| \(2\) | \(1\le h\le16\) | \(0\) | \(16\) |
| \(3\) | \(1\le h\le13\) | \(4/9\) | \(13\) |
| \(4\) | \(1\le h\le12\) | \(3/4\) | \(12\) |
| \(6\) | \(1\le h\le12\) | \(1/3\) | \(12\) |

There are fifty-three integer pairs in this necessary list. The equation \(\mu=12\) has the unique solution

\[
\boxed{m=2,\qquad h=16.}
\tag{13}
\]

For \(m=2\) and \(h\le15\), the residual is at least \(3/4\). For each other value of \(m\), the positive residual in the table is mandatory. Thus a proof that all Chern mass is captured by a single such pointed model would leave only the pair in (13). The stated exhaustion hypothesis alone does not assert this complete capture.

Very ampleness of \(H_j\) does not replace the lower bound \(h\ge1\) here by \(h\ge3\). The transported fiber is a smooth real surface in \(X_j\); it has not been shown to be holomorphic there. Nor does smooth convergence of the line bundles preserve very ampleness on the limiting fiber. A holomorphic realization of the elliptic fiber in an approximant would give \(h\ge3\) by restricting its very ample bundle, but that is an additional geometric hypothesis.
