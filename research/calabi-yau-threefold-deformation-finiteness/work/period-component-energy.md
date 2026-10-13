# A fixed vector excludes a shrinking Calabi–Yau neck

Date: 2026-10-14. Status: a derived uniform exclusion of the explicit separating neck, including degeneration into more than two components. The proof supplies component convergence and conservation of Higgs-arrow energy, so the \(4a\) energy defect in [period-node-semisimplification.md](period-node-semisimplification.md) cannot actually occur for a sequence of polarized VHS. It does not classify arbitrary shrinking curves for the prescribed representations.

Continuation, 2026-10-14: [period-braid-congruence.md](period-braid-congruence.md) closes the arbitrary-braid, unbounded-\(n\) gap for the explicit family \(\rho_n\). A character congruence forces every normalized component limit along \(n\to\infty\) to have fixed vectors, and the energy conservation proved here gives a contradiction. Thus only finitely many \(n\) can admit the prescribed polarized Hodge realization. The historical curve-classification limitation below remains accurate, but that classification is no longer needed for this family-specific finiteness result.

## Uniform exclusion

Let \(\gamma\) be the separating simple closed curve whose two sides have the tuples

\[
\begin{aligned}
\mathrm{main}:&\quad(A_n,(C,B_n)^5,C,U_n^{-1}),\\
\mathrm{tail}:&\quad(D,T_{0,n},U_n),
\end{aligned}
\qquad
U_n=A_nB_n^{-1},\quad T_{0,n}=(U_nD)^{-1}.
\tag{1}
\]

Thus \(\gamma\) separates the MUM point and the \(D\)-conifold point from the other twelve original punctures. Its monodromy is \(U_n\) or its inverse, according to orientation.

There exists \(\epsilon>0\) such that every polarized real CY-type VHS realizing any of the prescribed \(\rho_n\), on any marked fourteen-punctured rational curve, satisfies

\[
\boxed{\ell_{\mathrm{hyp}}(\gamma)\ge\epsilon.}
\tag{2}
\]

The constant is independent of \(n\). The assertion includes a fixed \(n\) and sequences with \(n\to\infty\), arbitrary twists about \(\gamma\), and simultaneous degeneration elsewhere on either side. It is non-effective: the proof gives existence rather than a numerical value of \(\epsilon\).

Consequently the explicit centralizer-gluing partition cannot be the unipotent neck required by [period-unipotent-neck.md](period-unipotent-neck.md). Its obstruction is stronger than the sign of a retained node logarithm: the proof allows the node matrices to lose rank or become the identity after different normalizations on the two sides.

## Pointwise energy estimate

Fix the real symplectic space and the weight-three Hodge numbers \((1,1,1,1)\). Its period domain is

\[
\mathbb D=\operatorname{Sp}_4(\mathbf R)/(\mathrm U(1)\times\mathrm U(1)).
\]

