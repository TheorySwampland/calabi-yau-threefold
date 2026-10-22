# Birational action survives removal of conic roots

Date: 2026-10-23. Status: a new local-openness and persistence deduction, together with a precise obstruction to strengthening the root-free reduction by cone arguments alone. The published rank-two family below is used only to identify the obstruction; no new Calabi–Yau example or Hodge-number computation is made.

## Result

Let $X$ be a smooth strict projective Calabi–Yau threefold, and let $g\in\operatorname{PsAut}(X)$. There are a positive integer $m$ and a very general smooth deformation $X^\circ$ with

$$
\Delta^{\mathrm{big}}_{X^\circ}=\varnothing
$$

such that $g^m$ deforms to a pseudo-automorphism $g^\circ$ of $X^\circ$ and, under parallel transport,

$$
\boxed{(g^\circ)^*=(g^*)^m\quad\text{on }N^1(X)_{\mathbf Z}.}
\tag{1}
$$

If $g$ is regular, $g^\circ$ can be taken regular. The same numerical persistence holds for an element of the Wilson extension

$$
W_X^{\mathrm{big}}\rtimes\operatorname{PsAut}(X).
\tag{2}
$$

More generally, a finite-index subgroup of any prescribed finitely generated subgroup of (2) acts on a common such fibre with its original numerical representation. In particular,

$$
d_1(g^\circ)=d_1(g)^m,
\tag{3}
$$

and infinite numerical order survives. Here $d_1$ denotes first dynamical degree; no identification with topological entropy of a general rational map is being made.

If $X$ belongs to the terminal class $\mathcal R$, then $X^\circ$ belongs to the terminal root-free subclass $\mathcal R_0$. Both Hodge numbers and Picard rank stay unchanged. Thus root removal does not eliminate the terminal residual carrying infinite numerical birational action or positive first dynamical degree.

There is also a sharp limitation to possible boundary conclusions: root-free smooth strict Calabi–Yau threefolds can have infinite marked flop chambers, positive first dynamical degree, no nonzero rational movable boundary class, and no fibre-type morphism on any smooth projective flop model. The existing rank-two family giving these properties is explained below. It does not settle the additional terminal-class condition or a sufficiently-high-rank assertion.

## An analytic open choice of representative

