# A Lebesgue dichotomy for the Green current

Date: 2026-10-14. Status: a new consequence of quantitative hypersurface approximation and Green-ray rigidity. Each actual hypersurface Green current is either absolutely continuous or purely singular with respect to smooth volume. In the one-point continuous quotient case, all the Green currents have the same type; the companion singular-overlap theorem excludes the singular alternative. A geometric product argument then makes the common Green square absolutely continuous. This does not determine the type of a canonical square or identify it with the Green square.

## Setting

Continuation, 2026-10-16: [the full-pencil theorem](quotient-null-full-pencil.md) removes the scalar pencil alternative and identifies one common positive-volume carrier. It yields a [measurable coframe](quotient-null-ac-coframe.md), a [weighted fractional shape estimate](quotient-null-pencil-besov.md), and a [common absolutely continuous maximal-entropy measure](quotient-null-volume-entropy.md). Neighborhood regularity and canonical-square identification remain unproved.

Use the accepted residual threefold, a smooth positive volume measure \(\mu\), and a fixed Kähler form \(h\). Absolute continuity of an order-zero current means absolute continuity of its coefficient measures, equivalently its positive trace measure, relative to \(\mu\). Singularity has the corresponding meaning. These properties are independent of the choice of smooth positive volume and Kähler trace.

For an actual Green current \(U\), retain the accepted inputs

\[
f^*U=\lambda U,\qquad \lambda>1,\qquad [U]=\alpha,
\tag{1}
\]

where the \(\lambda\)-eigenspace on \(H^{1,1}(X,\mathbf R)\) is one-dimensional. The class \(\alpha\) has the unique positive representative \(U\), by [Green-ray rigidity](quotient-null-rigidity.md). The current has Hölder potentials and compatible hypersurface plaques.

The [quantitative approximation](quotient-null-transversality.md) supplies positive closed uniformly laminar graph currents \(U_{r,Q}\le U\) inside grid cells, with

\[
\sum_Q\|U-U_{r,Q}\|_Q\le Cr^2.
\tag{2}
\]

