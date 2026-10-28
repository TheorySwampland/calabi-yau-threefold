# Period fiber and birational selection

Date: 2026-10-28. Status: general reductions with written arguments, awaiting independent review. No unrestricted bound for the minimum nef-big cube is proved.

## Result

Let \(\mathcal C\) be the exact class in the [problem](../input/56-calabi-yau-threefold-deformation-finiteness.md), and put

\[
\eta(X)=\min\{L^3:L\text{ integral nef and big on }X\}.
\]

**Theorem A.** For every positive integer \(\kappa\), there is an integer \(B(\kappa)\) such that, for every integral polarized weight-three Hodge structure \(P\),

\[
\#\left\{X/\simeq:\ X\in\mathcal C,\ \eta(X)\le\kappa,
\ (H^3(X,\mathbf Z)/\mathrm{torsion},Q_X)\simeq P\right\}
\le B(\kappa).
\tag{1}
\]

The isomorphism in (1) respects the Hodge filtration and the integral Poincaré pairing. The count is of ordinary isomorphism classes of varieties, not markings or choices of divisor. In particular, the same \(B(\kappa)\) bounds the number of smooth minimal models with \(\eta\le\kappa\) in every birational class.

This strengthens the fixed-variety orbit result in [integral boundary selection](integral-boundary-selection.md): the period fiber can contain different underlying threefolds. The bound is uniform in the Hodge structure, its rank, and the starting birational class, once \(\kappa\) is supplied.

**Theorem B.** Every birationally bounded collection of members of \(\mathcal C\) has an algebraically bounded collection of smooth members of \(\mathcal C\) representing all its birational classes.

Theorem B supplies smooth representatives; it does not identify every other smooth model with one of those representatives. Combining it with [deformation chamber transport](deformation-chamber-transport.md) gives a further criterion: a bound for all smooth minimal models of the geometric generic fiber of each of finitely many smooth bounding families bounds all smooth birational models of the original collection. The geometric-generic bound is an additional, currently unproved hypothesis.

## Uniform period count

