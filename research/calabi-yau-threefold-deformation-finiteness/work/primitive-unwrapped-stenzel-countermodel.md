# Complete Stenzel covers with collapsing cyclic quotients

Date: 2026-10-16. Batch 35. Status: explicit geometric construction and deductions; no compact realization is claimed.

## Result and scope

Completeness, noncollapse, Ricci-flat Kähler geometry in real dimension six, full holonomy $SU(3)$, a global parallel volume form, exactness of the Kähler form, and a nontrivial connected nilpotent isometry group do **not** imply splitting or flatness when the group may be compact. The Stenzel metric on $T^*S^3$, together with a free circle action, satisfies all of these conditions and has no Riemannian line.

There is also a sequence of complete smooth cyclic quotients whose universal covers are this fixed Stenzel manifold. After normalizing the curvature maximum to one, the quotient basepoints have curvature one, while the volume and the unweighted $L^2$-curvature of each fixed-radius ball are both of order $N^{-1}$.

This is a countermodel to an inference from the transported local geometric package. It is not a counterexample to the strict compact polarized problem: the quotients are noncompact, have $b_2=0$, and have infinite total $L^2$-curvature. Their limiting symmetry is a compact circle, rather than an effective proper action of $\mathbb R$. No construction of a compact cap with $b_2=1$, $c_2H=12$, and a very ample primitive $H$ is supplied.

## 1. The Stenzel space and its global forms

Let

$$
Q=\left\{z\in\mathbb C^4:\sum_{a=1}^4z_a^2=1\right\}.
$$

Writing $z=x+iy$, the defining equations are $|x|^2-|y|^2=1$ and $x\cdot y=0$. The map

$$
(u,v)\longmapsto \sqrt{1+|v|^2}\,u+iv,
\qquad u\in S^3,\quad v\in T_uS^3,
$$

is an $SO(4)$-equivariant diffeomorphism $TS^3\cong Q$. In particular, $Q$ is simply connected and retracts onto the real sphere $L=Q\cap\mathbb R^4$.

The Stenzel metric is complete, Ricci-flat Kähler, $SO(4)$-invariant, and asymptotic with all derivatives to the ordinary-double-point cone at rate $-3$. It has a global radial Kähler potential:

$$
\omega=i\partial\bar\partial\varphi,
\qquad \varphi=f(|z|^2).
$$

