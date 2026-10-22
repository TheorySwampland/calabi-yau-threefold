# A generic representative without positive-genus conic roots

Date: 2026-10-23. Status: a new general deduction from generic movable-cone constancy and the strict-jump implication in Wilson–Lutz deformation theory, pending independent mathematical review. No terminal-class hypothesis is needed for the main theorem. The terminal reduction gives a stronger application concerning the entire deformation-and-flop class.

## Result

Let $X$ be a smooth strict projective Calabi–Yau threefold. After shrinking its full Kuranishi family

$$
\pi:\mathcal X\longrightarrow B=\operatorname{Def}(X),
$$

there is a countable union $A\subset B$ of proper closed analytic subsets such that, for every $b\in B\setminus A$,

$$
\boxed{\Delta^{\mathrm{big}}_{X_b}=\varnothing.}
\tag{1}
$$

Here $\Delta^{\mathrm{big}}$ is the set of actual positive-genus SQM-conic roots in Lutz's notation. Its definition includes prime divisors that become conic fibration surfaces after a projective small modification. Consequently (1) says more than absence of the exceptional surfaces visible on the original model:

> No smooth projective flop model of $X_b$ contains a conic fibration surface over a positive-genus curve, and no such model has a primitive type-III contraction over a positive-genus curve.

In particular, on every such flop model $Z$,

$$
\Delta^{\mathrm{sm}}_Z=\Delta^{\mathrm{big}}_Z=\varnothing,
\qquad
W^{\mathrm{sm}}_Z=W^{\mathrm{big}}_Z=\{1\}.
\tag{2}
$$

These are groups attached to the chosen fibres and their actual roots. The assertion does not erase reflection actions constructed from roots on special deformation representatives.

Both Hodge numbers and Picard rank are unchanged:

$$
h^{p,q}(X_b)=h^{p,q}(X),\qquad \rho(X_b)=\rho(X).
\tag{3}
$$

## Published input

The following precise ingredients suffice.

