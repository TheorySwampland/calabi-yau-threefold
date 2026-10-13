# Rigidity and quantitative approximation on a Green ray

Date: 2026-10-13. Status: new application of current rigidity to the residual setting, with an elementary volume-preserving proof and a quantitative estimate. No interior-face rigidity or nonvanishing is claimed.

Each expanding or contracting Green ray has exactly one positive current in each fixed cohomology class on that ray. Thus every positive representative on such a ray has the already constructed Hölder potential; unbounded alternative metrics do not occur there. More precisely, an arbitrary representative whose negativity is at most \(\varepsilon\omega\) has normalized potential within \(O(\sqrt\varepsilon)\), in ambient \(L^1\), of the Green potential. The estimate is uniform over all such representatives. It does not give a uniform estimate on every woven plaque.

## Setting

Use the residual smooth projective Calabi–Yau threefold \(X\) and a hyperbolic automorphism \(g\) as in [quotient-null-foliation.md](quotient-null-foliation.md). On \(H^{1,1}(X,\mathbb R)\), the action is semisimple with eigenvalues
\[
\lambda,\lambda^{-1},1,1,\qquad \lambda>1.
\tag{1}
\]
Let \(\alpha\ne0\) be the nef expanding eigenclass, and let
\[
T_+=\theta_\alpha+dd^c\varphi_+\ge0,
\qquad g^*T_+=\lambda T_+
\tag{2}
\]
be its Hölder Green current. A nonzero holomorphic volume form \(\Omega\) gives a smooth invariant probability measure
\[
dV=\frac{i^{9}\Omega\wedge\overline\Omega}
 {\int_Xi^{9}\Omega\wedge\overline\Omega}.
\tag{3}
\]
Indeed \(g^*\Omega=\zeta\Omega\), and integration gives \(|\zeta|=1\). In particular
\[
\|u\circ g^n\|_{L^1(dV)}=\|u\|_{L^1(dV)}.
\tag{4}
\]
Fix a Kähler form \(\omega\) and write \(H=[\omega]\).

