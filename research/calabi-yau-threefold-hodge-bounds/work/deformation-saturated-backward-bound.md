# Backward small-transition bound with deformation saturation

Research date: 2026-10-16. Status: new synthesis, pending independent mathematical review. This note extends [backward-small-transition-bound.md](backward-small-transition-bound.md) in two directions: arbitrary independent smooth deformation may occur between transitions, and the actual smoothings may be projective analytic disc families. The main additional assertion is that deformation and birational saturation preserve birational boundedness for smooth strict projective Calabi–Yau threefolds.

## Result

All smooth threefolds below are connected complex projective varieties with trivial canonical bundle and $H^1(\mathcal O)=H^2(\mathcal O)=0$. For a collection $\mathscr C$ of such threefolds, write $\operatorname{Sat}(\mathscr C)$ for its closure under arbitrary finite sequences of the following two operations:

* replacing a variety by a smooth projective Calabi–Yau threefold birational to it;
* replacing a variety by another member of its entire smooth projective deformation class.

The number of these operations is unrestricted. Deformation equivalence may itself be witnessed by an arbitrary finite chain of connected smooth projective families. Connected smooth proper analytic families of the same projective Calabi–Yau threefolds give the same closure: near each fibre, an ample line bundle extends and stays ample because $H^2(\mathcal O)=0$, so their deformation paths are covered by local projective families.

**Saturation theorem.** If $\mathscr C$ is birationally bounded, then $\operatorname{Sat}(\mathscr C)$ is birationally bounded.

Now let $\mathscr F$ be a fixed bounded collection of smooth strict projective Calabi–Yau threefolds. Consider all finite chains of actual nontrivial projective small transitions

\[
X_j\longrightarrow Y_j\rightsquigarrow Z_j,
\qquad 0\le j<m,
\tag{1}
\]

with the following conditions.

* Each $Y_j$ is normal with isolated terminal Gorenstein cDV singularities, and $X_j\to Y_j$ is a projective small crepant resolution with smooth source.
* Each smoothing is a flat projective complex analytic family over a connected disc, with central fibre $Y_j$ and smooth Calabi–Yau fibres away from its centre. The named $Z_j$ is an actual smooth fibre. Relative projectivity is assumed.
* Between successive transitions, $X_{j+1}\in\operatorname{Sat}(\{Z_j\})$; arbitrary finite independent deformation and flop sequences may intervene.
* The terminal endpoint belongs to $\operatorname{Sat}(\mathscr F)$.

**Backward theorem.** Every smooth vertex of every such chain, including all intermediate deformation and flop models, belongs to one birationally bounded collection. Consequently their Hodge diamonds form a finite set. There are constants $R,H$ depending only on $\mathscr F$ such that every such vertex $X$ satisfies

\[
\boxed{h^{1,1}(X)\le R,\qquad h^{2,1}(X)\le H,}
\qquad
H=\max_{F\in\mathscr F}h^{2,1}(F).
\tag{2}
\]

Every chain has at most $H$ nontrivial small transitions. No bound on the number of intervening deformation or flop operations is required.

## Direct movable-volume proof of saturation

[movable-volume-saturation.md](movable-volume-saturation.md) gives a direct proof of the saturation theorem, independent of the class-label and degeneration argument recorded below. For every smooth strict projective Calabi–Yau threefold $X$, the spectrum

\[
\Sigma_{\mathrm{mov}}(X)
=\{\operatorname{vol}_X(D):D\in\operatorname{Pic}(X),\ [D]\in\overline{\operatorname{Mov}}(X)\cap\operatorname{Big}(X)\}
\]

