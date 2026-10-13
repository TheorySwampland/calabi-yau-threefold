# A reflection identity for mixed Ricci-flat variation

Date: 2026-10-14. Status: proved identities for the actual Ricci-flat family. They locate an exact cancellation in the proposed use of the full Kähler-moduli curvature tensor; no bound for the acceleration variance is obtained.

The second fundamental form of the Ricci-flat Kähler cone, viewed inside the space of Hermitian metrics with a fixed-volume \(L^2\) metric, is an orthogonal reflection of the nonharmonic Jordan product of its tangent forms. Consequently, every normal inner product appearing in the Gauss equation loses the distinction between exact acceleration and the component orthogonal to closed forms. The resulting intrinsic curvature depends only on harmonic projections of Jordan products. This cancellation holds for all mixed Kähler-class directions, not just the collapsing ray.

## The actual Ricci-flat map

Fix the complex structure of a compact Calabi–Yau manifold \(X\), and fix a smooth probability measure \(\mu\) proportional to its holomorphic volume measure. Let \(y=(y^1,\ldots,y^r)\) be affine coordinates on an open subset of the Kähler cone. Choose closed real \((1,1)\)-forms \(\theta_i\) representing the coordinate directions. Write the Ricci-flat metric in the corresponding class as

\[
\omega(y)=\sum_i y^i\theta_i+dd^c\varphi(y),
\qquad
\int_X\varphi(y)\,d\mu=0.
\tag{1}
\]

The Ricci-flat volume equation is

\[
\omega(y)^n=Q(y)\mu,
\qquad
Q(y)=\int_X\omega(y)^n.
\tag{2}
\]

Thus \(\mu\) is independent of every Kähler-class parameter. Set

\[
\alpha_i=\partial_i\omega,
\qquad
\alpha_{ij}=\partial_i\partial_j\omega=dd^c\varphi_{ij}.
\tag{3}
\]

The form \(\alpha_i\) is closed and has constant spatial trace

\[
\Lambda_\omega\alpha_i=\partial_i\log Q.
\tag{4}
\]

The Kähler identities therefore make \(\alpha_i\) harmonic. It is the harmonic representative of \([\theta_i]\). As the class directions range over \(H^{1,1}(X,\mathbf R)\), these derivatives span the whole space of harmonic real \((1,1)\)-forms.

Identify a real \((1,1)\)-form \(\xi\) with its Hermitian endomorphism \(\omega^{-1}\xi\), and write

\[
A_i=\omega^{-1}\alpha_i,
\qquad
U_{ij}=\omega^{-1}\alpha_{ij},
\qquad
J_{ij}=\frac12(A_iA_j+A_jA_i).
\tag{5}
\]

In formulas involving orthogonal projection, this identification is always made using the metric at the parameter under consideration. The inner product is

\[
\langle A,B\rangle_\mu
=\int_X\operatorname{tr}(AB)\,d\mu.
\tag{6}
\]

Since \(dV_\omega\) is a spatially constant multiple of \(\mu\), its orthogonal projections are the usual Hodge projections.

## The mixed Hessian is an exact projection

Let \(P\) be orthogonal projection onto harmonic real \((1,1)\)-forms, and let \(E\) be orthogonal projection onto exact real \((1,1)\)-forms. Let

\[
C=I-P-E.
\tag{7}
\]

Thus \(C\) projects onto the orthogonal complement of the closed real \((1,1)\)-forms. These are orthogonal projections in the \(L^2\) completion; all tensors used below are smooth. We do not need to identify the range of \(C\) with a particular differential-operator image.

**Proposition.** The actual mixed class Hessian satisfies

\[
\boxed{U_{ij}=2EJ_{ij}.}
\tag{8}
\]

**Proof.** Fix any smooth real function \(f\), independent of \(y\), and set \(\eta=dd^cf\). Harmonic orthogonality gives

\[
\int_X\operatorname{tr}
\bigl(\omega^{-1}\alpha_j\omega^{-1}\eta\bigr)\,d\mu=0.
\]

