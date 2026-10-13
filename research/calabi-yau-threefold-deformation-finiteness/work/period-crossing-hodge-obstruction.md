# Hodge obstruction for the constant crossing component

Date: 2026-10-14. The [constant component crossing the identity-tail curve](period-crossing-building.md) is dense and has bounded integral characters, but it cannot itself underlie a polarized real VHS of weight three and Hodge numbers \((1,1,1,1)\). Its vanishing standard parabolic cohomology forces an everywhere nonzero middle Higgs arrow, which contradicts its explicit monodromy kernel by Filip's theorem.

This excludes a stable limit retaining that entire component. It does not yet exclude further degeneration of this side, and it does not bound the parameter \(n\).

## Representation

Use the notation of the crossing construction. The component is a six-punctured rational curve with product-one tuple

\[
(W,D,S,U,V,Q),\qquad
Q=(WDSUV)^{-1},\qquad R=(SUV)^{-1}.
\tag{1}
\]

The first five entries are positive rank-one transvections, and

\[
\chi_Q(x)=(x-1)^2(x^2-x+1),\qquad Q^6=R^6.
\tag{2}
\]

The two-dimensional generalized \(1\)-eigenspace of \(Q\) has one nontrivial Jordan block. The other two eigenvalues are \(\zeta_6,\zeta_6^{-1}\). The subgroup is absolutely irreducible and Zariski dense, as proved by the exact certificate in the construction note.

For a semisimple rank-four local system on a punctured sphere with no invariant vectors, the standard parabolic cohomology has dimension

\[
\dim H^1_{\mathrm{par}}=\sum_i\operatorname{rank}(T_i-I)-8.
\]

The five transvections have rank one and \(Q-I\) has rank three, so

\[
H^1_{\mathrm{par}}(U,\mathbb V)=0.
\tag{3}
\]

This is the standard local system, not its adjoint representation. Equation (3) therefore does not assert rigidity of the character variety.

## Middle intersection-Higgs complex

Suppose a polarized real CY-type variation realizes (1). At each of the five unipotent punctures, the rank-one polarized nilpotent has its nonzero Hodge residue in the middle arrow

\[
\beta:E^{2,1}\longrightarrow E^{1,2}\otimes K_{\log}.
\]

At the remaining puncture, pass locally to the sixth-root cover. By (2), its nilpotent part is the same positive rank-one type. The semisimple part is the identity on this two-dimensional nilpotent block. The two middle Hodge lines consequently have parabolic weight zero; the nontrivial eigenvalues occupy the two outer Hodge lines. One can also see this directly from the rank-one limiting mixed Hodge structure: its length-two primitive block has types \((2,2)\) and \((1,1)\), which give the middle two graded Hodge lines. The remaining pure weight-three plane has types \((3,0)\) and \((0,3)\).

Write \(M=E^{2,1}\) for its ordinary Deligne-extended line bundle. Since all its parabolic weights are zero, the extended middle partner is \(M^{-1}\). Let \(\Sigma\) denote the six punctures. The middle summand of the intersection, or \(L^2\), Higgs complex is

\[
\left[M(-\Sigma)\xrightarrow{\beta}M^{-1}\otimes K_C\right].
\tag{4}
\]

Here is the local calculation at every puncture, including the mixed sixth-order one. In the nilpotent block, the monodromy-weight degrees of the source and target middle lines are \(+1\) and \(-1\). The local intersection complex uses \(W_0+tE\) in degree zero and \((W_{-2}+tE)\,dt/t\) in degree one. Its middle source is therefore \(tM\), and its target is \(tM^{-1}\,dt/t=M^{-1}\,dt\). The coefficient of the map in these two generators is the nonzero logarithmic middle residue. The outer eigenspaces with eigenvalues different from one do not alter this middle summand.

