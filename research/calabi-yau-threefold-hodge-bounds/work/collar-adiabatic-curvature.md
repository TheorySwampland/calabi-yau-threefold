# Collar adiabatic curvature

Batch-forty-three topological consequence: the [collar Chern restriction theorem](collar-chern-restriction.md) uses these estimates to prove c₂(X)|_H=p₁(TH)=0 over ℚ and ℝ on each active compact collar level. The argument removes uncontrolled transverse curvature by wedging with dh; it does not require metric or gauge convergence or give global extension.

## Status

This batch-42 note gives a new quantitative consequence of a smooth representative of a boundary class, and a stronger consequence on a localized holomorphic collar. The arguments are complete below, pending independent review. Accepted endpoint and collar inputs are not re-audited.

For the explicit Kähler forms $\omega_t=\beta+t\omega$, Hermitian–Yang–Mills metrics on the fixed holomorphic cotangent bundle give

$$
\int_K |F_{t,\mathrm{leaf}}|^2\,dV_\omega=O(t)
$$

on every compact subset of the rank-one locus of $\beta$. On a collar, the conormal's second fundamental form additionally satisfies

$$
\int_K |\mathcal B_{t,\mathrm{leaf}}|^2\,dV_\omega=O(t^{1/2}).
$$

The fiber norms here use the actual bundle metrics $h_t$, without a uniform comparison to a fixed bundle metric. Thus the conormal becomes parallel along the leaves in this integral sense. The proof also gives an $O(t^{1/2})$ bound for the $L^1$ norm of the induced leafwise cotangent curvature.

These estimates do not produce a globally extended conormal. Mixed curvature is only bounded in $L^2$, and purely transverse curvature can have an $L^2$ square of order $t^{-1}$. Control of the bundle metrics, transverse variation, and compatible gauges remains missing. No radical bound or existence of a smooth boundary representative is claimed.

## Setting

Let $X$ be the smooth compact projective Calabi–Yau threefold in the accepted endpoint. Fix a Kähler form $\omega$. Let $\beta$ be a nonzero smooth closed semipositive real $(1,1)$-form such that

$$
[\beta]^2=0,\qquad c_2(X)[\beta]=0.
$$

Positivity gives $\beta^2=0$ pointwise. Thus $\beta$ has rank one on the open set

$$
U=\{\beta\ne0\}
$$

and rank zero elsewhere. Write $\mathcal F=\ker\beta$ on $U$. For the first estimate, this is only a smooth complex rank-two distribution; holomorphicity is not assumed.

A smooth semipositive representative of any rational boundary class supplies these hypotheses, if such a representative exists. For the second estimate, use the accepted localized collar

$$
\beta=i\chi(h)\theta\wedge\overline\theta,
\qquad \theta=2\partial h,
$$

where $h\colon N\to I$ is a regular proper pluriharmonic collar, $\theta$ is a nowhere-zero closed holomorphic one-form on $N$, and $\operatorname{supp}\beta\Subset N$. The form extends smoothly by zero to $X$. Its class is a positive multiple of the chosen boundary class. This collar follows from two distinct smooth semipositive representatives under the accepted endpoint assumptions; see [Single-collar conormal cohomology](single-collar-conormal-cohomology.md).

All estimates are made on the smooth compact $X$. No additional regularity at the canonical singularities of its contraction is needed.

## Bundle metric

Set

$$
\omega_t=\beta+t\omega,\qquad 0<t\le1,
$$

and let $E=\Omega_X^1$. For each $t$ there is a smooth Hermitian metric $h_t$ on $E$ whose Chern connection $D_t$ has curvature $F_t$ satisfying

$$
F_t^{0,2}=0,\qquad \Lambda_{\omega_t}F_t=0,
\qquad \operatorname{tr}F_t=0.
$$

