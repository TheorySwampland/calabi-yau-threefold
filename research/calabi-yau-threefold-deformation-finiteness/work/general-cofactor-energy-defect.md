# Vanishing of the cofactor energy defect

Date: 2026-10-27. Status: a quantitative weighted vanishing estimate for the transverse twist and the Fisher-information defect under the direct cofactor \(L^r\) hypothesis, \(r>2\), and the actual fixed-volume curvature bound. No convergence of derivatives, inverse-density bound, or metric-trace moment beyond cohomological \(L^1\) is assumed. Converting the intrinsic weighted estimate to a global holomorphic line remains open; independent mathematical review remains pending.

The [preceding curvature note](general-ricci-flat-cofactor-rigidity.md) isolated a nonnegative Fisher term in a Schur-complement identity. That term can be controlled by a second identity: apply the Gauss equation to a fixed holomorphic transverse surface, then integrate with the divergence-free cofactor of its induced metric. A small positive power of the transverse determinant makes both the twist and the Fisher term appear with the same sign.

## Result

Let \(\omega_t\in\alpha+tH\) be the Ricci-flat path on the compact Calabi–Yau threefold, with \(\nu(\alpha)=2\) and \(c_2(X)\cdot\alpha=0\). Fix a smooth volume measure \(\mu\) determined by the holomorphic volume form, and write

\[
d_t=\det(g_0^{-1}g_t)\asymp t,
\qquad S_t=\operatorname{adj}(g_0^{-1}g_t).
\tag{ED1}
\]

Assume

\[
\sup_t\|S_t\|_{L^r(\mu)}<\infty
\quad\text{for some }r>2.
\tag{ED2}
\]

The actual geometric hypotheses supply

\[
\sup_t\int_X\operatorname{tr}_{g_0}g_t\,d\mu<\infty,
\qquad
\sup_t\int_X|\operatorname{Rm}(g_t)|_{g_t}^2\,d\mu<\infty.
\tag{ED3}
\]

