# Hodge gain for a nodal conic blowup

Date: 2026-10-25. Status: new virtual-Chern and normalization calculation, pending separate mathematical review. In the stated actual nodal blowup configuration, every smoothing gains at least $5m+2\kappa-4$ in the Hodge sum, where $m$ is the number of vertical double-curve fibres and $\kappa$ is the remaining surface ADE rank. In particular, one such fibre already gives positive gain. No smoothing is constructed by the numerical argument itself.

## Result

Let $Z$ be a projective canonical Calabi–Yau threefold with hypersurface singularities, whose reduced singular locus is a smooth rational curve $B$. Suppose

$$
g:W=\operatorname{Bl}_B Z\longrightarrow Z
\tag{1}
$$

is crepant and has one integral exceptional Cartier divisor $\overline E$. Assume $p:\overline E\to B$ is a flat plane-conic bundle and a resolution of its normalization is rational. Suppose $W$ has a smooth projective small crepant resolution

$$
\pi:X\longrightarrow W,
\qquad E=\pi^*\overline E,
\qquad f=g\circ\pi,
\tag{2}
$$

with $X$ strict Calabi–Yau. Impose the following local conditions.

* The nonnormal locus of $\overline E$ consists of $m$ distinct vertical doubled-conic fibres. Each has an ordinary double curve and two pinch points.
* At each corresponding $b\in B$, the target has the local form

$$
F=x^2+t^2Q_2(y,z,t)+G(y,z,t),\qquad G\in(y,z)^3,
\tag{3}
$$

where $Q_2(y,z,0)$ is nondegenerate and the binary cubic $g_3(y,z)$ in $G(y,z,0)$ has three distinct roots, none a root of $Q_2(y,z,0)$.
* The $3m$ ordinary nodes of $W$ supplied by these fibres are all its singular points. Away from the nonnormal fibres, $\overline E$ is normal with only Du Val singularities.

Write

$$
d=\overline E^3=E^3,
\qquad \kappa=\text{the total ADE rank away from those fibres},
\qquad \rho=\rho(X/Z).
\tag{4}
$$

Then every actual projective smoothing of $Z$ to a smooth strict Calabi–Yau threefold $T$ satisfies

$$
\boxed{
e(X)-e(T)=28-4d+6m,
\qquad
\rho\le9-d-m-\kappa.
}
\tag{5}
$$

Consequently, with $\delta=h^{1,1}(X)-h^{1,1}(T)$ and $S=h^{1,1}+h^{2,1}$,

$$
\boxed{
\Delta S=14-2d+3m-2\delta
\ge5m+2\kappa-4,
\qquad \delta\le\rho.
}
\tag{6}
$$

The conclusion applies to every actual smoothing component. It does not assume that $W$ itself has a global smoothing. The [nonnormal-conic lifting theorem](nodal-blowup-nonnormal-conic-smoothing.md) supplies an actual smoothing for $d\le4$ under its stated nodal-blowup hypotheses. The [simple-zero lemma](vertical-conductor-simple-zero-smoothing.md) is a separate local continuation mechanism at the same dissident type.

## The normalization after a small resolution

Let $N_0\to\overline E$ be the normalization. Along a doubled fibre, replacing $x$ by $t\xi$ gives the normalized conic equation

$$
\xi^2+Q_2(y,z,t)=0.
\tag{7}
$$

It is smooth near the fibre over $t=0$. Its conductor curve $C_0\simeq\mathbf P^1$ is that reduced fibre, so $C_0^2=0$. Its map onto the double line is a double cover branched at the two zeros of $Q_2(y,z,0)$.

