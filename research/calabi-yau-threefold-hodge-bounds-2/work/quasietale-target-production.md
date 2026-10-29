# A supplied noncanonical quasi-étale target bounds the source

Date: 2026-10-28. Starting state: 8620a6a. Status: new degree and movable-volume bounds from Jiang's published target theorem and smooth-locus topology, with an actual canonical-cover factorization; pending separate mathematical review. The main Hodge conclusion needs no descended polarization or minimizing-pullback presentation. It does not construct a noncanonical target for every source.

The [ramified-target section bound](ramified-target-section-bound.md) leaves zero divisorial ramification and a noncanonical target outside its Fano argument. Jiang supplies bounded models of these targets in codimension one. Their regular-locus fundamental groups control the entire finite covering degree, after which normalization constructs a uniformly bounded integral movable volume on the original source.

## The source theorem

Let $X$ be a smooth strict projective Calabi–Yau threefold with finite ordinary topological fundamental group. Its Picard number is arbitrary. Suppose there is an actual finite surjective quasi-étale morphism

$$
h:X\longrightarrow S,\qquad e=\deg h,
\tag{1}
$$

where $S$ is normal and noncanonical.

**Theorem.** These sources are birationally bounded and have uniformly bounded Hodge numbers. Their positive integral movable-volume minima, covering degrees $e$, and finite ordinary fundamental-group orders are uniformly bounded. No polarization descent, minimizing-pullback equality, section-codimension bound, or degree bound is an input.

There are absolute, not asserted effective, constants $M_J,N_J$ such that

$$
\boxed{
e\,|\pi_1(X)|\le N_J,\qquad
\mu_{\mathrm{mov}}(X)\le N_JM_J.
}
\tag{2}
$$

If the minimum is attained by an ample Cartier divisor on the original $X$, these original varieties themselves form a bounded family. Without that additional property, the conclusion is birational and Hodge boundedness; actual boundedness of every original small birational model is not inferred.

The earlier minimizing-pullback theorem remains a corollary, and its extra inherited-polarization bound is retained below.

## The precise target input

