# Equivariant node period and deformation gain

Research date: 2026-10-16. Status: new deduction from the actual period relation and finite-group equivariance, pending separate independent review. The group action must lift to the chosen smooth small resolution and act fiberwise on an actual smoothing. No equivariant resolution is inferred merely from a birational action.

## Statement

Let $f:X\to Y$ be a projective small crepant resolution from a smooth strict complex projective Calabi–Yau threefold, with isolated cDV singularities on $Y$. Suppose a finite group $G$ acts on $X$ and $Y$, the map $f$ is equivariant, and an actual projective smoothing $\mathcal Y\to\Delta$ of $Y$ has a compatible $G$ action trivial on the disk. Write

\[
g^*\Omega=\chi(g)\Omega,\qquad
m=|\operatorname{im}\chi|,
\qquad
q=h^{2,1}(Y_t)-h^{2,1}(X).
\]

Assume that $Y$ has at least one node. Let $C_1,\ldots,C_{N_0}$ be the exceptional curves over nodes, and let $V_1\subset H_2(X,\mathbf Q)$ be the span of exceptional components over the other singularities. Define the rational projected relation space

\[
K_0=\ker\left(\mathbf Q^{N_0}\longrightarrow
H_2(X,\mathbf Q)/V_1\right),
\qquad e_i\longmapsto[C_i]\bmod V_1.
\tag{1}
\]

The group acts on $\mathbf Q^{N_0}$ by $g e_i=e_{g i}$. Then $K_0\otimes\mathbf C$ contains a vector with every coordinate nonzero on which $G$ acts by $\chi^{-1}$. Consequently,

\[
\boxed{
G_{p_i}\subseteq\ker\chi\quad\text{at every node},
\qquad m\mid N_0,\qquad
\dim_{\mathbf Q}K_0\ge\varphi(m).
}
\tag{2}
\]

Here $G_{p_i}$ is the node stabilizer and $\varphi$ is Euler's totient. More precisely, every orbit of nodes has cardinality divisible by $m$. When the volume character is faithful, all node orbits are free and have cardinality $|G|=m$.

For each nonnode singularity $p$, let $n_p$ count its exceptional components and let $\mu_p$ be its Milnor number. Put

\[
D=\sum_{p\text{ nonnode}}\frac{\mu_p-n_p}{2}.
\]

Then the actual transition satisfies

\[
\boxed{q\ge\varphi(m)+D.}
\tag{3}
\]

In particular, for an entirely nodal target,

\[
\boxed{m\mid N,\qquad q=N-r\ge\varphi(m),}
\tag{4}
\]

where $r$ is the span of its exceptional curves. These bounds do not give a bound on $N$ or $r$ at fixed $q$: a rational relation space can contain one cyclotomic constituent while the permutation space has arbitrarily many orbits.

## The actual period relation

