# Backward bound for small-transition ancestors

Research date: 2026-10-16. Status: new synthesis, pending independent mathematical review. The theorem combines bounded choices of flop models, compatible replacement of a generic smoothing fibre, Jiao's degeneration theorem, and the positive $h^{2,1}$ cost of a nontrivial small transition.

## Result

Let $\mathscr F$ be a fixed bounded algebraic collection of smooth projective strict Calabi–Yau threefolds over $\mathbf C$. Its **birational saturation** consists of all smooth projective strict Calabi–Yau threefolds birational to a member of $\mathscr F$.

Consider all finite chains of actual nontrivial projective small transitions

\[
X_j\longrightarrow Y_j\rightsquigarrow Z_j,
\qquad 0\le j<m,
\tag{1}
\]

subject to the following conditions.

* Each smoothing is a flat projective algebraic family over a smooth pointed complex curve, with central fibre $Y_j$ and smooth strict Calabi–Yau fibres away from the central point. The named endpoint $Z_j$ is an actual smooth fibre of that family.
* Each $Y_j$ is normal with isolated terminal Gorenstein cDV singularities, and $X_j\to Y_j$ is a projective small crepant resolution with smooth strict Calabi–Yau source.
* For $j<m-1$, the next source $X_{j+1}$ is birational to $Z_j$; equivalently, finitely many projective Calabi–Yau flops may intervene.
* The terminal endpoint $Z_{m-1}$ belongs to the birational saturation of $\mathscr F$.

Then the collection of **all** smooth vertices of all such chains is birationally bounded. Their Hodge diamonds therefore belong to a finite set. In particular, there are constants $R,H$ depending only on $\mathscr F$ such that

\[
\boxed{h^{1,1}(X_0)\le R,\qquad h^{2,1}(X_0)\le H.}
\tag{2}
\]

One can take

\[
H=\max_{Z\in\mathscr F}h^{2,1}(Z).
\tag{3}
\]

The total chain length, cumulative exceptional rank, Milnor sum, and number of nodes are bounded. The constants are existential; no effective numerical evaluation is supplied.

The hypotheses allow an arbitrary number of flops and any Picard rank at intermediate stages. They require actual smooth endpoint fibres and actual smoothings. An independent jump to a different member of an entire smooth deformation class between stages is not included.

## Bounded choice of a generic model

The first input is [bounded-birational-cy-model.md](bounded-birational-cy-model.md): for any birationally bounded collection $\mathscr C$ of smooth strict Calabi–Yau threefolds, there are finitely many smooth projective families of flop representatives with relatively very ample line bundles. Consequently there is a finite set of very ample Hilbert polynomials, and a number $V_{\mathscr C}$, such that every $Z\in\mathscr C$ has a smooth flop model $Z^+$ carrying a very ample $A^+$ with

\[
(A^+)^3\le V_{\mathscr C}.
\tag{4}
\]