As in [saturated restriction](quotient-null-mixed-lamination.md#a-saturated-restriction-is-closed), finitely many translated grids admit a subordinate partition of unity \(\chi_{r,Q}\), with bounded overlap, covering any prescribed compact set and satisfying

\[
|d\chi_{r,Q}|\le C/r.
\tag{3}
\]

The bound (2) remains valid after this fixed finite enlargement. No canonical-current regularity is used below.

## Lebesgue decomposition in a graph box

**Lemma.** The absolutely continuous and singular parts of a positive closed uniformly laminar hypersurface graph current are closed within its graph box.

**Proof.** Write the current on a smaller box as

\[
V=\int_K[H_a]\,d\nu(a),\qquad
H_a=\{(z,F_a(z)):z\in B\subset\mathbf C^2\},
\qquad F_a(0)=a,
\tag{4}
\]

where \(K\) is a compact subset of a one-dimensional complex transversal. The graphs are pairwise disjoint and vary continuously in their compact-open topology.

For every fixed \(z\) in the smaller base, the holonomy \(a\mapsto F_a(z)\) is the restriction of a quasiconformal map between planar neighborhoods. Indeed, restrict the holomorphic motion to a complex disk in the base through \(0\) and \(z\), and apply the one-parameter \(\lambda\)-lemma. Both this map and its inverse preserve sets of planar Lebesgue measure zero. The precise planar input is recorded in [Cantat–Dupont, §4.1.1, Lemma 4.1, and §4.1.2, pp. 21–22](https://perso.univ-rennes1.fr/christophe.dupont/Articles/kummer-rigidity.pdf#page=21). Only that local holonomy statement is used, not their surface dynamical rigidity theorem.

Extend \(\nu\) by zero on the transversal and decompose it as

\[
\nu=f(a)\,dA(a)+\nu_s.
\tag{5}
\]

Integrating the same graphs against the two measures gives positive closed currents \(V_a,V_s\). The trace of a graph is a smooth positive density times base volume; on smaller graph boxes that density is bounded above and below uniformly, by the graph derivative bound.

If \(E\) is an ambient volume-null Borel set, almost every base slice \(E_z\) has planar area zero. The inverse holonomy sends \(E_z\) to an area-zero set. Fubini applied first in the graph parameter and then in the base therefore gives \(\|V_a\|(E)=0\).

Choose an area-zero Borel set \(N\) carrying \(\nu_s\). Its saturated graph union

\[
A_N=\{(z,F_a(z)):z\in B, a\in N\cap K\}
\tag{6}
\]

is Borel, since the graph parametrization is continuous and injective. Each base slice has planar area zero by the forward holonomy property, so \(A_N\) has ambient volume zero. It carries \(V_s\). Thus \(V_a,V_s\) are exactly the Lebesgue parts of \(V\), and they are closed because their transverse weights are constant on each entire plaque. \(\square\)

Both directions of absolute continuity of holonomy matter: the forward direction identifies the singular part, and the inverse direction identifies the absolutely continuous part. This argument is specific to complex codimension one, whose transverse holonomy is planar.

## Global closedness and dynamical purity

Write the coefficientwise Lebesgue decomposition of \(U\) as

\[
U=U_a+U_s.
\tag{7}
\]

At this stage these are positive order-zero currents. Closedness must be proved.

**Proposition.** Both currents in (7) are closed.

**Proof.** For \(b=a,s\), let \((U_{r,Q})_b\) be the corresponding Lebesgue part inside its cell. The local lemma makes it closed there. Lebesgue decomposition is a positive linear projection on measure coefficients, so

\[
0\le U_b-(U_{r,Q})_b=(U-U_{r,Q})_b,
\qquad
\sum_Q\|U_b-(U_{r,Q})_b\|_Q\le Cr^2.
\tag{8}
\]

For a smooth compactly supported test form \(\zeta\), use the partition in (3). Cellwise closedness gives

\[
\begin{aligned}
\langle U_b,d\zeta\rangle
&=\sum_Q\langle U_b,d(\chi_{r,Q}\zeta)\rangle\\
&=\sum_Q\langle U_b-(U_{r,Q})_b,
                      d(\chi_{r,Q}\zeta)\rangle.
\end{aligned}
\tag{9}
\]

Its absolute value is at most \(C_\zeta(1+r^{-1})Cr^2\), which tends to zero. Thus \(dU_b=0\). Apply this in a chart cover. \(\square\)

**Theorem.** Every actual Green current is either absolutely continuous or purely singular with respect to smooth volume.

**Proof.** A holomorphic automorphism and its inverse preserve smooth-volume null sets. Therefore (1) and uniqueness of Lebesgue decomposition give

\[
f^*U_a=\lambda U_a,\qquad f^*U_s=\lambda U_s.
\tag{10}
\]

By the proposition, their cohomology classes are defined. The simple eigenspace in (1) gives \([U_a]=c\alpha\). Pairing with \(h^2\) shows \(0\le c\le1\). If \(c=0\), positivity and zero mass imply \(U_a=0\). If \(c>0\), Green-ray uniqueness applied to \(c^{-1}U_a\) gives \(U_a=cU\). The latter current is absolutely continuous, so \(U\) is absolutely continuous and its singular part vanishes. Thus the intermediate values cannot occur. \(\square\)

The proof requires closedness of the two Lebesgue parts; it would be invalid for arbitrary positive closed currents if that step were omitted. It does not infer a regularity property from cohomology alone.

## One type in the one-point quotient case

Assume now that the [continuous potential quotient](quotient-null-potential-quotient.md#the-one-point-alternative) is a point. Its theorem gives a linear current-valued map

\[
L:W\longrightarrow\{\text{closed currents with Hölder potentials}\},
\qquad L(\alpha)=T_\alpha
\tag{11}
\]

for every actual Green ray, with three independent Green classes spanning \(W\). It also supplies infinitely many distinct Green rays on the irreducible projective null conic.

**Corollary.** All these Green currents are absolutely continuous, or all are purely singular. Accordingly, every current in the finite-dimensional space \(L(W)\) has absolutely continuous coefficients, or every current in that space has singular coefficients.

**Proof.** Choose three independent Green classes \(\alpha_i\). Taking the absolutely continuous part is linear on order-zero currents. The preceding theorem says

\[
(T_{\alpha_i})_a=\varepsilon_iT_{\alpha_i},
\qquad \varepsilon_i\in\{0,1\}.
\]

Consequently there is a linear endomorphism \(A\) of \(W\), defined by \(A\alpha_i=\varepsilon_i\alpha_i\), such that

\[
(L(v))_a=L(Av)\qquad(v\in W).
\tag{12}
\]

For every other Green ray \(\alpha\), the same purity theorem and injectivity of \(L\) give \(A\alpha=0\) or \(A\alpha=\alpha\). If \(A\) were neither zero nor the identity, its two eigenspaces would have dimensions one and two. Their projectivizations meet the irreducible null conic in finitely many points, contradicting the infinite set of actual Green rays. Thus \(A=0\) or \(A=I\), proving the assertion. \(\square\)

In the singular alternative, three basis currents are carried by the union of three ambient volume-null Borel sets. The same set carries every \(L(v)\). A countable union of its group translates can be used if an invariant null carrier is desired.

## A common null carrier for bounded mixed products

**Proposition.** If an actual Green current \(U\) is purely singular, there is a Borel set \(A_U\subset X\), with \(\mu(A_U)=0\), such that

\[
\mathbf1_{X\setminus A_U}(U\wedge P)=0
\tag{13}
\]

for every positive closed \((1,1)\)-current \(P\) with locally bounded potentials. The set can be chosen from the Green graph approximation, independently of \(P\).

**Proof.** Fix countably many scales and the finite translated-grid covers in a countable collection of relatively compact charts. Every \(U_{r,Q}\le U\) is purely singular. By the graph-box lemma, its transverse measure is singular with respect to planar area. Choose a full-measure area-zero transverse set and let \(A_{r,Q}\) be its saturated graph union (6). It is ambient volume-null.

The bounded-potential restriction formula gives, locally writing \(P=dd^cp\),

\[
U_{r,Q}\wedge P
=\int(\iota_a)_*dd^c(p|_{H_a})\,d\nu(a).
\tag{14}
\]

This current is carried by \(A_{r,Q}\), for every such \(P\). Let \(A_U\) be the countable union of these sets. The [mixed-carrier exhaustion](quotient-null-mixed-carrier.md), in the fixed partition-of-unity version used for [product commutation](quotient-null-mixed-lamination.md#product-commutation), gives

\[
\sum_Q\chi_{r,Q}(U_{r,Q}\wedge P)
\longrightarrow U\wedge P
\tag{15}
\]

in trace mass on compact subsets. Each approximant is carried by \(A_U\). Mass convergence, unlike merely weak convergence, passes this property to the limit. This proves (13). \(\square\)

In particular, for a purely singular Green current \(T_\alpha\), every mixed product \(T_\alpha\wedge\mathsf P_D\) has singular trace relative to \(\mu\). Taking a further countable union gives one null carrier for any prescribed countable singular Green collection and all of these mixed products. This assertion does not require the continuous quotient to be a point.

## Absolute continuity of a Green pair product

**Proposition.** If two actual Green currents \(U,V\) are absolutely continuous, then \(U\wedge V\) has absolutely continuous coefficients as a curve current.

**Proof.** Their uniformly laminar subcurrents in (2) are absolutely continuous by domination. The graph-box lemma then identifies their transverse measures as absolutely continuous with respect to planar area. The [transverse-pair exhaustion theorem](quotient-null-transversality.md#transverse-pair-coverage) reduces the assertion to a product of two such uniformly laminar subcurrents on a box where the relevant hypersurface plaques are uniformly transverse. Its approximation is in trace mass, so absolute continuity will pass from these products to the full product.

Choose coordinates \((z,w,t)\) in such a box. After shrinking the supported graph families, their intersection curves are graphs over \(t\), and the hypersurfaces are respectively graphs over \((z,t)\) and \((w,t)\). Denote their transverse measures by \(\nu_1,\nu_2\ll dA\), and their pairwise intersection curves by \(\Gamma_{a,b}\). The geometric product formula is

\[
U_0\wedge V_0=\int[\Gamma_{a,b}]\,d\nu_1(a)\,d\nu_2(b).
\tag{16}
\]

For fixed \(t\), this is the intersection of two transverse holomorphic curve laminations in a bidisk. On a first-family leaf, holonomy of the second family from a fixed complex transversal to that leaf is quasiconformal. It therefore sends \(\nu_2\) to a measure absolutely continuous with respect to leaf area. Meanwhile, the first family's holonomy and \(\nu_1\ll dA\) show, by the two Fubini arguments in the graph-box lemma, that a bidisk volume-null set meets almost every first-family leaf in an area-null set. The image of \(\nu_1\otimes\nu_2\) under the intersection map is consequently absolutely continuous on this \(t\)-slice.

Finally, graph area on \(\Gamma_{a,b}\) is a smooth positive density times \(dA(t)\), bounded on smaller uniform graph boxes. If an ambient Borel set has volume zero, its \(t\)-slices have volume zero for almost every \(t\). The preceding paragraph and Fubini give zero trace mass in (16). A countable cover of the transverse regular intersections proves absolute continuity of every geometric approximant; their mass exhaustion proves the proposition. \(\square\)

This is a geometric product argument. Absolute continuity of two arbitrary bounded-potential currents alone is not used as a sufficient condition for absolute continuity of their Bedford–Taylor product.

**One-point consequence.** The [singular-overlap theorem](quotient-null-singular-overlap.md#the-one-point-quotient-excludes-a-singular-green-current) proves that, when \(Q\) is a point, every actual Green current is absolutely continuous. Its extra inputs are the singular-polar theorem of De Philippis–Rindler and the tangency-finiteness theorem of Eremenko–Gabrielov. The proposition above therefore gives

\[
\boxed{
Q=\{\mathrm{point}\}
\quad\Longrightarrow\quad
T_\alpha\text{ and }R_*\text{ have absolutely continuous coefficients}.
}
\tag{17}
\]

Here \(R_*\) is the common invariant laminar Green square from the one-point quotient theorem. Its equality with a positive multiple of \(T_+\wedge T_-\) supplies the assertion in (17). No claim that its density is positive almost everywhere is included.

## Remaining comparison

The common Green square need not have the same ambient measure as \(\mu\), even when canonical currents are eventually identified. The existing equality is a law on the intrinsic potential sigma-algebra \(\mathcal S\). For a singular Green current in the non-point branch, (13) does not make its carrier \(A_U\) an element of \(\mathcal S\). The canonical law therefore cannot be applied to that null carrier without an additional measurability argument.

In the one-point branch, (17) gives \(L^1\) coefficient densities for the Green currents and their common square. It gives neither smoothness nor a positive lower density, and does not transfer absolute continuity to a bounded canonical representative. The [envelope reduction](quotient-null-envelope-gap.md) retains the separate continuity problem.

Thus the new dichotomy and singular-overlap theorem give actual Green regularity in the one-point branch, and an ambient volume-null mixed carrier whenever a singular Green current occurs. Canonical-square identification remains open.

Further consequences now include a [conditioning-truncated amplitude estimate and whole-ball angular regularity criterion](quotient-null-pencil-amplitude.md), [constant pullbacks on almost every entire Pesin curve](quotient-null-pesin-affine.md), and an [invariant transverse neutral tensor](quotient-null-transverse-metric.md). They do not yet give an open smooth patch. The [branched model](quotient-null-branched-pencil.md) prevents an unconditional ambient \(L^2\) amplitude bound; the [recurrent center model](quotient-null-recurrent-center.md) shows that even smoothness, finite invariant volume and non-elementary recurrence do not alone force the center to be holomorphic. Its global biregular extension fails at a precisely identified boundary.
