# Birational model transport through a deformation class

Research date: 2026-10-14. This note supplies the missing passage from a fixed general Schoen threefold to its entire smooth projective deformation class after allowing flops. The new argument uses algebraic parameter spaces of birational graphs to avoid assuming one Kuranishi neighborhood works for infinitely many different flop chains. Deductions are pending independent review.

## Result

For a smooth strict projective complex Calabi–Yau threefold $X$, let

\[
\mathscr B(X)=\{\mathcal D(Y):Y\text{ is smooth projective and birational to }X\},
\]

where $\mathcal D(Y)$ denotes smooth projective deformation class. All the varieties $Y$ in this definition are required to be Calabi–Yau; consequently a birational map between them factors into flops.

There is a sufficiently very general representative $X_{\mathrm{gen}}$ in a full local deformation family of $X$ such that

\[
\bigcup_{X'\in\mathcal D(X)}\mathscr B(X')
=\mathscr B(X_{\mathrm{gen}}).
\tag{1}
\]

Here the right side records deformation classes of birational models, not marked models, and not isomorphism classes. The same choice can be made sufficiently general for the small-successor transport theorem on the flopped side. In particular, if $\mathscr S_{\mathrm{bir}}(X)$ denotes smooth deformation classes obtained by flops followed by one forward small transition, then

\[
\bigcup_{X'\in\mathcal D(X)}\mathscr S_{\mathrm{bir}}(X')
=\mathscr S_{\mathrm{bir}}(X_{\mathrm{gen}}).
\tag{2}
\]

The argument does not require a finite algebraic family containing the entire deformation class, or finiteness of marked flop chambers. It does not itself prove finiteness of the sets in (1)–(2).

## Local flop input