These local intersection-complex and Hodge-decomposition rules are the ones recalled in [Hollborn–Müller-Stach, §1, pp. 2–3](https://arxiv.org/pdf/1302.3047), from Zucker's \(L^2\) theory. Their simplified Theorem 4.3 is not being applied to the mixed node: its stated assumption excludes such mixed eigenvalue behavior. The calculation above instead uses the generalized \(1\)-eigenspace for the middle block directly.

The map in (4) is nonzero and hence injective. Its cokernel is a torsion sheaf, and the hypercohomology of (4) in degree one is its space of global sections. This hypercohomology is the \((2,2)\) Hodge summand of (3), so it vanishes. The cokernel is therefore zero. Equivalently,

\[
\boxed{\beta:M\xrightarrow{\sim}M^{-1}\otimes K_C(\Sigma).}
\tag{5}
\]

In particular, \(\deg M=2\), and the middle arrow has no interior zero. The conclusion uses the entire zero parabolic cohomology, rather than a degree estimate alone.

## Kernel contradiction

Let \(x_W,x_D,x_S,x_U,x_V\) be the five free peripheral generators after eliminating the sixth generator. Since \(SUV=R^{-1}\) and \(R\) commutes with \(W\), the nonempty freely reduced word

\[
\eta=[x_W,x_Sx_Ux_V]
\tag{6}
\]

lies in the monodromy kernel. It is a nontrivial infinite-order element of this free group.

Take the degree-six cyclic cover branched at the \(Q\)-puncture and one of the original conifold punctures. Its restriction to the open curve is a finite unramified cover, and all peripheral monodromies upstairs are now unipotent positive transvections. Because the middle weights downstairs are zero, its Deligne middle lines pull back without correction. The logarithmic cotangent also pulls back, so (5) remains an isomorphism upstairs.

The pulled-back variation satisfies Assumption A in [Filip, Definition 2.1.9](https://arxiv.org/html/2110.07533v2#S2.SS1). His Theorem 2 gives a singular-value gap tending to infinity along elements whose hyperbolic displacement tends to infinity. Some positive power \(\eta^k\) belongs to the finite-index covering group, and all its positive powers have identity monodromy. Their hyperbolic displacements are unbounded. This contradicts the theorem. Filip also explicitly treats finite covers and elliptic parts in §2.1.16; the concrete cover here reduces directly to his unipotent formulation.

Thus (1) has no polarized real CY-type realization on any six-punctured rational curve.

## Consequence for degeneration

Suppose the fixed crossing curve \(\delta\) from the construction note is pinched in a sequence of hypothetical ten-puncture realizations. If its constant side remains a single smooth component after normalization of the stable source, independently normalized component compactness supplies a pure polarized CY-type variation on that side. This is impossible by the preceding theorem.

The statement also permits internal marking changes while this side remains in a compact part of its six-pointed moduli space. Indeed, normalized generator matrices and hence a finite trace-generating set of character coordinates stay bounded. Those coordinates are integers, so a subsequence has constant character. The finite trace-generation assertion follows from [Sikora, Theorem 3, Theorem 5 and Corollary 7](https://arxiv.org/html/1106.4837v4#S2). Every original representation on that side is an absolutely irreducible mapping-class transform of (1); the stabilized character therefore identifies the semisimple limit with one such transform. Its nontrivial kernel and its peripheral block types persist, and the same argument applies.

Consequently any hypothetical sequence with \(\ell(\delta)\to0\) must also degenerate the constant side. Arbitrary further degeneration of the other side is irrelevant to this conclusion. No positive lower bound for \(\ell(\delta)\) without the constant-side compactness condition is proved here.

The [crossing construction](period-crossing-building.md) remains useful despite this Hodge obstruction: bounded character and a quasi-unipotent node do not themselves force a fixed part. The additional zero-parabolic-cohomology and monodromy-kernel argument is essential for this particular component. It does not classify all crossing components or show that all their possible further decompositions have zero outer energy.

## Further degeneration continuation

The [constant-group congruence](period-crossing-congruence.md) and [parabolic tree formula](period-tree-parabolic-index.md) force every component away from the \(Q\)-root to have zero outer Higgs arrow. The [root-node analysis](period-constant-root-pair.md) excludes every positive-energy root with a two-conifold branch; only two retained conifolds and one three-conifold branch remain. Its middle arrow is invertible, but its own group kernel and positivity of the full constant side's outer energy remain unproved. This sharpens, without completing, the further-degeneration problem.