There is a useful strengthening of the preceding root-free selection theorem. [Lutz, Corollary 5.13](https://arxiv.org/html/2410.05949v3#S5.SS4) states that the loci $\Gamma_i$ associated with positive-genus SQM-conic classes appearing on small deformations form a locally finite arrangement in the Kuranishi base. Removing this arrangement gives a dense analytic open subset

$$
B^{\mathrm{rf}}=B\setminus\bigcup_i\Gamma_i
\tag{4}
$$

whose fibres have no big roots on any flop model. The loci are proper because a positive-genus conic divisor disappears under a full deformation. Local finiteness makes their union closed; a locally finite union of proper analytic subsets has empty interior. This proves the assertion about (4).

Thus the earlier selection need not be limited to a countable-complement conclusion: the representative can be chosen in an analytic open region containing no root-bearing fibre. This statement concerns the complement of the arrangement in Corollary 5.13; no separate assertion identifying every boundary point of the full root-free locus is required.

On a sufficiently small connected neighbourhood $U\subset B^{\mathrm{rf}}$, both the nef and closed movable cones are constant under parallel transport. Indeed every fibre is root-free, and the fixed-model generic-cone equalities apply at every point of the locally complete chart. Root-free deformation stability of these cones is therefore a genuine additional conclusion. It does not imply that either cone is rational polyhedral or that the marked flop chamber collection is finite.

## Persistence proof

[Lutz, Propositions 5.4, 5.9–5.11](https://arxiv.org/html/2410.05949v3#S5.SS4) construct the action of (2) on the Kuranishi family and prove that its action on the deformation base has finite image. The numerical action on a sufficiently general fibre is the prescribed integral action. The small Wilson and regular automorphism subgroup acts regularly on sufficiently general fibres.

For one element $g$, choose $m$ annihilating its image on the base. Its family action then restricts to a self-map on every sufficiently general fibre. Choose the fibre also in the complement supplied by [generic-root-free-representative.md](generic-root-free-representative.md). This gives (1). A pseudo-automorphism is stable on divisor classes under iteration, so its first dynamical degree is the spectral radius of this numerical action, proving (3).

For a finitely generated subgroup $G$, the kernel $G_0$ of its finite base action has finite index and is finitely generated. Choose a common representative of the family action for finitely many generators and their inverses, and then a sufficiently general fibre on which they restrict to pseudo-automorphisms. The group relations continue to hold, and the numerical matrices are unchanged. The assertion concerns this numerical representation; a new faithfulness assertion for an arbitrary presentation is unnecessary.

The terminal condition is preserved because it is defined over the whole deformation-and-flop class. Consequently, any argument excluding positive dynamical degree on $\mathcal R_0$ would also exclude it on all of $\mathcal R$. Selecting a root-free fibre does not make the dynamic exclusion easier by removing the given action.

This also explains the distinction between two groups. Although the actual root-generated group of $X^\circ$ satisfies $W_{X^\circ}^{\mathrm{big}}=1$, the finite-index part of (2) can still act on $X^\circ$ through pseudo-automorphisms. Vanishing generators as effective divisors do not imply vanishing numerical transformations.

## A general-family obstruction with no fibre-type morphism

[Oguiso, *Automorphism groups of Calabi–Yau manifolds of Picard number two*, Proposition 6.1 and Lemmas 6.3–6.7](https://arxiv.org/pdf/1206.1649v3#page=13), studies a general complete intersection of bidegrees $(1,1),(1,1),(2,2)$ in $\mathbf P^3\times\mathbf P^3$. Its two nef generators $h_1,h_2$ give generically finite projections. Their Stein contractions are small, their flops return the same threefold, and the factorization argument covers every minimal model. The two movable boundary rays are irrational. The product of the two covering involutions has eigenvalues $17\pm12\sqrt2$.

These facts yield the following deductions without further construction or intersection calculation.

First, every projective flop model is isomorphic to $X$, and the only primitive birational contractions on each model are small. A big conic root would become a primitive divisorial contraction on some flop model by Lutz's Proposition 3.11. Hence

$$
\Delta_X^{\mathrm{big}}=\varnothing
$$

on every model in this birational class.

Second, both generators of the nef cone are big, since their morphisms are generically finite. Every nonzero nef class is a nonnegative combination of them with at least one positive coefficient, so is big. The same is true on every flop model. If a nontrivial fibre-type morphism existed on one of them, pullback of an ample class from its base would give a nonzero nef class with zero cube. Thus none exists. This conclusion concerns morphisms on Calabi–Yau minimal models; it does not exclude ordinary rational pencils.

Third, the boundary of a two-dimensional cone consists of its two extremal rays. Their irrationality means

$$
\partial\overline{\operatorname{Mov}}(X)
\cap N^1(X)_{\mathbf Q}=\{0\}.
\tag{5}
$$

Every nonzero rational movable class is therefore interior and big. In particular, root absence and an infinite birational group do not together supply a rational nonbig movable class.

Finally, the positive dynamical degree is carried entirely by an infinite sequence of marked nef chambers separated by ordinary small walls. The abstract variety at each step may be isomorphic to $X$; the divisor markings distinguish the chambers. Finiteness of abstract minimal-model isomorphism classes would therefore not remove this obstruction.

This family has fixed Picard rank two. It is not an unbounded sequence, does not disprove a theorem with a sufficiently-high-rank hypothesis, and has not been shown to belong to $\mathcal R$. Its role is to refute the direct implication from all-model root absence to finite dynamics or rational nonbig boundary.

## Why the cubic argument cannot be recovered from root absence

The distinction between regular and birational actions is structural. A regular automorphism preserves the intersection cubic of its model. A pseudo-automorphism preserves volume and the movable cone but may cross small walls, where the cubic polynomial changes under the marking.

A short rank-two argument makes the obstruction exact. Suppose a pseudo-automorphism has, after taking a power, eigenvalues $\lambda,\lambda^{-1}$ on $N^1$, where $\lambda>1$. If a further positive power became regular on a projective flop model $Z$, it would preserve the nonzero cubic of $Z$. In eigen-coordinates, the four cubic monomials have weights

$$
\lambda^3,\quad\lambda,\quad\lambda^{-1},\quad\lambda^{-3}.
$$

None has weight one. Invariance would force the cubic to vanish identically, contradicting the positive cube of an ample divisor. Therefore no positive power can become regular on any such model. This is the cubic mechanism underlying the rank-two regular-automorphism finiteness theorem; it applies here to exclude a proposed regularization of the birational action.

Likewise, a rational eigenray cannot supply the desired divisor. For an integral lattice automorphism, a rational eigenvector has rational eigenvalue. The eigenvalue and its inverse are algebraic integers, so a positive rational eigenvalue is one. An expanding eigenray is necessarily irrational.

The invariant volume does make a movable eigenvector $\alpha$ with eigenvalue $\lambda\ne1$ nonbig: $\operatorname{vol}(\alpha)=\operatorname{vol}(g^*\alpha)=\lambda^3\operatorname{vol}(\alpha)$, so its volume vanishes. The missing property is rationality, not the existence of a real nonbig class.

In the small-Wilson argument, a rational plane spanned by expanding and contracting eigenvectors carried an identically zero cubic because the action preserved that cubic. Here the relevant birational transformation need not preserve any one chamber's cubic. Even when its two eigenrays span a rational plane, positive combinations can be big. The family above realizes exactly this failure.

## The remaining high-rank gate

Root absence removes positive-genus divisorial walls. It leaves ordinary small walls, rational-base type-III walls, and type-II walls. These are not interchangeable.

The accepted [high-Picard reduction](high-picard.md) still gives, above rank forty, a small extremal ray or a real nonbig nef class. Root absence excludes neither alternative. In the second alternative, [high-rank-cubic-boundary.md](high-rank-cubic-boundary.md) identifies the relevant missing input: near a nonbig nef ray with positive Chern pairing, local finiteness of rational contraction walls would produce a rational nef nonbig class. A classification of the individual wall types does not establish that local finiteness.

If there are no small contractions and the Chern functional is strictly positive on the whole nonzero nef cone, the same accepted analysis forces infinitely many type-III walls when no fibre-type morphism exists. On a root-free model their bases must be rational. For smooth exceptional conic bundles the remaining complexity is the number of singular fibres, rather than the base genus. The type-II finiteness input and the conic-bundle complexity condition are recorded with their primary sources in that note. Root removal supplies no bound on this remaining complexity.

There is therefore a concrete additional theorem that could make the terminal restriction useful:

> An infinite birational action or the relevant unbounded small-wall accumulation forces, somewhere in the full deformation-and-flop class, a positive-genus primitive contraction whose exceptional surface is not quasi-ruled elliptic.

Such a converse would contradict terminality and reactivate the rank-reduction mechanism. The available Wilson–Lutz comparison runs in the other direction: it constructs generic birational actions from special roots, while retaining an independent $\operatorname{PsAut}$ factor. Neither that comparison nor root absence proves the converse. Establishing this converse, or obtaining direct control of the surviving small and rational divisorial walls, remains a substantive missing geometric step.

## Further geometric refinement

The [rigidity and wall-collision obstruction](rigidity-obstructs-wall-collision.md) disproves the unrestricted terminal-specific converse proposed above. Every rigid strict Calabi–Yau is root-free throughout its full smooth deformation/flop class. A published classified rigid fibred class nevertheless has primitive positive-entropy actions and infinitely many marked small-flop chambers, by an arithmetic orbit argument. Its isolated curves have unbounded degree in every fixed ample polarization, so fixed-Hilbert-polynomial properness cannot force a collision. A useful converse must exclude the already bounded fibred and birational Chern-contraction branches, or return them as an alternative.
