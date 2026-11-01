# Local solvability near a product edge

Date: 2026-11-01. Status: a sufficient product theorem and a transverse concentration estimate, awaiting independent review. An actual product structure is an input, not a consequence of metric splitting.

## Result

The generic codimension-four model \(\mathbf C\times(\mathbf C^2/\Gamma)\), with \(\Gamma\subset SU(2)\) finite and free on \(S^3\), has a singular line meeting every round outer sphere. The [regular-collar theorem](metric-local-neumann.md) therefore does not directly apply to that threefold cone.

It does apply to the transverse complex surface, whose link is smooth. An actual biholomorphic product of a disc with such transverse domains then has a uniform weighted \(\bar\partial\) solver. The product may have corners, and its Neumann operator need not be compact. Uniform comparison of Hermitian metrics and weights preserves the solver and the degree-one gap without any derivative control, provided the underlying complex structure is unchanged.

This gives a sufficient package for a singular edge. It leaves the production of the actual product, or a substitute transverse operator estimate, as a geometric requirement.

## The product Hilbert complex

Let \(\Delta\subset\mathbf C\) be a fixed disc and \(V_i\) smoothly bounded domains in Hermitian complex surfaces. Equip

\[
P_i=\Delta\times V_i
\]

with the product Hermitian metric and the additive weight \(\phi_\Delta+\phi_{V_i}\). All Dolbeault operators below have their maximal distributional realization; their adjoints are the corresponding Hilbert adjoints. This formulation includes the corners of \(P_i\).

Write \(\Box_{A,q}\) for the weighted complex Laplacian on \((0,q)\)-forms on a factor \(A\), and assume degree-one coercivity

\[
\Box_{\Delta,1}\ge\lambda_\Delta I,
\qquad \Box_{V_i,1}\ge\lambda_V I,
\qquad \lambda_\Delta,\lambda_V>0,
\tag{1}
\]

with \(\lambda_V\) independent of \(i\). No gap on the orthogonal complement of degree-zero holomorphic functions is required here.

The product maximal complex is the tensor-product Hilbert complex. Its degree-one Laplacian is

\[
\begin{split}
\Box_{P_i,1}={}&
\bigl(\Box_{\Delta,1}\otimes I+I\otimes\Box_{V_i,0}\bigr)\\
&\oplus
\bigl(\Box_{\Delta,0}\otimes I+I\otimes\Box_{V_i,1}\bigr).
\end{split}
\tag{2}
\]