The first bound is cohomological. The second is the normalized Chern–Weil identity: \(c_2(X)\cdot[\omega_t]=t\,c_2(X)\cdot H\) and \(\int_X\omega_t^3\asymp t\). See [the normalization in the preceding note](general-ricci-flat-cofactor-rigidity.md#the-normalized-curvature-bound), or [Tosatti's Chern–Weil formula, page 762](https://ems.press/content/serial-article-files/31676?nt=1#page=8).

On a holomorphic volume coordinate ball with coordinates \((z,w_1,w_2)\), put

\[
E=\ker dz,
\quad G_t=g_t|_E,
\quad \sigma_t=\det G_t,
\quad q_t=d_t/\sigma_t.
\tag{ED4}
\]

Here and below the same letters \(S_t,d_t\) denote the corresponding cofactor tensor and determinant in the volume coordinates. Smooth fixed changes of frame affect only constants in (ED2)–(ED3). Let \(v_t\) be the unique vector satisfying \(dz(v_t)=1\) and \(g_t(v_t,\overline E)=0\). Thus \(|v_t|_{g_t}^2=q_t\). Define

\[
\begin{aligned}
\mathcal R_t&=S_t-\sigma_t v_t\otimes\overline v_t=d_tG_t^{-1}
&&\text{on }E^*,\\
f_t&=\log\sigma_t,\\
B_t&=\overline\partial_Ev_t\in E\otimes\overline E^*,\\
\mathcal F_t&=q_t|\partial_Ef_t|_{G_t}^2
=\sigma_t^{-1}\mathcal R_t(\partial f_t,\overline\partial f_t).
\end{aligned}
\tag{ED5}
\]

For every compact \(K\) in the coordinate ball and every

\[
0<\eta<\frac{r-2}{2},
\qquad a=1-\frac{\eta}{r-2}\in(1/2,1),
\tag{ED6}
\]

there is a constant independent of \(t\) such that

\[
\boxed{
\int_K\sigma_t^{2+\eta}
\left(|B_t|_{G_t}^2+\eta\mathcal F_t\right)d\mu
\le C_{K,\eta}\left(d_t+d_t^a\right)
\longrightarrow0.
}
\tag{ED7}
\]

This proves weighted vanishing of the Fisher defect itself, as well as the transverse antiholomorphic variation. It does not require the rank-one compactness theorem to have been applied first. In particular, no scalar second-moment defect is silently removed: (ED7) is an estimate along the actual approximating metrics.

The proportional-square and no-null-prime hypotheses are not used in this local energy estimate. They remain available for the regularity and global continuation step.

## The transverse Gauss identity

For fixed \(z\), the slice with tangent bundle \(E\) is a holomorphic surface with induced Kähler metric \(G_t\). At a point use a constant holomorphic shear preserving \(dz\) to make \(v_t=\partial_z\) and the mixed metric block zero. Let \(\mathrm{II}_t\) be the complex second fundamental form of this surface.

With the curvature convention

\[
\operatorname{HSC}_{g_t}(v_t)
=\frac{R(v_t,\overline v_t,v_t,\overline v_t)}{|v_t|_{g_t}^4},
\]

Ricci-flatness gives

\[
\sum_{a,b\in E}R_{a\overline a b\overline b}
=\operatorname{HSC}_{g_t}(v_t)
\tag{ED8}
\]

in a \(g_t\)-unitary frame. Indeed, the sum of the mixed terms is the negative of the pure normal term by \(\operatorname{Ric}(v_t,\overline v_t)=0\), while the total scalar curvature is zero. The Gauss equation and the surface Ricci formula therefore give

\[
-\operatorname{tr}_{G_t}\partial_E\overline\partial_E f_t
=\operatorname{HSC}_{g_t}(v_t)-|\mathrm{II}_t|^2.
\tag{ED9}
\]

Metric compatibility identifies \(B_t\) with the adjoint of the second fundamental form, with

\[
|B_t|_{G_t}^2=q_t|\mathrm{II}_t|^2.
\tag{ED10}
\]

For example, at the point with zero mixed block,

\[
g_t(\overline\partial_{\overline e_a}v_t,\overline e_b)
=-q_t\,\overline{\Gamma^z_{ab}},
\]

which gives (ED10) by contraction with \(G_t^{-1}\). Combining (ED9)–(ED10) yields the exact positive-twist identity

\[
\boxed{
\sigma_t^2|B_t|_{G_t}^2
=d_t\sigma_t\operatorname{HSC}_{g_t}(v_t)
+\sigma_t\mathcal R_t:\partial_E\overline\partial_E\log\sigma_t.
}
\tag{ED11}
\]

All Hessians in this note are coefficient Hessians; the common fixed factor \(i\) is omitted. The expression in (ED11) is unchanged by the constant coordinate shear used in its derivation.

## Piola integration

Set

\[
A_t=\sigma_t\mathcal R_t=d_t\operatorname{adj}G_t.
\tag{ED12}
\]

Since \(G_t\) is the complex Hessian of the restricted local Kähler potential, its cofactor is divergence-free in the transverse variables:

\[
\sum_a\partial_{w_a}A_t^{a\overline b}=0,
\qquad
\sum_b\partial_{\overline w_b}A_t^{a\overline b}=0.
\tag{ED13}
\]

Dependence on \(z\) causes no extra term, because \(A_t\) has only transverse components. Thus for every smooth compactly supported test function \(\phi\), integration by parts twice in the transverse variables gives

\[
\int\phi A_t:\partial_E\overline\partial_E u\,d\mu
=\int u A_t:\partial_E\overline\partial_E\phi\,d\mu.
\tag{ED14}
\]

Use the elementary identity

\[
\sigma_t^\eta\partial\overline\partial f_t
=\frac1\eta\partial\overline\partial(\sigma_t^\eta)
-\eta\sigma_t^\eta\partial f_t\otimes\overline\partial f_t.
\tag{ED15}
\]

Multiplying (ED11) by \(\phi\sigma_t^\eta\), and using (ED14)–(ED15), gives

\[
\boxed{
\begin{aligned}
&\int\phi\sigma_t^{2+\eta}
\left(|B_t|_{G_t}^2+\eta\mathcal F_t\right)d\mu\\
&\quad=d_t\int\phi\sigma_t^{1+\eta}
\operatorname{HSC}_{g_t}(v_t)\,d\mu
+\frac1\eta\int\sigma_t^\eta A_t:
\partial_E\overline\partial_E\phi\,d\mu.
\end{aligned}
}
\tag{ED16}
\]

Both terms on the left are nonnegative for \(\phi\ge0\). The Fisher term has not been estimated by discarding derivatives of a vanishing coefficient; it has been moved to the positive side of an exact integration identity.

## Quantitative bound

In these coordinates, \(\sigma_t\le C|S_t|\). Since \(2+2\eta<r\), (ED2)–(ED3) and Cauchy–Schwarz give

\[
d_t\int\phi\sigma_t^{1+\eta}
|\operatorname{HSC}_{g_t}(v_t)|\,d\mu
\le C_\phi d_t
\|\sigma_t\|_{L^{2+2\eta}}^{1+\eta}
\|\operatorname{Rm}(g_t)\|_{L^2(\mu)}
\le C_{\phi,\eta}d_t.
\tag{ED17}
\]

The cutoff term uses exactly the available first metric moment. In complex transverse dimension two, \(\operatorname{adj}G_t\) has the same trace as \(G_t\). Therefore

\[
\int|A_t|\,d\mu
\le Cd_t\int\operatorname{tr}G_t\,d\mu
\le Cd_t.
\tag{ED18}
\]

Also \(0\le\mathcal R_t\le S_t\), so

\[
|A_t|\le C|S_t|^2.
\tag{ED19}
\]

For \(a\) in (ED6), the exponents satisfy \(2(1-a)+\eta=r(1-a)\). Hence

\[
\begin{aligned}
\int\sigma_t^\eta|A_t|\,d\mu
&\le C\int|A_t|^a|S_t|^{r(1-a)}\,d\mu\\
&\le C\left(\int|A_t|\,d\mu\right)^a
\left(\int|S_t|^r\,d\mu\right)^{1-a}
\le C_\eta d_t^a.
\end{aligned}
\tag{ED20}
\]

Take \(\phi\ge0\) equal to one on \(K\), with fixed compact support. Combining (ED16)–(ED20) proves (ED7).

The estimate uses the threefold cohomological trace bound only in (ED18); no \(L^2\) trace estimate is hidden in the interpolation. The corresponding local identities also hold in higher complex dimension, but their global application is not pursued here.

## Intrinsic antiholomorphic energy

The entire antiholomorphic derivative of \(v_t\), not just its restriction to \(E\), has a useful interpretation. Since \(dz(v_t)=1\), \(\overline\partial v_t\) takes values in \(E\). At a point where the mixed block is zero, the Kähler and determinant identities give

\[
\overline\partial_{\overline v_t}v_t
=q_tG_t^{-1}\overline\partial_E f_t
\]

up to the immaterial sign convention for the mixed block. Consequently

\[
|\overline\partial v_t|_{g_t}^2
=|B_t|_{G_t}^2+\mathcal F_t.
\tag{ED21}
\]

Thus (ED7) implies

\[
\int_K\sigma_t^{2+\eta}|\overline\partial v_t|_{g_t}^2\,d\mu
\longrightarrow0.
\tag{ED22}
\]

Equivalently, take the cofactor column \(V_t=\sum_iS_t^{i\overline z}\partial_i=\sigma_tv_t\), and let \(\Pi_t\) be the \(g_t\)-orthogonal projection onto \(\mathbf Cv_t\). The derivative of \(\sigma_t\) is removed by the normal projection, giving

\[
\int_K\sigma_t^\eta
|(I-\Pi_t)\overline\partial V_t|_{g_t}^2\,d\mu
\longrightarrow0.
\tag{ED23}
\]

This is an intrinsic approximate holomorphic-line estimate. Its metric is still \(g_t\), which degenerates. It is not the fixed-background Sobolev estimate required in the usual weakly holomorphic subbundle theorem.

## Comparison with the local obstruction

For the explicit local Ricci-flat family from [the preceding note](general-ricci-flat-cofactor-rigidity.md#a-local-ricci-flat-obstruction),

\[
D=1-|z|^2,
\qquad\sigma_t=D^{-1},
\qquad |B_t|_{G_t}^2=D^{-2},
\qquad \mathcal F_t=0,
\qquad \operatorname{HSC}_{g_t}(v_t)=\frac1{tD^3}.
\tag{ED24}
\]

The curvature term in (ED16) then remains nonzero: \(d_t\sigma_t^{1+\eta}\operatorname{HSC}=D^{-4-\eta}\). This agrees exactly with the positive twist on the left. The example's normalized curvature energy diverges like \(t^{-2}\), so it fails (ED3). The new estimate therefore uses the actual Chern-null information that the local obstruction lacks.

## The conversion boundary

On a region where \(\sigma_t\ge\delta>0\), write \(m_t=\operatorname{tr}G_t\). If the eigenvalues of \(G_t\) are \(\lambda_1,\lambda_2\), then

\[
\frac{\lambda_{\min}}{\lambda_{\max}}
\ge\frac{\sigma_t}{m_t^2},
\qquad
\sigma_t^{2+\eta}|B_t|_{G_t}^2
\ge\frac{\sigma_t^{3+\eta}}{m_t^2}|B_t|_0^2.
\tag{ED25}
\]

Only \(\int m_t\le C\) is presently known. Hölder therefore converts (ED7) to convergence of \(B_t\) in \(L^{2/3}\) on \(\{\sigma_t\ge\delta\}\), which is below the distributional threshold. If a trace \(L^p\) estimate were available, the same calculation would give the exponent \(2p/(p+2)\); \(p=2\) is the first value reaching ordinary \(L^1\). No such trace estimate is asserted here.

Sets where \(m_t\) is large have small volume, but derivatives can concentrate on them. Cutting them out introduces boundary derivatives that are not controlled merely by their volume. The Fisher estimate does control the natural determinant-cutoff energy, but it does not by itself control the condition number of \(G_t\).

There is additional structure available for a possible compensated-compactness step: the cofactor columns satisfy the Piola equation, so

\[
\eta_t=\iota_{V_t}\Omega
\quad\text{satisfies}\quad
\partial\eta_t=0.
\tag{ED26}
\]

The retained root also supplies a positive closed current with continuous potentials and an absolutely continuous rank-two transverse part. These constraints may rule out a singular direction defect that a bare \(L^{2/3}\) estimate would permit, but that implication has not been established. The target is now to pass the approximate holomorphic-line estimate (ED23) through the high-condition-number set, or replace it by a fixed-background \(\overline\partial\) argument. Global meromorphic continuation across the zero-density set remains a subsequent problem.

## Curvature cutoff

There is a complementary localization estimate in [the connection note](general-cofactor-connection-estimate.md#curvature-cutoff-with-vanishing-boundary). Set \(K_t=|\operatorname{Rm}(g_t)|_{g_t}\), and let \(f_M(s)=\chi(s/M)\), where \(\chi\) is smooth, takes values in \([0,1]\), equals one on \([0,1]\), and vanishes on \([2,\infty)\). The Ricci-flat curvature inequality \(\Delta_{g_t}K_t\ge-C K_t^2\), applied to a convex function with second derivative \(|f_M'|^2\), gives

\[
\int_X\Gamma_t(f_M(K_t))\,d\mu\le C\frac{d_t}{M}.
\tag{ED27}
\]

Since \(dT_t=0\) and \(|S_t\,df|^2\le(\operatorname{tr}S_t)\Gamma_t(f)\), this implies

\[
\boxed{
\|d(f_M(K_t)T_t)\|_{L^1(g_0,\mu)}
\le C\sqrt{d_t/M}.
}
\tag{ED28}
\]

The lost cofactor mass obeys

\[
\int_X(1-f_M(K_t))\operatorname{tr}S_t\,d\mu
\le C M^{-2(1-1/r)}.
\tag{ED29}
\]

After direct rank-one compactness, each fixed-\(M\) weak limit is a positive closed \(L^r\) subcurrent of \(T\), directed by the same measurable line. These subcurrents approximate \(T\) in coefficient \(L^1\) as \(M\to\infty\). The quantitative estimates also hold for \(M=M_t\to\infty\).

This localization controls the current boundary of a curvature cutoff. It does not create an open set with uniformly bounded curvature or a fixed-coordinate gauge estimate. Combining it with (ED23) is a concrete remaining route to weak holomorphicity; that combination is not yet a proof.

## Global continuation

The [capacity and extension note](general-cofactor-root-energy-extension.md) separates the next global step from weak local holomorphicity. The closed cofactor defines a conservative recurrent Dirichlet form, but its polar sets can include real hypersurfaces tangent to the line, so zero capacity does not imply meromorphic removability.

It also gives an exact smooth local root whose direction is \(\mathbf C(\partial_w+e^{1/z}\partial_u)\) off \(\{z=0\}\), with a cofactor vanishing to infinite order on that divisor. The direction is holomorphic there and its canonical leaf metric is flat, yet it has no meromorphic continuation. The root restricts to zero on the divisor. This example does not satisfy an asserted compact Ricci-flat energy bound; it identifies the additional information that a global continuation theorem must use. A proof that every divisorial nonextension locus in the actual path is fully \(\alpha\)-null would use the no-null-prime hypothesis, but that implication and the analyticity of the exceptional set remain unproved.

Continuation on 2026-10-27: [global logarithmic cutoffs](general-cofactor-global-integrability.md) give an unconditional closed finite-part/concentration decomposition. [Curvature compactness](general-cofactor-curvature-saturation.md) makes every Borel curvature weight of the finite part closed. The [differential-inclusion note](general-cofactor-differential-inclusion.md) proves a singular-root polar and classical-interface restriction, while isolating the nilpotent derivative defect. Fisher control bounds transverse flux, not the full boundary of a determinant-truncated current.
