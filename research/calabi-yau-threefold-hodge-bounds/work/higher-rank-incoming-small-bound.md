# Incoming transition bound in arbitrary Picard rank

Research date: 2026-10-16. Status: new consequence of a published degeneration theorem, pending independent mathematical review. This independent one-step proof removes the central polarization-selection hypothesis from the incoming Hodge bound. The companion [backward-small-transition-bound.md](backward-small-transition-bound.md) establishes iteration for algebraic small-transition chains with intervening flops by adding bounded choices of birational models and compatible generic-fibre replacement.

## Result

Fix a positive real number $V$. Consider projective algebraic smoothings

\[
\pi:\mathcal Y\longrightarrow (C,0),\qquad
\mathcal Y_0=Y,\qquad \mathcal Y_t=Z_t\quad(t\ne0),
\tag{1}
\]

over smooth pointed complex curves. Assume that $Y$ is a normal projective Gorenstein canonical threefold with $K_Y\simeq\mathcal O_Y$, that the nearby fibres $Z_t$ are smooth strict Calabi–Yau threefolds, and that a general smooth fibre admits an ample Cartier divisor $H$ with

\[
0<H^3\le V.
\tag{2}
\]

Then the central targets $Y$ are **birationally bounded**. Every smooth projective threefold $X$ with $K_X\simeq\mathcal O_X$ birational to any such $Y$ has Hodge numbers in a finite set depending only on $V$.

In particular this applies to every actual projective small transition

\[
X\longrightarrow Y\rightsquigarrow Z_t
\tag{3}
\]

with smooth strict Calabi–Yau source and isolated terminal Gorenstein cDV target. There is a constant $B(V)$ such that

\[
\boxed{h^{1,1}(X),\ h^{2,1}(X)\le B(V).}
\tag{4}
\]

There is no restriction on the Picard rank of $Z_t$, no requirement that $H$ specialize to a nef or movable class, and no bound on $c_2(Z_t)\cdot H$ in the hypothesis. For (3), the total Milnor number, exceptional component count, and nodal span are bounded as well.

Every fixed bounded algebraic family of smooth strict Calabi–Yau endpoints satisfies (2), after choosing relatively ample line bundles on its finitely many defining families. Thus all its immediate predecessors satisfy (4). Merely specifying finitely many Hodge pairs does not supply (2).

## Published degeneration input

