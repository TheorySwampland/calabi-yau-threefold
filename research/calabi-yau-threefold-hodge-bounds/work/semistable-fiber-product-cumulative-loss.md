# Cumulative nodal loss from a semistable fiber product

Date: 2026-10-14. Status: new application of the geometric Picard formula and Shioda–Tate, pending independent review. This treats all actual projective small resolutions of semistable rational elliptic fiber products as initial sources. Subsequent transitions need not retain a fiber-product presentation.

## Result

Let $S_1,S_2\to\mathbf P^1$ be relatively minimal rational elliptic surfaces with section, all of whose singular fibers are multiplicative. Suppose their fiber product has an actual smooth projective small resolution $X_0$. Start from $X_0$ and allow any finite sequence of:

* smooth projective deformations;
* flops between smooth projective Calabi–Yau threefolds;
* forward projective nodal small transitions, each contracting its entire specified exceptional locus and smoothing every resulting node.

Write $\ell_j=S(X_{j-1})-S(X_j)$ for the loss of $S=h^{1,1}+h^{2,1}$ at the $j$th nodal transition. Then

$$
\boxed{\sum_j\max\{\ell_j,0\}\le82.}
\tag{1}
$$

If the generic elliptic fibers of the two initial surfaces are not isogenous, the bound improves to $81$. There are at most $83$ nontrivial nodal transitions, or at most $82$ in the nonisogenous case.

These statements hold even if later smooth fibers leave the original fiber-product class. Inverse transitions and divisorial transitions are not included. The bound is not asserted to be sharp.

More generally, any strict Calabi–Yau threefold obtained by a smooth projective crepant resolution of the fiber product of two relatively minimal semistable elliptic surfaces with section over a smooth curve belongs to the initial class above. The canonical calculation below forces the base to be $\mathbf P^1$ and both elliptic surfaces to be rational.

## Geometric source bound

For $t\in\mathbf P^1$, let $m_t,n_t$ be the numbers of irreducible components of the fibers of $S_1,S_2$, with value one at a smooth fiber. The common singular fibers are $I_{m_t}\times I_{n_t}$, giving $m_tn_t$ ordinary double points.

