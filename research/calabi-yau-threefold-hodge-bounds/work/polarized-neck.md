# Integral polarization and flat quotient neck

Date: 2026-10-12.

Status: the neck flux inequality is published. The local regularity adaptation and conditional cap-count deduction below are derived results, pending independent review. The stronger subsequent [quotient-cap theorem](quotient-cap.md) bounds the homology inside a cap with an exact holomorphic quotient collar and trivial canonical bundle. Combined with the global argument in [near-flat-topology.md](near-flat-topology.md), it proves Hodge boundedness at fixed Chern pairing and bounded normalized diameter. It still allows bounded-diameter degenerations with fixed topology and $c_2H=12$. See [chern-energy.md](chern-energy.md) for that phenomenon and [rank-one-energy.md](rank-one-energy.md) for the separate energy gap using $b_2=1$.

## Normalization

Let $X_i$ be a compact Ricci-flat Kähler threefold with an ample integral class $H_i$. Write $d_i=H_i^3$ and let $g_i$ have Kähler form $\omega_i$ with

$$
[\omega_i]=\lambda_i H_i,\qquad
\operatorname{Vol}_{g_i}(X_i)=1,\qquad
\lambda_i=(6/d_i)^{1/3}.
$$

Here $dV_g=\omega^3/6$. For a fixed positive Chern–Weil normalization constant $A$,

$$
E_2(g_i):=\int_{X_i}|\operatorname{Rm}_{g_i}|^2\,dV_{g_i}
=A\,c_2(X_i)\cdot[\omega_i].
$$

If $c_2(X_i)\cdot H_i=12$, then $E_2(g_i)=12A\lambda_i\to0$ when $d_i\to\infty$. In the metric

$$
g_{H_i}=\lambda_i^{-1}g_i,\qquad
\omega_{H_i}=\lambda_i^{-1}\omega_i,
$$

the Kähler class is integral and $E_2(g_{H_i})=12A$. Distances are multiplied by $\lambda_i^{-1/2}$. A noncollapse bound $\operatorname{Vol}B(x,r)\geq\kappa r^6$ is invariant under this rescaling, while a diameter upper bound is not. A uniform unit-volume diameter bound supplies such a $\kappa$ by Bishop–Gromov.

## Published flux constraint