[Jiao, *Boundedness of slc degenerations of polarized log Calabi–Yau pairs*, Theorem 1.1, Forum of Mathematics, Sigma 13 (2025), e144](https://doi.org/10.1017/fms.2024.149), applies to a normal total space over a smooth curve with relatively trivial log canonical class, slc central fibre, and a divisor whose general restriction is a polarized log Calabi–Yau pair of fixed dimension, coefficient parameter, and polarization volume. Its conclusion is birational boundedness of each central component, uniformly in those data.

Here use dimension $3$, boundary $0=1\cdot0$, and the generic polarization volume. Definition 4.1 asks for an effective ample integral divisor on the general fibre; a sufficiently small positive multiple added to the zero boundary must remain slc. The discussion after Corollary 1.2 explicitly imposes no positivity on its central specialization. Definition 2.4 uses ordinary birational boundedness by a finite-type projective family, rather than a generically finite domination statement.

The remaining work is to supply that generic divisor, verify the relative canonical hypothesis, and pass from birational boundedness to the Hodge bound.

## Generic divisor without central positivity

First replace $H$ by $m_0H$, where $m_0=1536$. The effective base-point-free theorem used in [rank-one-incoming-small-bound.md](rank-one-incoming-small-bound.md), applied on the smooth fibre, makes $m_0H$ globally generated. It remains ample. Choose an effective member $N_t$; a general one is smooth by Bertini. Its volume belongs to the finite list

\[
v=m_0^3d,\qquad d\in\mathbf Z,\quad 1\le d\le V.
\tag{5}
\]

The divisor need not already be part of the smoothing data. At a smooth fibre the obstruction to deforming $H$ lies in $H^2(Z_t,\mathcal O_{Z_t})=0$, and $H^1(Z_t,\mathcal O_{Z_t})=0$ removes infinitesimal ambiguity. Thus the relative Picard functor is étale near this point. A finite-type étale neighborhood dominates an open subset of the curve and provides the class over a finite extension of its function field. A further finite extension, if needed, gives an actual line bundle. Ampleness is open.

Normalize the base curve in that finite extension and choose a point above $0$. Base change preserves the central fibre $Y$ over $\mathbf C$. After shrinking about that point, the family again has reduced normal Gorenstein fibres, with smooth fibres away from the central point. A nonzero generic section of the extended $m_0H$ gives an effective generic divisor. Its closure in the normal total space is an effective integral Weil divisor $N$ whose restriction to a general fibre is ample Cartier and has volume (5).

This is sufficient for Jiao's theorem: $N$ need not be Cartier or positive on the central fibre. On the smooth generic fibre, $(Z_t,uN_t)$ is klt for sufficiently small positive rational $u$. Consequently $(Z_t,0),N_t$ is a $(3,1,v)$-polarized log Calabi–Yau pair.

## Relative canonical class

After shrinking the curve, (1) is a Gorenstein morphism: it is flat and its central and nearby fibres are Gorenstein. Hence its relative dualizing sheaf $\omega_{\mathcal Y/C}$ is invertible. The total space is normal: the Cohen–Macaulay property gives $S_2$, and the generic fibre and the generic points of the reduced normal central fibre give regularity in codimension one.

Every fibre has trivial canonical line bundle and one-dimensional space of its sections. Cohomology and base change therefore make

\[
\mathcal E=\pi_*\omega_{\mathcal Y/C}
\]

a line bundle. The evaluation homomorphism

\[
\pi^*\mathcal E\longrightarrow\omega_{\mathcal Y/C}
\tag{6}
\]

is an isomorphism on each fibre, since a nonzero section of its trivial canonical bundle is nowhere zero. Nakayama's lemma makes (6) an isomorphism on the total space. Thus

\[
K_{\mathcal Y}\sim_C0.
\tag{7}
\]

These statements are unchanged by the finite curve base change above. Canonical $Y$ is slc, so all hypotheses of Jiao's theorem now hold with $(d,c,v)=(3,1,v)$. Taking the finite union over (5) proves birational boundedness of $Y$ and hence of the sources $X$ in the result.

## Hodge comparison with a birational model

The following elementary extension of the pointwise comparison in [crepant-bounded-family.md](crepant-bounded-family.md) is useful here.

**Lemma.** Let $X$ be a smooth projective threefold with $K_X\simeq\mathcal O_X$, and let $W$ be any smooth projective variety birational to $X$. Then

\[
h^{p,q}(X)\le h^{p,q}(W)\qquad\text{for every }p,q.
\tag{8}
\]

To prove it, transport a nowhere-zero three-form $\omega$ from $X$ to $W$. It is a global regular form on $W$: the rational map from smooth $W$ to proper $X$ is defined at every codimension-one point, so the transported form has no divisorial pole and extends across the remaining codimension-two set. Write

\[
D=\operatorname{div}_W(\omega)\ge0.
\tag{9}
\]

Suppose a prime divisor $E$ on $X$ does not appear as a divisor on $W$. Its centre on $W$ has codimension at least two. Smooth $W$ is terminal, so the order of the same rational form along this valuation is

\[
\operatorname{ord}_E(\omega)
=a(E,W)+\operatorname{ord}_E(D)>0.
\tag{10}
\]

This contradicts the fact that $\omega$ is nowhere zero on $X$. Thus every prime divisor on $X$ appears on $W$.

The birational map consequently identifies open subsets

\[
U\subset X,\qquad U\subset W,
\qquad \operatorname{codim}_X(X\setminus U)\ge2.
\tag{11}
\]

The complement in $W$ may contain divisors. This common-open assertion follows, for example, by taking the normalized graph: an exceptional divisor over $W$ cannot dominate a divisor of $X$, by the preceding valuation argument.

For $k\le3$, support duality gives $H^k_{X\setminus U}(X,\mathbf Q)=0$, since $X\setminus U$ has real dimension at most two. Hence $H^k(X,\mathbf Q)$ injects into $H^k(U,\mathbf Q)$. By [Deligne, *Théorie de Hodge II*, Corollary 3.2.17](https://www.numdam.org/item/PMIHES_1971__40__5_0.pdf), the image of either smooth proper compactification in $H^k(U,\mathbf Q)$ is its lowest-weight piece. Therefore there is a surjection of pure Hodge structures

\[
H^k(W,\mathbf Q)\twoheadrightarrow
W_kH^k(U,\mathbf Q)\simeq H^k(X,\mathbf Q)
\quad(k\le3).
\tag{12}
\]

This proves (8) for $p+q\le3$, and Poincaré duality gives the remaining degrees.

In particular, (8) uses birationality and the trivial canonical bundle of $X$; a crepant morphism $W\to X$ is not required.

## Uniform bound

The bounded projective models supplied by birational boundedness admit smooth projective resolutions in finitely many families after stratifying the finite-type base. One resolves the generic fibres, spreads out over nonempty open subsets, and treats the smaller-dimensional closed complements by Noetherian induction. An explicit reference is [Nicaise, *Relative motives and the theory of pseudo-finite fields*, Definition 5.3 and Proposition 5.4](https://modnet.imj-prg.fr/preprints/papers/archive/46.pdf).

Write these smooth projective models as $W_s$. Their Hodge numbers take finitely many values. Apply (8) to every $X$ birational to a central target to obtain a uniform bound for each Hodge number, hence a finite set of Hodge diamonds. This proves (4).

The same bound can include the endpoints $Z_t$: use the constant degeneration of each polarized $Z_t$ in the class (1)–(2), increasing the finite maximum if necessary. For the small transitions (3), the standard local Euler calculation gives

\[
\sum_p(\mu_p+n_p)=e(X)-e(Z_t),
\tag{13}
\]

where $n_p$ is the number of exceptional irreducible curves over $p$. Both Euler characteristics belong to bounded finite sets by the preceding argument, so (13) bounds $\sum_p\mu_p$, $\sum_pn_p$, and the number and homological span of nodes. If $B(V)$ bounds both independent Hodge numbers of both endpoints, the coarse estimate $\sum_p(\mu_p+n_p)\le4B(V)$ suffices. The accepted local inequality $n_p^2\le\mu_p$ in [cdv-root-milnor-bound.md](cdv-root-milnor-bound.md) then bounds $\sum_pn_p^2$ as well.

## Scope

The main one-step conclusion depends only on bounded generic ample volume. Fixed-class ampleness transport can fail, as shown by the actual nodal construction in [nodal-polarization-transport-failure.md](nodal-polarization-transport-failure.md); this does not obstruct the argument, which uses a generic divisor and permits arbitrary central specialization.

The separate [movable-specialization-nef.md](movable-specialization-nef.md) gives a stronger positivity statement for a specified class when its central movability is known. That hypothesis is unnecessary for the present Hodge bound.

The result gives birational boundedness and Hodge boundedness of all immediate predecessors. It does not assert algebraic boundedness of the original central targets or of every smooth birational model. The additional inputs in [bounded-birational-cy-model.md](bounded-birational-cy-model.md) and [relative-generic-model-replacement.md](relative-generic-model-replacement.md) supply bounded polarized choices up to flops and compatible degenerations. Their combination establishes the backward-iteration theorem in the companion note. The present one-step proof does not depend on those extra arguments.

The displayed theorem is stated for algebraic projective curve smoothings, exactly matching the published degeneration theorem. Extending the formulation to an arbitrary analytic smoothing germ requires an algebraization argument preserving the relevant generic polarization; this is not silently included in the statement.
