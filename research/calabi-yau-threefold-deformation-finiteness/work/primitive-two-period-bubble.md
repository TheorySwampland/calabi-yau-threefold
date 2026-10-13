# A two-period obstruction to nonexact curvature bubbles

Date: 2026-10-14. Status: a proved strengthening of [the four-period bubble obstruction](primitive-energy-escape.md). A nonzero Kähler two-period forces finite rescaled \(L^2\) curvature. Consequently a smooth bubble asymptotic to a nonflat cone must have exact Kähler form, excluding the resolved conifold. In Picard rank one, bounded curvature and Euclidean volume growth give the same exactness conclusion without an asymptotically conical assumption. Exact smoothing bubbles are not excluded.

## Setting

Let \((X_i,H_i)\) be smooth projective Calabi–Yau threefolds with integral ample polarizations. Put

\[
d_i=H_i^3,\qquad c_i=c_2(X_i)H_i,
\qquad 0\le c_i\le C_2<\infty.
\]

Normalize the Ricci-flat Kähler metrics by

\[
[\omega_i]=\frac{c_1(H_i)}{d_i^{1/3}},
\qquad \int_{X_i}\omega_i^3=1.
\tag{1}
\]

For a fixed curvature-norm convention, write \(\kappa>0\) for the universal Chern–Weil constant. Then

\[
E_i:=\int_{X_i}|\operatorname{Rm}_{g_i}|^2\,dV_{g_i}
=\kappa c_i d_i^{-1/3}.
\tag{2}
\]

The target primitive branch has \(c_i=12\). The first result below needs only the integrality of \(H_i\) and the bound on \(c_i\); it does not need primitivity, Picard rank one, a diameter bound, or a noncollapse hypothesis.

Assume that \(r_i\to0\) and that the pointed rescalings \((X_i,r_i^{-2}g_i,J_i)\) converge smoothly on compact subsets to a complete smooth Kähler manifold \((M,g_\infty,J_\infty)\). Thus for embeddings from an exhaustion of \(M\),

\[
\phi_i^*(r_i^{-2}\omega_i)\longrightarrow\omega_\infty.
\tag{3}
\]

This is an assumption of actual smooth Kähler bubble convergence. No assertion that such a bubble exists follows merely from the existence of a local metric model.

## A nonzero two-period gives finite energy

**Proposition.** If an integral two-cycle \(Z\) in \(M\) has nonzero signed period

\[
A_Z=\int_Z\omega_\infty\ne0,
\]

then

\[
\boxed{
\int_M|\operatorname{Rm}_{g_\infty}|^2\,dV_{g_\infty}
\le\kappa C_2|A_Z|<\infty.
}
\tag{4}
\]

**Proof.** Represent \(Z\) by a finite piecewise smooth singular cycle. Its support lies in a compact subset, so \(\phi_i(Z)\) is defined for large \(i\). Integrality gives

\[
m_i:=\langle c_1(H_i),[\phi_i(Z)]\rangle\in\mathbf Z.
\]

Equations (1) and (3) give

\[
\frac{m_i}{d_i^{1/3}}
=\int_{\phi_i(Z)}\omega_i
=r_i^2(A_Z+o(1)).
\tag{5}
\]

Because \(A_Z\ne0\), the integer \(m_i\) is nonzero for large \(i\), and \(|m_i|\ge1\). In real dimension six, the \(L^2\) curvature integral scales by inverse length squared under the rescaling in (3). Therefore

\[
\begin{aligned}
\int_{X_i}|\operatorname{Rm}_{r_i^{-2}g_i}|^2\,dV_{r_i^{-2}g_i}
&=\frac{E_i}{r_i^2}\\
&=\kappa c_i\frac{d_i^{-1/3}}{r_i^2}\\
&=\kappa c_i\frac{|A_Z+o(1)|}{|m_i|}\\
&\le\kappa C_2|A_Z+o(1)|.
\end{aligned}
\tag{6}
\]

Smooth convergence transfers this bound to every compact subset of \(M\). Exhaustion proves (4). The absolute values are essential when \(Z\) is not a holomorphic curve; no positivity or deformation of its representative was used. \(\square\)