There is a fixed invariant Riemannian metric \(g_{\mathbb D}\) such that every horizontal holomorphic map from the unit disk, with its complete curvature-minus-one metric, is length-decreasing. This is [Griffiths, *Periods of integrals on algebraic manifolds III*, Theorem 10.1, printed p. 158](https://www.numdam.org/item/PMIHES_1970__38__125_0.pdf); the formulation for a fixed homogeneous period domain is also stated in [Engel–Tayou, Theorem 3.3](https://arxiv.org/html/2305.00943v2#S3).

Apply it to the universal covering disk of a punctured algebraic curve \(U\). For its lifted period map \(\Phi\),

\[
\Phi^*g_{\mathbb D}\le g_{\mathrm{hyp}}.
\tag{3}
\]

Use the previous normalization of the Higgs-energy measure,

\[
\mu_H=\frac{i}{2\pi}\operatorname{tr}(\theta\wedge\theta^\dagger).
\]

The trace norm of \(\theta\) is an invariant positive Hermitian norm on the horizontal tangent space. At a fixed flag it is comparable to \(g_{\mathbb D}\); transitivity makes the same comparison constant valid at every flag. Hence a constant \(C_H\), depending only on this fixed Hodge type and normalization, satisfies

\[
0\le\mu_{3,0}\le\mu_H\le C_H\,dA_{\mathrm{hyp}}.
\tag{4}
\]

Here \(\mu_{3,0}\) is the energy measure of the outer arrow \(E^{3,0}\to E^{2,1}K_{\log}\). The same inequality holds for each individual arrow. No equality between a particular normalization of \(g_{\mathbb D}\) and the trace metric is assumed; the fixed comparison constant suffices.

Every \(g\in\operatorname{Sp}_4(\mathbf R)\) acts holomorphically on \(\mathbb D\), preserves its horizontal distribution and invariant metric, and takes the Hodge metric at a flag to the Hodge metric at its translated flag. Therefore all the energy measures in (4) are unchanged by real symplectic conjugation. The conjugating matrices may diverge.

## Stable source metric and energy conservation

Suppose a sequence of curves of fixed topological type has a stable limit, with \(s\) original punctures and \(q\) nodes. On each component of the punctured normalization take its complete hyperbolic metric. Truncate each cusp by a horocycle of length \(\delta\), and let \(K_\delta\) be the union of the resulting compact cores. There are \(s+2q\) cusp ends. A cusp beyond a horocycle of length \(\delta\) has area exactly \(\delta\).

The source hyperbolic metrics converge on component compact subsets. One precise primary input is [Obitsu–Wolpert, *Grafting hyperbolic metrics and Eisenstein series*, Theorem 4 and §4](https://arxiv.org/pdf/0704.3169): their plumbing expansion allows unpaired original punctures and complex plumbing parameters, including twist. On compact subsets away from the nodes it gives convergence to the component metrics; the local curvature equation upgrades this to smooth convergence.

Embed \(K_\delta\) into the nearby curves using these component charts. Gauss–Bonnet gives equality between the area of each smooth curve and the sum of the full component areas, because Euler characteristic is additive after replacing a node by two punctures. Consequently

\[
\operatorname{Area}\bigl(U_j\setminus K_{\delta,j}\bigr)
=(s+2q)\delta+o_j(1).
\tag{5}
\]

This formulation does not require exact matching between cutoff curves in a plumbing chart and intrinsic horocycles on \(U_j\). It controls all new necks and all original cusps together. In the two-component case (1), \(s+2q=16\).

Combining (4) and (5),

\[
\limsup_{j\to\infty}
\int_{U_j\setminus K_{\delta,j}}\mu_{H,j}
\le C_H(s+2q)\delta.
\tag{6}
\]

The right side tends to zero as \(\delta\to0\). The [companion metric calculation](period-no-neck-energy.md) also gives a direct collar estimate and a conformal-cylinder version. Neither estimate requires finite monodromy, bounded integral bases, or a lower bound on the injectivity radius of a target quotient.

If the normalized period maps converge smoothly on the component compact subsets, (6) proves conservation of the total energy and of each arrow energy separately:

\[
\lim_j\int_{U_j}\mu_{p,q,j}
=\sum_v\int_{U_v}\mu_{p,q,v}.
\tag{7}
\]

The next section supplies that convergence, rather than retaining it as a hypothesis.

## Independently normalized component limit

Fix one component \(U_v\) of the punctured normalization and a basepoint \(x_v\). Choose nearby basepoints \(x_{v,j}\). Select real symplectic matrices \(g_{v,j}\) taking the period flags at these basepoints to one fixed flag \(F_*\in\mathbb D\). Such matrices exist by transitivity.

An invariant Riemannian metric on a homogeneous space is complete. Hence \((\mathbb D,g_{\mathbb D})\) is proper by Hopf–Rinow: closed bounded balls are compact. The quotient map \(G\to G/V=\mathbb D\), with \(V=\mathrm U(1)^2\) compact, is proper. In particular,

\[
\{g\in G:d_{\mathbb D}(F_*,gF_*)\le R\}
\quad\text{is compact for every }R<\infty.
\tag{8}
\]

Choose based generators for \(\pi_1(U_v,x_v)\), represented by paths lying in a fixed component compact subset. Their nearby representatives have uniformly bounded hyperbolic length by source-metric convergence. Equation (3) bounds the displacements of the normalized monodromy matrices at \(F_*\). Equation (8) therefore puts every generator matrix in a compact subset of \(G\). After a subsequence all generator matrices converge, and their relations persist; they define a representation \(\rho_v\).

On the universal cover of \(U_v\), exhaust by compact subsets reached by bounded families of paths from the chosen basepoint. The same contraction estimate bounds the normalized period images inside compact balls of \(\mathbb D\) and gives equicontinuity. Arzelà–Ascoli and a diagonal subsequence give locally uniform convergence. Holomorphic local coordinates and Cauchy estimates upgrade it to smooth convergence; the converging component complex structures cause no difficulty in the plumbing charts. The limit is a holomorphic map into \(\mathbb D\), not merely its compact dual, because its image on each such compact set stays in a compact subset of \(\mathbb D\). Horizontality is a closed first-order condition, and equivariance passes to the limit with the generator matrices.

Thus each component carries a real polarized VHS of the same Hodge numbers, possibly reducible or constant. No integral lattice for the limiting representation is asserted. No compatibility between the different matrices \(g_{v,j}\) at a node is required. There are finitely many components, so all these subsequences can be taken simultaneously. Smooth convergence of the flags implies smooth convergence of their Hodge metrics, Higgs fields, and individual arrow-energy measures. This proves the premise of (7).

## Fixed vector lemma

Let \(\mathbb V\) be any real polarized weight-three VHS of Hodge numbers \((1,1,1,1)\) on a punctured algebraic curve. If its local system has a nonzero invariant real vector, then

\[
\theta^{3,0}=0.
\tag{9}
\]

Indeed, the fixed-part theorem makes the entire invariant space \(W=H^0(U,\mathbb V)\) a constant polarized Hodge substructure, and gives an orthogonal decomposition into sub-VHS

\[
\mathbb V=W\oplus W^{\perp}.
\]

These assertions require no integral lattice; see [Landesman–Litt, Proposition 4.1.4(1)–(2)](https://arxiv.org/pdf/2202.00039), or [Esnault–Kerz, Theorem 5.1(iii)–(iv)](https://page.mi.fu-berlin.de/esnault/preprints/helene/152_non_ab_Hodge.pdf). The fact that the whole component is an algebraic punctured curve matters here; no analogous semisimplicity claim for an isolated analytic punctured disk is used.

Since the weight is odd and the polarization alternating, the nonzero polarized real space \(W\) has dimension two or four. If it has dimension four, the whole variation is constant. If it has dimension two, its Hodge types are either \((3,0)+(0,3)\) or \((2,1)+(1,2)\), because every total Hodge number is one. The source and target of \(\theta^{3,0}\) therefore lie in different summands of the displayed decomposition. The connection preserves those summands, so this arrow vanishes. This proves (9).

The fixed-vector property survives the normalizations above. Suppose all nearby component-subgroup representations fix a nonzero vector \(w_j\). After conjugation take

\[
u_j=\frac{g_{v,j}w_j}{\|g_{v,j}w_j\|}
\]

for any fixed Euclidean norm on \(V\). A subsequence converges to a unit vector \(u\). Every limiting generator fixes \(u\), because every normalized generator fixes \(u_j\). Hence (9) applies to the limiting component. Boundedness of \(g_{v,j}\) or of \(w_j\) is unnecessary.

## Proof of the uniform lower bound

The main-side group in (1) fixes \(e_2\): each of \(A_n,B_n,C\) fixes it. The tail-side group fixes \(e_1\): both \(U_n\) and \(D\) fix it, and therefore so does \(T_{0,n}\). These are pointwise fixed vectors for every \(n\).

Suppose contrary to (2) that a sequence of realizations has \(\ell_j(\gamma)\to0\). By compactness of the stable moduli of each cut side, pass to a stable limit including this node, allowing additional nodes on both sides. To choose stable component charts one may change markings inside each side and twist along \(\gamma\). Every resulting component subgroup is still a subgroup of one of the two original side groups, up to conjugacy. It therefore still has a fixed vector.

The normalized component limits constructed above all have invariant vectors, so their outer Higgs arrows vanish by (9). Equation (7) now gives

\[
\lim_j\int_{U_j}\mu_{3,0,j}=0.
\tag{10}
\]

On the other hand, the original chain has zero parabolic weights and positive top Hodge degree. Its Chern–Weil identity is

\[
\int_{U_j}\mu_{3,0,j}
=\deg E_j^{3,0}=a_j\ge1,
\tag{11}
\]

as established in [period-higgs-realization.md](period-higgs-realization.md#energy-constraint). Equations (10) and (11) contradict each other. This proves (2).

The same argument proves a useful general criterion: for fixed source topological type and this Hodge type, a separating curve whose two side groups each have an invariant vector cannot shrink along a sequence with outer-arrow energy bounded below by a positive constant. It is the subgroup condition, rather than a list of named peripheral matrices, that is invariant under a change of the relevant markings.

## Exact two-component comparison

If no further nodes occur, the stronger representation calculation in [period-node-semisimplification.md](period-node-semisimplification.md) identifies the limits exactly. The main and tail characters are independent of \(n\), since the whole restrictions are separately conjugate to their \(n=1\) versions. Thus whether \(n\) is fixed, bounded, or tends to infinity, any semisimple limits are

\[
\sigma\oplus\mathbf1\oplus\mathbf1,
\qquad\mathbf1^{\oplus4},
\]

respectively. The rank-two \(\sigma\) has twelve primitive elliptic cusp monodromies and contributes energy one; the tail contributes zero. Equations (7) and the original total energy \(4a+1\) would then give \(4a+1=1\). The earlier proposed defect \(4a\) is ruled out by (6). The outer-arrow argument above is preferable for further degenerations, since it needs neither a fixed character nor the exact energy-one calculation.

## Boundary component that can retain the top energy

For any stable degeneration of these variations, at least one normalized component must retain nonzero outer-arrow energy, by (7) and (11). The fixed-vector lemma gives a necessary representation-theoretic condition: its normalized limiting local system has no invariant vector. More strongly, a component whose nearby subgroup representations have any common fixed vector, even a varying one, cannot carry that energy.

For a degeneration described by the standard cyclic interval partitions of the displayed tuple, every branch not containing the MUM point is contained in a proper interval of the thirteen positive factors. Such an interval cannot contain both the first factor \(A_n\) and the last factor \(D\). Its vanishing vectors lie in a subspace of dimension at most three, so the transvection subgroup fixes a nonzero vector in the symplectic orthogonal complement. All normalized components on that branch have zero outer energy. Hence in this restricted class of degenerations the unique component containing the MUM point must retain all of the top-arrow energy.

For example, pinching the standard eleven-factor block \((C,B_n)^5,C\), with node product \(B_n^{-1}\), is also excluded uniformly: the block-side group fixes a vector, and its complementary group generated by \(T_{0,n},A_n,D\) fixes \(e_1\). This remains an exclusion after further degenerations by the same proof.

Arbitrary braid images of simple curves need not have side groups generated by the untransported vectors \(a,b,c,d\). No assertion that their spans have dimension at most three is made. To obtain a bound on \(n\), one must still control those possible shrinking curves or prove that every surviving degeneration has a component incapable of retaining the required outer energy. The current argument excludes the explicit escape and gives a general test, but it does not settle all boundary strata or deformation finiteness.