The domain identification and spectral statement are [Chakrabarti, *Spectrum of the complex Laplacian on product domains*, arXiv:0911.3451v2, Theorem 1.1 and §3](https://arxiv.org/pdf/0911.3451v2). The additive-weight extension is explicit immediately after [Chakrabarti–Shaw, *The Cauchy–Riemann equations on product domains*, arXiv:0911.0103v2, Theorem 1.1](https://arxiv.org/pdf/0911.0103v2#page=1); the same operator formula follows by treating the weights as metrics on exterior-product trivial holomorphic line bundles, as in [Berger, arXiv:1508.01749v1, Theorem 1.1 and (1.3)](https://arxiv.org/pdf/1508.01749v1#page=2).

Since each degree-zero Laplacian is nonnegative, (1)–(2) imply

\[
Q_{P_i}(v):=\|\bar\partial v\|^2+
\|\bar\partial^*v\|^2
\ge\lambda\|v\|^2,
\qquad \lambda=\min(\lambda_\Delta,\lambda_V).
\tag{3}
\]

In particular every closed \((0,1)\)-form \(f\) has a solution

\[
\bar\partial u=f,
\qquad \|u\|\le\lambda^{-1/2}\|f\|.
\tag{4}
\]

Infinite-dimensional Bergman kernels in degree zero do not obstruct (3): each summand in total degree one contains a factor in degree one. There is no inference from a smooth outer sphere or from a compact-test estimate to the full graph domain.

## Stability under metric comparison

Suppose the same complex manifold \(P_i\) carries another Hermitian metric and weight, with degreewise norm comparison

\[
A_q^{-1}\|v\|_{\rm prod}\le\|v\|_{\rm act}
\le A_q\|v\|_{\rm prod},
\qquad q=0,1,2,
\tag{5}
\]

where the constants are independent of \(i\). Uniform pointwise comparison of the metrics and a uniform bound for the difference of the weights suffice for (5). The metrics need not be close, and their derivatives need not be controlled.

The maximal \(\bar\partial\) operators have the same domains as sets, because their distributional definitions are unchanged and the norms are equivalent. Their adjoints can change. It is therefore better to transfer right inverses rather than compare adjoint coefficients.

**Proposition 1.** Under (1) and (5), every closed actual \(L^2\) degree-one form has a solution with

\[
\|u\|_{\rm act}\le
A_0A_1\lambda^{-1/2}\|f\|_{\rm act}.
\tag{6}
\]

Moreover the full actual degree-one graph-domain energy satisfies

\[
\|v\|_{\rm act}^2\le
\frac{\max\{A_0^2A_1^2,A_1^2A_2^2\}}{\lambda}
\left(\|\bar\partial v\|_{\rm act}^2+
\|\bar\partial_{\rm act}^*v\|_{\rm act}^2\right).
\tag{7}
\]

**Proof.** The product solution in (4) gives (6) by applying (5) in degrees zero and one. Put \(T=\bar\partial_{0}\), \(S=\bar\partial_{1}\), and let \(P\) be the actual orthogonal projection to \(\ker S\). For a form \(v\) in the actual joint domain, write \(v=z+w\), where \(z=Pv\) and \(w=(I-P)v\). Then \(T^*_{m act}z=T^*_{m act}v\), \(T^*_{m act}w=0\), and \(Sw=Sv\).

Apply (6) to \(z\). If \(Tu=z\) with the stated bound, then

\[
\|z\|_{\rm act}^2
=\langle Tu,z\rangle_{\rm act}
\le A_0A_1\lambda^{-1/2}
\|z\|_{\rm act}\|T^*_{m act}v\|_{\rm act}.
\]

For the other component, (3) supplies a product right inverse of \(S\) on its range with norm at most \(\lambda^{-1/2}\). Indeed, the product minimal preimage is orthogonal to \(\ker S\), hence is annihilated by \(T^*\), and (3) applies. After comparison in degrees one and two, a preimage of \(Sv\) has actual norm at most \(A_1A_2\lambda^{-1/2}\|Sv\|_{\rm act}\). The vector \(w\) is the actual minimal preimage, so it satisfies the same bound. Orthogonality of \(z,w\) proves (7). ∎

Thus an actual biholomorphism \(D_i\simeq\Delta\times V_i\), together with (5) after pullback, is enough. This assertion does not compare \(\bar\partial\) for different complex structures.

## Transverse surface supply

The factor assumptions have a concrete Ricci-flat source. Suppose the transverse domains \(V_i\) converge to a bounded neighborhood of the vertex in \(\mathbf C^2/\Gamma\), with the complex-surface analogue of the actual smooth conic collar and bounded-Lipschitz weights in [the regular-collar theorem](metric-local-neumann.md#regular-conic-collar). Their weights converge on regular compact subsets and the collar to \(a r^2/2\), with \(a>0\).

The same proof gives a uniform factor gap \(\lambda_V>0\). The only dimension-dependent changes are the real-four-dimensional Sobolev exponent and Hardy inequality. Interior compact-support Bochner control gives \(W^{1,2}\to L^4\); therefore the mass of a normalized bounded-energy form in a transverse radius-\(\varepsilon\) ball is at most

\[
C\operatorname{Vol}(B(\varepsilon))^{1/2}
\le C'\varepsilon^2.
\tag{8}
\]

The smooth \(S^3/\Gamma\) outer collar gives boundary compactness, and radial Hardy removes the vertex in the cone limit. Positive limiting Levi form then excludes a nonzero near-kernel exactly as in the earlier argument. This is a dimension change in that proof, not an assumption that the transverse surface is already an algebraic resolution or has a global Kähler potential.

The fixed disc, with weight \(a|z|^2\), has a positive degree-one gap by the elementary weighted Bochner–Kodaira identity. Equations (3) and (7) consequently give local solvability on the actual threefold products, and on uniformly comparable metrics there, even though their limits have a singular line meeting the boundary.

## Transverse mass control

The product mechanism controls the directions normal to the singular line rather than every boundary frequency. This can be seen directly, without the spectral gap.

Assume the transverse factors have uniformly noncollapsed Ricci-flat geometry on a fixed interior ball around \(p_i\), uniform interior Sobolev inequality, and weights with bounded value and gradient. Choose a transverse cutoff \(\zeta_i\), equal to one on a fixed smaller ball and compactly supported in that interior ball, with bounded gradient. In the product decomposition, write a degree-one form as an axial component and a transverse component. Formula (2), or its quadratic-form version, controls their transverse degree-zero and degree-one energies separately.

Apply the scalar or one-form compact-support Bochner identity in each transverse fiber to \(\zeta_i v(z,\cdot)\). Kato and the transverse Sobolev inequality give

\[
\int_\Delta
\|\zeta_i v(z,\cdot)\|_{L^4(V_i)}^2\,e^{-\phi_\Delta}dV_\Delta
\le C\bigl(Q_{P_i}(v)+\|v\|^2\bigr).
\tag{9}
\]

Here conjugating by the bounded-Lipschitz transverse weight only adds a bounded zeroth-order term. The constants do not depend on the axial distance to \(\partial\Delta\), since no axial cutoff or axial derivative estimate is used. Hölder in each transverse fiber and its volume upper bound now yield

\[
\int_{\Delta\times B_{V_i}(p_i,\varepsilon)}|v|^2e^{-\phi}
\le C\varepsilon^2
\bigl(Q_{P_i}(v)+\|v\|^2\bigr).
\tag{10}
\]

The argument first applies on a tensor-product graph core and extends by density. Equation (10) reaches the axial boundary and excludes concentration in the transverse shrinking center. It is stated for the product energy; arbitrary metric comparison alone does not identify the actual adjoint energy with that product energy on the same form. The comparison theorem instead transfers the solver by the operator argument above.

## Why a general perturbation is still missing

A full-boundary \(L^{2+\delta}\) estimate for bounded graph energy is stronger than needed and can fail on a fixed product. On the unit disc take normalized holomorphic functions \(h_k(z)=\sqrt{(k+1)/\pi}\,z^k\), and take a fixed compactly supported transverse \((0,1)\)-form \(v\) of norm one. In the unweighted product,

\[
u_k=h_k\otimes v,
\qquad \|u_k\|_2=1,
\qquad Q(u_k)=Q(v),
\]

while \(\|u_k\|_{2+\delta}\to\infty\) and \(\|\nabla_z u_k\|_2\to\infty\). Such forms can concentrate axially, although (10) still controls transverse concentration. This also shows why a small coefficient multiplying an axial derivative cannot automatically be absorbed into the product graph energy. It does not prove failure of a suitably controlled nonproduct perturbation theorem.

Nor does zero capacity alone give (10). A cutoff near the singular line produces the graph commutator

\[
\int |d\chi_\varepsilon|^2|v|^2,
\tag{11}
\]

whereas capacity controls only \(\int|d\chi_\varepsilon|^2\). One needs information about the form as well. Scalar Neumann heat domination is not supplied by the complex Neumann condition: on a flat half-space, its tangential coefficients obey a boundary relation of the form \(\partial_\nu v_j=-i\partial_{J\nu}v_j\), giving an unsigned tangential boundary term in a rough Bochner integration. The domain distinction is the one already recorded in [the local Neumann note](metric-local-neumann.md#the-operator-domain).

For general GH approximants to \(\mathbf C\times(\mathbf C^2/\Gamma)\), the missing input can therefore be stated concretely: produce an actual biholomorphic product with uniform metric comparison, or establish a uniform transverse Gaffney estimate and compatible transverse Sobolev control by another mechanism. Mere GH splitting, a smooth product tangent cone away from its singular line, or formal small coefficients do not presently provide either package. No general local realization theorem, global Kähler realization, or deformation-finiteness result is inferred here.
