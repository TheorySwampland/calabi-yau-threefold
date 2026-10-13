# Filtered tangent and Deligne bundle of the ten puncture family

Date: 2026-10-14. This note gives necessary local conditions on any polarized CY-type realization of the [saturated ten-puncture representation](period-mum-content-counterfamily.md). Its [parabolic pairing and kernel obstruction](period-new-parabolic.md) already force

\[
L=E^{3,0}=\mathcal O(1),\qquad M=E^{2,1}=\mathcal O(3),\qquad K_{\log}=\mathcal O(8).
\]

The logarithmic filtered isomonodromy tangent is zero unless the unique extra outer zero is also a middle zero. In that exceptional case it is exactly one-dimensional. The [actual-family argument](period-common-zero-integrability.md) proves that this tangent cannot integrate to a nonconstant family, so every hypothetical realization remains locally isolated on the reduced Hodge locus. Independently, the canonical Deligne bundle has one of exactly two splitting types described below.

## Common zero

Let \(C=\mathbf P^1\), let \(\Sigma=\{p_0,\ldots,p_9\}\), and let \(p_0\) be the MUM point. Write the outer and middle logarithmic Higgs arrows as \(\alpha\) and \(\beta\). The known divisor constraints are

\[
\operatorname{div}(\alpha)=p_1+\cdots+p_9+q,\qquad q\ne p_0,
\qquad \deg\operatorname{div}(\beta)=2,
\]

where both middle zeros are in \(C\setminus\Sigma\). Thus the common-zero divisor

\[
D=\gcd(\operatorname{div}\alpha,\operatorname{div}\beta)
\]

is either empty or the single reduced interior point \(q\). In particular, a double outer zero at a conifold never creates a common zero.

For the symplectic adjoint bundle with its Hodge filtration, the negative graded pieces are

\[
\mathfrak g_1=ML^{-1}\oplus M^{-2}=\mathcal O(2)\oplus\mathcal O(-6),
\qquad \mathfrak g_2=(LM)^{-1}=\mathcal O(-4),
\qquad \mathfrak g_3=L^{-2}=\mathcal O(-2).
\tag{1}
\]