Let CD1 denote [Chen–Donaldson, *Volume estimates for Kähler–Einstein metrics: the three-dimensional case*, JDG 93 (2013), 175–189](https://archive.ymsc.tsinghua.edu.cn/pacm_download/21/958-JDG-93-2-a1-che.pdf), and CD2 denote [Chen–Donaldson, *Volume estimates for Kähler–Einstein metrics and rigidity of complex structures*, JDG 93 (2013), 191–201](https://archive.ymsc.tsinghua.edu.cn/pacm_download/21/959-JDG-93-2-a2-chen.pdf).

For a **nontrivial** finite subgroup $\Gamma\subset U(3)$ acting freely on $S^5$, suppose a standard quotient annulus embeds holomorphically in a compact Kähler manifold $(X,\omega)$. Let $\Sigma$ be its unit-radius link with the outward orientation. Since $H^1(\Sigma;\mathbb R)=H^2(\Sigma;\mathbb R)=0$, the quantity

$$
I(\Sigma,\omega)=\int_\Sigma\theta\wedge\omega^2,
\qquad d\theta=\omega|_\Sigma,
$$

is well-defined. CD2, Proposition 1, p. 195, gives

$$
[\omega/(2\pi R)]\text{ integral}
\quad\Longrightarrow\quad
I(\Sigma,\omega)\geq(2\pi R)^3.
$$

This proposition only uses compact Kähler geometry and polarization. CD2, Theorem 3, p. 193, permits a sufficiently small deformation of the quotient-annulus complex structure to be straightened on a smaller annulus. Its use requires a buffer between the original and smaller domains.

For an annulus in the rescaled metric $r_i^{-2}g_i$, the parameter is

$$
R_i=\frac{\lambda_i}{2\pi r_i^2}.
$$

If these annuli converge smoothly as Kähler annuli to the standard unit annulus in $\mathbb C^3/\Gamma$, complex rigidity and the flux inequality give

$$
I(\Sigma_i,r_i^{-2}\omega_i)\geq(\lambda_i/r_i^2)^3.
$$

For the standard Euclidean normalization, the limiting flux is

$$
I(\Sigma_0,\omega_0)
=\int_{B_{\mathbb C^3/\Gamma}(0,1)}\omega_0^3
=\frac{\pi^3}{|\Gamma|}.
$$

Consequently

$$
\boxed{r_i^2\geq\frac{\lambda_i}{\pi}|\Gamma|^{1/3}(1+o(1)).}
$$

Thus the integral polarization excludes such necks at scales $o(\sqrt{\lambda_i})$. It allows scales comparable to $\sqrt{\lambda_i}$, and also allows fixed normalized scales as $\lambda_i\to0$. In particular, this published inequality does not rule out the flat quotient degeneration at fixed $c_2H$.

## Local regularity adaptation

The following lemma is a localization of CD2's proof, not a verbatim instance of its main theorem. The latter is stated with a positive Einstein constant and a global diameter bound.

**Lemma.** Fix $\kappa>0$. There are $\epsilon_0,K>0$ such that the following holds. Let $(X,g,\omega)$ be a connected closed Ricci-flat Kähler threefold with $[\omega]\in H^2(X;\mathbb Z)$ and

$$
\operatorname{Vol}_gB(x,s)\geq\kappa s^6
\quad\text{for }0<s\leq\operatorname{diam}_gX.
$$

For $0<r\leq\min\{1,\operatorname{diam}_gX/4\}$, if

$$
r^{-2}\int_{B(x,r)}|\operatorname{Rm}|^2\,dV\leq\epsilon_0,
$$

then $|\operatorname{Rm}|\leq Kr^{-2}$ on $B(x,r/2)$.

**Proof.** Otherwise take counterexamples $(X_i,g_i,\omega_i,x_i,r_i)$ for which the normalized ball energy tends to zero, while $r_i^2|\operatorname{Rm}|$ is unbounded somewhere in the half-ball. Rescale by $r_i^{-2}$. Noncollapsed Einstein compactness gives a limit on the unit ball, with flat metric on its regular set. If a neighborhood of the closed half-ball were regular, smooth convergence would bound its curvature. Thus the limit has a singular point in the interior, with room to take smaller balls.

Take a tangent cone at that point. Choose tangent scales $s_j\downarrow0$, and then sufficiently late members $i(j)$ of the sequence, so that the further rescaled spaces converge to this cone and their energy on every fixed bounded ball tends to zero. In particular, impose the diagonal condition

$$
s_j^{-2}r_{i(j)}^{-2}
\int_{B(x_{i(j)},r_{i(j)})}|\operatorname{Rm}_{g_{i(j)}}|^2\,dV
\longrightarrow0.
$$

For any fixed tangent scale this is possible by passing arbitrarily far along the original sequence; a diagonal subsequence gives convergence on all fixed bounded sets. The relevant small balls lie inside the original unit ball after the first rescaling.

CD1, Propositions 2–5, exclude a codimension-four quotient component by its definite energy cost and identify the remaining cone as $\mathbb C^3/\Gamma$, where $\Gamma$ acts freely on $S^5$. The group is nontrivial, since a Euclidean tangent cone would make the point regular. These are local applications of the cone argument, so no diameter upper bound on $X_i$ is needed.

The total blowup factor relative to the integral-polarization metric is

$$
\ell_j=(r_{i(j)}s_j)^{-1}\longrightarrow\infty,
$$

because $r_i\leq1$. On each fixed regular cone annulus, Einstein regularity gives smooth metric convergence. After a subsequence the parallel complex structures also converge. Apply CD2's complex-rigidity theorem on a larger annulus and restrict to a smaller buffered annulus. This supplies holomorphic embeddings whose rescaled Kähler forms converge smoothly to the flat model.

Their boundary flux therefore stays bounded. On the other hand, the rescaled Kähler form has class $\ell_j^2[\omega_{i(j)}]$. CD2's flux proposition, with $2\pi R=\ell_j^2$, gives

$$
I(\Sigma_j,\ell_j^2\omega_{i(j)})\geq\ell_j^6\longrightarrow\infty,
$$

a contradiction. This proves the lemma. Its constants depend only on the noncollapse constant and dimension: otherwise the same counterexample compactness argument applies. Positive Einstein constant and a bounded global diameter are not inputs to this localized argument; Ricci-flatness supplies the Ricci bound, the stated condition supplies noncollapse, and $r\leq1$ supplies the required upper radius bound.

## Conditional cap cost

Work in an integral-polarization metric $g_H$, with $[\omega_H]=H$. Let $W\subset X$ be a compact connected smooth six-dimensional region with boundary $\Sigma\simeq S^5/\Gamma$, where $2\leq|\Gamma|\leq Q$. Assume the following.

* An annular neighborhood of $\Sigma$, including its metric and second fundamental form with the outward orientation of $W$, is sufficiently close after rescaling to a standard flat quotient annulus.
* The enlarged region $W^+$ contains the metric unit neighborhood of $W$.
* The ambient metric has the noncollapse constant $\kappa$ used in the local lemma.

The first hypothesis can be replaced by the explicit requirement that the Chern–Gauss–Bonnet boundary term $\mathcal B_g(\Sigma)$ satisfy

$$
\left|\mathcal B_g(\Sigma)-\frac1{|\Gamma|}\right|<\frac1{4Q}.
$$

Smooth metric convergence on a buffered flat quotient annulus implies this requirement. For an actual noncollapsed flat quotient tangent cone, its unit-ball volume is $v_6/|\Gamma|$, so $|\Gamma|\leq v_6/\kappa$. Thus $Q$ can be chosen from noncollapse in that application.

**Derived cap estimate.** There is $\delta(\kappa,Q)>0$ such that every such cap satisfies

$$
E_2(W^+,g_H):=\int_{W^+}|\operatorname{Rm}_{g_H}|^2\,dV_{g_H}
\geq\delta(\kappa,Q).
$$

To prove this, first fix a universal radius $r_0\in(0,1)$. It may be chosen to satisfy $r_0\leq\operatorname{diam}(X,g_H)/4$ for every integral Kähler threefold: $H^3\geq1$ gives $\operatorname{Vol}(X,g_H)\geq1/6$, while Bishop–Gromov gives $\operatorname{Vol}(X,g_H)\leq v_6\operatorname{diam}(X,g_H)^6$.

Suppose $E_2(W^+,g_H)<\delta$, with $\delta\leq\epsilon_0r_0^2$. Every $r_0$-ball centered in $W$ lies in $W^+$ and has normalized energy below $\epsilon_0$. The local lemma therefore gives

$$
\sup_W|\operatorname{Rm}|\leq K r_0^{-2}=:K_0.
$$

The six-dimensional Euler form is cubic in curvature, so its integral obeys

$$
\left|\int_W\operatorname{Pf}(\operatorname{Rm})\right|
\leq C_6\int_W|\operatorname{Rm}|^3\,dV
\leq C_6K_0E_2(W^+,g_H).
$$

Chern–Gauss–Bonnet with boundary gives

$$
\chi(W)=\int_W\operatorname{Pf}(\operatorname{Rm})+\mathcal B_g(\Sigma).
$$

Taking also $\delta\leq(4QC_6K_0)^{-1}$ puts the integer $\chi(W)$ at distance less than $1/(2Q)$ from $1/|\Gamma|$. But for $2\leq|\Gamma|\leq Q$ the distance from $1/|\Gamma|$ to any integer is at least $1/Q$. This contradiction proves the estimate.

## Conditional count

Suppose $W_1,\ldots,W_N$ have pairwise disjoint enlarged regions $W_a^+$ and satisfy the preceding cap hypotheses with the same constants. Since the global integral-polarization energy is $A\,c_2(X)\cdot H$,

$$
\boxed{N\leq\frac{A\,c_2(X)\cdot H}{\delta(\kappa,Q)}.}
$$

In particular, $c_2H=12$ gives $N\leq12A/\delta$. An overlap bound $m$ for the enlarged regions multiplies the right-hand side by $m$. In unit-volume normalization, each enlarged cap costs at least $\lambda\delta$ in $L^2$ energy.

For caps transferred from distinct flat quotient regions at fixed normalized scales, their physical radii in $g_H$ grow like $\lambda^{-1/2}$. A physical unit enlargement then has normalized width $\sqrt\lambda$, so finitely many separated caps retain disjoint enlargements for sufficiently small $\lambda$.

This counts only caps satisfying the stated geometric hypotheses. It is not a bound on arbitrary nested levels of a bubble tree, and it is not a bound on the number of second-homology generators inside a cap. No description of a cap as a crepant resolution has been assumed.

## Relative Chern pairing

There is an exact integral statement, but it does not give the missing positivity. Let $W$ have boundary $\Sigma=S^5/\Gamma$, put $\alpha=\omega/\lambda$, and choose $d\beta=\alpha|_\Sigma$. With a cutoff $\chi$ equal to one near the boundary, the form $\alpha-d(\chi\beta)$ defines a relative real cohomology class. Transfer through $S^5\to\Sigma$ shows that multiplication by $|\Gamma|$ kills the boundary obstruction to an integral relative lift. Hence

$$
Q_W:=\int_Wc_2(\nabla)\wedge\alpha
-\int_\Sigma c_2(\nabla)\wedge\beta
\in\frac1{|\Gamma|}\mathbb Z.
$$

Here the product is the pairing of the integral absolute class $c_2(TX)|_W$ with the relative lift of $|\Gamma|H$, divided by $|\Gamma|$. The vanishing of $H^1(\Sigma;\mathbb R)$ makes the real relative lift unambiguous.

Neither positivity nor nonvanishing of $Q_W$ follows. On a radius-$r$ annulus, if the rescaled curvature has size at most $\eta$ and the rescaled primitives have bounded norm, the boundary correction is bounded by

$$
\left|\int_\Sigma c_2(\nabla)\wedge\beta\right|
\leq C\frac{r^2}{\lambda}\eta^2.
$$

Flat annular convergence gives $\eta\to0$, but need not control this product. The flux inequality gives a lower bound, not an upper bound, on $r^2/\lambda$. Thus one cannot replace the analytic cap cost by an asserted positive integer local $c_2H$ contribution.

## Remaining implication

A fixed Chern budget and noncollapse can pay for only boundedly many disjoint caps of the controlled kind above. This estimate by itself does not bound the second homology inside a cap. CD2, §5(1), presents a nearby crepant-resolution description as an expectation, rather than proving it there.

The subsequent [local filling proof](quotient-cap.md) supplies the missing description for an inner cap with an exact holomorphic quotient collar and holomorphically trivial canonical bundle. It uses an explicit Kähler extension, projective compactification, Hartogs extension, negativity, and McKay correspondence; it does not invoke that expectation as a theorem. The [global near-flat argument](near-flat-topology.md) proves that a bounded-diameter sequence of vanishing total energy has finitely many such caps and fixed smooth exterior after taking a subsequence, so its Betti numbers are bounded. Nested bubble complexity is absorbed by the whole-cap filling theorem.

The neck-scale constraint and the cap-count estimate are compatible with a fixed higher-Picard example having $c_2H=12$, unbounded $H^3$, bounded normalized diameter, and uniform noncollapse. They do not assert its exclusion.