The topological and analytic inputs are proved in [Node period obstruction for a mixed small target](mixed-cdv-node-period-obstruction.md#direct-period-proof-of-necessity). The ordinary nodal relation and its orientation convention are also described in [Rollenske–Thomas, Theorems 1.2–1.3 and the discussion following them](https://arxiv.org/pdf/0810.0141#page=2). Their local residue computation is equation (1.4), p. 4. The argument here keeps the group action on these constructions.

Choose disjoint invariant collections of resolved Milnor neighborhoods $U_p$ and let $M$ be the common exterior in $X$. For a node, $U_p$ retracts to its exceptional $\mathbf P^1$; the corresponding five-dimensional link $L_p$ has a one-dimensional third cohomology group. Choose its generator by Poincaré duality from the complex orientation of the exceptional curve. This choice is compatible with $G$: a holomorphic map carries the positive fundamental class of $C_i$ to that of $C_{g i}$.

As the links are disjoint, the relevant Mayer–Vietoris map is

\[
H^3(M,\mathbf C)\longrightarrow
\bigoplus_pH^3(L_p,\mathbf C)
\longrightarrow H^4(X,\mathbf C).
\tag{5}
\]

Poincaré duality identifies the second map with inclusion of the exceptional curve classes. The link generators at nonnodes have more than one component, but their entire image is $V_1\otimes\mathbf C$. Thus restriction of any closed three-form on $M$ yields a vector in (1) after retaining the node coordinates.

The exteriors in the smoothing can be identified with $M$ equivariantly: average a horizontal connection over the finite group and integrate it over the small disk. A relative holomorphic volume form can be chosen with character $\chi$ by applying the character projector to an extension of the central volume form. The projected form is nonzero on the central fiber, and hence is nowhere zero on sufficiently small fibers. The character on the one-dimensional volume space is unchanged under this equivariant deformation.

Let $\gamma_i(t)$ be the vanishing three-sphere whose orientation is compatible with the selected exceptional curve, and put

\[
v_i(t)=\int_{\gamma_i(t)}\Omega_t.
\tag{6}
\]

At a node the local family has equation $\sum_{j=1}^4z_j^2=a_i(t)$. The residue computation gives

\[
v_i(t)=a_i(t)\bigl(c_i(t)+O(a_i(t))\bigr),
\qquad c_i(0)\ne0.
\tag{7}
\]

Hence every $v_i(t)$ is nonzero for sufficiently small nonzero $t$, even when $a_i(t)$ has higher contact order. Equations (5)–(7) give a full-support vector

\[
v(t)=(v_i(t))\in K_0\otimes\mathbf C.
\tag{8}
\]

This uses an actual fiberwise equivariant smoothing. It does not replace a possibly higher-order arc by a nonzero first-order tangent vector.

## Character and stabilizer

The selected small resolution removes the sign ambiguity in the vanishing-cycle orientation: changing the ruling corresponds to changing that sign. Since the action lifts to $X$, it preserves the selected ruling at a stabilized node and carries selected rulings to selected rulings between nodes. Consequently

\[
g_*\gamma_i(t)=\gamma_{g i}(t).
\]

Using the volume character,

\[
v_{g i}(t)
=\int_{g_*\gamma_i(t)}\Omega_t
=\int_{\gamma_i(t)}g^*\Omega_t
=\chi(g)v_i(t).
\tag{9}
\]

For the left permutation action on coefficient vectors this says

\[
g v(t)=\chi(g)^{-1}v(t).
\tag{10}
\]

If $g$ fixes a node, its coordinate in (9) is unchanged. Full support forces $\chi(g)=1$, proving the stabilizer assertion in (2). The orbit size is

\[
[G:G_{p_i}]=[G:\ker\chi]\,[\ker\chi:G_{p_i}],
\]

which proves the divisibility statement.

There is also a local explanation. An automorphism of a node induces a conformal linear transformation $A$ of its four-dimensional tangent space, with quadratic equation character $\psi$. Preserving one ruling of the tangent quadric places $A$ in the ruling-preserving component, where $\det A=\psi^2$. The residue volume character is therefore $\det A/\psi=\psi$. Its smoothing coordinate has the inverse deformation character. A smoothing fixed by the stabilizer can be nonzero only when that character is trivial. If the ruling is exchanged, the determinant sign changes; that case is excluded by the lift to the chosen small resolution and cannot be silently included in this theorem.

## Rational dimension and gain

Choose $g\in G$ such that $\chi(g)$ has order $m$. The rational operator induced by $g$ on $K_0$ has a primitive $m$th root as an eigenvalue by (10). Its characteristic polynomial lies in $\mathbf Q[T]$ and is divisible by the cyclotomic polynomial $\Phi_m(T)$. Hence

\[
\dim_{\mathbf Q}K_0\ge\deg\Phi_m=\varphi(m).
\tag{11}
\]

This argument does not require that $G$ itself be cyclic or that the order of $g$ equal $m$.

Let $n_1$ be the total number of nonnodal exceptional components and let $r_1=\dim V_1$. If $r$ is the span of all exceptional curves, elementary linear algebra gives

\[
\dim K_0=N_0-(r-r_1),
\qquad
n-r=\dim K_0+(n_1-r_1),
\quad n=N_0+n_1.
\tag{12}
\]

The exact transition identity from [the cDV loss theorem](cdv-small-transition-loss.md) is

\[
q=(n-r)+D.
\tag{13}
\]

Since $n_1-r_1\ge0$, equations (11)–(13) prove (3). The completed quadratic Milnor bound further gives, if $s_1$ is the number of nonnode singularities and $\mu_1=\sum_{p\text{ nonnode}}\mu_p$,

\[
\boxed{
s_1\le q-\varphi(m),\qquad
n_1\le2\bigl(q-\varphi(m)\bigr),\qquad
\mu_1\le4\bigl(q-\varphi(m)\bigr).
}
\tag{14}
\]

These are additional costs at a stage containing nodes. No subtraction of $\varphi(m)$ is asserted for a node-free stage.

## Consequence

For a purely nonsymplectic action with nonuniruled quotient, the previously completed order theorem permits $m\in\{2,3,4,5,6,8,10,12\}$. In a compatible entirely nodal transition the new minimum gains are

| Volume-character order | Minimum $q$ |
| --- | ---: |
| $2$ | $1$ |
| $3,4,6$ | $2$ |
| $5,8,10,12$ | $4$ |

For arbitrary finite actions, $q=1$ in a nodal transition forces $m=1$ or $2$. The second case requires an even node count. Thus the [actual 53-node circuit](schoen-fifty-three-node-circuit.md), with gain one, cannot carry a compatible finite action with nontrivial volume character throughout its chosen small resolution and smoothing. This excludes such an equivariant structure on that transition; it makes no claim that either smooth endpoint has no nonsymplectic automorphism.

For a chain with compatible fiberwise group action at every stage, let $Q$ be total complex-moduli gain and let $k_0$ count stages containing nodes. Summing (14), and using the ordinary nonnodal bounds at node-free stages, gives total nonnodal component count at most $2(Q-k_0\varphi(m))$ and total nonnodal Milnor number at most $4(Q-k_0\varphi(m))$. In particular $k_0\varphi(m)\le Q$.

The result supplies a symmetry obstruction and a stronger moduli budget. It does not establish equivariance for arbitrary transitions, bound the number of node orbits, or bound the monodromy discriminant in [the integral monodromy theorem](nodal-integral-monodromy-bound.md). The universal Hodge-sum question remains open.