Since \(H^0(\mathfrak g_2)=H^0(\mathfrak g_3)=0\), the [filtered de Rham comparison](period-filtered-rigidity.md#filtered-de-rham-comparison), including its logarithmic boundary argument, applies without change. The relevant two-term complex is

\[
\mathcal B_1^\bullet=
\left[\mathfrak g_1\xrightarrow{(\beta,-\alpha)}\mathfrak g_2K_{\log}\right]
=\left[\mathcal O(2)\oplus\mathcal O(-6)\longrightarrow\mathcal O(4)\right].
\tag{2}
\]

Contraction by the Higgs field gives the morphism from \(T_C(-\Sigma)=\mathcal O(-8)\), represented by \((\alpha,\beta)\). Dividing these two entries by their common divisor gives

\[
\mathcal H^0(\mathcal B_1^\bullet)=T_C(-\Sigma)(D),
\qquad
\mathcal H^1(\mathcal B_1^\bullet)=(\mathfrak g_2K_{\log})|_D.
\tag{3}
\]

The first identity follows by saturating the kernel of \((\beta,-\alpha)\); the second follows because its image is \(\mathfrak g_2K_{\log}(-D)\). The contraction map factors through the natural inclusion

\[
T_C(-\Sigma)\longrightarrow T_C(-\Sigma)(D).
\tag{4}
\]

On a curve, the hypercohomology spectral sequence yields an injection

\[
H^1(T_C(-\Sigma)(D))\hookrightarrow\mathbb H^1(\mathcal B_1^\bullet).
\tag{5}
\]

It follows that the kernel of the filtered isomonodromy obstruction is precisely

\[
\ker\!\left(H^1(T_C(-\Sigma))\longrightarrow H^1(T_C(-\Sigma)(D))\right).
\tag{6}
\]

Here this is the exact first-order tangent, rather than only an upper bound. In the Čech description, vanishing means that local sections \(\xi_i\in\mathfrak g_1\) solve both \(\delta\xi=\theta(\kappa)\) and \([\theta,\xi_i]=0\). Lifting each \(\xi_i\) to a symplectic endomorphism of Hodge filtration degree at least \(-1\) gives local first-order self-dual flags. The first equation glues them on the prescribed isomonodromic pointed deformation. The adjoint logarithmic connection lowers this lift by at most two filtration degrees; the second equation kills precisely its degree \(-2\) component. Thus the glued flag satisfies relative logarithmic Griffiths transversality. Different choices differ by

\[
H^0(T_C(-\Sigma)(D))=0,
\]

so no extra filtration tangent occurs over a fixed pointed base. This is the converse to the necessary Čech obstruction in the earlier note. It concerns the logarithmic subbundle filtration and imposes no extra first-order equations fixing the zero divisor.

If \(D=0\), (4) is an isomorphism and the tangent is zero. If \(D=q\), the exact sequence

\[
0\longrightarrow\mathcal O(-8)\longrightarrow\mathcal O(-7)
\longrightarrow\mathcal O(-7)|_q\longrightarrow0
\]

identifies (6) with the one-dimensional image of \(H^0(\mathcal O(-7)|_q)\) in \(H^1(\mathcal O(-8))\). Thus

\[
\boxed{\dim T_{\mathrm{filtered,isom}}=\deg D\in\{0,1\}.}
\tag{7}
\]

For comparison, \(\dim\mathbb H^1(\mathcal B_1^\bullet)=7\) in both cases. With a common zero, its six-dimensional \(H^1(\mathcal O(-7))\) piece receives the pointed tangent, while its remaining one-dimensional quotient is the torsion cokernel in (3). The common-zero direction is a Schiffer class supported at the interior point \(q\); the point \(q\) is not an additional marked puncture.

The filtered deformation framework is [Lam–Litt, Proposition 7.4.1](https://arxiv.org/html/2501.13175v1#S7.SS4), and the relevant proper polarized flag space is [Esnault–Kerz, Appendix A, Proposition A.2](https://arxiv.org/html/2408.13910v5#A1). Positivity is an open condition on the polarized flag component as in that appendix. Equation (7) alone does not assert that its exceptional tangent integrates, nor that any of these hypothetical points exists.

## Canonical Deligne bundle

Let \(V\) be the nilpotent-residue Deligne extension of a hypothetical realization, and let \(F^2\subset V\) be its rank-two Hodge subbundle. It is Lagrangian and fits into

\[
0\longrightarrow\mathcal O(1)\longrightarrow F^2
\longrightarrow\mathcal O(3)\longrightarrow0.
\tag{8}
\]

The extension space is \(H^1(\mathcal O(-2))\), of dimension one. Its zero class gives \(F^2\simeq\mathcal O(3)\oplus\mathcal O(1)\); every nonzero class gives \(F^2\simeq\mathcal O(2)^{\oplus2}\). For example, after tensoring the cotangent Euler sequence by \(\mathcal O(3)\), its nontrivial extension is

\[
0\longrightarrow\mathcal O(1)\longrightarrow\mathcal O(2)^{\oplus2}
\longrightarrow\mathcal O(3)\longrightarrow0.
\]

The flat symplectic pairing extends nondegenerately over the unipotent Deligne lattice. Lagrangianity gives the bundle exact sequence

\[
0\longrightarrow F^2\longrightarrow V\longrightarrow(F^2)^*\longrightarrow0.
\tag{9}
\]

For either splitting type of \(F^2\), every summand of \(F^2\otimes F^2\) has nonnegative degree, so

\[
\operatorname{Ext}^1((F^2)^*,F^2)=H^1(F^2\otimes F^2)=0.
\]

Consequently (9) splits as a holomorphic vector bundle, and

\[
\boxed{
V\simeq
\mathcal O(3)\oplus\mathcal O(1)\oplus\mathcal O(-1)\oplus\mathcal O(-3)
\quad\text{or}\quad
\mathcal O(2)^{\oplus2}\oplus\mathcal O(-2)^{\oplus2}.
}
\tag{10}
\]

This is a condition on the canonical extension of the specified flat representation. It is stronger than a statement about the associated graded Higgs bundle; no holomorphic splitting of the flat connection is asserted. The two possibilities give a concrete Riemann–Hilbert test if one can compute the canonical extension as the marked points vary. Nothing here proves that one of these types occurs for the prescribed representation, or bounds \(n\).

## Connection and determinant test

The two splitting types lead to [explicit polynomial connection forms](period-polynomial-connection.md). The [isomonodromic determinant calculation](period-malgrange-jet.md) gives a five-dimensional Hankel first jet, a two-dimensional determinantal tangent and vanishing of the determinant through order five. The determinant may be identically zero; no parameter bound follows.