is invariant under every smooth projective deformation and flop. A central integral big movable class flops to a nef and big class, whose spaces of sections in all positive powers stay constant on one common neighborhood by generation of a single multiple and Kawamata–Viehweg vanishing. [Lutz, Proposition 5.9](https://arxiv.org/html/2410.05949v3#S5.SS3) realizes the big Wilson group by small modifications between very general fibres over an automorphism of the full deformation germ. It therefore preserves the generic section function. Theorem 4.15(2) moves any generic integral big movable class to such a central class. These two directions identify the central and generic spectra; recentering full charts then proves invariance through arbitrary deformation chains.

Each volume is a positive integer, being the cube on a nef flop model. In particular, the minimum $\mu_{\mathrm{mov}}(X)$ is a numerical invariant of the whole alternating closure.

For a birationally bounded starting collection $\mathscr C$, [bounded-birational-cy-model.md](bounded-birational-cy-model.md) provides smooth flop representatives with one uniform bound $V$ on an ample cube. Strict transform gives a movable volume at most $V$ on each starting variety. Spectrum invariance supplies such a volume on every $Y\in\operatorname{Sat}(\mathscr C)$. Flopping that class to a nef and big divisor $L$ gives $L^3\le V$ on a smooth model. A uniform base-point-free multiple and [Borisov–Zhan Li, Theorem 3.2](https://sites.math.rutgers.edu/~borisov/pubs/pdf/BoundCICY.pdf#page=5) prove birational boundedness. Equivalently, the explicit canonical images in the cited note embed with degree at most $6144^3V$.

This proves the saturation theorem with no increase of $V$ along the alternating chain. The following sections give a second proof, using fixed-class nef data, birational class labels, and specialization to every smooth central fibre; the analytic specialization statement is also the input needed for actual singular predecessors.

## Bound throughout one deformation class

The first input for the second proof is [deformation-class-nef-volume.md](deformation-class-nef-volume.md). Given a smooth strict Calabi–Yau threefold $F$ and an ample Cartier divisor $A$, every member $F'$ of its entire smooth projective deformation class has a nef and big Cartier divisor $L_{F'}$ with

\[
L_{F'}^3=A^3,
\qquad
c_2(F')\cdot L_{F'}=c_2(F)\cdot A.
\tag{3}
\]

The class is allowed to change. The proof uses the small Wilson Weyl-group correction in [Lutz, Theorem 4.15(1)](https://arxiv.org/html/2410.05949v3#S4.SS4). Its generic-fibre isomorphisms preserve the cubic form and the second Chern class. Nef bigness of a specified integral class is open by base-point-freeness and vanishing. Recentring full Kuranishi charts and applying the correction proves that the existence of a class with the fixed pair (3) is locally constant, hence constant through any finite deformation chain.

This argument uses the generic nef cone of a **full** Kuranishi chart at every fibre. A restricted smoothing curve or special subfamily need not have that generic cone. The conclusion for an arbitrary restricted family follows only after establishing the existence property on full charts.

A uniform generated multiple of $L_{F'}$, followed by its canonical birational image and a uniform very ample multiple on that image, gives one fixed Hilbert polynomial depending only on (3). Hence the entire deformation class of $F$ is birationally bounded. A finite collection of initial pairs gives the same conclusion uniformly for the union of their deformation classes.

## A class label invariant under both operations

Let $\mathcal D(X)$ denote smooth projective deformation class, and define

\[
\mathscr B(X)
=\{\mathcal D(X'):X'\text{ is a smooth Calabi–Yau threefold birational to }X\},
\]

\[
\mathscr I(X)
=\bigcup_{X'\in\mathcal D(X)}\mathscr B(X').
\tag{4}
\]

These are sets of deformation-class labels. The class-label transport theorem in [birational-deformation-transport.md](birational-deformation-transport.md) proves that, for a sufficiently very general point of a full local deformation chart of $X$,

\[
\mathscr B(X_{\mathrm{gen}})=\mathscr I(X).
\tag{5}
\]

It also proves that the union of the labels over any nonempty full-chart open equals $\mathscr I(X)$. The proof uses countably many finite-type Hilbert parameter spaces of birational graphs; a fixed flop chain deforms on a full neighborhood, so the corresponding graph stratum dominates the source chart. Chevalley's theorem supplies a dense open for each label. This gives (5) without intersecting countably many unspecified shrinking neighborhoods.

By definition, $\mathscr I$ is invariant under deformation. It is also invariant under a fixed birational replacement. Indeed, factor that replacement into finitely many smooth projective flops. [Lutz, Lemma 3.4 and the proof of Proposition 5.4](https://arxiv.org/pdf/2410.05949) extend this finite chain to an isomorphism between full deformation germs. Corresponding nearby fibres are birational, so their sets $\mathscr B$ agree pointwise. Taking the union over these full neighborhoods and using the open-subset invariance gives

\[
X\dashrightarrow X'\text{ birational}
\quad\Longrightarrow\quad
\mathscr I(X)=\mathscr I(X').
\tag{6}
\]

Thus $\mathscr I$ is invariant under every finite alternating deformation and birational sequence. This compatibility is the step that a bound for each individual deformation class does not supply on its own.

## Specialization back to every smooth fibre

The second new input is [analytic-smoothing-polarization-algebraization.md](analytic-smoothing-polarization-algebraization.md). Suppose a projective analytic disc family has irreducible normal Gorenstein canonical central fibre $Y$ with $K_Y\simeq\mathcal O_Y$, and at least one smooth fibre has a smooth birational model polarized by a very ample divisor with Hilbert polynomial $P$.

The note constructs a projective algebraic curve family with **exactly the same central variety $Y$** and with a generic smooth birational model carrying the same polynomial $P$. It uses the analytic Hilbert classifying map, the finite-type constructible locus of polarized birational diagrams, the identity principle, an algebraic curve through the central Hilbert point and the good locus, and a finite function-field extension. Neither the original analytic germ nor its entire family of birational classes must be retained.

The relative MMP in [relative-generic-model-replacement.md](relative-generic-model-replacement.md) then realizes the polarized generic model in a $K$-trivial degeneration with a canonical central fibre birational to $Y$. [Jiao, Theorem 1.1](https://doi.org/10.1017/fms.2024.149) gives birational boundedness from the fixed finite list of generic volumes. The construction also applies to a smooth central fibre.

Combining this with the bounded smooth flop representatives of [bounded-birational-cy-model.md](bounded-birational-cy-model.md) yields the following uniform assertion:

> If $\mathscr E$ is birationally bounded, then all normal Gorenstein canonical $K$-trivial central fibres of projective analytic disc families having at least one smooth fibre in $\operatorname{Bir}(\mathscr E)$ are birationally bounded. The same holds for every smooth Calabi–Yau model birational to one of these central fibres.

Here $\operatorname{Bir}$ means saturation by smooth Calabi–Yau birational models. The original source polarization and the graph polynomial may be unbounded; only the chosen target polarization polynomial needs to belong to the fixed finite set. The assertion is uniform for **every** allowed central fibre, rather than for just a very general central member.

## Proof of saturation theorem

Start with a birationally bounded $\mathscr C$. The bounded-representative theorem supplies finitely many bounded smooth projective families of flop models, such that each $X\in\mathscr C$ is birational to a fibre of one of them. Stratify their bases into finitely many connected smooth-family pieces. Choose one representative from each piece, denoted $F_1,\ldots,F_r$, with an ample divisor on each.

Every chosen flop representative therefore belongs to one of the finitely many deformation classes $\mathcal D(F_i)$. Put

\[
\mathscr E=\bigcup_{i=1}^{r}\mathcal D(F_i).
\tag{7}
\]

The fixed-class bound (3) proves that $\mathscr E$ is birationally bounded.

Take any $Y\in\operatorname{Sat}(\mathscr C)$. There is some initial $X\in\mathscr C$ connected to $Y$ by a finite alternating sequence, and a chosen flop representative of $X$ in some $\mathcal D(F_i)$. Invariance (6) gives

\[
\mathcal D(F_i)\in\mathscr I(Y).
\tag{8}
\]

By (5), a sufficiently very general fibre $Y_{\mathrm{gen}}$ of a full local deformation chart of $Y$ has a smooth birational model in $\mathcal D(F_i)$. Therefore

\[
Y_{\mathrm{gen}}\in\operatorname{Bir}(\mathscr E).
\tag{9}
\]

Choose the full chart in a small projective Kuranishi ball. An analytic disc through its central point and a point satisfying (9) gives a smooth projective analytic family with actual central fibre $Y$ and a named smooth fibre in $\operatorname{Bir}(\mathscr E)$. If the deformation space is zero-dimensional, use the constant family. The uniform specialization assertion of the preceding section now bounds all such $Y$ birationally, using only the fixed collection (7).

This proves the saturation theorem. The bound does not depend on the length of the alternating sequence reaching $Y$. In particular, this proof does not apply a one-disc bound an unspecified number of times.

## Predecessor and finite iteration

Let $\operatorname{Pre}_{\mathrm{an}}(\mathscr C)$ consist of sources of the projective analytic small transitions in (1) with at least one named smooth endpoint in $\mathscr C$. The uniform specialization assertion, applied to the actual singular central fibre and its small resolution, proves

\[
\mathscr C\text{ birationally bounded}
\quad\Longrightarrow\quad
\operatorname{Pre}_{\mathrm{an}}(\mathscr C)
\text{ birationally bounded}.
\tag{10}
\]

For this one-step boundedness statement, smallness and terminality are stronger than necessary: the same argument applies to a normal Gorenstein canonical $K$-trivial central fibre and any smooth Calabi–Yau model birational to it. Smallness enters the finite-depth argument below.

Define

\[
\mathscr C_0=\operatorname{Sat}(\mathscr F),
\qquad
\mathscr C_{k+1}
=\operatorname{Sat}\!\left(
\mathscr C_k\cup\operatorname{Pre}_{\mathrm{an}}(\mathscr C_k)
\right).
\tag{11}
\]

The saturation theorem and (10) show inductively that every $\mathscr C_k$ is birationally bounded.

The accepted topological result in [cdv-small-transition-loss.md](cdv-small-transition-loss.md) gives

\[
g_j=h^{2,1}(Z_j)-h^{2,1}(X_j)\ge1
\tag{12}
\]

for each actual nontrivial small transition. Deformation and flops preserve the Hodge numbers, so

\[
m\le\sum_jg_j
=h^{2,1}(Z_{m-1})-h^{2,1}(X_0)
\le H.
\tag{13}
\]

All smooth vertices of all allowed chains, including every intervening model, belong to the single birationally bounded collection $\mathscr C_H$. The Hodge comparison for smooth $K$-trivial models of a birationally bounded family, recorded in [higher-rank-incoming-small-bound.md](higher-rank-incoming-small-bound.md), gives finitely many Hodge diamonds. Taking $R$ to bound their Picard numbers proves (2). Along each actual chain, (12) gives the stated sharper bound $h^{2,1}\le H$.

## Cumulative local budget

For the actual isolated cDV singularities, let $n_{j,p}$ count exceptional components and let $\mu_{j,p}$ be the Milnor number. Deformation and flop bridges preserve Euler characteristic, so the formulas from [backward-small-transition-bound.md](backward-small-transition-bound.md) still telescope:

\[
\sum_{j,p}(n_{j,p}+\mu_{j,p})
=e(X_0)-e(Z_{m-1})
\le2(R+H-1),
\tag{14}
\]

\[
\sum_j\bigl(\rho(X_j)-\rho(Z_j)\bigr)\le R-1.
\tag{15}
\]

In particular the cumulative node count is at most $R+H-1$. The local root–Milnor inequality also gives $\sum_{j,p}n_{j,p}^2\le2(R+H-1)$. These quantities belong to the original transitions; the auxiliary algebraic replacements are used only to prove boundedness.

## Fibered endpoint

[Engel–Filipazzi–Greer–Mauri–Svaldi, Corollary 1.2, proved as Corollary 8.3](https://arxiv.org/html/2507.00973#S8), gives boundedness of smooth strict Calabi–Yau threefolds admitting a fibration over a positive-dimensional lower-dimensional normal projective base. As in [geometric-reduction.md](geometric-reduction.md), this includes genus-one, K3-surface, and abelian-surface fibrations, without a section or a chosen polarization.

Let $\mathcal F^*$ be the arbitrary finite deformation-and-birational saturation of this fibered collection. The saturation theorem now gives **birational boundedness of $\mathcal F^*$ itself**, strengthening its previously known Hodge bound. The backward theorem gives a single birational bound for every small-transition ancestor of $\mathcal F^*$, with arbitrary independent deformation and flops between stages and projective analytic smoothings.

Equivalently, any collection for which every member reaches $\mathcal F^*$ by such an actual chain has uniformly bounded Hodge numbers. This is a boundedness theorem conditional only on that geometric reachability for the collection under consideration; no universal reachability claim is made.

## Scope

The two restrictions left from the preceding backward theorem—independent deformation jumps and analytic smoothing families—are removed in the present stated projective setting. The original analytic germ need not admit an algebraic model; only a substitute curve degeneration with the same central variety and bounded generic polarization is required and proved.

The one-step predecessor lemma applies more broadly to canonical Gorenstein degenerations, but the finite-depth proof above uses the positive $h^{2,1}$ increase specific to the allowed nontrivial small transitions. It does not establish an analogous cost for every divisorial transition. An additional operation already known to connect two members of the same deformation-and-birational saturation may be absorbed into $\operatorname{Sat}$ without consuming this cost; other zero-cost arrows require their own argument.

No claim is made that every smooth strict projective Calabi–Yau threefold reaches a fibered endpoint, or that finitely many endpoint Hodge pairs suffice in place of the bounded endpoint family. The unrestricted Hodge-boundedness problem remains a reachability or complementary-geometry problem beyond the collection proved bounded here.