The bounded-volume input is [Martinelli–Schreieder–Tasin, Corollary 10](https://www.pure.ed.ac.uk/ws/portalfiles/portal/77051018/1610.08932.pd.pdf): the members with \(\eta\le\kappa\) are algebraically bounded. Finite smooth stratification and relative ample bundles then give a constant \(C(\kappa)\) such that every one of these varieties has some integral ample polarization of cube at most \(C(\kappa)\).

For a bounded ample cube, Szendrői constructs finitely many smooth quasi-projective polarized moduli covers with universal families. His [Theorem 4.2](https://arxiv.org/pdf/alg-geom/9708011v3) proves finite period fibers; the argument below extracts a uniform fiber bound using period algebraization. This is the same bounded polarized-moduli setup used in the uniform orbit count of [integral boundary selection](integral-boundary-selection.md#uniform-orbit-count), and does not require a new classification of Hilbert polynomials.

Boundedness gives finitely many third-cohomology ranks and Hodge types. For each type, choose the full integral symplectic group of the free middle-cohomology lattice, or a fixed torsion-free congruence subgroup and level structures. The Poincaré pairing polarizes the entire third cohomology because \(H^1(X,\mathbf C)=0\). It is independent of the chosen ample divisor. Thus a fixed unmarked integral Hodge structure gives one point in the full arithmetic quotient, or at most the fixed finite congruence index many points in the level quotient.

On each of the finitely many moduli covers \(U_j\), infinitesimal Torelli makes the period map locally immersive. [Bakker–Brunebarbe–Tsimerman, Theorem 1.1](https://benjamin-bakker.github.io/griffiths.pdf), algebraizes it as

\[
U_j\xrightarrow{p_j}W_j\longrightarrow\Gamma_j\backslash D_j,
\tag{2}
\]

with \(W_j\) of finite type and the second map analytically injective. The fibers of \(p_j\) are zero dimensional, so \(p_j\) is quasi-finite. Their cardinalities have a finite global upper bound: a separated quasi-finite finite-type map factors as an open immersion followed by a finite map, and finite-fiber lengths are bounded over a quasi-compact base.

Sum these bounds over \(j\), including the finite indices needed to forget level structures. Every threefold in (1) supplies at least one polarized moduli point among these covers. Distinct underlying isomorphism classes cannot be represented by the same moduli point. This proves (1). It is unnecessary to bound the number of possible polarizations on a fixed threefold separately.

Only the existence of a bounded ample polarization on each underlying variety was used. The stronger bounded completion of a specified nef-big divisor in the preceding note is not needed for Theorem A.

## Consequence for a birational class

Any two smooth projective minimal threefolds birational to a smooth member of \(\mathcal C\) are related by flops. Their free integral third cohomology, Hodge filtration, and Poincaré pairing agree; this is the input used explicitly in [Szendrői, Corollary 4.4 and its proof](https://arxiv.org/pdf/alg-geom/9708011v3). Therefore all such models occur in one period fiber of (1).

Consequently, if \(Z_i\) are pairwise nonisomorphic smooth minimal models of any one member, then

\[
\#\{i:\eta(Z_i)\le\kappa\}\le B(\kappa).
\tag{3}
\]

For an infinite sequence this implies \(\eta(Z_i)\to\infty\). More precisely, its counting function is bounded by the same function \(B\) for every starting birational class. Retaining the pinned deformation invariance of \(\eta\), replacing each \(Z_i\) by an arbitrary member of its smooth projective deformation class does not change (3).

There is also a uniform statement over a supplied contraction. Let \((M,A)\) be a projective canonical \(K\)-trivial threefold with \(A\) ample Cartier and \(A^3\le v\). Every smooth projective crepant model \(f:Z\to M\) belonging to \(\mathcal C\) has the nef-big Cartier divisor \(f^*A\) of cube at most \(v\). Hence at most \(B(v)\) ordinary isomorphism classes of these \(Z\) occur. The bound depends only on \(v\), not on \(M\).

This conclusion requires the morphism to that supplied \(M\). An arbitrary flop of \(Z\) may make the transform of \(f^*A\) nonnef. The proof does not count those additional models by their unchanged section-ring volume.

## Smooth bounded representative

The [birational upgrade](birational-upgrade.md) constructs a bounded collection of terminal \(K\)-trivial models \(M\) and ample Cartier bundles \(A_M\), with

\[
A_M^3\le V,
\tag{4}
\]

such that each original smooth \(X\) is isomorphic in codimension one to one of them. Its strict transform \(D\) is big and movable on \(X\), and

\[
R(X,D)\simeq R(M,A_M),\qquad\operatorname{vol}(D)=A_M^3.
\tag{5}
\]

Choose a positive multiple of \(D\) with an effective representative and a sufficiently small rational boundary coefficient. The threefold divisor-directed MMP for that klt big boundary terminates. Movability excludes divisorial contractions: a contracted divisor for a divisor-directed minimal model would be an asymptotically fixed divisorial component. All steps are therefore small and \(K\)-trivial, hence flops.

The endpoint \(Y\) is smooth, since threefold flops between minimal models of a smooth threefold preserve smoothness. It remains in \(\mathcal C\). The transformed \(D_Y\) is integral Cartier, nef and big. Its semiample model is

\[
Y\longrightarrow\operatorname{Proj}R(Y,D_Y)
\simeq\operatorname{Proj}R(M,A_M)=M.
\tag{6}
\]

Section rings and volume are preserved through this divisor-directed process, so

\[
D_Y^3=\operatorname{vol}(D_Y)=A_M^3\le V.
\tag{7}
\]

Thus all such endpoints \(Y\) lie in the bounded collection \(\{Y\in\mathcal C:\eta(Y)\le V\}\) by MST. At least one endpoint represents each original birational class. This proves Theorem B. Since \(M\) is terminal, the crepant morphism (6) is small: an exceptional divisor would have discrepancy zero over \(M\), contradicting terminality.

The theorem makes no simultaneous-family MMP assertion. Each individual source may require a different finite sequence of flops. Uniformity comes from its preserved section-ring volume and the boundedness theorem applied after reaching the nef endpoint.

## Generic model criterion

Take the bounded smooth representatives from Theorem B. After finite stratification they are covered by finitely many smooth projective families

\[
p_i:\mathcal Y_i\longrightarrow S_i,
\tag{8}
\]

where \(S_i\) is smooth and integral and all fibers belong to \(\mathcal C\). Write \(Y_{i,\bar\eta}\) for the geometric generic fiber over \(\overline{\mathbf C(S_i)}\).

**Theorem C.** Assume that for each \(i\) there is an integer \(V_i\) bounding the minimum integral nef-big cube on every smooth projective minimal model of \(Y_{i,\bar\eta}\). Then all smooth members of \(\mathcal C\) birational to members of the original birationally bounded collection form an algebraically bounded collection. They meet finitely many of the exact deformation classes in the problem. One may use the unchanged bound

\[
\eta(X)\le\max_iV_i.
\tag{9}
\]

**Proof.** Choose a bounded representative \(Y_{i,s}\) birational to the given \(X\). The specialization theorem in [deformation chamber transport](deformation-chamber-transport.md) applies to (8): every smooth minimal model of the special fiber has \(\eta\le V_i\). In particular this holds for \(X\). MST now bounds the whole collection; finite smooth stratification gives the specified deformation relation. \(\square\)

The specialization argument uses actual deformations of the chosen SQM to a projective formal family, the common algebraic generic source, and a finite-type Hilbert image connecting a spread generic selector back to the special target. It does not require one common analytic neighborhood for all birational models or termination of an arbitrary infinite sequence of flops. Its final unchanged-bound step uses the retained deformation invariance of \(\eta\).

Finitely many ordinary smooth models of each \(Y_{i,\bar\eta}\) are a sufficient hypothesis for Theorem C: choose one ample line bundle on each of those finitely many models and maximize their cubes. Neither this generic finiteness nor a generic cone conjecture is proved here. The criterion separates that missing geometric assertion from possible unbounded behavior confined to special fibers.

For the inherited common-point-kernel source sector, birational boundedness is already a retained input, so Theorem B supplies the smooth bounding families needed in (8). Theorem C then gives a general alternative to bounding all exceptional point objects separately. It does not establish the generic hypothesis for those families, and it does not provide universal birational boundedness for the unrestricted class.

## What algebraization supplies

Fix \(\kappa\), and group the finite polarized moduli covers above by integral Hodge type. For one group, take their disjoint union \(U\) and use a common arithmetic period quotient. Period algebraization gives a quasi-finite algebraic map \(U\to W\). Consequently

\[
R_{\kappa}=U\times_W U
\tag{10}
\]

is a finite-type algebraic relation, quasi-finite over each factor. It contains every pair of low-height birational models after compatible level choices. This is a bounded algebraic envelope of the birational relation, not an assertion that every pair with the same period is birational.

The full unpolarized realization space is not supplied as one finite-type source by BBT. Increasing \(\kappa\) changes the polarized moduli spaces and may introduce new period sheets. There is no uniform bound on their total number in (8), and no theorem here that their union is definable or quasi-compact.

This limitation is substantive. A countable disjoint union of copies of an algebraic base maps locally isomorphically to that base, while each finite subunion has a quasi-finite algebraic period-type map. Such an abstract system meets the local immersion and every bounded-stage finiteness requirement but has infinitely many sheets. It is not a construction of Calabi–Yau models; it shows that finite-type algebraization of each bounded stage cannot by itself establish a bound on the stage at which all models occur.

The needed global bridge must therefore control either the geometric-generic birational models or the extension of these sheets across the full deformation component. The separate [deformation transport note](deformation-chamber-transport.md) addresses that bridge through actual SQM extensions, rather than through the finite-height period relation alone.