**Corollary.** If the bubble has infinite total \(L^2\) curvature, then

\[
\boxed{[\omega_\infty]=0\quad\text{in }H^2(M,\mathbf R).}
\tag{7}
\]

Indeed, (4) excludes every nonzero integral period. Integral cycles span real homology, and the de Rham pairing proves (7). In particular, such a bubble contains no compact complex curve. More generally, exactness excludes every compact positive-dimensional complex analytic subvariety by Stokes' theorem and Kähler positivity.

This improves the earlier conclusion \([\omega_\infty]^2=0\) for this class of bubbles. The improvement uses the bounded Chern degree in (2); the earlier four-period result did not.

## Curvature on a nonflat cone

Let

\[
g_C=d\rho^2+\rho^2g_L
\]

be a six-dimensional Riemannian cone with smooth compact link \(L\). Set

\[
a_2=\int_L|\operatorname{Rm}_{g_C}|^2\big|_{\rho=1}\,dV_{g_L}.
\]

If the cone is nonflat, \(a_2>0\). Curvature norms scale as \(\rho^{-2}\), while the volume element is \(\rho^5\,d\rho\,dV_L\). Hence the exact identity is

\[
\boxed{
\int_{\{R<\rho<2R\}}|\operatorname{Rm}_{g_C}|^2\,dV_{g_C}
=\frac{3a_2}{2}R^2.
}
\tag{8}
\]

Suppose a complete metric \(g\) is asymptotic to this cone at some rate \(-\nu<0\), with derivative control through order two:

\[
|\nabla_C^j(g-g_C)|_{g_C}=O(\rho^{-\nu-j}),
\qquad 0\le j\le2.
\]

After dilation, its metric on \(1<\rho<2\) converges in \(C^2\) to \(g_C\). Therefore

\[
\int_{\{R<\rho<2R\}}|\operatorname{Rm}_{g}|^2\,dV_g
=\left(\frac{3a_2}{2}+o(1)\right)R^2.
\tag{9}
\]

In particular, \(\int_M|\operatorname{Rm}_{g}|^2=\infty\). This conclusion uses the nonflatness of the asymptotic cone, not merely the nonflatness of the complete metric. An ALE metric has a flat cone and is not covered by (9).

Combining (7) and (9), every smooth bubble with a nonflat asymptotically conical end has exact Kähler form.

## The resolved conifold is excluded

The small resolution of the ordinary double point is

\[
M_{\mathrm{res}}=\mathcal O_{\mathbf P^1}(-1)^{\oplus2}.
\]