The three nodes of $W$ lie at the three roots of $g_3$, as calculated in [the local blowup criterion](vertical-conductor-simple-zero-smoothing.md#recognition-on-an-actual-conic-blowup). These roots avoid the branch positions. Near any one of them, analytic coordinates put the pair into the form

$$
W:\ ab+ev=0,
\qquad \overline E:\ e=0.
\tag{8}
$$

One small resolution is the blowup of $(a,e)$. On the chart $e=a\lambda$, its equation becomes $b=-\lambda v$, and the divisor is $a\lambda=0$. Its two normalization branches are smooth. One maps to the corresponding old branch by the blowup of its origin; the other maps isomorphically. The other small resolution interchanges those roles.

Thus either choice blows up exactly one of the two normalization points above each node. The normalization $N\to E$ is obtained from $N_0$ by these $3m$ distinct point blowups. Its conductor consists of disjoint curves

$$
C_1,\ldots,C_m\simeq\mathbf P^1,
\qquad C_a^2=-3,
\tag{9}
$$

each still mapping with degree two to its double curve $D_a\subset E$, with two branch points. The normalization remains rational and has precisely the same Du Val singularities away from these curves.

Cartier adjunction and finite normalization duality give

$$
\nu^*\omega_E=\omega_N\Bigl(\sum_a C_a\Bigr).
\tag{10}
$$

Adjunction on each $C_a$ gives $K_NC_a=1$. Since the conductor curves are disjoint, squaring (10) proves

$$
d=K_N^2+2m-3m=K_N^2-m,
\qquad K_N^2=d+m.
\tag{11}
$$

This construction derives the $(-3)$ conductor from the actual nodal blowup and its small resolution. It requires no chosen preceding ordinary-flop history.

## The vertical curve rank

The minimal resolution $\widetilde N\to N$ is rational and crepant, and its $\kappa$ exceptional ADE classes are independent. Hence

$$
b_2(N)=10-K_N^2-\kappa=10-d-m-\kappa.
\tag{12}
$$

The conductor square gives a short exact sequence of rational constant sheaves

$$
0\longrightarrow\mathbf Q_E
\longrightarrow\nu_*\mathbf Q_N\oplus\mathbf Q_D
\longrightarrow\alpha_*\mathbf Q_C\longrightarrow0,
\tag{13}
$$

where $C=\coprod C_a$, $D=\coprod D_a$ and $\alpha:C\to D$ is the conductor double cover. This can be checked on the ordinary double-crossing and pinch-point charts: the last map subtracts the value pulled back from $D$ from the value on each normalization branch.

Both $H^1(C,\mathbf Q)$ and $H^1(D,\mathbf Q)$ vanish. Moreover

$$
\alpha^*:H^2(D,\mathbf Q)\longrightarrow H^2(C,\mathbf Q)
\tag{14}
$$

is an isomorphism, acting by multiplication by two on every component. The cohomology sequence of (13) therefore gives $b_2(E)=b_2(N)$.

Every $f$-contracted curve lies in $E$ and maps to a point of $B$. The pushforward $H_2(E,\mathbf Q)\to H_2(B,\mathbf Q)$ has rank one, since an ample curve section of $E$ has a component dominating $B$. Thus the numerical span of the contracted curves has dimension at most $b_2(E)-1$. Combining this with (12) proves the rank bound in (5).

## Virtual Euler calculation on the singular blowup

Write $k=c_1(\omega_{\overline E})$ and let $\ell$ be a fibre class on $\overline E$. Then

$$
k^2=d,\qquad k\ell=-2,\qquad \ell^2=0.
\tag{15}
$$

Every plane conic, including a doubled line, has $H^0(\mathcal O)=\mathbf C$ and $H^1(\mathcal O)=0$. Flatness and base change give $Rp_*\mathcal O_{\overline E}=\mathcal O_B$, so $\chi(\mathcal O_{\overline E})=1$. Surface Riemann–Roch for its local-complete-intersection virtual tangent bundle yields

$$
\int_{\overline E}c_2^{\mathrm{vir}}=12-d.
\tag{16}
$$

This is a virtual Chern number; it is not being identified with the topological Euler characteristic of the nonnormal surface.

The conic blowup cotangent calculation remains an identity of perfect classes on nodal $W$:

$$
[\Omega_W^1]-[g^*\Omega_Z^1]
=j_*\mathcal A,
\qquad
\mathcal A=[\Omega_{\overline E/B}^1]
-[\omega_{\overline E}\otimes p^*\mathcal O_B(d-4)],
\tag{17}
$$

where $j:\overline E\hookrightarrow W$. The exact sequences establishing it are supplied in [the nodal-blowup lifting theorem](nodal-blowup-nonnormal-conic-smoothing.md). Their validity at a node can also be checked directly: in a blowup chart with exceptional coordinate $s$ and strict-transform equation $H=0$, the pulled-back hypersurface relation is $s$ times its residual relation. If a cotangent relation maps to a multiple $\lambda dH$, the two transverse components imply $s\mid\lambda$: their conic derivatives have no common annihilator in the reduced local ring of $\overline E$, since at least one derivative is nonzero on each generic analytic branch. The kernel is therefore the stated invertible module on $\overline E$, with no extra point-supported term. Both source and target cotangent presentations stay left exact on pullback, so their classes equal the virtual cotangent classes.

For completeness, the calculation of (17) in degree two on $\overline E$ is

$$
\operatorname{rk}\mathcal A=0,
\qquad c_1(\mathcal A)=(6-d)\ell,
\qquad
\operatorname{ch}_2(\mathcal A)
=2d-8-c_2^{\mathrm{vir}}.
\tag{18}
$$

The normal bundle of $j$ is $\omega_{\overline E}$ by crepant adjunction. Cartier Grothendieck–Riemann–Roch, valid for these perfect classes on the local-complete-intersection $W$, therefore gives

$$
\begin{aligned}
\int_W\operatorname{ch}_3(j_*\mathcal A)
&=\int_{\overline E}
\left(\operatorname{ch}_2(\mathcal A)
-\frac{k}{2}c_1(\mathcal A)\right)\\
&=2d-8-(12-d)+(6-d)\\
&=2d-14.
\end{aligned}
\tag{19}
$$

The virtual first Chern classes of $W$ and $Z$ vanish. Their virtual cotangent third Chern characters are minus one half of the corresponding virtual tangent third Chern classes. Birational pushforward and (17)–(19) consequently give

$$
\boxed{e_{\mathrm{vir}}(W)-e_{\mathrm{vir}}(Z)=28-4d.}
\tag{20}
$$

This extends the [normal-conic Chern calculation](nonprimitive-conic-smoothing-hodge-cost.md#the-euler-calculation-does-not-require-primitivity) to the actual nodal partial model. Normality of the conic surface and smoothness of $W$ were not used in (15)–(20).

## The node correction and Hodge gain

For a threefold with isolated ordinary nodes, the virtual Euler characteristic differs from the topological one by minus the number of nodes. This is the isolated-singularity Milnor-class formula; a node has Milnor number one and its three-dimensional Milnor fibre has Euler characteristic zero. See [Maxim, *On the Milnor classes of complex hypersurfaces*, §1](https://people.math.wisc.edu/~lmaxim/Milnor.pdf). It applies to the local-complete-intersection $W$ and does not require a global smoothing of $W$.

Replacing each node by the exceptional $\mathbf P^1$ of its small resolution instead increases the topological Euler characteristic by one. Thus

$$
e_{\mathrm{vir}}(W)=e(W)-3m,
\qquad e(X)=e(W)+3m,
\qquad e(X)-e_{\mathrm{vir}}(W)=6m.
\tag{21}
$$

Virtual Chern numbers are constant in an actual proper local-complete-intersection smoothing of $Z$, so $e_{\mathrm{vir}}(Z)=e(T)$. Equations (20)–(21) give the Euler formula in (5).

The canonical target has rational singularities and $H^1(\mathcal O_Z)=H^2(\mathcal O_Z)=0$. Its independent Cartier line bundles extend to the smoothing. The [Picard extension argument](nonprimitive-conic-smoothing-hodge-cost.md#picard-extension-and-the-uniform-cost) therefore gives $\delta\le\rho$, without a factoriality or primitivity hypothesis. The strict Calabi–Yau Euler identity now gives

$$
\Delta h^{2,1}=14-2d+3m-\delta,
\qquad
\Delta S=14-2d+3m-2\delta.
\tag{22}
$$

Substituting $\rho\le9-d-m-\kappa$ proves (6). For $m\ge1$, the lower bound is at least one.

The estimate concerns the actual smooth small resolution of the nodal blowup. It must not be applied to an abstract nonnormal surface, a relative anticanonical image with unverified threefold singularities, or a contraction with additional exceptional divisors or uncounted small curves. Within its stated scope, however, the vertical double curve improves the Hodge estimate once a smoothing exists; it is not a source of uncontrolled Hodge loss.