The general rigidity statement is known: [Sibony–Soldatenkov–Verbitsky, *Rigid currents on compact hyperkähler manifolds*, Theorem 1.1, p.1126](https://smf.emath.fr/sites/default/files/2025-12/ens_ann-sc_58_1125-1154__sample.pdf#page=2), recalls the Dinh–Sibony theorem that a dynamical-degree gap \(d_{p-1}<d_p\) supplies a rigid Green current. Here \(p=1\), \(d_0=1<\lambda=d_1\), and the expanding eigenspace is one-dimensional. The proof below instead uses the invariant volume explicitly and also gives the approximation rate.

## Uniform potential compactness

Choose a linear smooth closed representative \(v\mapsto\theta_v\) of real \((1,1)\)-cohomology, with \(\theta_H=\omega\). If a family of positive currents has cohomology classes in a bounded set, their global potentials relative to this splitting, normalized by
\[
\int_Xu\,dV=0,
\]
have uniformly bounded \(L^1(dV)\) norms.

To see this, the smooth representatives on a bounded class set have a common lower curvature bound. The potentials are therefore quasi-plurisubharmonic with one fixed lower bound. The usual compactness theorem for normalized quasi-plurisubharmonic functions gives a uniform \(L^1\) bound. Replacing a fixed smooth reference volume by \(dV\) preserves this bound because the two positive smooth volumes are uniformly comparable.

## Uniqueness without a regularity assumption

**Theorem.** If \(T\ge0\) is any positive closed current with \([T]=\alpha\), then \(T=T_+\).

**Proof.** For every integer \(n\ge0\), the positive current
\[
Q_n=\lambda^n(g^{-n})^*T
\]
has class \(\alpha\). Write
\[
Q_n=\theta_\alpha+dd^cu_n,
\qquad \int_Xu_n\,dV=0.
\]
Uniform potential compactness bounds \(\|u_n\|_1\) independently of \(n\). Normalize \(\varphi_+\) in the same way. Pulling the difference \(Q_n-T_+\) forward by \((g^n)^*\) and dividing by \(\lambda^n\) gives
\[
T-T_+=dd^c\left(\lambda^{-n}
               (u_n-\varphi_+)\circ g^n\right).
\tag{5}
\]
By (4), the functions in parentheses tend to zero in \(L^1(dV)\). Their distributional \(dd^c\) tends to zero, while the left side of (5) is independent of \(n\). Therefore it is zero. \(\square\)

Apply the same argument to \(g^{-1}\), and then to every conjugate of \(g\). Every orbit Green class used in [quotient-null-orbit-support.md](quotient-null-orbit-support.md) is consequently rigid. Equality of two such cohomology classes implies equality of their normalized currents, not merely equality of their cohomological wedge products.

For a fixed smooth reference \(\theta_\alpha\), any two global potentials giving a positive representative differ by a constant. Thus the Hölder metric is forced by the class on this ray.

## A uniform square-root estimate

**Theorem.** There is a constant \(C\), depending on \(g,\omega\) and the chosen splitting, such that the following holds. If \(0<\varepsilon\le1\) and \(T\) is any closed current satisfying
\[
[T]=\alpha,\qquad T\ge-\varepsilon\omega,
\tag{6}
\]
then, for the normalized global potential \(u\) defined by
\[
T-T_+=dd^cu,\qquad \int_Xu\,dV=0,
\]
one has
\[
\boxed{\;\|u\|_{L^1(dV)}\le C\sqrt\varepsilon.\;}
\tag{7}
\]
The current in (6) may have analytic singularities or arbitrary quasi-plurisubharmonic potentials.

**Proof.** Put \(P=T+\varepsilon\omega\ge0\). Choose an integer \(n\ge0\) with
\[
\lambda^n\asymp\varepsilon^{-1/2},
\qquad \varepsilon\lambda^{2n}\le1;
\tag{8}
\]
for example take the integer part of \(\log(1/\varepsilon)/(2\log\lambda)\).

The positive current
\[
Q_n=\lambda^n(g^{-n})^*P
\]
has class
\[
v_n=\alpha+\varepsilon\lambda^n(g^{-n})^*H.
\tag{9}
\]
By (1), \(\|(g^{-n})^*H\|=O(\lambda^n)\), so (8) keeps the classes (9) in a fixed bounded set. Write \(Q_n=\theta_{v_n}+dd^cw_n\), with mean-zero \(w_n\). The preceding compactness observation gives
\[
\|w_n\|_1\le C_0.
\tag{10}
\]

For each class \(v\), let \(\psi_v\) be the mean-zero smooth potential defined linearly by
\[
g^*\theta_v=\theta_{g^*v}+dd^c\psi_v.
\]
In particular \(\|\psi_v\|_1\le C_1\|v\|\). Iteration gives
\[
(g^n)^*\theta_{(g^{-n})^*H}
=\omega+dd^ch_n,
\quad
h_n=\sum_{j=0}^{n-1}\psi_{(g^{-(j+1)})^*H}\circ g^j.
\tag{11}
\]
Equation (4) and the cohomological norm bound yield
\[
\int_Xh_n\,dV=0,
\qquad \|h_n\|_1\le C_2\lambda^n.
\tag{12}
\]

Pull back the expression for \(Q_n\), use (2), and subtract \(\varepsilon\omega\). The result is
\[
T-T_+=dd^c\left(
\varepsilon h_n+
\lambda^{-n}(w_n-\varphi_+)\circ g^n
\right).
\tag{13}
\]
Every function on the right has mean zero. Hence this parenthesized function is exactly \(u\). Equations (4), (10), and (12) give
\[
\|u\|_1\le C_3\bigl(\varepsilon\lambda^n+\lambda^{-n}\bigr)
\le C\sqrt\varepsilon
\]
by (8). \(\square\)

In particular, every smooth test \((2,2)\)-form \(\eta\) satisfies
\[
|\langle T-T_+,\eta\rangle|
\le C_\eta\sqrt\varepsilon,
\tag{14}
\]
uniformly over (6). This is an explicit uniform convergence statement for all almost-positive representatives on one dynamical ray.

## Scope for the plaque problem

Rigidity removes the metric-choice problem on every selected Green ray, and (7) controls the full almost-positive family in an ambient topology. Neither assertion proves rigidity for an integral interior class \(D\): an interior class can be expressed as positive sums of Green classes, but a general positive current in \(D\) has not been proved to split into currents in those summand classes.

Also, ambient \(L^1\) control does not control the restriction to every holomorphic disk. Concentration can occur on sets of zero ambient volume, and restrictions to individual disks need not be continuous for ambient \(L^1\) convergence. The estimate therefore does not insert a supremum over test currents inside the plaque average in [quotient-null-moderate.md](quotient-null-moderate.md), or supply the section-uniform zero estimate ruled out from the reduced hypotheses by [quotient-null-suspension.md](quotient-null-suspension.md).

A next usable strengthening would be a decomposition theorem for positive currents in the null face, or a restriction estimate using the actual Green-ray dynamics and the woven trace measure. The square-root estimate specifies the ambient uniformity available before such an additional step.

The suspension countermodel does not carry the volume-preserving hyperbolic expansion used in (1)–(5). It has no holomorphic volume form on its threefold, and its horizontal dynamics does not expand the tautological class on cohomology. Its coordinate-hyperplane currents, numerically in the same class as its smooth null form, explicitly violate the Green-ray uniqueness proved here. Thus the present rigidity is an additional constraint arising from the actual Calabi–Yau dynamics, rather than another consequence of the incidence package realized by that example.

For tangent compatibility, rigidity makes the positive current attached to each eigenray independent of its construction: two conjugate constructions producing the same ray give proportional currents. It does not identify currents attached to distinct rays, or guarantee that a supported hypersurface plaque passes through every point of a mixed product's support. The incidence proposition in [quotient-null-orbit-support.md](quotient-null-orbit-support.md#compatibility-with-the-actual-woven-plaque) already proves, without a finite-web assumption, that all actual supported woven plaques have one curve germ at every point carrying a transverse pair of supported Green hypersurfaces. Establishing that this carrier has full woven measure remains a separate geometric question after uniqueness.
