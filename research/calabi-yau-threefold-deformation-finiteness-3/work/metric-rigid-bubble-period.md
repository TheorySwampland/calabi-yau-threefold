# Rigid period lattices and shrinking middle homology

Date: 2026-11-01. Status: new restrictions on actual smooth shrinking bubbles, with a complete period argument; awaiting independent review. No bubble-extraction theorem, uniform diameter bound, or nonexistence result for a rigid Picard-one threefold is obtained.

## Result

Let \(X_i\) be smooth strict projective CY threefolds with

\[
h^{2,1}(X_i)=0,
\qquad \int_{X_i}\omega_i^3=1,
\]

and let \(g_i\) be their Ricci-flat Kähler metrics. Suppose that, for \(r_i\to0\), there is actual pointed smooth Kähler convergence on compact subsets

\[
(X_i,r_i^{-2}g_i,p_i,J_i)
\longrightarrow(B,g_B,p,J_B).
\tag{1}
\]

The smooth limit \(B\) need not have an a priori conical end. Completeness may be added when invoking the \(L^2\) consequence below. No diameter or Picard-rank hypothesis is needed for the period argument.

Then:

* The intersection pairing on the ordinary compact-cycle homology \(H_3(B,\mathbf R)\) is identically zero. Equivalently,
  \[
  H_c^3(B,\mathbf R)\longrightarrow H^3(B,\mathbf R)
  \quad\text{is the zero map}.
  \tag{2}
  \]
* A limiting parallel holomorphic volume form \(\Omega_B\) has periods contained in one real line in \(\mathbf C\). Thus, for some phase \(\vartheta\),
  \[
  \operatorname{Im}(e^{-i\vartheta}\Omega_B)
  \quad\text{is de Rham exact on }B.
  \tag{3}
  \]