The exact deformation statement needed here is contained in [Lutz, *The Morrison Cone Conjecture under Deformation*, Lemma 3.4 and the proof of Proposition 5.4](https://arxiv.org/pdf/2410.05949): a flop of smooth Calabi–Yau threefolds extends between their full Kuranishi families and induces an isomorphism of their deformation germs. Lutz cites Kollár–Mori, *Classification of three-dimensional flips*, JAMS 5 (1992), Theorem 12.6.2. The cited work is the 1992 article, not the 1998 book. Lutz's precise smooth strict Calabi–Yau application was checked; the original article's more general hypotheses were not independently checked.

Thus a fixed finite chain

\[
X=X_0\dashrightarrow X_1\dashrightarrow\cdots\dashrightarrow X_m=Y
\]

extends, after shrinking, over a full neighborhood in $\operatorname{Def}(X)$, and every target family is locally complete. Its neighborhood may depend on the chain. This last qualification is essential: intersecting countably many unspecified neighborhoods need not leave a neighborhood or a noncentral point.

The following parameter-space argument replaces that invalid intersection.

## Dominating graph parameter

Choose a smooth irreducible algebraic source parameter space $S$, with a smooth projective family $\mathcal X\to S$, that is locally complete at every point under consideration. Such charts exist here by taking a sufficiently positive polarization and an open subset of the corresponding Hilbert scheme: the polarized deformation obstruction vanishes because $H^2(X,\mathcal O_X)=0$, and the Calabi–Yau Kuranishi space is smooth. Extra embedding directions cause no difficulty.

There is a countable collection of finite-type algebraic parameter spaces for diagrams

\[
\mathcal X_s\longleftarrow\Gamma\longrightarrow Y\subset\mathbf P^N
\tag{3}
\]

where $Y$ is smooth and the induced map is birational and an isomorphism in codimension one. Indeed, let $N$ and the relevant Hilbert polynomials vary, use relative Hilbert schemes for the target and graph, impose incidence, and stratify by geometric integrality, birationality of the projections, and the dimensions of the exceptional images. These are finite-type constructible conditions after flattening and stratification. No bound on $N$, degree, or polarization is asserted or needed.

Each connected smooth-target stratum carries a smooth projective family of targets, hence one target deformation-class label. If necessary replace strata by their irreducible components and connected open subsets. Smoothness and the codimension-one isomorphism ensure that the target is again a strict Calabi–Yau: the canonical form agrees in codimension one, and $H^1(\mathcal O)$ and $H^2(\mathcal O)$ are birational invariants here.

Suppose the label $\mathcal D(Y)$ occurs for a birational model of some $\mathcal X_s$. The local flop input deforms the diagram over an analytic neighborhood of $s$, with a locally complete target family in the same class. Choose a relative projective embedding of that family. After restricting to a dense open part, its graph is flat and gives points of one of the graph parameter spaces (3). The algebraic closure of a suitable irreducible component of this analytic family dominates $S$, because its image contains an analytic open subset of $S$.

The smooth-target open subset of that dominating component is irreducible and connected, and its target family still has label $\mathcal D(Y)$. Chevalley's theorem therefore gives a nonempty Zariski-open subset

\[
U_Y\subset S
\tag{4}
\]

such that every $s'\in U_Y$ has a birational model in $\mathcal D(Y)$. This is a statement about the image of a parameter space; it does not require choosing a simultaneous birational model over all of $U_Y$.

There are only countably many strata, hence only countably many labels needing opens (4). A sufficiently very general $s_{\mathrm{gen}}$ belongs to all of them. Therefore

\[
\mathscr B(\mathcal X_{s_{\mathrm{gen}}})
=\bigcup_{s\in S}\mathscr B(\mathcal X_s).
\tag{5}
\]

Moreover, the union on the right is unchanged if $S$ is replaced by any nonempty analytic open subset: every such open meets every nonempty Zariski-open set (4). This open-subset invariance is the property needed to cross deformation charts.

## Passage between full chart

Two full local deformation charts at the same fiber have a common full local deformation neighborhood, up to their classifying maps and harmless embedding parameters. Their target-label unions agree by the open-subset invariance just proved. The same argument applies to nearby fibers of a connected smooth projective family, because versality is open and the full Kuranishi charts overlap.

Hence the union of birational target deformation-class labels is locally constant along a smooth projective deformation family. It is constant on the entire deformation class, including a class described by a chain of such families. Combining this with (5) proves (1).

This argument transports class labels. It neither identifies a birational model on every special fiber nor asserts that the movable cones of special and general fibers coincide.

## Small successor after a flop

For a fixed birational model $Y$ of a source fiber, the isomorphism of Kuranishi germs makes sufficiently general nearby $Y$ a sufficiently general member of its own deformation class. Apply the small-successor transport theorem from [small-deformation-closure.md](small-deformation-closure.md) on this target side. Every small-transition successor class available anywhere in $\mathcal D(Y)$ is therefore available on a sufficiently general target in the simultaneous flop family.

For simultaneous capture, enlarge the graph parameter spaces rather than intersecting neighborhoods of individual flop chains. Add an embedded contraction target $Z\subset\mathbf P^M$ and the graph of a projective small morphism $Y\to Z$. Stratify so that the targets are flat, normal, terminal Gorenstein Calabi–Yau threefolds and the morphisms are small with connected fibers. The relevant graph, incidence, fiber-dimension, normality, and singularity conditions give countably many finite-type strata, just as in (3).

Also record an irreducible component of the Hilbert scheme of $Z$ which contains smooth Calabi–Yau fibers. The connected smooth open of that component has one smooth deformation-class label. All possible projective smoothings are captured this way after choosing a sufficiently positive embedding. There are only countably many ambient dimensions, Hilbert polynomials, and components. Restricting to the corresponding incidence locus for $Z$ preserves the finite-type and countability assertions. Unobstructed deformation of a terminal Calabi–Yau target, together with $H^2(\mathcal O_Z)=0$ and a sufficiently positive embedding, ensures that this label agrees with its unique local smoothing class; it does not select an arbitrary branch at the singular fiber.

Now fix a particular diagram and smoothing class occurring over $s\in S$. The local flop input first supplies a full source and target deformation family. The small-contraction support extension proved in [small-deformation-closure.md](small-deformation-closure.md) supplies the final small contraction over a nonempty analytic neighborhood, and the terminal smoothing-class argument keeps its label constant there. Embeddings and graphs can again be chosen and flattened on a dense open part. Therefore some irreducible component of the enlarged parameter space dominates $S$ and carries the desired smoothing label.

Chevalley's theorem supplies a dense Zariski-open subset of $S$ on which that label occurs. Intersect the countably many such opens and then use the same open-overlap argument as before. This proves (2). In particular, neither a uniform neighborhood for all chains nor an unsupported assertion that an arbitrary smooth-target Hilbert component dominates the source is being used: dominance comes from the full simultaneous flop family and the extended small contraction for that particular label.

Equivalently, deformation may be moved before a fixed finite flop chain and before its final small transition, while retaining the final smooth deformation-class label. This does not assert that the special exceptional curves, singularities, or polarizations remain individually unchanged.

## Schoen consequence

The new calculation in [schoen-flop-small-transition.md](schoen-flop-small-transition.md) treats every smooth projective minimal model of a fixed general original Schoen threefold. Its small contraction targets have disjoint rectangular blocks of nodes, with

\[
N=\sum_i a_i b_i,
\qquad
r=\sum_i(a_i+b_i-1),
\qquad
\sum_i a_i\leq9,\quad\sum_i b_i\leq9.
\tag{6}
\]

The target is smoothable exactly when every block has $a_i,b_i\geq2$. Its smoothing has Hodge pair

\[
(19-r,\ 19+N-r).
\tag{7}
\]

Equation (2), together with local completeness of the original Schoen family, extends that calculation to the entire initial Schoen smooth deformation class, allowing arbitrary smooth projective deformation and arbitrary finite flop chains before the first small transition. The result is exactly $131$ possible first-successor Hodge pairs, with sharp Hodge sum at most $85$. It includes $(13,21)$, obtained from two $2\times2$ zero blocks after flopping an off-diagonal block.

This is a first-smoothing statement. It gives neither a classification of the new $131$ target deformation classes nor control of their later flopped models.

## Exact remaining stage

The distinction becomes concrete in [del-pezzo-section-flop.md](del-pezzo-section-flop.md). After the original Schoen transition to a product hypersurface of Hodge pair $(3,75)$, a section flop and a small Weierstrass contraction yield a smoothing of Hodge pair $(2,272)$:

\[
(19,19)\ \longrightarrow\ (3,75)
\ \dashrightarrow\ (3,75)
\ \longrightarrow\ (2,272).
\tag{8}
\]

The dashed arrow is a flop and preserves the Hodge pair; it changes the available contraction geometry. Thus the sharp $130$ bound of [schoen-forward-small-closure.md](schoen-forward-small-closure.md) does not extend to the operation that also allows flops. The value $274$ supplied by (8) is an attained Hodge sum, not a proved upper bound for the enlarged closure.

There is nevertheless a finite-depth restriction. Flops and smooth projective deformations preserve $h^{1,1}$. The first smoothing in (6) has $r\geq3$, hence $h^{1,1}\leq16$. Every subsequent nontrivial forward small transition strictly decreases $h^{1,1}$, and projectivity requires $h^{1,1}\geq1$. Thus a chain beginning in the Schoen class contains at most

\[
1+(16-1)=16
\tag{9}
\]

nontrivial small-transition smoothings, regardless of the number of intervening flops. This is an upper bound; attainment is not asserted.

The unresolved step is branching control after these newly exposed successor classes. Finite depth alone does not bound the Hodge-number increase at one later step. In particular, infinitely many marked chambers from Mordell–Weil translations do not by themselves imply infinitely many abstract models or infinitely many smoothing classes; conversely, one cannot discard those chambers merely because they preserve the Hodge pair.