Differentiate in \(y^i\). The measure is fixed by (2), \(\partial_i\eta=0\), and \(\partial_i\omega^{-1}=-\omega^{-1}\alpha_i\omega^{-1}\). Consequently,

\[
\langle U_{ij}-A_iA_j-A_jA_i,\omega^{-1}\eta\rangle_\mu=0.
\]

By the \(dd^c\)-lemma, these \(\eta\) exhaust the smooth exact real \((1,1)\)-forms. Since \(\alpha_{ij}\) is itself exact, the identity proves (8). \(\square\)

For comparison with the scalar source equation, differentiating (2) twice gives

\[
\Delta_\omega\varphi_{ij}
=\operatorname{tr}(A_iA_j)
-\mathbb E_\mu\operatorname{tr}(A_iA_j),
\qquad
\Delta_\omega=\Lambda_\omega dd^c.
\tag{9}
\]

The exact-form Hodge identity gives its bilinear version

\[
\boxed{
\langle U_{ij},U_{kl}\rangle_\mu
=\operatorname{Cov}_\mu
\left(\operatorname{tr}(A_iA_j),
\operatorname{tr}(A_kA_l)\right).
}
\tag{10}
\]

Indeed, for exact real \((1,1)\)-forms \(\xi,\zeta\), integration of \(\xi\wedge\zeta\wedge\omega^{n-2}\) vanishes, so their inner product equals the integral of the product of their traces. Equation (9) then proves (10).

## The normal tensor is a reflection

Let \(\mathcal M\) denote the space of smooth positive Hermitian \((1,1)\)-forms on the fixed complex manifold, equipped with

\[
\mathbf g_\omega(\xi,\zeta)
=\int_X\operatorname{tr}
\bigl(\omega^{-1}\xi\omega^{-1}\zeta\bigr)\,d\mu.
\tag{11}
\]

This is the \(L^2(\mu)\) metric obtained from the affine-invariant metric on the pointwise cone of positive Hermitian matrices. The fixed measure in (11) is essential. It is not the varying-volume metric on the full space of arbitrary Riemannian metrics.

For the Ricci-flat immersion, its ambient covariant derivative in affine class coordinates is represented by

\[
\nabla^{\mathcal M}_i\alpha_j
\longleftrightarrow U_{ij}-J_{ij}.
\tag{12}
\]

The tangent space is exactly the harmonic subspace. Combining (8) with (12) therefore gives

\[
\nabla^{\mathrm{RF}}_i\alpha_j\longleftrightarrow-PJ_{ij},
\qquad
\mathrm{II}_{ij}=EJ_{ij}-CJ_{ij}.
\tag{13}
\]

Put

\[
N_{ij}=(I-P)J_{ij},
\qquad
\mathcal R=E-C
\quad\text{on }(\operatorname{im}P)^\perp.
\tag{14}
\]

The operator \(\mathcal R\) is a self-adjoint orthogonal involution. Thus

\[
\boxed{
\mathrm{II}_{ij}=\mathcal R N_{ij},
\qquad
\langle\mathrm{II}_{ij},\mathrm{II}_{kl}\rangle_\mu
=\langle N_{ij},N_{kl}\rangle_\mu.
}
\tag{15}
\]

Although \(\mathcal R\) varies with the metric, the Gauss equation uses its inner products at a single parameter. No derivative of \(\mathcal R\) occurs there.

## Cancellation in the full Gauss equation

Let \(u,v\) be arbitrary real class directions. Write \(A=A_u\), \(B=A_v\), and \(J(A,B)=(AB+BA)/2\). Use the curvature convention in which the pointwise positive-Hermitian-matrix cone has

\[
R^{\mathcal M}(u,v,v,u)
=-\frac14\|[A,B]\|_{L^2(\mu)}^2.
\tag{16}
\]

For the skew-Hermitian commutator, the norm in (16) is \(\int_X\operatorname{tr}([A,B]^*[A,B])\,d\mu\). The elementary trace identity