The external input is Chen Jiang, *A gap theorem for minimal log discrepancies of noncanonical singularities in dimension three*, [Journal of Algebraic Geometry 30 (2021), 759–800](https://doi.org/10.1090/jag/759). We use [arXiv:1904.09642v3, Theorem 1.6, printed p. 4](https://arxiv.org/pdf/1904.09642v3#page=4): noncanonical projective klt threefolds with numerically trivial canonical divisor are bounded modulo flops.

In [§2.4, printed p. 6](https://arxiv.org/pdf/1904.09642v3#page=6), this supplies normal projective $\mathbf Q$-Gorenstein models in a bounded family, isomorphic to the original varieties in codimension one. The selected models remain klt Calabi–Yau by the negativity observation there. Rational connectedness is not a hypothesis of Theorem 1.6.

For (1), the [finite-norm descent](ramified-target-section-bound.md#finite-norm-gives-the-divisor-descent) makes $S$ $\mathbf Q$-factorial because $X$ is smooth. That argument uses no Picard-rank hypothesis. Quasi-étaleness and norm give

$$
K_X=h^*K_S,\qquad K_S\sim_{\mathbf Q}0,
\qquad A_X(w)=e_wA_S(u)
\tag{3}
$$

for every divisorial extension $w/u$. The discrepancy identity makes $S$ klt. Its stated noncanonicity therefore puts it exactly in Jiang's theorem.

Choose the resulting normal projective model and a very ample Cartier divisor on it:

$$
S_b\dashrightarrow S
\quad\text{isomorphic in codimension one},\qquad
\boxed{B^3\le M_J}.
\tag{4}
$$

A relative projective embedding of the bounded family, after finite stratification, gives one uniform $M_J$ from its finitely many fibre Hilbert polynomials. This is an actual selected model with an actual Cartier divisor.

## The regular-locus group is unchanged

**Lemma.** If two normal complex varieties $S$ and $S_b$ are isomorphic in codimension one, then

$$
\boxed{\pi_1(S_{\mathrm{reg}})\simeq\pi_1((S_b)_{\mathrm{reg}}).}
\tag{5}
$$

These are ordinary topological fundamental groups, with compatible basepoints.

Choose isomorphic open sets $U\subset S$ and $U_b\subset S_b$ whose complements have complex codimension at least two. Smoothness is intrinsic on these isomorphic opens, so their regular parts give one common smooth open $U^\circ$. Its complement in either regular locus still has complex codimension at least two.

Removing a closed complex algebraic subset of codimension at least two from a smooth complex variety preserves its fundamental group. Choose a Whitney stratification of that subset. Loops and homotopies of loops can be perturbed, relatively to their prescribed boundaries, away from strata of real codimension at least four: their parameter spaces have real dimensions one and two. This proves both surjectivity and injectivity. Applying the argument to both inclusions of $U^\circ$ proves (5).

This lemma concerns regular loci. It does not identify the fundamental groups of the whole singular spaces.

## Bounded models give a finite list of groups

The bounded projective family containing the selected $S_b$ has finitely many topological types of pairs

$$
(S_b,\operatorname{Sing}S_b).
$$

Here the singular subset must be retained. First stratify the base so that the relevant family is flat and the selected normal fibres lie in normal-fibre loci. The relative nonsmooth locus is then a closed algebraic subset restricting to each fibre's singular locus. Apply projective topological triviality simultaneously to the family and this subset. The required compatible statement is [Parusiński–Păunescu, Theorem 9.3, printed p. 36](https://math.univ-cotedazur.fr/~parus/publis/PPs.pdf#page=36). Each of the finitely many algebraic strata has finitely many connected components.

Consequently the regular loci have fundamental groups in a finite list

$$
G_1,\ldots,G_s.
\tag{6}
$$

Some groups in this list may be infinite. Let $N_J\ge1$ bound the orders of the **finite** groups in the list. No finiteness assertion for every member of the bounding family is needed.

Now put

$$
S^\circ=S_{\mathrm{reg}},\qquad X^\circ=h^{-1}(S^\circ).
$$

Purity makes $X^\circ\to S^\circ$ a finite étale cover of degree $e$. The complement of $X^\circ$ in smooth $X$ has complex codimension at least two, since $h$ is finite and $S$ is normal. Thus

$$
\pi_1(X^\circ)\simeq\pi_1(X).
\tag{7}
$$

The covering-space index formula, with no Galois hypothesis, gives

$$
\boxed{
|\pi_1(S_{\mathrm{reg}})|
=e\,|\pi_1(X)|.
}
\tag{8}
$$

The right side is finite by the source hypothesis. Through (5), its group is therefore one of the finite groups in (6), and

$$
\boxed{e\,|\pi_1(X)|\le N_J.}
\tag{9}
$$

This bounds the **whole** degree before choosing a source polarization. It is the step that removes the minimizing-pullback hypothesis from the Hodge theorem.

## Normalization produces a bounded movable source class

Normalize $S_b$ in the original field $\mathbf C(X)$:

$$
h_b:X_b\longrightarrow S_b,\qquad \deg h_b=e.
\tag{10}
$$

Over the common codimension-one open in (4), this normalization agrees with the original normal finite cover $X\to S$. Complements upstairs still have codimension at least two, because the maps are finite. Hence

$$
X_b\dashrightarrow X
\quad\text{is an isomorphism in codimension one}.
\tag{11}
$$

The new finite map is quasi-étale: every prime divisor lies over a prime represented in the common open, where the original cover has no ramification. Since $S_b$ is klt, so is $X_b$. The rational volume form inherited from $X$ has order zero at every prime of $X_b$, making $K_{X_b}\sim0$ Cartier. Thus $X_b$ is canonical Gorenstein.

The actual line bundle $L_b=h_b^*B$ is ample Cartier, with

$$
\boxed{L_b^3=eB^3\le N_JM_J.}
\tag{12}
$$

Transfer a divisor representing it to its strict transform $L_X$ on smooth $X$. It is integral Cartier. The prime-divisor section test on the normal models gives equality of the complete graded section rings,

$$
\boxed{
H^0(X,mL_X)=H^0(X_b,mL_b)
\quad(m\ge0),
}
\tag{13}
$$

inside the same rational-function field, after compatible trivializations.

Sufficiently divisible multiples of $L_b$ are free. Hence $L_X$ has no stable fixed prime, is big and movable, and

$$
\boxed{
\operatorname{vol}_X(L_X)=eB^3\le N_JM_J,\qquad
\mu_{\mathrm{mov}}(X)\le N_JM_J.
}
\tag{14}
$$

This constructs the integral source divisor; it does not merely compare an intersection number on a different field.

The inherited smooth-flop statement makes $L_X$ nef and big on a smooth projective flop model. Its complete section ring gives a crepant morphism to the actual canonical ample model $X_b$. The [bounded movable-volume consequence](../../calabi-yau-threefold-hodge-bounds/work/movable-volume-saturation.md#uniform-birational-bound), together with the standing smooth birational Calabi–Yau Hodge comparison, gives birational boundedness and uniform Hodge numbers. This proves the main theorem.

If an ample Cartier $H$ on the original $X$ attains this minimum, then

$$
H^3=\mu_{\mathrm{mov}}(X)\le N_JM_J.
\tag{15}
$$

The same ample-Cartier boundedness input used in [the earlier source transfer](common-quotient-production.md#bounded-target-volume-bounds-the-degree-as-well) then bounds those original varieties. The existence of an ample minimizer on every original small model is not asserted.

## The inherited-polarization corollary

Suppose, additionally, that the actual ample minimum descends under (1),

$$
H=h^*A,\qquad A\text{ ample Cartier}.
$$

The preceding constructed divisor retains the exact comparison

$$
eA^3=H^3\le\operatorname{vol}_X(L_X)=eB^3.
$$

Therefore

$$
\boxed{A^3\le B^3\le M_J.}
\tag{16}
$$

This preserves the original minimum-cancellation theorem. No minimum is assigned to $S_b$ or to a resolution. The stronger main result no longer requires this extra presentation.

## The canonical cover remains inside the source field

The actual index-cover factorization is also retained. Let $\ell$ be the exact torsion order of $K_S$. Choose a rational three-form $\theta$ defining $K_S$, fix a nowhere-zero $\Omega_X$, and write

$$
h^*\theta=g\Omega_X,\qquad g\in\mathbf C(X)^*.
$$

Choose $\phi\in\mathbf C(S)^*$ with $\operatorname{div}_S(\phi)=\ell K_S$. Quasi-étaleness gives $\operatorname{div}_X(g)=h^*K_S$, so the rational function $h^*\phi/g^\ell$ has zero divisor. It is a constant $c\in\mathbf C^*$ by projectivity. Choosing $\alpha^\ell=c$ yields

$$
\boxed{h^*\phi=(\alpha g)^\ell.}
\tag{17}
$$

Thus the canonical-cover field $\mathbf C(S)(t)$, with $t^\ell=\phi$, embeds in $\mathbf C(X)$ by $t\mapsto\alpha g$. Exactness of $\ell$ makes this extension have degree $\ell$: a smaller Kummer degree would make $\phi$ a $p$th power for a prime $p\mid\ell$ and make $(\ell/p)K_S$ principal.

Normalizing gives an actual finite factorization

$$
\boxed{
X\xrightarrow{p}T\xrightarrow{\pi}S,\qquad
\deg\pi=\ell,\qquad \ell\mid e,\qquad \ell\le N_J.
}
\tag{18}
$$

The index cover is a root of a unit at each codimension-one point of $S$. Both maps in (18) are quasi-étale, using multiplication of ramification indices in the discrete-valuation-ring tower. The form

$$
\Omega_T=\frac{\pi^*\theta}{t},
\qquad p^*\Omega_T=\alpha^{-1}\Omega_X
\tag{19}
$$

has zero divisor. Hence $T$ is projective canonical Gorenstein with $K_T\sim0$, by klt discrepancy comparison and integrality of its discrepancies.

If the additional Cartier presentation of the preceding section is supplied, it retains

$$
A_T=\pi^*A,\qquad H=p^*A_T,\qquad
\boxed{A_T^3=\ell A^3\le N_JM_J.}
\tag{20}
$$

No Galois assumption on the original cover is used. The canonical-cover degree is already bounded by the whole-degree argument; an additional global-index theorem is unnecessary for this strengthened proof.

## Effect on the common-frame problem

Every supplied finite quasi-étale map from the stated smooth finite-$\pi_1$ source to a normal noncanonical target is now in a uniformly Hodge-bounded sector. This includes the noncanonical uniruled image left outside the [ramified section theorem](ramified-target-section-bound.md#the-quasi-étale-noncanonical-remainder), independently of component dimension, section codimension, degree, or descent of the chosen source minimum.

The previous explicit ramified estimates, including the conditional value $w\le450$, keep their original scopes. The new constants are existential. No Fano-cover argument is applied to zero ramification.

Finite ordinary fundamental group is used in (8)–(9). The already bounded infinite-fundamental-group Hodge alternative in the standing reduction remains separate; this proof gives no uniform covering-degree or movable-volume bound for that alternative.

The existence requirement also remains: the source must admit the actual finite quasi-étale morphism (1) with noncanonical target. The common-frame coefficient test need not produce a proper component, and a rational map with uncontrolled extraction is not substituted for (1). Producing a useful target in the remaining birational or primitive-frame case remains open.