* If all \(X_i\) have the same rigid complex isomorphism type, then \(\Omega_B\) itself is de Rham exact.
* Under the actual scattering-end comparison retained in [metric-bubble-cohomology.md](metric-bubble-cohomology.md#actual-conical-end), (2) gives \(\mathcal H^3_{(2)}(B)=0\). In the additional Picard-one semismall-bubble sector of that note, all \(L^2\) harmonic forms consequently vanish.

These conclusions restrict the bubble's middle intersection and volume periods, not its ordinary middle Betti number. A one-dimensional radical, as in the deformed conifold, remains possible when the rigid compact varieties vary. The nonflat complete metric on \(\mathbf C^3\) discussed below also survives every displayed restriction.

## The exact rank-two period identity

Rigidity and the Hodge decomposition give

\[
H^3(X_i,\mathbf C)=H^{3,0}(X_i)\oplus H^{0,3}(X_i),
\qquad b_3(X_i)=2.
\tag{4}
\]

Choose the parallel holomorphic volume forms so that

\[
i\Omega_i\wedge\overline{\Omega_i}=\omega_i^3.
\tag{5}
\]

Their pointwise norms are then one fixed dimensional constant. The free lattice \(H_3(X_i,\mathbf Z)/\mathrm{tors}\) has a unimodular alternating pairing. Choose a symplectic basis \(A_i,B_i\), with a common orientation convention, and put

\[
a_i=\int_{A_i}\Omega_i,
\qquad b_i=\int_{B_i}\Omega_i.
\]

Poincaré duality and the bilinear relation give

\[
1=i\int_{X_i}\Omega_i\wedge\overline{\Omega_i}
=2\operatorname{Im}(\overline{a_i}b_i).
\tag{6}
\]

Changing the symplectic intersection convention changes both signs and has no effect on the argument. Consequently the period map

\[
P_i:H_3(X_i,\mathbf R)\longrightarrow\mathbf C,
\qquad c\longmapsto\int_c\Omega_i
\]

is a real linear isomorphism, and, for arbitrary real classes \(c,d\),

\[
2\operatorname{Im}\bigl(\overline{P_i(c)}P_i(d)\bigr)=c\cdot d.
\tag{7}
\]

This follows directly by expressing \(c,d\) in the basis \(A_i,B_i\); no bound on their coordinates is required. The normalized period lattice has covolume \(1/2\). The [inherited arithmetic realization note](../../calabi-yau-threefold-deformation-finiteness-2/work/rigid-arithmetic-realization.md) already distinguishes this fixed covolume from a lower bound for one nonzero period. We retain that distinction.

## Vanishing of the compact middle intersection

**Theorem 1.** Under (1), the middle intersection form on \(H_3(B,\mathbf R)\) is zero.

**Proof.** First take two integral homology classes represented by compact piecewise smooth three-cycles \(C,D\subset B\). Their supports, and small perturbations making them transverse, lie in one compact subset of \(B\). Smooth convergence supplies orientation-preserving embeddings of a neighborhood of that compact subset into \(X_i\) for all sufficiently large \(i\). Denote the transported cycles by \(C_i,D_i\).

The local intersections are unchanged by the embedding, and the cycles have no additional intersections outside its image. Thus

\[
[C_i]\cdot[D_i]=[C]\cdot[D]
\tag{8}
\]

as an integer, independent of \(i\). Meanwhile smooth convergence in the rescaled metric gives

\[
\operatorname{Mass}_{g_i}(C_i)+\operatorname{Mass}_{g_i}(D_i)
\le C_{C,D}r_i^3.
\tag{9}
\]

The pointwise norm bound from (5) therefore implies

\[
|P_i([C_i])|+|P_i([D_i])|\le C'_{C,D}r_i^3.
\tag{10}
\]

Applying (7) and (8) gives

\[
|[C]\cdot[D]|
\le C''_{C,D}r_i^6\longrightarrow0.
\tag{11}
\]

Hence this fixed intersection is zero. Every real homology class is a finite real linear combination of integral classes modulo torsion, so the same conclusion holds over \(\mathbf R\). ∎

The proof uses ordinary homology, whose singular cycles have compact support. It does not identify cycles at different scales without actual convergence embeddings. It also does not require the image of \(H_3(B)\) in any approximant to be injective.

**Corollary 2.** The map in (2) is zero.

**Proof.** Poincaré duality on the oriented six-manifold identifies \(H_c^3(B,\mathbf R)\) with ordinary \(H_3(B,\mathbf R)\). If \(\alpha\) is such a compactly supported class, evaluating its image in ordinary \(H^3\) on another compact cycle is exactly the middle intersection of their Poincaré-dual cycles. Theorem 1 makes every evaluation zero. The real de Rham pairing with ordinary homology detects a cohomology class, so the image of \(\alpha\) is zero. ∎

The rank of \(H_3(B)\) itself need not vanish: the entire group may be the radical of its intersection form. This is precisely why an ordinary third Betti number cannot be substituted for the map in (2).

## A common phase for all bubble periods

The rescaled forms

\[
\Omega_i'=r_i^{-3}\Omega_i
\tag{12}
\]

are parallel and have a common pointwise norm for \(r_i^{-2}g_i\). Choose phases so that their values in a smoothly converging unitary frame at the basepoint converge. Parallel transport and smooth Kähler convergence then give, after one diagonal subsequence, a nonzero parallel holomorphic form \(\Omega_B\) with

\[
\Omega_i'\longrightarrow\Omega_B
\quad\text{smoothly on every compact subset of }B.
\tag{13}
\]

**Proposition 3.** The real span of \(\{\int_C\Omega_B:[C]\in H_3(B,\mathbf R)\}\) has dimension at most one.

**Proof.** For the two fixed compact cycles above, Theorem 1 and (8) give \([C_i]\cdot[D_i]=0\) exactly for every sufficiently large \(i\). The period identity (7), divided by \(r_i^6\), therefore gives

\[
\operatorname{Im}\left(
\overline{\int_{C_i}\Omega_i'}\int_{D_i}\Omega_i'
\right)=0.
\]

Pass to the limit using (13). Thus every pair of bubble periods has zero real determinant. A real subspace of \(\mathbf C\) with this property has dimension at most one. ∎

Rotate this line to the real axis. Every period of \(\operatorname{Im}(e^{-i\vartheta}\Omega_B)\) then vanishes, which proves (3) by de Rham theory. If all periods vanish, \(\Omega_B\) is itself exact. No bound for the growth of a primitive at infinity is obtained.

For a compact oriented special Lagrangian three-cycle, its \(\Omega_B\)-period is a nonzero positive multiple of its volume times its phase. Proposition 3 therefore forces the phases of any two such cycles to agree modulo \(\pi\). This also excludes two disjoint compact special Lagrangians of different phases modulo \(\pi\); disjointness already makes their local intersection zero but does not by itself impose phase agreement on a general noncompact CY manifold.

## A stronger statement within one rigid class

**Proposition 4.** If all \(X_i\) are isomorphic as complex varieties to one fixed rigid \(X\), with the volume normalization in (5), then every fixed integral compact bubble cycle transports to a torsion class in \(H_3(X_i,\mathbf Z)\) for all sufficiently large \(i\). Moreover \(\Omega_B\) is de Rham exact.

**Proof.** Fix a normalized holomorphic volume form on \(X\). Under any chosen complex isomorphism \(X_i\simeq X\), the form \(\Omega_i\) differs from this form by a unit complex scalar. Its period lattice is consequently fixed up to rotation. That lattice is discrete and has a positive shortest nonzero length \(\ell_X>0\).

Equation (10) eventually makes the period of a fixed transported integral cycle smaller than \(\ell_X\), so the period is zero. Since the real period map is an isomorphism by (7), the integral class is torsion. Its rescaled period is still exactly zero; (13) then makes the corresponding \(\Omega_B\)-period zero. Apply this to each compact cycle and use de Rham theory. ∎

For the problem's exact smooth-projective relation, a rigid deformation class contains one complex isomorphism type; this is already proved in [rigid-geometric-selection.md](../../calabi-yau-threefold-deformation-finiteness-2/work/rigid-geometric-selection.md#consequence-for-geometric-selection). Thus Proposition 4 applies to arbitrary fixed-volume Kähler variation within one such class, including higher Picard rank. It does not give a common \(\ell_X\) across different rigid classes.

In particular, a shrinking bubble inside one fixed rigid class cannot contain a compact special Lagrangian cycle. Across different rigid classes, one shrinking nonzero period remains compatible with (6), so this stronger exclusion is unavailable.

## Square-integrable consequence

Assume \(B\) is complete and has the actual conical-end comparison required in [metric-bubble-cohomology.md](metric-bubble-cohomology.md#actual-conical-end): outside a compact subset, one fixed diffeomorphism identifies its metric with a metric uniformly comparable to \(dr^2+r^2h\) on a smooth compact link. The retained use of [Hausel–Hunsicker–Mazzeo, Theorem 1A, printed p. 4](https://arxiv.org/pdf/math/0207169v2#page=4) then gives

\[
\mathcal H^3_{(2)}(B)
\simeq\operatorname{im}(H_c^3(B,\mathbf R)\to H^3(B,\mathbf R))=0.
\tag{14}
\]

If the additional semismall affine-bubble hypotheses of the linked note hold, it already gives vanishing in every degree other than three. Equation (14) closes the remaining degree, so all \(L^2\) harmonic forms vanish in that combined sector. The actual end comparison remains necessary; a polynomial GH rate to a cone with singular link is not substituted for it.

## Why this does not force a global deformation

The results do not eliminate all nonflat complete bubbles. The [retained Stenzel model](../../calabi-yau-threefold-deformation-finiteness/work/primitive-unwrapped-stenzel-countermodel.md#1-the-stenzel-space-and-its-global-forms) on the smooth deformed conifold has the topology of \(T^*S^3\): its middle group has rank one and its skew intersection form is zero. Its one volume period is compatible with Proposition 3. More starkly, [Yang Li's complete Ricci-flat metric on \(\mathbf C^3\), Theorem 1.1](https://doi.org/10.1007/s00222-019-00861-w), is nonflat and has Euclidean volume growth, while

\[
H_3(\mathbf C^3)=0,
\qquad H^1(\mathbf C^3,T_{\mathbf C^3})=0.
\tag{15}
\]

The second equality is Cartan B for the coherent tangent sheaf on the Stein manifold. Thus nonflat complete Ricci-flat geometry does not by itself supply either compact middle homology or an infinitesimal deformation of the underlying complex manifold. This is a local-model limitation; no occurrence of Li's metric as a bubble of a compact rigid CY is asserted.

Even a locally smoothable contraction introduces a different deformation problem. For a projective small resolution \(Y\to\overline Y\) of a nodal CY with exceptional curves \(C_1,\ldots,C_N\), the image of the infinitesimal localization map from deformations of the singular target to its node parameters is

\[
\ker\left[\mathbf C^N\longrightarrow H^{2,2}(Y),
\quad(t_j)\longmapsto\sum_jt_j[C_j]\right].
\tag{16}
\]

This is Friedman's relation criterion in [Rollenske–Thomas, arXiv:0810.0141v3, §3, equation (3.2), printed p. 8](https://arxiv.org/pdf/0810.0141v3#page=8), translated from the blowup of the nodes to the small resolution. Independent exceptional classes kill all global local-smoothing parameters; simultaneous smoothing requires a relation with every coefficient nonzero, as in their Theorems 1.2–1.3. BTT for the smooth \(Y\) integrates its own \(H^1(T_Y)\) and does not remove the target's relation condition (16).

Nor does successful smoothing force \(H^1(T_Y)\ne0\). The actual rigid Beauville threefold with \((h^{1,1},h^{2,1})=(36,0)\) contracts 27 \((-1,-1)\)-curves; their relation space has dimension six, and the nodal target smooths to \((15,6)\). See [Filippini–Garbagnati, arXiv:1102.1854v2, Proposition 3.3 and §5, printed pp. 20–21](https://arxiv.org/pdf/1102.1854v2#page=20). This changes topology through the singular target, while the original smooth source stays rigid. It is an illustration of the deformation-space distinction, not a claim of a Picard-one contraction or a metric bubble realization.

The retained [rigid transition-isolation theorem](rigid-transition-isolation.md) separately excludes a projective canonical transition with a rigid Picard-one endpoint. The new period restriction here concerns actual shrinking regions and does not assume such a global transition. To turn it into a diameter bound would require either forcing an excluded bubble period configuration or proving that every possible remaining bubble generates a genuine global deformation. Neither step is established.
