# Rank one Chern energy under a diameter bound

Date: 2026-10-12.

Status: a derived theorem from Chen–Donaldson's three-dimensional energy estimate and noncollapsed Einstein convergence, with the full argument below. This deduction remains subject to independent review. The diameter hypothesis is essential to the present argument; an unconditional rank-one gap is not established. The higher-rank counterexample is recorded in [chern-energy.md](chern-energy.md).

## Theorem

For every $D>0$ there exists $\varepsilon(D)>0$ such that every connected closed nonflat Ricci-flat Kähler threefold $(M,g,\omega)$ satisfying

$$
\operatorname{Vol}_g(M)=1,\qquad
\operatorname{diam}_g(M)\leq D,\qquad
b_1(M)=0,\qquad b_2(M)=1
$$

satisfies

$$
\boxed{\int_M|\operatorname{Rm}_g|^2\,dV_g\geq\varepsilon(D).}
$$

Here Betti numbers have real coefficients. Simple connectedness is unnecessary. The vanishing of $b_1$ is used to separate a transferred spherical-space-form link. Projectivity and an integral Kähler class are unnecessary for this metric statement.

For a projective threefold in the target class, $b_1=0$ and $b_2=h^{1,1}=\rho$. Consequently this applies to its nonflat Ricci-flat metric whenever $\rho=1$ and the unit-volume diameter is bounded by $D$. Chern–Weil theory converts the conclusion into the corresponding positive lower bound for $c_2(M)\cdot[\omega]$, with a universal normalization factor.

## Literature input