\[
\langle A^2,B^2\rangle_\mu
-\|J(A,B)\|_\mu^2
=\frac14\|[A,B]\|_\mu^2
\tag{17}
\]

and orthogonality of \(P\) give

\[
\begin{aligned}
&\langle N(u,u),N(v,v)\rangle_\mu
-\|N(u,v)\|_\mu^2\\
&\quad=\frac14\|[A,B]\|_\mu^2
-\langle P(A^2),P(B^2)\rangle_\mu
+\|P J(A,B)\|_\mu^2.
\end{aligned}
\tag{18}
\]

By (15), the left side is exactly the normal term in the Gauss equation. Equations (16) and (18) cancel the commutator term and yield

\[
\boxed{
R^{\mathrm{RF}}(u,v,v,u)
=\|P J(A,B)\|_\mu^2
-\langle P(A^2),P(B^2)\rangle_\mu.
}
\tag{19}
\]

Polarization gives the entire curvature tensor. In particular, computing more mixed sectional curvatures does not recover the size of \(EJ_{ij}\), and hence does not recover the covariance in (10). The full Gauss equation reduces to the compressed harmonic products, while the exact and nonclosed normal components have disappeared through the orthogonal reflection.

## The null hyperplane determines the compressed product

On the residual threefold, let \(W=\ker(c_2(X)\cdot-)\). For \(u,v\in W\), write

\[
uv=k(u,v)c_2(X).
\]

Let \(\alpha_u,\alpha_v\) be their harmonic representatives, and put

\[
s_u=\Lambda_\omega\alpha_u,
\quad s_v=\Lambda_\omega\alpha_v,
\quad \beta=\mathcal H_\omega^4(c_2(X)),
\quad \gamma=*_{\omega}\beta,
\quad \tau=\Lambda_\omega\gamma.
\]

Since the Hodge projection commutes with \(\Lambda_\omega\), the identities

\[
\Lambda_\omega(\alpha_u\wedge\alpha_v)
=s_u\alpha_v+s_v\alpha_u-2\alpha_{J(A_u,A_v)},
\qquad
\Lambda_\omega\beta=\tau\omega-\gamma
\]

give the exact formula

\[
\boxed{
P J(A_u,A_v)
=\frac12\left(s_uA_v+s_vA_u
-k(u,v)(\tau I-\omega^{-1}\gamma)\right).
}
\tag{20}
\]

Thus the Lorentz cup-product structure explicitly determines precisely the quantities retained by (19). It does not determine \(EJ_{ij}\). Even in the rank-four residual, where all harmonic real \((1,1)\)-forms lie in the span of the metric and the three directions from \(W\), this distinction remains.

For the collapsing ray \(\omega_t\in D+tH\), take at a fixed \(t\) the class direction \(tH\). Then \(A_u=t\omega_t^{-1}\dot\omega_t=B_t\), and \(U_{uu}=t^2\omega_t^{-1}\ddot\omega_t=G_t\). Equations (8) and (10) become

\[
G_t=2E(B_t^2),
\qquad
\|G_t\|_\mu^2
=\operatorname{Var}_\mu(\operatorname{tr}B_t^2).
\tag{21}
\]

The acceleration source is therefore exactly a component which the Gauss cancellation does not bound. An estimate for this component must use additional spatial, parameter, or positivity information; the intrinsic Lorentz curvature calculation alone does not supply it. This does not exclude deriving such an estimate from other properties of the actual Ricci-flat family.

## Source

The related smooth-form Gauss approach appears in [Wilson, *Sectional curvatures of Kähler moduli*, Theorem 4.1 and the following remark, pp. 22–23](https://arxiv.org/pdf/math/0307260#page=22). A cohomological treatment of the induced connection and curvature is [Magnússon, *Cohomological expression of the curvature of Kähler moduli*, Proposition 2.3 and Theorem 2.5, pp. 6–7](https://arxiv.org/pdf/2004.06881#page=6). The fixed-measure differentiation, projection identity (8), reflection (15), and cancellation (19) above include their own derivations, with the normalization and curvature convention stated explicitly.