The underlying family MMP is Kollár–Mori, *Classification of three-dimensional flips*, Proposition 12.4.2, whose statement is reproduced in [Lin, Theorem 3.1](https://arxiv.org/pdf/math/0011242#page=10). Smoothness of the required representatives follows from [Kollár, *Flops*, Theorem 4.9 and Corollary 4.11](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/935429C246CD9BA763F639D42166A39D/S0027763000001240a.pdf/div-class-title-flops-div.pdf). These inputs apply to birational boundedness, rather than to the weaker assertion of bounded Hodge numbers.

There is a distinction between the named endpoint fibre and the general fibre of its particular smoothing. Let $Z=\mathcal Y_{t_1}$ be the named smooth fibre and choose $Z^+$ and $A^+$ as above. A finite flop chain from $Z$ to $Z^+$ extends over the full local deformation spaces, by [Lutz, Lemma 3.4 and the proof of Proposition 5.4](https://arxiv.org/pdf/2410.05949), using Kollár–Mori's simultaneous-flop theorem. The line bundle $A^+$ extends because $H^2(Z^+,\mathcal O_{Z^+})=0$, and remains ample on a sufficiently small neighborhood. Its Hilbert polynomial and cube stay constant.

Restrict this local simultaneous family to the original smoothing curve near $t_1$. It supplies, on a nonempty analytic open part of that algebraic curve, smooth birational models with the same bounded polarization polynomial. To pass to the generic fibre algebraically, parameterize embedded targets and birational graphs in relative Hilbert schemes. The analytic family lies, after flattening and restricting, in a finite-type stratum whose image contains an analytic open subset of the curve. Its algebraic closure dominates the curve. A closed point of its generic fibre is defined over a finite function-field extension, yielding a generic polarized birational model after a finite curve base change.

Thus the geometric generic fibre of the original smoothing has a smooth flop model with an ample Cartier polarization of volume in the same finite list as (4). The finite cover may be ramified over the singular fibre; its central fibre is still the original reduced variety over $\mathbf C$.

This argument uses only a neighborhood of the chosen smooth fibre. It neither claims that every fibre has the same birational model nor assumes that the entire smooth deformation class is bounded.

## Compatible degeneration replacement

The second input is [relative-generic-model-replacement.md](relative-generic-model-replacement.md). It applies to a projective curve smoothing with terminal Gorenstein central fibre and to a chosen ample polarization on a smooth generic flop model. After a finite base change, it constructs a projective family

\[
\mathcal Y^+\longrightarrow C
\tag{5}
\]

whose generic fibre is that chosen model, whose central fibre $Y^+$ is irreducible normal Gorenstein canonical and birational to $Y$, and whose canonical class is relatively trivial.

Here is the mechanism relevant to boundedness. Close a general effective divisor in the chosen generic ample system, take its strict transform on the original family, and make a projective small $\mathbf Q$-factorialization. Its divisor $D$ is big and movable over the curve. Horizontal fixed divisors are excluded by generic movability, and the sole vertical prime divisor is the central fibre, which a chosen representative avoids.

Run the relative $(K+\epsilon D)$ MMP with a sufficiently small positive rational $\epsilon$. The pair is klt and the boundary is relatively big, so [BCHM, Theorem 1.2 and Corollaries 1.4.2–1.4.3](https://arxiv.org/pdf/math/0610203) provide the required finite program and good model. Every divisorial negative contraction would force a fixed component of $D$, so the program is small on the total space. Since $K\sim_C0$, its steps are crepant for the canonical divisor. The central Cartier divisor remains the divisor of a base parameter, and the pair consisting of the total space and central fibre remains plt.

In the smooth generic flop case used here, stop at the good minimal model. Its generic semiample morphism to the prescribed $Z^+_\eta$ is small, because both generic models have the same prime divisors, and is therefore an isomorphism onto the $\mathbf Q$-factorial target. Thus the good minimal model itself is the family (5), with the prescribed generic fibre.

Its central fibre remains birational to $Y$; it is normal by plt adjunction, and its canonical divisor is Cartier and trivial. Klt plus Gorenstein makes it canonical. It is therefore an admissible central fibre for Jiao's theorem, even if central divisors have been contracted during modifications that are small on the four-dimensional total space. The central singularities need not remain isolated or terminal.

No uniform bound on the number of MMP steps or on the Cartier multiples used on the total space is needed. The uniform input for the next theorem is the original generic polarization volume (4).

## Predecessor preserves birational boundedness

For a collection $\mathscr C$ of smooth strict Calabi–Yau threefolds, let $\operatorname{Pre}(\mathscr C)$ consist of sources of transitions as in (1) having at least one named smooth endpoint fibre in $\mathscr C$.

**Proposition.** If $\mathscr C$ is birationally bounded, then $\operatorname{Pre}(\mathscr C)$ is birationally bounded.

Indeed, choose bounded polarized flop representatives by (4), pass from the named endpoint to the generic fibre as above, and use (5) to replace its degeneration. The new generic polarization volumes belong to a finite set, the new central fibre is slc, and the total canonical class is relatively trivial. [Jiao, Theorem 1.1](https://doi.org/10.1017/fms.2024.149) therefore places all new central fibres $Y^+$ in a birationally bounded collection.

Every original predecessor $X$ is birational to $Y$, hence to $Y^+$. It follows directly that all such $X$ form a birationally bounded collection. This proves the proposition. The full one-step application and the Hodge comparison for arbitrary bounded birational models are recorded in [higher-rank-incoming-small-bound.md](higher-rank-incoming-small-bound.md).

Birational saturation also preserves birational boundedness, because it does not change the set of birational classes. Finite union preserves it as well.

## Finite backward iteration

Let $\operatorname{Bir}$ denote saturation by smooth projective strict Calabi–Yau models in the same birational classes. Starting with

\[
\mathscr C_0=\operatorname{Bir}(\mathscr F),
\]

define recursively

\[
\mathscr C_{k+1}
=\operatorname{Bir}\bigl(\mathscr C_k\cup\operatorname{Pre}(\mathscr C_k)\bigr).
\tag{6}
\]

The proposition proves by induction that every $\mathscr C_k$ is birationally bounded. This gives a bound at every prescribed finite backward depth; it does not require a finite number of contraction faces or flop chambers.

For every nontrivial small transition between smooth strict Calabi–Yau threefolds, the accepted result in [cdv-small-transition-loss.md](cdv-small-transition-loss.md) gives

\[
g_j=h^{2,1}(Z_j)-h^{2,1}(X_j)\ge1.
\tag{7}
\]

Birational smooth Calabi–Yau threefolds are connected by flops and have the same Hodge numbers. Consequently, for a chain (1) ending in $Z_{m-1}$,

\[
m\le\sum_{j=0}^{m-1}g_j
=h^{2,1}(Z_{m-1})-h^{2,1}(X_0)
\le H.
\tag{8}
\]

Every smooth vertex of every allowed chain therefore belongs to the single birationally bounded collection $\mathscr C_H$. The Hodge comparison lemma in the one-step note bounds the Hodge diamond of every smooth $K$-trivial model birational to a bounded smooth resolution: its nowhere-zero top form prevents the extraction of a new divisor, giving a common open subset and a surjection of pure Hodge structures in degrees at most three. Poincaré duality handles the remaining degrees.

Thus all Hodge diamonds in $\mathscr C_H$ belong to a finite set. Taking $R$ to bound their Picard numbers proves (2); inequality (8) gives the sharper fixed value (3) for all ancestors' $h^{2,1}$.

## Cumulative local budget

Let $n_{j,p}$ and $\mu_{j,p}$ denote the exceptional component count and Milnor number at a singularity of $Y_j$. The Euler formula and birational invariance of the smooth Hodge numbers telescope:

\[
\sum_{j,p}(n_{j,p}+\mu_{j,p})
=e(X_0)-e(Z_{m-1})
\le2(R+H-1).
\tag{9}
\]

The last inequality uses $h^{1,1}(Z_{m-1})\ge1$ and $h^{2,1}(X_0)\ge0$. In particular, cumulative node count is at most $R+H-1$, since each node contributes two to the left side. The cumulative exceptional rank is

\[
\sum_j\bigl(\rho(X_j)-\rho(Z_j)\bigr)
=\rho(X_0)-\rho(Z_{m-1})\le R-1.
\tag{10}
\]

The local inequality $n_{j,p}^2\le\mu_{j,p}$ from [cdv-root-milnor-bound.md](cdv-root-milnor-bound.md) also gives

\[
\sum_{j,p}n_{j,p}^2\le2(R+H-1).
\tag{11}
\]

These sums refer to the actual original transitions. The auxiliary MMP replacements used in proving boundedness are not substituted into their local topological formulas.

## Fibered endpoint

There is an unconditional geometric endpoint collection to which the theorem applies. [Engel–Filipazzi–Greer–Mauri–Svaldi, *Boundedness of some fibered $K$-trivial varieties*, Corollary 1.2, proved as Corollary 8.3](https://arxiv.org/html/2507.00973#S8), proves boundedness of Calabi–Yau threefolds admitting a fibration. This is the previously accepted literature input in [geometric-reduction.md](geometric-reduction.md).

Take $\mathscr F$ to be all smooth projective strict Calabi–Yau threefolds possessing a proper surjective morphism with connected fibres to a normal projective base of dimension one or two. The cited theorem includes genus-one, K3-surface, and abelian-surface fibrations, with no section or chosen polarization required.

It follows that **all ancestors of fibered endpoints through the actual small-transition chains (1), allowing arbitrary intervening flops, are birationally bounded and have uniformly bounded Hodge numbers**. The same holds when the terminal endpoint is only birational to a fibered threefold. This is a single bound over the whole fibered endpoint collection, rather than a separate bound for each fibration type or chosen family.

This corollary does not replace the endpoint condition by membership in the larger class $\mathcal F^*$ from the geometric-reduction note, which also permits arbitrary smooth deformation. That enlargement requires the additional deformation-closure argument specified below.

## Reachability and limitation

This proves a bound for the entire backward small-transition closure of a bounded smooth endpoint collection, with arbitrary intervening projective flops. Equivalently, any collection of smooth strict Calabi–Yau threefolds for which every member reaches the stated terminal birational saturation by an allowed chain is birationally bounded and has bounded Hodge numbers.

It does not prove such reachability for all Calabi–Yau threefolds, nor provide a bounded terminal catalogue for the unrestricted problem. The endpoint assumption is bounded algebraic models, not merely finitely many endpoint Hodge pairs.

Unrestricted independent smooth deformation between stages is a separate enlargement: birational boundedness of a collection is not, by the arguments here, proved to imply birational boundedness of its entire smooth deformation saturation. Similarly, arbitrary analytic smoothing germs require the corresponding algebraization step. These enlargements are not included in the theorem above.

## Saturated extension

The twenty-eighth-batch [deformation-saturated backward theorem](deformation-saturated-backward-bound.md) supplies both enlargements left open by the proof above: arbitrary independent smooth deformations and actual projective analytic disc smoothings. It includes endpoints in the full fibered saturation. The [divisorial extension](divisorial-backward-depth.md) additionally admits its stated positive-cost steps and absorbs every smooth elliptic-scroll arrow. The preceding proof and its original scope are retained; universal reachability and a bounded terminal catalogue remain open. These extensions are new deductions pending separate review.