* [Lutz, Proposition 3.1](https://arxiv.org/html/2410.05949v3#S3.SS1): in a smooth deformation family, the closed movable cone has one value outside a countable union of proper closed analytic subsets.
* [Lutz, Proposition 3.11, Corollary 3.7, Lemma 3.4, and the proof of Theorem 1.3](https://arxiv.org/html/2410.05949v3#S3.SS3): a positive-genus SQM-conic root forces strict enlargement of the closed movable cone under a full very general deformation. The contraction is obtained after flops; its divisorial face disappears; the comparison of generic movable cones is compatible with those flops.
* [Lutz, Proposition 3.10](https://arxiv.org/html/2410.05949v3#S3.SS3): absence of big roots implies equality with the generic movable cone.

Thus, for a smooth strict projective Calabi–Yau threefold $V$, these statements give the pointwise equivalence

$$
\Delta_V^{\mathrm{big}}=\varnothing
\quad\Longleftrightarrow\quad
\overline{\operatorname{Mov}}(V)
=\overline{\operatorname{Mov}}(V^{\mathrm{gen}}).
\tag{4}
$$

The deformation in (4) is the full local deformation space of $V$. Equality in an arbitrarily restricted family would not imply root absence.

## A locally complete deformation chart

One must justify that a very general fibre cannot acquire new deformation directions unavailable in the family originally chosen for $X$.

Put $n=h^{2,1}(X)$. The base $B$ is smooth of dimension $n$. The Hodge number $h^{2,1}(X_b)$ is constant in this smooth projective family. Contraction with a local relative holomorphic volume form identifies $T_{X_b}$ with $\Omega^2_{X_b}$, so

$$
h^1(X_b,T_{X_b})=n.
$$

Cohomology and base change make $R^1\pi_*T_{\mathcal X/B}$ a vector bundle of rank $n$. The Kodaira–Spencer morphism

$$
\operatorname{KS}:T_B\longrightarrow R^1\pi_*T_{\mathcal X/B}
\tag{5}
$$

is an isomorphism at the central point. After shrinking $B$, its determinant is nowhere zero. It is therefore an isomorphism at every point.

For each $b\in B$, the classifying map from the germ $(B,b)$ to the Kuranishi germ of $X_b$ has invertible differential. Both germs are smooth of dimension $n$, so this map is a local analytic isomorphism. The family is consequently a full local deformation at every fibre. Strictness also gives $H^0(T_{X_b})=H^0(\Omega^2_{X_b})=0$, so there is no infinitesimal automorphism issue in this argument.

This step excludes a misleading alternative: a family constrained to preserve an elliptic ruled divisor may have a constant movable cone while containing that divisor on every fibre. Such a constrained family is not the locally complete chart used here.

## The generic cone cannot enlarge again

Trivialize the divisor local system over the polydisk $B$. Let

$$
M=\overline{\operatorname{Mov}}(X_b)
\qquad (b\in B\setminus A)
\tag{6}
$$

be the generic cone supplied by the first published input. Fix any $b\in B\setminus A$, and choose a small connected neighbourhood $U\subset B$ of $b$ which is a full local deformation chart for $X_b$.

Apply generic constancy again on $U$. Let $M_U$ be its generic movable cone and $A_U$ its exceptional countable union. There is a point

$$
c\in U\setminus(A\cup A_U).
\tag{7}
$$

Indeed a proper analytic subset of the connected manifold $B$ cannot contain $U$, and the Baire theorem prevents these countably many proper analytic subsets from covering $U$. Evaluating the cone at $c$ gives

$$
M_U=\overline{\operatorname{Mov}}(X_c)=M.
\tag{8}
$$

Since $U$ is locally complete, $M_U$ is precisely the generic cone of the full deformation of $X_b$. But (6) already gives $\overline{\operatorname{Mov}}(X_b)=M$. Thus (8) and (4) prove (1).

If $n=0$, the same argument is immediate: the full Kuranishi germ is a point, so strict cone enlargement is impossible and (4) excludes a big root. No positive-dimensional parameter space is required.

The countability argument is applied once to movable cones. It is unnecessary to enumerate birational models, extend infinitely many flop sequences over a common neighbourhood, or estimate a deformation codimension for each individual ruled surface.

## Why all flop models are covered

Suppose a projective flop model $Z$ of $X_b$ contained a positive-genus conic fibration surface $E_Z$. Its strict transform $E\subset X_b$ is a prime divisor, and the given flop map together with the ruling of $E_Z$ is an SQM-model witnessing

$$
E\in\Delta^{\mathrm{big}}_{X_b}.
$$

This contradicts (1). Likewise, the exceptional divisor of a positive-genus primitive type-III contraction on $Z$ is itself such a surface. This proves the simultaneous assertion about all flop models directly from the definition of the big root set.

The small root set alone would not justify this conclusion. It detects quasi-ruled elliptic surfaces on the selected model and controls jumping of its nef cone. Big roots include positive-genus conic divisors exposed only after flops and control the movable cone. In particular, making $\Delta^{\mathrm{sm}}_{X_b}$ empty is weaker than the argument above.

Disappearance of an exceptional divisor should also be distinguished from disappearance of every curve in its ruling ray. These differ outside the quasi-ruled elliptic case; the latter distinction concerns the nef wall. See [Wilson, *Symplectic deformations of Calabi–Yau threefolds*, §4](https://arxiv.org/pdf/alg-geom/9707007#page=19). The proof of (1) uses the loss of a divisorial movable-cone face, not disappearance of every rational curve or every nef wall.

## Application to the terminal reduction

Let $\mathcal R$ be the terminal class of [positive-genus-rank-reduction.md](positive-genus-rank-reduction.md): on every smooth projective representative obtained by deformation and flops, every primitive positive-genus type-III contraction has quasi-ruled elliptic exceptional surface. Define the more convenient set of representatives

$$
\mathcal R_0
=\{T\in\mathcal R:\Delta_T^{\mathrm{big}}=\varnothing\}.
\tag{9}
$$

Every $T\in\mathcal R$ has a very general deformation $T^\circ\in\mathcal R_0$ with identical Hodge numbers and Picard rank. Membership in $\mathcal R$ is preserved because its definition already quantifies over the whole deformation-and-flop class.

Combining this with the accepted rank-reduction theorem, every initial $X$ admits a terminal endpoint $T^\circ\in\mathcal R_0$ such that

$$
\boxed{
h^{1,1}(X)+h^{2,1}(X)
\le h^{1,1}(T^\circ)+h^{2,1}(T^\circ),
\qquad
\rho(T^\circ)\le\rho(X).
}
\tag{10}
$$

The chain uses at most $\rho(X)-1$ rank-lowering transitions, followed by a smooth deformation. Therefore the universal Hodge-sum question is equivalent to the same question on $\mathcal R_0$.

Even without rank reduction, (1) shows that the universal question is equivalent to its restriction to root-free representatives. The extra content of (10) is the terminal restriction on what may occur elsewhere in the deformation-and-flop class, together with the Hodge-monotone chain reaching it.

## Limit of the reduction

The theorem gives no persistence obstruction to removing all actual positive-genus conic roots at one very general representative. Its limitation is in the quantifier over further deformations.

* Roots may return at special fibres. Thus $\mathcal R_0$ is not asserted to be closed under deformation, and (1) does not say that the whole deformation-and-flop class is root-free.
* The good locus is obtained as the complement of a countable union. A nonempty analytic or Zariski open root-free locus has not been proved.
* Ordinary flops, exceptional divisors contracted to points, and conic divisors over rational curves are not excluded. Neither equality of the nef and movable cones nor finiteness of the chamber decomposition follows.
* The groups in (2) are the Wilson groups of the selected root-free fibre. Automorphisms, pseudo-automorphisms, and actions inherited through special-fibre deformation constructions can remain nontrivial. This argument supplies no bound on their size or on Picard rank.
* The final deformation in (10) preserves both Hodge numbers. It is not an additional rank drop and does not subtract the intersection-cohomology contributions of a finite-small contraction.

The remaining target can therefore be represented by a threefold with no positive-genus conic roots on any flop model, while its entire deformation-and-flop class retains the terminal elliptic-only contraction restriction. A uniform Hodge bound for that residual class is still required.

## Current follow-up

The [birational-persistence follow-up](root-free-birational-persistence.md) strengthens the choice to a dense analytic open region, using Lutz's locally finite root-locus arrangement. Prescribed birational actions survive after taking powers, including positive first dynamical degree. Root absence therefore does not imply finitely many ordinary small chambers or a rational nonbig movable boundary.

## Further geometric refinement

The [rigidity follow-up](rigidity-obstructs-wall-collision.md) strengthens the conclusion for every rigid strict Calabi–Yau: no big root occurs anywhere in its entire smooth deformation-and-flop saturation. This does not force finite marked chambers or finite dynamics; the published classified rigid fibred class supplies both failures. The residual rank question therefore needs more than root absence, even in the stronger all-deformation form.