It carries the Candelas–de la Ossa asymptotically conical Ricci-flat Kähler metric, with rate \(-2\) to the nonflat conifold cone. A primary mathematical account is [Conlon–Hein, Example 4.4 and Theorem 4.3](https://arxiv.org/pdf/1205.6347#page=14).

Its exceptional curve \(C\simeq\mathbf P^1\) has

\[
\int_C\omega_{\mathrm{res}}>0.
\]

If this metric arose as the smooth bubble in (3), the two-period proposition would give finite \(L^2\) curvature. Equation (9) gives infinite \(L^2\) curvature instead. Thus this resolved-conifold bubble is impossible under the bounded-Chern-degree hypothesis, even though \(H^4(M_{\mathrm{res}})=0\) made the previous four-period obstruction ineffective.

The same argument excludes every asymptotically conical candidate with a nonflat cone and any nonzero Kähler two-period. It does not require that a limiting exceptional curve deform holomorphically on the compact threefolds: only its topological two-cycle is transported.

## A consequence without conical asymptotics

Return now to the strict Picard-one setting of [primitive-energy-escape.md](primitive-energy-escape.md): \(h^1(\mathcal O_{X_i})=h^2(\mathcal O_{X_i})=0\), and \(H_i\) generates \(\operatorname{Pic}(X_i)/\mathrm{tors}\). That note proves that no nonflat Ricci-flat ALE Kähler threefold can be a smooth shrinking bubble of this sequence.

Suppose a nonflat smooth bubble in this setting additionally has bounded full curvature and Euclidean volume growth:

\[
\sup_M|\operatorname{Rm}_{g_\infty}|\le K<\infty,
\qquad
\operatorname{Vol}_{g_\infty}B(p,R)\ge vR^6\quad(R>0).
\tag{10}
\]

Its total \(L^2\) curvature must be infinite. Otherwise

\[
\int_M|\operatorname{Rm}_{g_\infty}|^3\,dV_{g_\infty}
\le K\int_M|\operatorname{Rm}_{g_\infty}|^2\,dV_{g_\infty}<\infty.
\]

The Ricci-flat ALE theorem of [Bando–Kasue–Nakajima, Theorem 1.5](https://doi.org/10.1007/BF01389045), whose hypotheses and conclusion are reproduced in [Buzano–Yudowitz, Theorem 2.7](https://link.springer.com/article/10.1007/s00209-023-03272-z#Sec2), would make the bubble ALE. This contradicts the preceding exclusion. The same theorem directly excludes finite \(L^3\) curvature.

Consequently (10) implies

\[
\boxed{
[\omega_\infty]=0,
\qquad
\int_M|\operatorname{Rm}|^2=\int_M|\operatorname{Rm}|^3=\infty.
}
\tag{11}
\]

No asymptotically conical hypothesis or classification of non-ALE limits was used here.

In particular, assume the normalized compact metrics have uniformly bounded diameter and unbounded maximum curvature. Rescale at a global curvature maximum:

\[
Q_i=\max_{X_i}|\operatorname{Rm}_{g_i}|\longrightarrow\infty,
\qquad r_i=Q_i^{-1/2}.
\]

The fixed total volume \(1/6\), Ricci-flatness, and the diameter bound give uniform local noncollapse by Bishop–Gromov. The rescaled curvature is bounded by one. Standard injectivity and Ricci-flat derivative estimates then give a complete smooth pointed subsequential limit satisfying (10), with curvature norm one at its basepoint. Parallel complex structures converge too. Thus every such maximum-curvature bubble satisfies (11). A critical-energy bound was not assumed in this argument.

## A necessary separation of scales

Whenever the smooth bubble has infinite \(L^2\) curvature, the rescaled global energies must tend to infinity: a compact subset of the limit can be chosen with arbitrarily large curvature integral and then transferred using smooth convergence. Equation (2) therefore implies

\[
\boxed{
r_i^2d_i^{1/3}\longrightarrow0.
}
\tag{12}
\]

Indeed, a subsequence with \(r_i^2d_i^{1/3}\ge\epsilon>0\) would give \(E_i/r_i^2\le\kappa C_2/\epsilon\). For maximum-curvature bubbles, (12) is equivalently

\[
\frac{Q_i}{d_i^{1/3}}\longrightarrow\infty.
\tag{13}
\]

There is also a direct outer-radius restriction for an actual conical annulus in \(X_i\). Fix a nonflat cone. If, after rescaling by its outer radius \(s_i\), an annulus \(s_i/2<\rho<s_i\) is sufficiently close to that cone in \(C^2\), (8) gives a constant \(c>0\), depending on this cone and the permitted error, such that

\[
c s_i^2\le E_i\le\kappa C_2d_i^{-1/3}.
\]

Hence

\[
s_i\le\sqrt{\kappa C_2/c}\,d_i^{-1/6}.
\tag{14}
\]

The constant is not asserted uniform over cones approaching a flat cone. More fundamentally, (14) bounds the physical outer radius, not the ratio of outer radius to the much smaller bubble scale. Equations (12)–(14) therefore do not bound the depth of an exact conifold neck.

## Scope

The new result removes the resolved conifold and all other nonexact nonflat-cone AC models from the bounded-Chern-degree bubble list. With bounded diameter in the primitive Picard-one setting, every nonflat maximum-curvature bubble must instead be exact Kähler, have infinite critical and subcritical total curvature, and occur at the smaller scale in (12).

The Stenzel smoothing on \(T^*S^3\) has \(H^2=0\), so it has no nonzero two-period to which (4) applies. This note neither constructs it inside a compact sequence satisfying the target assumptions nor excludes that possibility. No degree bound or upper bound on neck depth has been obtained.