Let $\delta=1$ if the generic elliptic curves over $\mathbf C(t)$ are isogenous and $\delta=0$ otherwise. The Picard calculation of [Kapustka–Kapustka, *Fiber products of elliptic surfaces with section and associated Kummer fibrations*, PDF pp. 3–4](https://arxiv.org/pdf/0802.3760#page=4), simplifies to

$$
h^{1,1}(X_0)
=19+\delta+\sum_t(m_t-1)(n_t-1).
\tag{2}
$$

Only common reducible fibers contribute to the sum. The formula concerns an actual projective small resolution; it does not assert that every pair of surfaces admits one.

Each rational elliptic surface has Picard number ten. The Shioda–Tate formula gives

$$
\sum_t(m_t-1)\le8,
\qquad
\sum_t(n_t-1)\le8.
\tag{3}
$$

For a precise primary exposition, see [Schütt–Shioda, *Elliptic surfaces*, Corollary 6.13, PDF p. 29](https://arxiv.org/pdf/0907.0298#page=29): the omitted summand in each inequality is the nonnegative Mordell–Weil rank. Thus, without enumerating elliptic fiber configurations,

$$
\sum_t(m_t-1)(n_t-1)
\le\left(\sum_t(m_t-1)\right)
\left(\sum_t(n_t-1)\right)
\le64.
$$

Equation (2) proves the uniform source bounds

$$
\boxed{h^{1,1}(X_0)\le84,\qquad
h^{1,1}(X_0)\le83\text{ if }\delta=0.}
\tag{4}
$$

The upper bound is geometric: it uses the elliptic surfaces' component lattices and their rank-eight budget. It is not obtained by restricting to one fixed set of exceptional curves on one threefold.

## Canonical restriction on the construction

Let more generally $S_i\to B$ be relatively minimal semistable elliptic surfaces with section over a smooth projective curve. Write $\mathcal L_i$ for their fundamental line bundles. The elliptic surface canonical bundle formula gives

$$
\omega_{S_i}\simeq f_i^*(\omega_B\otimes\mathcal L_i),
\qquad \deg\mathcal L_i=\chi(\mathcal O_{S_i})\ge0.
$$

See [Schütt–Shioda, Theorem 6.8 and §6.7](https://arxiv.org/pdf/0907.0298#page=26). A section rules out multiple fibers, so no multiple-fiber term occurs. Adjunction for the fiber product gives

$$
\omega_{S_1\times_B S_2}
\simeq f^*(\omega_B\otimes\mathcal L_1\otimes\mathcal L_2).
\tag{9}
$$

All its singularities are nodes: locally, the only singular product is $xy=t$, $uv=t$, giving $xy-uv=0$. Thus (9) also computes the canonical bundle on any crepant resolution.

If a smooth projective crepant resolution is strict Calabi–Yau, its morphism to $B$ has connected fibers, so $H^1(B,\mathcal O_B)$ injects into its $H^1(\mathcal O)$. Hence $B\simeq\mathbf P^1$. The two zero sections give a section of the fiber product in its smooth locus; it lifts to a crepant resolution. Pulling (9) back by this section shows that the base line bundle must be trivial. Therefore

$$
\chi(\mathcal O_{S_1})+\chi(\mathcal O_{S_2})=2.
\tag{10}
$$

Neither summand is zero. Indeed, a semistable elliptic surface over $\mathbf P^1$ with Euler number $12\chi=0$ has no singular fibers. A smooth elliptic scheme with section over $\mathbf P^1$ is the constant product $E\times\mathbf P^1$: its $j$-invariant is constant, and the remaining finite automorphism twisting is trivial on the simply connected base. Its fiber product is then $E\times S_j$, which has nonzero irregularity, as does every smooth birational model. This contradicts strictness.

Thus both summands in (10) equal one. The canonical formula then gives $K_{S_i}=f_i^*\mathcal O_{\mathbf P^1}(-1)$, with $q(S_i)=p_g(S_i)=0$; the surfaces have Kodaira dimension $-\infty$ and are rational. This proves the broader assertion in the result.

The same calculation rules out common-base-change amplification. A base change $B'\to\mathbf P^1$ of degree $d$ gives, after relatively minimal semistable resolution, fundamental bundles of degree $d$ on each factor. The canonical base line bundle of their fiber product has degree

$$
2g(B')-2+2d>0\qquad(d>1).
\tag{11}
$$

Its pullback is numerically nontrivial, as witnessed by the zero section. Consequently this base-changed product has no crepant Calabi–Yau resolution. Ramification can enlarge the cycles $I_m$ and the node grids, but it simultaneously destroys the canonical condition required for the proposed unbounded Calabi–Yau circuit family.

## Full-support transition budget

At a forward nodal transition let $N_j>0$ be the total number of nodes and $r_j>0$ the rank of all exceptional curve classes. The conifold identities are

$$
h^{1,1}(X_j)=h^{1,1}(X_{j-1})-r_j,
\qquad
h^{2,1}(X_j)=h^{2,1}(X_{j-1})+s_j,
\qquad s_j=N_j-r_j.
\tag{5}
$$

See [Rossi, *Homological type of geometric transitions*, Theorem 4.1](https://arxiv.org/pdf/1001.0457#page=14). Smoothing all nodes requires a relation supported on the entire exceptional locus, so

$$
s_j\ge1.
\tag{6}
$$

This uses the full-support criterion, not the presence of a relation on only part of the locus; see [Rollenske–Thomas, Theorems 1.2–1.3](https://arxiv.org/pdf/0810.0141#page=2).

Smooth deformations and smooth flops preserve the Hodge numbers. Since every final projective threefold has $h^{1,1}\ge1$, equation (5) telescopes to

$$
\sum_j r_j\le h^{1,1}(X_0)-1.
\tag{7}
$$

The individual loss is $\ell_j=r_j-s_j$. If $J$ is the set of indices with positive loss and $J\ne\varnothing$, then

$$
\begin{aligned}
\sum_j\max\{\ell_j,0\}
&=\sum_{j\in J}(r_j-s_j)\\
&\le\sum_{j\in J}r_j-|J|\\
&\le h^{1,1}(X_0)-2.
\end{aligned}
\tag{8}
$$

If $J$ is empty, the left side is zero. Substituting (4) proves (1). Since every $r_j\ge1$, (7) also bounds the number of transitions as stated.

The sum of positive losses is bounded, not merely the net change in $S$. A transition increasing $S$ cannot supply additional Picard rank for a later loss: it also decreases $h^{1,1}$ in (5). This is why arbitrary later geometric models are allowed in the statement.

## Circuit consequence and limitation

Any minimal relation circuit which is itself the entire exceptional locus of one projective nodal contraction from an initial source in this class, or one of its smooth deformations or flops, has $N=r+1$. Its projective target has Picard number at least one, so

$$
N\le h^{1,1}(X_0)\le84.
$$

The new [fifty-three-node construction](schoen-fifty-three-node-circuit.md) supplies a much larger actual projective circuit than the rigid-quotient example. Its source has Hodge pair $(83,2)$, its exceptional rank is fifty-two, and its smoothing has Hodge pair $(31,3)$, giving loss fifty-one. This lies within the nonisogenous bound above.

Neither (1) nor this example bounds the source Picard number for an arbitrary Calabi–Yau threefold. In particular, the argument does not exclude an unbounded circuit family outside the semistable rational elliptic fiber-product class.
