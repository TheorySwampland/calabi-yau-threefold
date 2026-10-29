# Production of one birationally primitive endpoint

Date: 2026-10-28. Status: application of Gross's conditional production theorem with its fourfold MMP hypotheses now supplied; the resulting use in this research awaits separate mathematical review. This produces an actual endpoint and one degeneration from a birational source model. It does not bound the endpoint.

## Result

Let $X$ be a smooth connected projective strict Calabi–Yau threefold over $\mathbf C$.

**Theorem.** There exist a smooth projective Calabi–Yau threefold $X^{\mathrm m}$ obtained from $X$ by flops, a projective normal Gorenstein canonical Calabi–Yau threefold $Y$, a crepant birational morphism

$$
g:X^{\mathrm m}\longrightarrow Y,
\tag{1}
$$

and one projective analytic smoothing over a disc germ

$$
\pi:\mathcal Y\longrightarrow (\Delta,0),
\qquad \mathcal Y_0\simeq Y,
\tag{2}
$$

whose general fibre $B$ is smooth and birationally primitive.

There is also a flat projective **algebraic** curve-germ family with the same central fibre $Y$ and smooth general fibre $B_{\mathrm{alg}}$ smoothly deformation equivalent to $B$. Consequently,

$$
\mu(B_{\mathrm{alg}})=\mu(B).
\tag{3}
$$

For this algebraic replacement, no assertion that $B_{\mathrm{alg}}$ itself is birationally primitive is needed. The endpoint deformation class, and hence the minimum used in the volume comparison, is retained.

Here a smooth Calabi–Yau is primitive if it has no birational contraction to a variety admitting a smoothing to a different smooth deformation class. It is birationally primitive if every minimal model is primitive. The adjective concerns all birational minimal models, not just the chosen nef chamber.

The central fibre in (2) may have positive-dimensional singular locus. The morphism (1) need not be small, and it need not exist from the original marked model $X$. These are permitted features of the produced degeneration.

If $X$ is already birationally primitive, a constant family suffices. Otherwise the theorem supplies a nontrivial reduction to some birationally primitive endpoint. It does not prescribe which endpoint is obtained.

## Primary theorem and modern hypothesis

The [entry](../ENTRY.md) and [active continuation](continuation.md) were read fully for this continuation beyond `f2a94a1`. The accepted transition comparison and integral-Weil extraction are used as baseline; their proofs are not re-audited here.