Here is the existence argument. A Ricci-flat Kähler metric in $[\omega_t]$ makes $E$ Hermitian–Einstein of slope zero. Hence $E$ is polystable for that Kähler class. Slope stability depends on the class, so the Donaldson–Uhlenbeck–Yau theorem supplies a Hermitian–Einstein bundle metric for the particular background form $\omega_t$ as well. The determinant bundle is holomorphically trivial. Its induced metric has harmonic logarithm by the trace of the Hermitian–Einstein equation, so its curvature vanishes. The standard existence inputs are [Yau's Calabi theorem](https://doi.org/10.1002/cpa.3160310304) and [Uhlenbeck–Yau](https://doi.org/10.1002/cpa.3160390714).

The metric $h_t$ is a metric on the fixed holomorphic bundle $\Omega_X^1$. It need not be the cotangent metric induced by the background $\omega_t$. In particular, estimates below do not assert a bound on its condition number relative to a fixed Hermitian metric.

We use the ordinary unitary-connection norm, with

$$
c_2(E,h_t)=\frac{1}{8\pi^2}\operatorname{tr}(F_t\wedge F_t)
$$

when $\operatorname{tr}F_t=0$. Since $F_t$ is primitive of type $(1,1)$ on a threefold, the Kähler star identity gives

$$
\begin{aligned}
\int_X |F_t|^2_{h_t,\omega_t}\,dV_{\omega_t}
&=8\pi^2\int_X c_2(E)\wedge\omega_t\\
&=C_0t,\qquad
C_0=8\pi^2\int_X c_2(X)\wedge\omega.
\end{aligned}
\tag{1}
$$

Here $c_2(E)=c_2(X)$ and $c_2(X)[\beta]=0$. The pointwise norm decomposition below extracts directional information from (1) in the fixed geometry of the collar.

## Directional energy

At a point of $U$, choose an $\omega$-unitary coframe $\zeta_1,\zeta_2,\zeta_3$ such that

$$
\omega=i\sum_{j=1}^3\zeta_j\wedge\overline\zeta_j,
\qquad
\beta=ib\,\zeta_1\wedge\overline\zeta_1,
\qquad b>0.
$$

The indices $2,3$ are tangent to $\mathcal F$. Write

$$
F_t=\sum_{j,k}(F_t)_{j\bar k}\,
\zeta_j\wedge\overline\zeta_k.
$$

The coefficients are measured with the Hilbert–Schmidt norm from $h_t$. Put

$$
\begin{aligned}
P_t&=\sum_{a,b=2}^3\|(F_t)_{a\bar b}\|_{h_t}^2,\\
M_t&=\sum_{a=2}^3\|(F_t)_{1\bar a}\|_{h_t}^2,\\
T_t&=\|(F_t)_{1\bar1}\|_{h_t}^2.
\end{aligned}
$$

The eigenvalues of $\omega_t$ relative to $\omega$ are $(b+t,t,t)$. Therefore

$$
|F_t|^2_{h_t,\omega_t}\,dV_{\omega_t}
=\left((b+t)P_t+2tM_t+
\frac{t^2}{b+t}T_t\right)dV_\omega.
\tag{2}
$$

This is an exact pointwise identity. It follows by multiplying the coefficient weight $(\lambda_j\lambda_k)^{-1}$ in the curvature norm by $\lambda_1\lambda_2\lambda_3=(b+t)t^2$ in the volume form.

**Proposition.** For every compact $K\Subset U$ there is a constant $C_K$, independent of $t$, such that

$$
\int_K P_t\,dV_\omega\le C_Kt.
\tag{3}
$$

More globally,

$$
\int_U bP_t\,dV_\omega\le C_0t.
\tag{4}
$$

**Proof.** Every summand in (2) is nonnegative. Integrate over $U$ and use (1), obtaining (4). The function $b=\operatorname{tr}_\omega\beta$ has a positive minimum on $K$, which gives (3). ∎

This assertion needs only one smooth semipositive representative. It does not require the null distribution to be holomorphic, a second representative, or a real-analytic coefficient.

For comparison, (1)–(2) give only

$$
\int_K M_t\,dV_\omega=O(1),\qquad
\int_K T_t\,dV_\omega=O(t^{-1}).
\tag{5}
$$

The latter follows from the uniform upper bound on $b$ and $0<t\le1$. The Hermitian–Einstein equation additionally reads

$$
(F_t)_{2\bar2}+(F_t)_{3\bar3}
=-\frac{t}{b+t}(F_t)_{1\bar1},
$$

but supplies no bound on transverse derivatives of the connection.

## Conormal variation

Now assume $\beta$ is a localized collar. On $N$ the nowhere-zero form $\theta$ spans a holomorphic line subbundle

$$
S=\mathscr O_N\theta\subset E|_N.
$$

Let $P_t^S$ denote the $h_t$-orthogonal projection to $S$, and let $\mathcal B_t$ be the second fundamental form of this holomorphic subbundle for $D_t$. Thus

$$
\mathcal B_t\in
\mathcal A^{1,0}\bigl(N,\operatorname{Hom}(S,S^{\perp_{h_t}})\bigr).
$$

With the same base coframe as above, set

$$
|\mathcal B_{t,\mathrm{leaf}}|^2
=\|\mathcal B_t(\zeta_2^\vee)\|^2
+\|\mathcal B_t(\zeta_3^\vee)\|^2.
$$

All norms on the Hom bundle are induced by $h_t$. Introduce the fixed positive mass

$$
V_\beta=\int_N b\,dV_\omega
=\frac12\int_X\beta\wedge\omega^2.
$$

**Proposition.** The second fundamental form satisfies

$$
\int_N b|\mathcal B_{t,\mathrm{leaf}}|^2\,dV_\omega
\le \sqrt{2C_0V_\beta}\,t^{1/2}.
\tag{6}
$$

Consequently, for every compact $K\Subset\{\chi(h)>0\}$,

$$
\int_K |\mathcal B_{t,\mathrm{leaf}}|^2\,dV_\omega
=O_K(t^{1/2}).
\tag{7}
$$

**Proof.** Give $S$ its induced metric. Since $\theta$ is a global holomorphic frame on $N$, its first Chern form is exact there. Since $\beta\wedge\omega$ is closed and compactly supported in $N$, Stokes' theorem gives

$$
\int_N c_1(S,h_t|_S)\wedge\beta\wedge\omega=0.
\tag{8}
$$

The curvature formula for a holomorphic subbundle, evaluated on a unit vector spanning $S$, says

$$
(F_{S,t})_{a\bar a}
=\operatorname{tr}\bigl(P_t^S(F_t)_{a\bar a}\bigr)
-\|\mathcal B_t(\zeta_a^\vee)\|^2.
$$

After inserting $c_1(S)=iF_{S,t}/(2\pi)$ in (8), this yields the exact identity

$$
\int_N b|\mathcal B_{t,\mathrm{leaf}}|^2\,dV_\omega
=\int_N b\,\operatorname{tr}\left(
P_t^S\bigl((F_t)_{2\bar2}+(F_t)_{3\bar3}\bigr)
\right)dV_\omega.
\tag{9}
$$

An orthogonal rank-one projection has Hilbert–Schmidt norm one in the metric defining it. Therefore the absolute value of the integrand on the right, without $b$, is at most $\sqrt{2P_t}$. Applying Cauchy–Schwarz and (4) gives

$$
\begin{aligned}
\int_N b|\mathcal B_{t,\mathrm{leaf}}|^2\,dV_\omega
&\le\sqrt2
\left(\int_N bP_t\,dV_\omega\right)^{1/2}
\left(\int_N b\,dV_\omega\right)^{1/2}\\
&\le\sqrt{2C_0V_\beta}\,t^{1/2}.
\end{aligned}
$$

This proves (6). A positive lower bound for $b$ on $K$ proves (7). No comparison between $h_t$ and a fixed bundle metric was used. ∎

Thus the squared $L^2$ norm is $O(t^{1/2})$, or equivalently the $L^2$ norm is $O(t^{1/4})$. These exponents should not be interchanged.

## Induced leafwise connection

On the collar, the holomorphic quotient

$$
Q=E|_N/S\simeq\Omega_{\mathcal F}^1
$$

is the cotangent bundle along the regular holomorphic foliation $\mathcal F=\ker\theta$. Give it the quotient metric from $h_t$. The quotient curvature formula expresses its curvature as the orthogonal compression of $F_t$ plus a quadratic expression in $\mathcal B_t$. In leaf directions this gives a pointwise estimate, with a universal constant $c$,

$$
|F_{Q,t,\mathrm{leaf}}|
\le |F_{t,\mathrm{leaf}}|
+c|\mathcal B_{t,\mathrm{leaf}}|^2.
$$

Combining (4), (6), and Cauchy–Schwarz yields

$$
\int_N b|F_{Q,t,\mathrm{leaf}}|\,dV_\omega
=O(t^{1/2}).
\tag{10}
$$

For each compact $K$ in the active collar,

$$
\int_K |F_{Q,t,\mathrm{leaf}}|\,dV_\omega
=O_K(t^{1/2}).
\tag{11}
$$

The dual metrics on the leafwise tangent bundle give the same estimate. These are genuine leafwise Chern connections: restricting the quotient holomorphic bundle and its metric to a leaf commutes with the Chern-connection construction. Equation (11) asserts small curvature in integral norm; it does not identify a limiting flat metric or connection on a leaf.

## Extension gap

The accepted [single-collar obstruction](single-collar-conormal-cohomology.md) rules out an actual global conormal extension by producing a nonzero $H^1$ class in a scalar-acyclic boundary twist. The present result supplies a new analytic feature of that same local conormal: it is asymptotically parallel in leaf directions for explicitly constructed global Hermitian–Yang–Mills connections.

The remaining limitations are precise.

* The norm on the bundle varies with $h_t$. Fixing its determinant does not bound the ratio of its eigenvalues.
* The mixed curvature bound in (5) does not tend to zero, and the transverse curvature bound permits divergence.
* The second fundamental estimate controls only differentiation along $\ker\theta$. There is no estimate here for its transverse derivative.
* Small integral curvature on the collar supplies neither gauges compatible across all leaves nor an extension across the complement of the collar.

Consequently these estimates cannot yet be substituted for the extension hypothesis in the degree-one cohomological contradiction. They isolate a concrete remaining analytic task: obtain transverse and gauge control compatible with the fixed holomorphic bundle, sufficient to turn the local conormal into a global coherent subsheaf. This note does not assume that control.
