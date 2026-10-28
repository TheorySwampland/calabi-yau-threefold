# Why a toric CY central fiber does not have a universal normal cap

Date: 2026-10-28. Status: a normality obstruction for the cone construction and a counterexample to universal proper log-CY realization preserving the dual complex. Deductions await independent review. This does not disprove finiteness of smooth projective CY3 deformation classes.

## Result

The proposed universal realization is false when it requires preserving the full dual complex:

\[
\begin{gathered}
X_0(B,\mathcal P,s)\text{ a projective toric slc CY3 central fiber}\\
\centernot\Longrightarrow
\text{a proper normal lc fourfold pair }(V,D),\quad
K_V+D\sim_{\mathbf Q}0,\quad
\mathcal D_{\mathrm{MR}}(V,D)\simeq B.
\end{gathered}
\tag{1}
\]

A flat Hantzsche–Wendt three-manifold supplies an actual Gross–Siebert input with projective strict smooth fibers, but its fundamental group has infinite profinite completion. Here strictness means the coherent-cohomology conditions of the present problem and does not assume simple connectedness. [Kollár–Xu, *The dual complex of Calabi–Yau pairs*, arXiv:1503.08320v2, Theorem 2(4)](https://arxiv.org/pdf/1503.08320v2), makes that completion finite for every proper lc log-CY pair whose dual complex has dimension at least two. This excludes the cap in (1), including a cap obtained by a crepant modification. The companion [global-cap note](affine-global-cap.md) also realizes the counterexample by an explicit free quotient of a Legendre-product degeneration.

The elementary cone construction exhibits the missing geometric condition directly. Coning over a nonnormal central fiber remains nonnormal; its normalization separates the component cones and adds conductor boundary. Even a normal cone over a smooth CY has an additional log canonical center at its vertex, so its full pair dual complex is not just the visible hyperplane section.

The conclusion concerns realization preserving \(B\) as the dual complex of the complete normal pair. It does not prohibit every embedding of \(X_0\) into a proper variety with unrelated boundary or different log canonical centers.

## Predecessor boundary

The pinned old unit at commit \(8fd695b\) already constructs proper normal Gorenstein lc projective cones over smooth CY3s in [primitive volume and the lc Fano boundary](../../calabi-yau-threefold-deformation-finiteness/work/general-primitive-volume.md). Its resolution, discrepancy and section-ring calculations are retained here. The [isolated-lc note](../../calabi-yau-threefold-deformation-finiteness/work/general-isolated-lc-bound.md) also records that affine cone smoothability need not globalize to smoothability of its projective cone.

The exact predecessor search found no statement that an arbitrary nonnormal toric CY central fiber can be capped by a proper normal log-CY pair preserving its dual complex. The point of the present note is the distinction between the smooth-base cone and that stronger central-fiber realization.

## The projective cone cannot repair normality

Let \(X_0\) be reduced and projective, \(L\) ample Cartier, and

\[
R=\bigoplus_{j\ge0}H^0(X_0,L^j),\qquad
C=\operatorname{Proj}R[z],\qquad\deg z=1.
\tag{2}
\]

Then \((z=0)\simeq X_0\). The affine chart \((z\ne0)\) is \(\operatorname{Spec}R\), with the homogeneous cone vertex as its distinguished point. Therefore

\[
C\text{ normal}\Longrightarrow R\text{ normal}
\Longrightarrow\operatorname{Proj}R=X_0\text{ normal}.
\tag{3}
\]

Thus if \(X_0\) is nonnormal, the proposed cap is nonnormal. More geometrically, away from the vertex the projective cone is the total space of \(L\) over \(X_0\); it retains the nonnormal double locus along a whole line-bundle direction. This defect is not confined to a removable isolated vertex.

Passing to \(L^r\), a Veronese section ring, or an embedding with better generation does not change (3), because the underlying Proj remains \(X_0\). Normal generation and normality of the ring are separate requirements when the base itself is nonnormal.

Even favorable canonical-module data do not solve this problem. Suppose, for example, that the section ring is Cohen–Macaulay with \(\omega_R\simeq R\). Adding a degree-one variable gives

\[
\omega_{R[z]}\simeq R[z](-1).
\tag{4}
\]

Consequently the cone has the expected formal adjunction identity \(K_C+(z=0)\sim0\), under the usual Cartier interpretation of \(\mathcal O_C(1)\). Nevertheless it fails the normality required of an lc ambient pair. Gorenstein symmetry, integrality of the polarization, and the anticanonical equation do not imply normality.

## Normalization changes the boundary problem

Write the normalization and conductor of the central fiber as

\[
\nu:\coprod_iX_i\longrightarrow X_0,
\qquad \Theta_i\subset X_i.
\]

For a toric log-CY central fiber, each \(X_i\) is a projective normal toric threefold and \(\Theta_i\) is its full toric boundary. The slc adjunction identity is

\[
K_{X_i}+\Theta_i\sim0.
\tag{5}
\]

Normalizing (2) gives the disjoint union of the normal component cones \(C_i\). The pullback of the putative log-CY equation includes their conductor divisors:

\[
K_{C_i}+X_i+\operatorname{Cone}(\Theta_i)\sim0.
\tag{6}
\]

Each pair in (6) is a complete toric fourfold with its toric boundary. After a toric dlt refinement its dual complex is a three-sphere. The original gluing between different \(X_i\), which encoded \(B\), has been removed. Retaining that gluing between component cones returns a nonnormal ambient space; dropping it gives different normal pairs. Normalization is therefore not a cap construction preserving the original \(X_0\) and \(B\).

This is the normalization-and-conductor distinction in the definition of slc singularities. It is not a failure of an index or a failure to choose a sufficiently divisible polarization.

## A normal smooth-base cone still has extra lc data

For comparison, let \(X\) be a smooth projective CY3 and form its normal projective cone \(V\) with hyperplane section \(D\simeq X\). The pinned cone construction gives a resolution

\[
f:Y=\mathbf P_X(\mathcal O_X\oplus L)\longrightarrow V.
\]

Let \(E\) be the negative section contracted to the vertex, and let \(D_Y\) be the disjoint positive section mapping to \(D\). Its canonical calculation is

\[
K_Y+D_Y+E=f^*(K_V+D)\sim0.
\tag{7}
\]

The vertex is a log canonical center with log discrepancy zero even though it is disjoint from the visible boundary \(D\). The two components of the crepant dlt boundary \(D_Y+E\) are disjoint. Hence

\[
\mathcal D_{\mathrm{MR}}(V,D)\simeq S^0.
\tag{8}
\]

This illustrates why an anticanonical hyperplane calculation must not be identified with preservation of the full pair dual complex. Kollár–Xu's invariant includes every coefficient-one divisor on a crepant dlt model, including divisors extracted from ambient lc centers; see Definition 1 and Theorem 13 of their paper.

## An actual flat-base obstruction to any universal cap

For a self-contained statement of the obstruction, take

\[
T=(\mathbf R/2\mathbf Z)^3
\]

and the two commuting involutions

\[
a(x,y,z)=(x+1,-y,-z),\qquad
b(x,y,z)=(-x,y+1,-z+1).
\tag{9}
\]

They generate \(G\simeq(\mathbf Z/2)^2\). Each nonidentity element translates by one in a coordinate on which its linear part is identity, so the action is free. The linear parts lie in \(\operatorname{SL}_3(\mathbf Z)\). Therefore \(B=T/G\) is a compact oriented integral-affine three-manifold without discriminant. It has a fourfold torus cover, so

\[
1\longrightarrow\mathbf Z^3\longrightarrow\pi_1(B)
\longrightarrow G\longrightarrow1.
\tag{10}
\]

The sublattices \(r\mathbf Z^3\) are normal, and their finite quotients have orders tending to infinity. Thus \(\widehat{\pi_1(B)}\) is infinite.

The linear sign representations have no invariant vectors or two-forms. Transfer from the torus gives

\[
H^1(B,\mathbf C)=H^2(B,\mathbf C)=0,
\qquad H^3(B,\mathbf C)=\mathbf C.
\tag{11}
\]

The unit cubical decomposition is preserved. Let \(f:\mathbf R\to\mathbf R\) linearly interpolate \(f(k)=k^2\) at integers, and put

\[
\varphi(x,y,z)=f(x)+f(y)+f(z).
\tag{12}
\]

Its slopes and positive bends are integral. The identities

\[
f(-x)=f(x),\qquad f(x+1)-f(x)=2x+1
\tag{13}
\]

show that (12) descends as a strictly convex integral multivalued PL polarization. The affine data are positive and simple, with no discriminant conditions to check.

Use [Gross–Siebert I, arXiv:math/0309070v3, Theorems 5.4 and 2.34, Proposition 2.37, and Theorem 2.39](https://arxiv.org/pdf/math/0309070v3), with trivial lifted gluing data. These give an actual projective toric central fiber \(X_0(B,\mathcal P,1)\), with trivial dualizing sheaf and the two vanishings in (11). For projectivity, the gluing obstruction of the identity data is the identity; there is no need to assume every gluing choice is unobstructed.

[Gross–Siebert, *From real affine geometry to complex geometry*, arXiv:math/0703822v3, Theorem 1.30 and Corollary 1.31](https://arxiv.org/pdf/math/0703822v3), then supplies projective reconstruction. With no affine discriminant this is the smooth Mumford situation, discussed in introduction remark (1). Thus this is a toric CY degeneration with actual smooth projective strict CY3 fibers. Toroidal dlt refinement subdivides its cell complex and preserves its PL space \(B\). No identification with a conjectural topological SYZ compactification is needed.

Suppose a proper normal lc pair \((V,D)\) with \(K_V+D\sim_{\mathbf Q}0\) realized this \(B\) as its full dual complex. Its dual dimension would be three. Kollár–Xu Theorem 2(4) would make \(\widehat{\pi_1(B)}\) finite, contradicting (10). This proves (1). Their Proposition 5 supplies a stronger low-dimensional sphere-quotient conclusion, but the finite-profinite statement alone suffices.

For a direct algebraic realization, the [global-cap note](affine-global-cap.md) uses the Legendre family \(E_t:y^2=x(x-1)(x-t)\) and the two-torsion section \((0,0)\). After resolving its \(I_2\) fiber, that section meets the nonidentity component; translation interchanges both components and both nodes. The product action corresponding to (9) is therefore free on the entire product degeneration, not merely its generic fiber, and its central dual complex is precisely \(B\).

The complex Hantzsche–Wendt fibers are members of the known abelian-cover sector. They serve here to distinguish allowable degeneration bases from allowable dual complexes of proper normal log-CY pairs, not to produce infinitely many CY deformation classes.

## Why deformation and Rees constructions do not restore the implication

A normal projective-over-a-disk smoothing total space is a local four-dimensional ambient space for its central fiber. The central fiber is Cartier with trivial normal bundle, and in the Gorenstein log-CY situation the expected local adjunction is available. Properness over a disk or a complete DVR is not properness over \(\mathbf C\). The flat example above shows that no general compactification preserving both log triviality and the same full dual complex can be inferred from this local ambient space.

Deformation to the normal cone starts with a chosen embedding. If \(X_0\) is already Cartier in a normal fourfold, it uses the ambient whose existence is being sought; if one starts with an arbitrary high-dimensional projective embedding, it does not produce a fourfold without an additional extension construction. The normal-cone component itself retains the nonnormal base. A normalized Rees algebra can change the ambient geometry, but supplies no automatic equality \(K+D\sim0\) or preservation of the conductor gluing and full dual complex.

There is also a simple numerical distinction for a proposed projective family compactification. Suppose \(f:Y\to C\) is a flat Gorenstein family over a complete smooth curve, with

\[
\omega_{Y/C}\simeq f^*\lambda
\]

for a line bundle \(\lambda\), and let \(D\) be the sum of \(s\) distinct reduced whole fibers. Then

\[
K_Y+D\sim f^*\!\left(K_C+\lambda+\sum_{j=1}^s p_j\right).
\tag{14}
\]

With connected fibers, log triviality imposes

\[
\deg\lambda=2-2g(C)-s.
\tag{15}
\]

In particular, a one-fiber cap over \(\mathbf P^1\) requires Hodge-line degree one. This is a global constraint absent from a formal neighborhood of a single degeneration. Equation (15) is only stated under its displayed relative-canonical hypothesis; it is not used as a general canonical bundle formula for arbitrary singular compactifications.

## Consequence for the geometric route

The local toric and log reconstruction package can genuinely produce smooth projective strict CY3 degenerations whose bases cannot occur as dual complexes of proper normal log-CY pairs. Applying a global dual-complex theorem to all such bases would therefore assume a false cap principle.

Cone, normalization, and Rees constructions do not bypass this obstruction. Any restricted cap theorem usable for the spherical residual must add hypotheses that exclude the flat example and must preserve the full crepant pair dual complex, including ambient lc centers. No such restricted universal realization has been established here.