The production statement is [Gross, *Primitive Calabi–Yau threefolds*, arXiv:alg-geom/9512002v1, Theorem 3.4, §3](https://arxiv.org/pdf/alg-geom/9512002#page=23). Gross assumes the existence of $\mathbf Q$-factorializations and flops for terminal fourfolds. Under that assumption, his theorem produces a minimal model of the source that is a crepant terminal resolution of the central fibre of one family with smooth birationally primitive general fibre. Definitions 0.2 and 2.4 give the meanings of primitive and birationally primitive.

The stated MMP assumptions are now available:

* [BCHM, *Existence of minimal models for varieties of log general type*, Corollary 1.4.3](https://arxiv.org/pdf/math/0610203) gives projective small $\mathbf Q$-factorialization of a terminal variety. Terminality is preserved by this crepant small modification.
* BCHM, Theorem 1.2 and Corollaries 1.4.1–1.4.2, supplies the required flips and directed relative minimal models. The divisors used to transport a further birational contraction in Gross's proof are relatively big: on the general fibre they are pullbacks of ample divisors under birational contractions. Thus a small effective boundary and MMP with scaling supply the terminating nef-model construction actually needed in that proof.
* For Gross's analytic disc formulation, [Fujino, *Minimal model program for projective morphisms between complex analytic spaces*, Theorems 1.7, 1.14 and 1.24](https://arxiv.org/pdf/2201.11315) gives the corresponding directed MMP, flips and small $\mathbf Q$-factorializations. A sufficiently small closed disc is a Stein compact set satisfying the stated noetherian condition. The theorem permits the repeated shrinkings around that compact set required by the argument. Thus the analytic category is covered before the algebraic replacement below is made.
* [Kawamata, *Flops connect minimal models*, Theorem 1](https://arxiv.org/pdf/0704.1013), together with [Kollár, *Flops*, Theorem 2.4](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/935429C246CD9BA763F639D42166A39D/S0027763000001240a.pdf/div-class-title-flops-div.pdf), makes the source minimal model smooth: it is connected to the smooth $X$ by threefold flops, which preserve smoothness.

This discharges the hypotheses in Gross's theorem. No boundedness conjecture for primitive Calabi–Yaus is used to obtain (1)–(2).

## What the construction produces

Gross's proof proceeds by induction on the source Picard number and chooses general intermediate fibres. At a nonprimitive stage, a birational contraction is followed by an actual smoothing. If the general smooth fibre still has a further reduction, its next contracting polarization is brought back over the preceding family after finite base change, $\mathbf Q$-factorialization and relative flops. The resulting relatively semiample divisor contracts that family. The next smoothing component is then incorporated into a deformation of the new central fibre. Iterating this construction produces the single family (2).

The conclusion is stronger than merely listing a finite sequence of arrows: the original birational class occurs as a crepant resolution of the central fibre of one actual projective degeneration. The induction does not supply a uniform bound for the source Picard number or a bounded list of endpoints.

For the deformation-theoretic merging in this argument, one works in actual polarized deformation families. Ample bundles extend after the indicated base changes, and sufficiently high multiples place the families in a Hilbert scheme. When the contracted general fibres lie on a chosen smoothing component, their limit lies on its closure; a curve through the limit and the smooth open part gives the combined smoothing. This describes the compatible-family operation used in the construction. It is not a claim that an arbitrary sequence of special representatives chooses one common smoothing component.

## Algebraic representative with the same endpoint type

Choose a relatively ample line bundle on Gross's projective analytic family (2). A sufficiently high power gives a relative embedding into a fixed $\mathbf P^N\times\Delta$ and a holomorphic classifying map to the finite-type Hilbert scheme for its fixed Hilbert polynomial. The irreducible analytic disc image is contained in one irreducible algebraic Hilbert component $H$, and $H$ contains both the central point $[Y]$ and a chosen smooth birationally primitive fibre point $[B]$.

Choose an irreducible algebraic curve in $H$ through $[Y]$ and $[B]$, not contained in the locus of singular fibres. Such a curve is obtained by sufficiently ample complete intersections through the two points; if $H$ is already a curve, use $H$ itself. Normalize the curve and pull back the Hilbert universal family. This is a flat projective algebraic family. Choose a preimage $0$ of $[Y]$; its fibre is still exactly $Y$.

The smooth-fibre locus in the normalized curve is a nonempty Zariski open subset, hence connected. It contains a preimage of $[B]$ and the general fibres sufficiently close to $0$. Restriction to this open subset is a smooth projective family. Thus its general fibre $B_{\mathrm{alg}}$ is smoothly deformation equivalent to the actual primitive $B$ obtained by Gross. In the constant case use the constant algebraic family instead.

Equation (3) follows from [the accepted joint-spectrum theorem](transition-cone-specialization.md), which also preserves the full second-Chern spectrum on nef models. This argument does not assume that the primitive locus is Zariski open or that primitiveness is invariant under smooth deformation. It retains exactly the endpoint deformation type needed to apply the algebraic canonical-degeneration comparison with $\mu(B)$.

## Finite base change and divisor extension

The base changes in the production have no claimed uniform degree. Their role is to make the necessary divisor classes single-valued, not to bound the base curve's complexity.

On the punctured base of a smoothing of strict Calabi–Yau threefolds, $H^2$ has Hodge type $(1,1)$. A relative ample class is monodromy invariant. Its cup-product pairing is negative definite on primitive degree-two cohomology, so the induced integral monodromy group is finite. A finite base change kills it. Equivalently, this is the finite Picard-monodromy step in Gross's Proposition 3.2. A selected geometric generic line bundle and the finite amount of birational data can be defined after a further finite base extension if necessary.

The resulting generic divisor is extended by taking its Weil closure on the total space. It becomes $\mathbf Q$-Cartier after total-space $\mathbf Q$-factorialization. This construction does not require an isomorphism

$$
\operatorname{Pic}(Y)\simeq\operatorname{Pic}(B),
$$

which would be unjustified for a general canonical central fibre. Nor does it give a uniform Cartier multiple. Gross's Proposition 3.1 expresses the relevant comparison only after tensoring with $\mathbf Q$ and under his specified family condition. The modern integral-Weil extraction avoids needing to bound the resulting Cartier index when comparing volumes.

## Normal canonical central fibre

The normal canonical central-fibre condition is retained in the production, rather than supplied only after choosing an endpoint.

A projective one-parameter smoothing with normal Gorenstein canonical central fibre has a Gorenstein total space near that fibre. After shrinking, its relative canonical bundle is trivial. Inversion of adjunction makes the pair consisting of the total space and the central fibre plt. The total space is terminal: a valuation centred in the central fibre has discrepancy equal to its pair discrepancy plus its positive integral order on the base parameter; the total canonical divisor is Cartier, so the discrepancy is positive. Away from that fibre the family is smooth.

Finite base change preserves the central fibre itself. Normality follows from flatness and geometrically normal fibres; the same adjunction argument applies to the new total space. A small $\mathbf Q$-factorialization and a relative flop are crepant for the pair, since the central fibre is the divisor of the base parameter. Its strict transform remains an irreducible reduced normal canonical Cartier fibre. Smoothness of fourfold flops is not required.

When the relatively nef-big divisor is contracted, its central restriction gives the crepant ample contraction of that canonical threefold. Relative vanishing for sufficiently divisible positive multiples gives base change for the section ring. Consequently the central fibre of the contracted projective family is the corresponding normal canonical ample model. These are the central models to which the next smoothing component is attached in Gross's construction.

Thus (2), and its algebraic representative with the same central fibre, are actual degenerations with the kind of central fibre needed by the general canonical-degeneration comparison. They are not merely a chain of birational correspondences between unrelated fibres.

## Prescribed chain versus produced endpoint

The theorem guarantees some endpoint $B$ for each source $X$. It is safe to use its single produced family without multiplying a transition constant at each induction step.

It is not asserted here that every preassigned endpoint reached by an arbitrary zigzag of smooth deformations, flops and contractions occurs in a degeneration with central fibre birational to the original source. In particular, a contraction available only on a special smooth representative may select a smoothing component of a canonical target which is not followed by nearby contracted fibres. Smooth deformation equivalence by itself does not supply that compatibility.

A specified chain can be merged by the family operation described above when its next contractions and smoothing components are supplied compatibly over general intermediate fibres. Without that data, this note invokes Gross's endpoint-existence theorem rather than claiming compression to the preassigned endpoint. This distinction does not weaken the universal existence of (1)–(2).

## Remaining endpoint problem

The companion general canonical-degeneration comparison can now be applied once to the algebraic representative of (2), using (3) to retain the produced primitive endpoint's minimum. No uniform bound for the number of intermediate contractions or for the degrees of the auxiliary base changes is required for that one application.

What remains is boundedness of the endpoint's minimum volume, or another bounded geometric presentation of the birationally primitive class. That class has not been reduced to Picard number one, and every Picard-number-one Calabi–Yau is already primitive. The theorem supplies a global reduction and an actual endpoint, but does not resolve this residual boundedness problem or prove the unrestricted Hodge bound.
