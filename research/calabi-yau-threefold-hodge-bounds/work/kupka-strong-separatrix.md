# Algebraization of a strong Kupka separatrix

## Scope

This note proves an algebraization alternative for a compact elliptic Kupka curve with transverse saddle-node type. The proof uses the torsion of the weak normal eigenline, transfers torsion to the strong eigenline by Calabi–Yau adjunction, and applies Pereira's algebraization theorem to the convergent strong separatrix. It does not require convergence of the weak separatrix.

The result is local along the curve until the final application of projectivity. No classification of all canonical foliation singularities is asserted, and no Hodge bound or contradiction to the remaining residual branch follows from this note alone.

## Statement

Let \(X\) be a smooth projective complex threefold with \(K_X\simeq\mathcal O_X\), and let \(\mathcal F\) be a codimension-one holomorphic foliation. Suppose that \(C\) is a compact connected component of its Kupka set, that \(C\) is elliptic, and that its transverse type is a saddle-node of multiplicity \(m=k+1\), where \(k\ge1\).

Let \(L_s,L_w\subset N_{C/X}\) denote the strong and weak normal eigenlines. Then

\[
N_{C/X}=L_s\oplus L_w,
\qquad
L_w^{\otimes k}\simeq\mathcal O_C,
\qquad
L_s^{\otimes k}\simeq\mathcal O_C.
\]

There is a smooth convergent strong separatrix germ \(S\) around \(C\), with

\[
N_{C/S}\simeq L_s,
\qquad
S\cap\operatorname{Sing}(\mathcal F)=C.
\]

The displayed intersection is reduced even when the singular scheme of \(\mathcal F\) is nonreduced. At least one of the following holds:

* \(\mathcal F\) is a rational pullback of a foliation on a projective surface.
* The Zariski closure of \(S\) is an invariant algebraic surface.

Consequently, any independent exclusion of rational surface pullbacks forces the strong separatrix to algebraize. The theorem does not require global simplicity, canonical singularities, or simple connectedness beyond its stated hypotheses.

## Local input