These assertions are given by [Conlon–Hein, Proposition 5.9 and Lemma 5.14](https://arxiv.org/pdf/1205.6347#page=21). The full holonomy is $SU(3)$, as stated in [Karigiannis–Min-Oo, abstract](https://arxiv.org/pdf/math/0412312). The zero section is special Lagrangian; see [Conlon–Hein, Example 1.3](https://arxiv.org/pdf/1205.6347#page=1).

With $d^c=\frac{i}{2}(\bar\partial-\partial)$, put $\lambda=d^c\varphi$. Then

$$
\omega=d\lambda.
$$

A global holomorphic volume form is

$$
\Omega=\operatorname{Res}_Q
\frac{dz_1\wedge dz_2\wedge dz_3\wedge dz_4}
{\sum_{a=1}^4z_a^2-1}.
$$

It is nowhere zero and, after multiplication by a constant, is the normalized parallel volume form of the Stenzel metric. Every $A\in SO(4)$ preserves the defining quadratic polynomial and has complex determinant one, hence preserves $\Omega$. It also preserves $\varphi$, $\lambda$, $\omega$, and $g$.

The AC geometry gives $|\mathrm{Rm}|=O(r^{-2})\to0$, positive asymptotic volume ratio, and bounded curvature. Bishop–Gromov comparison then gives a positive lower bound for $\operatorname{Vol}_g B_g(x,1)$, independent of $x\in Q$. Since the metric is nonflat, the positive curvature supremum is attained. Scale $g$, $\omega$, and the normalization of $\Omega$ so that

$$
\sup_Q|\mathrm{Rm}_g|=|\mathrm{Rm}_g|(p)=1
$$

for some $p\in Q$. All subsequent metrics use this fixed normalization.

## 2. A free circle preserving the full Calabi–Yau structure

For the standard real planar rotation $R_\theta$, let

$$
A_\theta=\operatorname{diag}(R_\theta,R_\theta)\in SO(4).
$$

The matrices act complex linearly on $\mathbb C^4$ and preserve $Q$. If $\theta\notin2\pi\mathbb Z$, all eigenvalues of $A_\theta$ are $e^{i\theta}$ or $e^{-i\theta}$, so $A_\theta-I$ is invertible even over $\mathbb C$. Thus $A_\theta z=z$ would force $z=0\notin Q$. The resulting $S^1$-action is free and proper, and preserves $g,J,\omega,\lambda,\Omega$.

This group is connected, abelian, and nilpotent. Its one-dimensional orbits are automatically isotropic. Thus this example does not refute a proposed abelianity or isotropy theorem; it refutes a further implication from those properties to splitting.

The universal parameterization by $\mathbb R$ has kernel $2\pi\mathbb Z$. It is not an effective proper noncompact $\mathbb R$-action. Its infinitesimal generator also has unbounded length at infinity: on the asymptotic cone its nonzero angular field has length comparable to $r$. Consequently the example does not address a theorem that requires a globally bounded generator.

## 3. An elementary obstruction to a line

Here is a direct argument independent of the full-holonomy assertion.

The real sphere $L=S^3$ is Lagrangian and minimal. These facts also follow directly from the radial potential: complex conjugation is an antiholomorphic isometry, its fixed set is totally geodesic, and its fixed tangent spaces are Lagrangian.

Suppose $Q$ contained a Riemannian line. The [Cheeger–Gromoll splitting theorem](https://doi.org/10.4310/jdg/1214430220) would give a nonzero parallel vector field $V$. Since $J$ is parallel, $JV$ is another parallel vector field, orthogonal to $V$. Since $Q$ is simply connected, their dual one-forms are exact:

$$
df=V^\flat,\qquad dh=(JV)^\flat,
\qquad \nabla^2f=\nabla^2h=0.
$$

For the compact minimal submanifold $L$, the restrictions of $f$ and $h$ are harmonic, because their intrinsic Laplacians are the tangential traces of the ambient Hessians plus the mean-curvature terms. Hence both restrictions are constant. At every point of $L$,

$$
T L\subset\operatorname{span}\{V,JV\}^{\perp}.
$$

The space on the right is a complex two-plane with its nondegenerate restricted Kähler form. It cannot contain a three-dimensional isotropic real subspace. This contradicts the Lagrangian property of $L$.

Thus $Q$ has no line and no Euclidean factor. In particular, the circle symmetry does not produce a splitting. The same proof applies to any simply connected complete Kähler manifold with nonnegative Ricci curvature and a compact minimal Lagrangian submanifold.

## 4. Complete cyclic quotients and their topology

Let

$$
\Gamma_N=\{A_{2\pi k/N}:0\leq k<N\},
\qquad Q_N=Q/\Gamma_N,
\qquad q_N=\pi_N(p).
$$

Each quotient is smooth and complete, and $\pi_N:Q\to Q_N$ is its degree-$N$ universal Riemannian covering. The invariant forms descend to $\lambda_N,\omega_N,\Omega_N$, with

$$
\omega_N=d\lambda_N,
\qquad \sup_{Q_N}|\mathrm{Rm}_{g_N}|=|\mathrm{Rm}_{g_N}|(q_N)=1.
$$

The global parallel $\Omega_N$ gives holonomy contained in $SU(3)$; its restricted holonomy is the upstairs $SU(3)$, so its full holonomy is also $SU(3)$.

The explicit equivariant tangent-bundle description shows

$$
Q_N\cong T(S^3/\Gamma_N),
\qquad \pi_1(Q_N)=\mathbb Z/N\mathbb Z.
$$

The base $S^3/\Gamma_N$ is the lens space $L(N,1)$. Consequently $Q_N$ retracts onto a three-manifold, $b_2(Q_N)=0$, and $H^4(Q_N;\mathbb Z)=0$; in particular its ordinary $c_2$ vanishes. Its integral $H^2$ can have torsion, which does not affect the exactness assertion. Every ordinary Kähler two-period vanishes.

The finite cyclic subgroups $\Gamma_N\subset S^1$ become dense in $S^1$ in the compact-open topology on isometries. Thus the fixed universal covers with their deck actions have the equivariant limit

$$
(Q,g,p,\Gamma_N)\longrightarrow(Q,g,p,S^1).
$$

The corresponding pointed quotient limit is $Q/S^1$, a smooth five-dimensional orbit space equipped with its quotient metric.

## 5. The precise volume and energy denominator

Set $D=\sup_{a\in S^1}d_g(p,ap)<\infty$. For every fixed $R>0$, the covering distance formula gives

$$
\pi_N^{-1}\!\left(B_{g_N}(q_N,R)\right)
=\bigcup_{\gamma\in\Gamma_N}B_g(\gamma p,R).
$$

Therefore

$$
B_g(p,R)
\subset\pi_N^{-1}\!\left(B_{g_N}(q_N,R)\right)
\subset B_g(p,R+D).
$$

Integration over a degree-$N$ covering yields the two-sided bounds

$$
\frac{\operatorname{Vol}_g B_g(p,R)}{N}
\leq\operatorname{Vol}_{g_N}B_{g_N}(q_N,R)
\leq\frac{\operatorname{Vol}_g B_g(p,R+D)}{N},
$$

and

$$
\frac{E_g(B_g(p,R))}{N}
\leq E_{g_N}(B_{g_N}(q_N,R))
\leq\frac{E_g(B_g(p,R+D))}{N},
\qquad E_g(U)=\int_U|\mathrm{Rm}_g|^2\,dV_g.
$$

All quantities upstairs are finite, independent of $N$, and strictly positive. In particular,

$$
\operatorname{Vol}_{g_N}B_{g_N}(q_N,R)=\Theta_R(N^{-1}),
\qquad E_{g_N}(B_{g_N}(q_N,R))=\Theta_R(N^{-1}).
$$

The vanishing unweighted energy is caused by the covering multiplicity. It does not give small average energy: the ratio of energy to volume is bounded below by

$$
\frac{E_g(B_g(p,R))}{\operatorname{Vol}_g B_g(p,R+D)}>0.
$$

These statements concern balls centered at $q_N$, or at projections of fixed compact sets upstairs. They do not assert uniform collapse at all centers of the noncompact quotients.

## 6. Infinite upstairs energy and expanding domains

The asymptotic cone is nonflat. Its link is the unit tangent sphere bundle of $S^3$, diffeomorphic to $S^3\times S^2$, rather than a spherical space form. On a six-dimensional nonflat cone, the integral of $|\mathrm{Rm}|^2$ over a radial annulus $[R,2R]$ is a positive constant times $R^2$. The AC convergence with derivatives gives the same positive leading order for Stenzel. Consequently

$$
\int_Q|\mathrm{Rm}_g|^2\,dV_g=\infty,
\qquad \int_{Q_N}|\mathrm{Rm}_{g_N}|^2\,dV_{g_N}=\infty
\quad\text{for every }N.
$$

One can nevertheless arrange total small energy on expanding domains. Take $S^1$-invariant relatively compact smooth radial disk-bundle domains $U_j\Subset Q$ exhausting $Q$, with $p\in U_j$ and $d_g(p,\partial U_j)\to\infty$. Choose integers $N_j>j\bigl(1+E_g(U_j)\bigr)$. Then

$$
E_{g_{N_j}}(U_j/\Gamma_{N_j})
=\frac{E_g(U_j)}{N_j}<\frac1j.
$$

The invariant boundaries have the same distance from the projected basepoint as their preimages have from $p$, so these boundary distances tend to infinity downstairs as well. The simply connected covers $U_j$ exhaust the complete nonflat Stenzel manifold. Thus small total energy on each expanding downstairs domain still does not imply finite energy on the complete unwrapped limit when the degrees diverge. The domains have boundaries; this observation does not produce the compact manifolds required by the main problem.

## 7. Consequence for the proposed rigidity step

The example rules out the implication

$$
\begin{gathered}
\text{complete noncollapsed Ricci-flat Kähler six-manifold},\\
\operatorname{Hol}=SU(3),\quad\omega\text{ exact},\quad
\Omega\text{ global},\quad\sup|\mathrm{Rm}|=1,\\
\text{nontrivial nilpotent symmetry arising as a deck-group limit}
\end{gathered}
\quad\Longrightarrow\quad\text{flat or split}.
$$

It leaves open additional mechanisms that exclude compact limiting groups, bound covering multiplicities, control global energy after unwrapping, or exploit the compact polarization to exclude these local models. It also leaves nonabelian symmetry questions untouched.

The rank of the action matters. The companion [maximal-torus rigidity note](primitive-unwrapped-maximal-torus.md) treats a complete free proper abelian action of real dimension three with Lagrangian orbits. Stenzel supplies only a one-dimensional circle action and therefore does not conflict with that result. The present example complements the [period-transport note](primitive-unwrapped-period-transport.md): exact Kähler periods and a global volume form survive here, but those transported restrictions do not eliminate the nonflat complete cover.
