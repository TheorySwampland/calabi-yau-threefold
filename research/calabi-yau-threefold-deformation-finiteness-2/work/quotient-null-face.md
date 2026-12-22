# The Chern-null face in higher-rank quotients

Date: 2026-10-28.

Status: an arbitrary-rank rational-null quotient theorem, null-face structure, and a bounded-source quotient theorem when the source Picard number is at most four. The positive-entropy rationality problem in general is not claimed solved. Independent mathematical review remains pending.

## The rational-null sector

For a smooth projective strict Calabi–Yau threefold \(Y\), put

\[
\mathcal C_0(Y)=\operatorname{Nef}(Y)\cap c_2(Y)^\perp.
\tag{1}
\]

The distinction is between a nonzero real point of (1) and a nonzero rational point. The accepted numerical-semiampleness input applies to the latter. It does not itself supply one from the former.

**Proposition 1.** Smooth projective strict Calabi–Yau threefolds admitting a nonzero rational class in \(\mathcal C_0(Y)\) form an algebraically bounded collection, with no bound on Picard rank imposed.

**Proof.** Multiply to obtain a nonzero integral nef class \(D\).

If \(D^3=0\), accepted numerical semiampleness supplies a semiample numerical representative of a positive rational multiple. Its morphism has positive-dimensional base of dimension less than three. The resulting fibered CY3s are bounded by [Engel–Filipazzi–Greer–Mauri–Svaldi, arXiv:2507.00973v1, Corollaries 1.2 and 8.3](https://arxiv.org/html/2507.00973v1#S8).

If \(D^3>0\), ordinary nef-big basepoint freeness gives a birational \(c_2\)-contraction. For a non-isomorphic contraction, [Oguiso–Sakurai, *Calabi–Yau threefolds of quotient type*, arXiv:math/9909175v1, Theorem 3.4, pp. 26–27](https://arxiv.org/pdf/math/9909175v1) lists the Klein form \(X_7\), the Calabi form \(X_3\), and the two further quotient-resolution forms \(X_{3,1},X_{3,2}\). The underlying abelian threefold is the fixed Klein Jacobian or \(E_{\zeta_3}^3\); the indicated finite groups have orders at most \(27\); the crepant resolution is unique. Their convention permits non-simply-connected sources and includes the smooth strict class here. This is an actual classification of birational \(c_2\)-contractions, not a classification of arbitrary crepant resolutions of arbitrary abelian quotients.

There are finitely many affine action types in these fixed forms. For clarity, finite linear parts have finitely many conjugacy classes in the arithmetic unit group of \(\operatorname{End}(A)\), by the same Borel finite-subgroup input retained in [quotient numerical data](quotient-numerical-data.md#arithmetic-finite-subgroup-input). For a fixed finite linear action \(G\) on \(A=V/\Lambda\), affine lifts modulo translation conjugacy are classified by \(H^1(G,A)\). Since higher group cohomology of the characteristic-zero vector space \(V\) vanishes,

\[
H^1(G,A)\simeq H^2(G,\Lambda),
\tag{2}
\]

which is finite. The unique resolutions therefore form a finite isomorphism list. If the \(c_2\)-contraction is an isomorphism, Oguiso–Sakurai's Theorem 3.3 places it in the previously controlled flat/type-A sector. Combining the cases proves the proposition. \(\square\)

The big case needs no uniform estimate on the chosen \(D^3\). The geometry of the contraction bounds the source independently of that polarization.

## Rationality survives every free quotient

**Theorem 2.** For any finite étale quotient \(p:Y\to X=Y/G\) of smooth projective strict Calabi–Yau threefolds,

\[
\mathcal C_0(Y)\cap N^1(Y)_{\mathbf Q}\ne\{0\}
\quad\Longleftrightarrow\quad
\mathcal C_0(X)\cap N^1(X)_{\mathbf Q}\ne\{0\}.
\tag{3}
\]

Consequently every free quotient of every source satisfying the left side belongs to the globally bounded collection of Proposition 1. Neither quotient rank nor normalization of \(G\) by a chosen source automorphism is required.

**Proof.** Pullback proves the reverse implication. For the forward implication, take a nonzero integral nef Chern-null source divisor \(D\), and use its actual norm line bundle

\[
L=\operatorname{Nm}_{p}\mathcal O_Y(D).
\]

Its pullback has numerical class \(\sum_{g\in G}g^*D\), which is nonzero and nef. Nonvanishing follows by intersecting with the square of any ample source class. Thus \(L\) is nonzero and nef, since nefness descends under a finite map. The exact norm identity gives

\[
c_2(X)L=c_2(Y)D=0.
\tag{4}
\]

This proves (3), and Proposition 1 applies directly to \(X\). \(\square\)

In particular, once a rational null class is found on the source, the finite action creates no new rationality issue. Conversely a quotient rational null class would pull back to one on the source. The higher-rank obstruction is therefore already a source null-face problem.

The same pullback-and-average proof works over \(\mathbf R\). Hence the property “the real null face is nonzero but has no nonzero rational point” is preserved by finite étale covers and quotients within the standing class.

## A big real null point is enough

**Proposition 3.** If \(\mathcal C_0(Y)\) contains a big real class, then it contains a big rational class. Hence all free quotients of such a source are in the bounded sector of Theorem 2.

**Proof.** Let \(\alpha\) be nef, big and Chern-null. The nef cone is locally rational polyhedral in the big cone by [Kawamata, *On the cone of divisors of Calabi–Yau fiber spaces*, Theorem 1.9](https://arxiv.org/pdf/alg-geom/9701006). The zero set of the nonnegative integral functional \(c_2(Y)\) is a face of the nef cone. In a rational polyhedral neighborhood of \(\alpha\), that face is rational polyhedral as well. Rational points are dense in its real span, and bigness is open. A sufficiently close rational point is therefore nef, big, nonzero and Chern-null. \(\square\)

This applies also when a finite-group average of real null classes is big, because that average is itself a big point of the same source null face. It does not say that a nonbig real null ray is rational.

More generally, if the linear span of \(\mathcal C_0(Y)\) is a nonzero rational subspace, then its nonempty relative interior contains a rational point. The same criterion applies to the invariant face on a quotient. Its rational-span hypothesis is additional geometry, not a consequence of the rationality of the ambient hyperplane \(c_2^\perp\).

## A dynamical class that is integral

The [dynamics companion](quotient-null-dynamics.md) proves a direct sufficient mechanism. Suppose an actual automorphism of \(Y\) has infinite order and zero entropy. After taking a power, its numerical action is \(U=I+N\), with \(N\ne0\) nilpotent. For a suitable integral ample \(H\), let \(k\) be maximal with \(N^kH\ne0\). Then

\[
\frac{U^nH}{n^k}\longrightarrow\frac{N^kH}{k!},
\qquad D=N^kH\in N^1(Y)_{\mathbf Z}
\tag{5}
\]

gives a nonzero nef class. Preservation of \(c_2\) and the cubic gives

\[
c_2(Y)D=0,\qquad D^3=0.
\tag{6}
\]

In fact the dynamics note proves \(D^2=0\). The action on \(H^4\) is dual inverse to that on \(H^2=N^1_{\mathbf R}\), so its polynomial growth has the same maximum degree \(k\). Dividing the transported square by \(n^{2k}\) therefore gives zero. Thus the selected class has numerical dimension one.

Theorem 2 applies to every finite free quotient of \(Y\), in every rank. The construction uses powers of an actual automorphism, so its nefness is justified. The unipotent factor in an abstract Jordan decomposition of a positive-entropy matrix is not automatically an actual automorphism or a nef-cone-preserving map.

## The remaining face

After removing the preceding bounded sector, a source relevant to the generic-infinite-automorphism route must satisfy

\[
\mathcal C_0(Y)\ne\{0\},
\qquad
\mathcal C_0(Y)\cap N^1(Y)_{\mathbf Q}=\{0\},
\qquad
\alpha^3=0\text{ for every }\alpha\in\mathcal C_0(Y).
\tag{7}
\]

It cannot have an infinite-order zero-entropy automorphism. Infinite source automorphism group still supplies a nonzero real null class by the compact-slice argument retained from the rank-two packet. The unresolved step is rationality in (7).

Such a source has finite fundamental group. Indeed, the Beauville–Bogomolov splitting cover of a threefold with infinite fundamental group is either an abelian threefold or a product of a K3 surface with an elliptic curve. In the first case \(c_2=0\); in the second, pullback of an ample K3 divisor is a nonzero rational nef Chern-null class. Its norm supplies one on \(Y\), contrary to (7). This is also the type-A/type-K distinction in [Oguiso–Sakurai, §2](https://arxiv.org/pdf/math/9909175v1).

The universal finite étale cover is therefore a simply connected strict CY3. Rational-null nonexistence lifts by (3), and every source automorphism lifts to that universal cover. Thus an infinite-automorphism obstruction reduces to the simply connected rationality question below, rather than introducing a separate fundamental-group problem.

This is a recognized problem even before introducing a finite quotient. [Oguiso, *Automorphisms of Calabi–Yau threefolds from algebraic dynamics and the second Chern class*, arXiv:2407.17297v1, Question 0.9](https://arxiv.org/pdf/2407.17297v1) asks whether infinite automorphism group forces a nonzero rational nef Chern-null class, under his simply-connected strict-CY3 convention. His Proposition 0.11 separates that question from nef abundance. The accepted semiampleness input here addresses the latter step once a rational class exists; it does not answer Question 0.9.

The [face-geometry companion](quotient-null-face-geometry.md) examines the intersection structure of (7). In particular it distinguishes the rationality of a face's linear span from its inclusion in a rational hyperplane. No actual compact CY3 with the rational-point-free full face (7) is asserted.

## Structure of a nonbig face

Here are the additional conclusions of [the geometry companion](quotient-null-face-geometry.md), with their hypotheses retained.

If a nef cone \(\mathcal F\subset\mathcal C_0(Y)\) is entirely nonbig and spans a real space \(S\) of dimension at least two, then all its mixed cubes vanish. The product map has a one-dimensional image:

\[
\operatorname{Sym}^2 S\longrightarrow N_1(Y)_{\mathbf R},
\qquad
DE=q_H(D,E)\gamma,
\qquad \gamma H=1,
\tag{8}
\]

where \(H\) is ample and \(q_H(D,E)=HDE\). Its restriction to \(S\) is nondegenerate of signature \((1,\dim S-1)\). This is a surface-pullback intersection pattern; neither \(S\) nor \(\gamma\) is automatically rational.

If additionally

\[
\dim S=\rho(Y)-2\ge3,\qquad
F_Y|_{\ker c_2(Y)}\ne0,
\tag{9}
\]

then the companion's cubic-factor argument proves that \(S\) is rational. Its relative interior supplies a rational null class. The same argument applies to the cone generated by a finite \(G\)-orbit of a real nef null class \(\alpha\). If the average has cube zero and the orbit span satisfies (9), its Reynolds image is the line of \(\sum_g g^*\alpha\); rationality of the orbit span makes this particular average ray rational.

The geometric limitation is actual. On the Calabi quotient resolution \(X_3\), the companion constructs a four-dimensional minimal nef Chern-null face with no nonzero rational point, all cubes zero, and a numerical-dimension-two interior. It is the pullback of the positive-semidefinite Hermitian face with kernel \((1,\sqrt2,\sqrt3)\) on \(E_{\zeta_3}^3\). Its common square ray is irrational, and there are no degree-zero curves through a general point. Thus the numerical-dimension-two pattern alone does not produce a fibration or rationalize a minimal face. The full Chern-null face of \(X_3\) contains big rational points, so this example does not realize (7).

## The rank-four reflection mechanism

**Theorem 4.** Suppose \(\rho(Y)=4\), \(\operatorname{Aut}(Y)\) is infinite, and a finite subgroup \(G\) has \(\dim N^1(Y)^G=3\). Then \(\mathcal C_0(Y)\) contains a nonzero rational class.

The complete argument, including its integral lattices, is in [the dynamics companion](quotient-null-dynamics.md). Its mechanism can be summarized precisely. If rationality failed, all infinite-order elements would have positive entropy, and forward and inverse Perron classes would force the null-face span \(S\) to have dimension two. Put \(U=\ker c_2(Y)\), of dimension three.

The numerical \(G\)-image is a reflection, with rational negative-eigenline \(L\subset U\). Its invariant irrational plane \(S\) must contain \(L\); otherwise it would be the rational fixed plane in \(U\). When \(F|_U\ne0\), reflection invariance and the irrational hyperplane factor defining \(S\) force \(F|_U\) to descend to a nondegenerate binary cubic on \(U/L\). The radical is exactly \(L\), so it is preserved by every actual automorphism. The integral action on \(U/L\) is finite, as are the actions on \(L\) and \(N^1/U\). An infinite finite-index numerical subgroup would therefore be unipotent, contradicting the zero-entropy theorem.

When \(F|_U=0\), write \(F=c_2Q\). The quadratic form \(Q|_U\) is rational Lorentzian of signature \((1,2)\). A positive-entropy integral isometry has a rational reciprocal-quadratic Perron plane. That plane lies in the null-face span, again forcing rationality. This case does not require the finite reflection.

**Corollary.** If \(\rho(Y)=4\), \(\operatorname{Aut}(Y)\) is infinite, and the full null face has no rational point, every finite subgroup of \(\operatorname{Aut}(Y)\) acts trivially on \(N^1(Y)\).

Indeed any nontrivial finite numerical image has fixed rank at most three. Fixed rank three is excluded by Theorem 4. Fixed rank at most two makes the nonzero averaged real null class rational in the kernel of the invariant Chern functional, or is impossible when that kernel is zero.

For a numerically trivial free action, the norm of any ample source bundle \(H\) satisfies

\[
p^*\operatorname{Nm}_p(H)\equiv |G|H,
\qquad
\operatorname{Nm}_p(H)^3=|G|^2H^3.
\tag{10}
\]

Thus the residual irrational face need not be rationalized to bound these quotients.

## Bounded quotients from sources of rank at most four

**Theorem 5.** Let \(\mathcal B\) be an algebraically bounded collection of smooth projective strict Calabi–Yau threefolds with \(\rho(Y)\le4\). Then all finite free quotients of members of \(\mathcal B\) are algebraically bounded, with no restriction on quotient Picard number or divisorial contractions.

**Proof.** Present \(\mathcal B\) by finitely many smooth projective families with relative ample bundles \(H\). Their cubes are bounded. The retained finite-cover theorem bounds \(|G|\), so only finitely many abstract groups occur.

For each \(G\), use the retained finite \(H^3\)-isometry tuple space \(T_G\) and the separated étale actual free-action space \(R_G\to T_G\), as constructed in [the frozen deformation note](quotient-degree-deformation.md#application-to-an-actual-action-locus). Take a finite smooth integral stratification of \(T_G\). Source Picard rank is constant on each stratum. Consider its common geometric generic source.

If that source has finite automorphism group, the geometric generic fiber of \(R_G\) is finite. The retained separated-étale normalization lemma makes the whole action space over the stratum finite type. Its universal quotients form a bounded collection.

Suppose instead that the common generic source has infinite automorphism group. If it has a rational nef Chern-null class, Theorem 2 gives one on the generic quotient of every actual action branch. Take any action point \(r\), and choose a smooth connected affine finite-type étale action neighborhood through it. Over a finite extension of its function field, accepted numerical semiampleness provides an actual semiample numerical representative of a positive multiple of the generic quotient null class. Its line bundle and generating sections spread over a nonempty open after a finite cover. Hence there is an actual complex closed point \(r'\) of the original action neighborhood whose quotient lies in the bounded rational-null sector of Proposition 1.

The quotients at \(r\) and \(r'\) are fibers of the same actual smooth projective family over a connected smooth base. The rational-null sector has only finitely many of the specified deformation classes. Thus all these special quotients, even across infinitely many action branches, belong to that same finite class list. The finite cover used to spread the generic line bundle is needed only above the good open; it need not extend over \(r\).

The remaining generic alternative has infinite automorphism group and no rational null class. The dynamics companion excludes this when source rank is at most three. In source rank four, the preceding corollary makes every finite subgroup numerically trivial. Therefore the generic \(G\)-action on each branch is numerically trivial. Its action on the free \(H^2\) local system is locally constant, so it remains trivial at every point of the connected action branch. Equation (10) gives a uniform ample quotient cube using the original bounded source polarization and the uniform covering-degree bound. These quotients are bounded as well.

Only finitely many groups and strata were used. The finite-generic and numerically trivial sectors are algebraically bounded directly. The rational-null generic sector lies in the deformation saturation of one globally bounded collection, so it is also bounded by the retained deformation-spectrum input described next. Their union proves the theorem. \(\square\)

The upgrade from a finite deformation list to algebraic boundedness is inherited, not a new assertion of this note. The pinned [deformation-nef-spectrum theorem, Theorems A–B, commit \(3849a09\)](https://github.com/TheorySwampland/research-atlas-cache/blob/3849a09b2b61bb6bf30c028093dedc8b27f6e213/problem/0056-calabi-yau-threefold-deformation-finiteness/attempt/20261027-contraction-and-flop-inertia/deformation-nef-spectrum.md) preserves \(\eta\) under the exact smooth-projective deformation relation and bounds the entire deformation saturation by Martinelli–Schreieder–Tasin. It is used with its recorded evidence status. Even without that upgrade, the argument above directly gives the exact deformation-finiteness conclusion for the rational-null generic sector.

In particular Theorem 5 supplies a uniform actual equivariant ample selector: choose an ample bundle of bounded cube on each quotient and pull it back with its canonical \(G\)-linearization. The source cube is multiplied by \(|G|\), which is uniformly bounded. No claim about a prescribed source polarization's full tensor orbit is involved.

## Remaining scope

The frozen [rank-two quotient theorem](quotient-exceptional-degree.md) used the one-dimensional rational kernel of the quotient Chern functional to make the averaged real null class rational. That step is absent in higher rank.

The present note removes the source-rank-four sector by combining a new reflection argument with actual deformation families. Its proof does not require central nef specialization and does not require a separate arbitrary-rank divisorial selector. The [geometry companion's rank-free nef-specialization theorem](quotient-null-face-geometry.md) remains an independent positive result.

For arbitrary higher source rank, the unresolved generic alternative is an infinite positive-entropy automorphism group with a genuinely nonbig rational-point-free full null face and a nontrivial finite numerical action. A universal rational-null theorem would remove that alternative, but is not supplied here. No cone conjecture, automatic rationality of real rays, or boundedness of arbitrary flop models is assumed.