The main source is [Chen–Donaldson, *Volume estimates for Kähler–Einstein metrics: the three-dimensional case*, Journal of Differential Geometry 93 (2013), 175–189](https://archive.ymsc.tsinghua.edu.cn/pacm_download/21/958-JDG-93-2-a1-che.pdf), abbreviated CD below. Its standing hypothesis allows $\operatorname{Ric}=0$ and requires a volume noncollapse constant $\kappa$. It does not require an integral polarization.

* CD, p. 177, says that a domain $U$ **carries homology** when $H_2(\partial U;\mathbb R)\to H_2(U;\mathbb R)$ is not surjective. This property is monotone under inclusion: a subdomain carrying homology forces the containing domain to carry homology.
* CD, Proposition 1, p. 178, supplies $\delta_0(\kappa),K(\kappa)>0$: if $B(x,r)$ carries no homology and $r^{-2}\int_{B(x,r)}|\operatorname{Rm}|^2\leq\delta_0$, then $|\operatorname{Rm}|\leq Kr^{-2}$ on $B(x,r/3)$.
* CD, Propositions 3–5, pp. 178–180, identify noncollapsed small-energy metric-cone limits in complex dimension three as $\mathbb C^3/\Gamma$, with $\Gamma\subset U(3)$ acting freely on $S^5$, and give smooth convergence on regular annuli.

The general convergence input is noncollapsed Einstein compactness and regularity, as used in CD: convergence is smooth on compact subsets of the regular set. A Euclidean tangent cone marks a regular point. See also [Anderson, *Convergence and rigidity of manifolds under Ricci curvature bounds*, Inventiones Mathematicae 102 (1990), 429–445](https://doi.org/10.1007/BF01233434).

The different Chen–Donaldson paper on complex-structure rigidity, JDG 93 (2013), 191–201, imposes additional positivity and integrality assumptions in its main theorem. That theorem is not an input here.

## Symplectic cut lemma

Let $(M,\omega)$ be a connected closed Kähler threefold with $b_1(M)=0$ and $b_2(M)=1$. Suppose a connected embedded hypersurface $\Sigma\simeq S^5/\Gamma$, for a finite group acting freely and preserving orientation, bounds a compact region $W$. Orient $\Sigma$ as $\partial W$ and let $E$ be the complementary compact region, so that $\partial E=-\Sigma$.

Real cohomology of the link vanishes in degrees one and two. In particular, choose $\theta$ with $d\theta=\omega|_\Sigma$, and define

$$
I(\Sigma,\omega)=\int_\Sigma\theta\wedge\omega^2.
$$

The value is independent of the choice of primitive. Assume $I(\Sigma,\omega)>0$. Then

$$
H_2(W;\mathbb R)=0.
$$

Indeed, if $H^2(E;\mathbb R)=0$, write $\omega=d\beta$ on $E$. The restrictions of $\beta$ and $\theta$ differ by an exact one-form on $\Sigma$, giving

$$
0<\int_E\omega^3
=\int_{\partial E}\beta\wedge\omega^2
=-I(\Sigma,\omega)<0,
$$

a contradiction. Hence $b_2(E)\geq1$. Mayer–Vietoris and $H_1(\Sigma;\mathbb R)=H_2(\Sigma;\mathbb R)=0$ give

$$
H_2(M;\mathbb R)
\simeq H_2(W;\mathbb R)\oplus H_2(E;\mathbb R).
$$

Since $b_2(M)=1$, it follows that $b_2(W)=0$.

The role of $b_1(M)=0$ is to guarantee separation when the hypersurface is constructed. A connected two-sided oriented hypersurface in a closed oriented manifold is nonseparating only if some loop has nonzero algebraic intersection with it. This would give a nonzero class in $H^1(M;\mathbb R)$. Thus the transferred connected link separates $M$ into the two regions used above.

## Proof

### Limit with zero curvature on its regular set

Suppose the theorem fails. There are manifolds $(M_i,g_i,\omega_i)$ satisfying its assumptions with

$$
\mathcal E_i=\int_{M_i}|\operatorname{Rm}_{g_i}|^2\,dV_{g_i}\longrightarrow0.
$$

Bishop–Gromov comparison gives the uniform bound

$$
\operatorname{Vol}_{g_i}B(x,r)\geq D^{-6}r^6
\quad(0<r\leq\operatorname{diam}_{g_i}M_i).
$$

After a subsequence there is a compact noncollapsed Gromov–Hausdorff limit $Y$. Smooth Einstein convergence on its regular set and $\mathcal E_i\to0$ imply that the regular metric is flat. On any region of smooth metric convergence the parallel tensors $J_i$ and $\omega_i$ also converge after passing to a subsequence, so the smooth limit is Kähler.

If $Y$ is entirely regular, convergence is smooth globally through diffeomorphisms. The limit is a closed flat manifold. By Bieberbach it has a finite torus cover. Transfer this same cover to every sufficiently late $M_i$. Every Ricci-flat metric on a six-dimensional torus is flat: its six independent harmonic one-forms are parallel by Bochner, and their evaluations give a parallel coframe. Thus $g_i$ is flat, contradicting the hypothesis. It remains to exclude a singular point of $Y$.

### Tangent cone and diagonal choice

Choose $p\in\operatorname{Sing}(Y)$ and tangent scales $r_j\downarrow0$ such that $(Y,r_j^{-1}d_Y,p)$ converges to a metric cone $C$. Choose indices $i(j)$ sufficiently large that, for points $p_j\in M_{i(j)}$ tending to $p$,

$$
(M_{i(j)},r_j^{-2}g_{i(j)},p_j)
\longrightarrow(C,o)
$$

on every bounded set, and simultaneously

$$
r_j^{-2}\mathcal E_{i(j)}\longrightarrow0.
$$

This is a diagonal choice: for each fixed tangent scale one may pass arbitrarily far along the original sequence. The second limit must be imposed; unscaled $\mathcal E_i\to0$ alone would not control shrinking scales.

Write $g'_j=r_j^{-2}g_{i(j)}$ and $\omega'_j=r_j^{-2}\omega_{i(j)}$. In real dimension six,

$$
\int_{M_{i(j)}}|\operatorname{Rm}_{g'_j}|^2\,dV_{g'_j}
=r_j^{-2}\mathcal E_{i(j)}\longrightarrow0.
$$

CD's cone result now applies. Its codimension-four exclusion is substantive: a cone modeled transversely on $\mathbb C^2/G$ for nontrivial $G$ forces a definite normalized $L^2$ energy at a suitable fixed scale (CD Proposition 2). Consequently the cone is smooth off its vertex; its flat regular metric has spherical-space-form link. Thus

$$
C=\mathbb C^3/\Gamma,\qquad
\Gamma\subset U(3),
$$

where $\Gamma$ acts freely on $S^5$. The group is nontrivial, because a Euclidean tangent cone would make $p$ regular in the noncollapsed Einstein limit.

### Buffered annulus and positive flux

Consider the fixed cone annulus $1/2<r<2$ and the link $\Sigma_0=\{r=1\}$. Smooth convergence holds on compact subannuli. Taking an additional subsequence for the parallel complex structures, it is smooth Kähler convergence. Transfer $\Sigma_0$ to a smooth embedded hypersurface $\Sigma_j$ in $M_{i(j)}$.

Use a buffer on both sides of the link: for all large $j$, the annular identification covers, for example, the closed annulus $3/4\leq r\leq5/4$. The transferred radial level separates the central region from the exterior. By Gromov–Hausdorff exhaustion of this wholly regular annulus, the inner component $W_j$ can be chosen with fixed constants $0<a<b$ such that

$$
B_{g'_j}(p_j,a)\subset\operatorname{int}(W_j)
\subset W_j\subset B_{g'_j}(p_j,b).
$$

For example one may shrink $a$ and enlarge $b$ from $1/2$ and $2$ if needed. All paths from the inner ball to the distant exterior must cross the transferred annulus and its level hypersurface. The condition $b_1(M_{i(j)})=0$ ensures that this connected hypersurface separates globally. This is the same standard transfer of a cone-like level hypersurface to a region containing the central ball that CD uses in §2.2, pp. 182–183. No convergence of the metric inside $W_j$ is being assumed.

Orient $\Sigma_j$ outward from $W_j$. On the cone, the radial primitive

$$
\theta_0=\tfrac12\,\iota_{r\partial_r}\omega_0
$$

satisfies $d\theta_0=\omega_0$, and

$$
\int_{\Sigma_0}\theta_0\wedge\omega_0^2
=\int_{B_C(o,1)}\omega_0^3>0.
$$

The corresponding flux on $\Sigma_j$ is positive for all sufficiently large $j$. To make this continuity precise, pull the restrictions of $\omega'_j$ back to the fixed link. They converge smoothly to $\omega_0|_{\Sigma_0}$ and are exact because $H^2(\Sigma_0;\mathbb R)=0$. Choose their primitives with $d^*G$ for a fixed smooth metric on the link, where $G$ is the Hodge Green operator. These primitives converge smoothly to a primitive of the limiting form. The integral is independent of the primitive, so

$$
I(\Sigma_j,\omega'_j)
\longrightarrow I(\Sigma_0,\omega_0)>0.
$$

The symplectic cut lemma therefore gives $H_2(W_j;\mathbb R)=0$.

### Regularity at the cone vertex

The region $W_j$ carries no homology because its second homology vanishes. By CD's monotonicity under inclusion, its contained metric ball $B_{g'_j}(p_j,a)$ also carries no homology. Its normalized energy obeys

$$
a^{-2}\int_{B_{g'_j}(p_j,a)}|\operatorname{Rm}_{g'_j}|^2\,dV_{g'_j}
\leq a^{-2}r_j^{-2}\mathcal E_{i(j)}\longrightarrow0.
$$

The diameter of the rescaled manifold tends to infinity, since unit original volume gives a positive lower bound on original diameter. Thus the radius restriction in CD's Proposition 1 holds for this fixed $a$. The proposition yields

$$
\sup_{B_{g'_j}(p_j,a/3)}|\operatorname{Rm}_{g'_j}|
\leq K(\kappa)a^{-2}.
$$

Together with local volume noncollapse, this supplies a positive local injectivity radius at the center and smooth Einstein compactness on a smaller ball. Hence the limiting cone vertex is a smooth point. This contradicts the nontriviality of $\Gamma$ and completes the proof.

## Scope

The proof uses no uniform curvature bound, no injectivity-radius assumption, no ALE classification, and no assertion that a general metric degeneration is a crepant resolution. The combination of the rank-one topological constraint, positive Kähler flux through a spherical-space-form link, and CD's homology-sensitive energy estimate supplies the needed local regularity.

The constant depends on the diameter bound through noncollapse. The argument does not bound the unit-volume diameter across all rank-one Calabi–Yau threefolds. It therefore does not yet prove an unconditional rank-one Chern-energy gap or the unrestricted Hodge bound.

## Polarization consequence

Let $X$ be a simply connected target threefold with $\rho=1$, let $L$ be its primitive ample generator, and write

$$
d=L^3,\qquad c=c_2(X)\cdot L>0.
$$

The Ricci-flat metric in the class $(6/d)^{1/3}c_1(L)$ has Riemannian volume one. If its diameter is at most $D$, Chern–Weil theory and the theorem give a constant $\varepsilon_1(D)>0$ with

$$
\boxed{\frac{c}{d^{1/3}}\geq\varepsilon_1(D),\qquad
d\leq\left(\frac{c}{\varepsilon_1(D)}\right)^3.}
$$

In particular, if a sequence of such threefolds has bounded $c$ but $d\to\infty$, then its unit-volume Ricci-flat diameters must tend to infinity. Otherwise a subsequence would have bounded diameter and contradict the displayed estimate. Within rank one, replacing $L$ by a multiple leaves both the normalized class and this ratio unchanged, so rescaling the integral polarization cannot improve the diameter hypothesis.

The Hodge implication of bounded $c$ is already available separately. [Kanazawa, September 2026 preprint, version 2, Theorem 5.3](https://arxiv.org/html/2609.17513v2#S5.SS2) proves

$$
e(X)+6c_2(X)\cdot H>0
$$

for a **very ample** divisor $H$ when $c_2(X)\cdot H>0$. Equality in the nonstrict inequality occurs only in the zero-Chern case. [Gallego–Purnaprajna, Part 2, Corollary 1.10, PDF page 38](https://arxiv.org/pdf/alg-geom/9703036) makes $8L$ very ample, with no extra hypothesis on the ample line bundle; the source scope is also recorded in [integral-small-transition.md](integral-small-transition.md). Taking $H=8L$ and using $e(X)=2(1-h^{2,1}(X))$ therefore yields

$$
2(1-h^{2,1}(X))+48c>0,
\qquad
\boxed{h^{2,1}(X)\leq24c.}
$$

If $L$ itself is very ample, the sharper conclusion is $h^{2,1}(X)\leq3c$. The difference matters: the theorem's coefficient $6$ is stated for very ample polarizations and is not being asserted directly for every ample generator. For example, an embedded polarized smoothing with $c_2\cdot H=12$ has $h^{2,1}\leq36$ when its rank is one, because its retained hyperplane class is already very ample.

Thus fixed $c$ already bounds rank-one Hodge numbers without a degree or energy bound. The analytic result additionally bounds the primitive degree when diameter is controlled; it consequently bounds the possible Hilbert polynomials and the polarized family in that subclass. A sequence with unbounded rank-one Hodge number would require $c\to\infty$. Neither the analytic result nor the cited algebraic inequality supplies an upper bound on $c$ for all rank-one threefolds.