The Kupka product theorem gives analytic product charts along a connected Kupka component, with a fixed transverse foliation. The component is smooth and the two distinct transverse eigenvalues determine normal eigenline bundles. The product statement and normal splitting are recorded in [Calvo-Andrade, Corrêa and Fernández-Pérez, Theorem 2.2 and Theorem 2.6](https://arxiv.org/html/1408.7020).

For a transverse saddle-node, choose the strong coordinate \(x\) and weak coordinate \(y\). Formal normal coordinates give

\[
v=x(1+\alpha y^k)\frac{\partial}{\partial x}
+y^{k+1}\frac{\partial}{\partial y},
\qquad
\omega=x(1+\alpha y^k)\,dy-y^{k+1}\,dx.
\tag{1}
\]

The strong separatrix \(\{y=0\}\) is convergent and unique. The weak separatrix \(\{x=0\}\) is uniquely determined formally but need not converge. The transverse formal normalization and its distinction from analytic normalization are described in [Loray, *Versal deformation of the analytic saddle-node*, introduction, equations (1)–(2) and the discussion of the central manifold](https://arxiv.org/html/math/0403079). The coordinate names in (1) interchange Loray's weak and strong coordinates.

Only the formal normalization is used in the next calculation. Convergence is invoked separately for the strong separatrix.

## Torsion calculation

Take product charts along \(C\), formally normalized as in (1), and retain a local coordinate \(z\) along \(C\). The unique strong and weak formal separatrices cannot be exchanged by an overlap. Thus its transverse coordinates satisfy

\[
x_i=A_{ij}x_j,
\qquad
y_i=B_{ij}y_j,
\tag{2}
\]

where \(A_{ij},B_{ij}\) are formal units. Their restrictions to \(C\) are the actual holomorphic transition factors of the corresponding conormal eigenlines. Write

\[
\omega_i=h_{ij}\omega_j
\]

after expressing both forms in the same coordinates. Comparing the coefficient of \(x_j\,dy_j\) at first normal order gives

\[
h_{ij}|_C=(A_{ij}|_C)(B_{ij}|_C).
\tag{3}
\]

Next set \(x_j=0\) in the coefficients and compare the leading coefficient of \(y_j^{k+1}\,dx_j\). Since \(dx_i=A_{ij}\,dx_j\) modulo \(x_j\), this gives

\[
h_{ij}|_C=(A_{ij}|_C)(B_{ij}|_C)^{k+1}.
\tag{4}
\]

Equations (3)–(4) imply

\[
(B_{ij}|_C)^k=1.
\]

Therefore the weak conormal eigenline, and hence its dual \(L_w\), has order dividing \(k\). This argument concerns the finite normal jets and the actual line bundle on \(C\); it does not turn the formal weak separatrix into an analytic surface.

Ordinary adjunction for the smooth curve gives

\[
L_s\otimes L_w
=\det N_{C/X}
\simeq K_C\otimes K_X^{-1}|_C
\simeq\mathcal O_C.
\tag{5}
\]

Here both the ellipticity of \(C\) and the holomorphic triviality of \(K_X\) are used. Thus \(L_s\simeq L_w^{-1}\), proving the asserted torsion for the strong eigenline as well.

## Convergent surface

In every analytic Kupka product chart, the convergent strong transverse separatrix produces a smooth invariant surface through \(C\). Uniqueness makes these surfaces agree on overlaps after shrinking around \(C\). They glue to a smooth surface germ \(S\), and its tangent normal direction along \(C\) is the strong eigenline. Hence \(N_{C/S}\simeq L_s\).

The formal singular ideal in (1) is

\[
I_{\operatorname{Sing}(\mathcal F)}=(x,y^{k+1}).
\]

On the convergent strong surface \(S=\{y=0\}\), this ideal restricts to \((x)\). Faithful flatness of completion gives the same reduced intersection in the analytic local ring. Compactness of \(C\) and the Kupka product neighborhoods permit a common shrinking with no other singular component present. Thus \(S\cap\operatorname{Sing}(\mathcal F)=C\) is connected and compact, and \(S\) is a semi-global separatrix.

Pereira's Theorem 7.13 applies to a semi-global separatrix whose singular intersection, pulled back to its normalization, is a smooth curve with torsion normal bundle. It yields precisely the rational surface-pullback or algebraic-closure alternative stated above. Its statement does not impose global simple singularities. See [Pereira, *Closed meromorphic 1-forms*, Section 7.1 and Theorem 7.13](https://arxiv.org/html/2206.09745).

## Global closure

Suppose that the algebraization alternative holds and put \(A=\overline S^{\mathrm{Zar}}\). The algebraic surface \(A\) need not be smooth along \(C\): continuation of the same global surface can return with another local branch, necessarily a convergent weak branch if it is distinct from the strong one.

What the proof guarantees is a distinguished lift \(C_s\simeq C\) to the normalization \(A^\nu\), with a smooth neighborhood agreeing with the strong surface germ. In particular,

\[
N_{C_s/A^\nu}\simeq L_s
\]

is torsion. An argument on the algebraized surface should use this normalization statement. Smoothness of the whole closure, or uniqueness of its local branch along \(C\), requires a separate argument.

## Holonomy limitation

Torsion of these normal line bundles does not imply finite holonomy of the foliation. For the model

\[
v=x\frac{\partial}{\partial x}+y^{k+1}\frac{\partial}{\partial y},
\]

a positive meridian around \(C\) inside the punctured strong separatrix has transverse holonomy

\[
h(y)=y\bigl(1-2\pi i k y^k\bigr)^{-1/k}.
\]

Indeed, the leaf equation is \(d(y^{-k})=-k\,d\log x\). The germ \(h\) has derivative one and infinite order. The proof above uses Pereira's algebraization alternative, not a finite-holonomy stability argument.

## Diagonal limitation

The torsion conclusion is specific to the nonzero saddle-node jet. Let \(E\) be an elliptic curve and choose a nontorsion line bundle \(L\in\operatorname{Pic}^0(E)\). On

\[
Y=\operatorname{Tot}(L\oplus L^{-1})
\]

use locally constant transition functions for \(L\). Then

\[
\omega=x\,dy-\lambda y\,dx
\]

glues to a global integrable form. For \(\lambda\ne0,-1\), its zero section is an everywhere-Kupka elliptic curve. Also

\[
K_Y\simeq\pi^*\bigl(K_E\otimes\det(L\oplus L^{-1})^{-1}\bigr)
\simeq\mathcal O_Y.
\]

Both invariant surface germs have nontorsion normal bundles for \(E\), namely \(L\) and \(L^{-1}\). Thus the trivial determinant of \(N_{E/Y}\) alone cannot supply Pereira's torsion hypothesis in the diagonal case. This is a noncompact neighborhood example; it makes no assertion about a projective Calabi–Yau realization or the residual global foliation.
