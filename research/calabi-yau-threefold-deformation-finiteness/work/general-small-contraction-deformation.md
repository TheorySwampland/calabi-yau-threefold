# Projective deformation of a small contraction

Date: 2026-10-25. Status: an actual obstruction to universal nodal deformation, lying at virtual Euler number zero, and a sufficient localization criterion for the deformation route. The new deductions await independent review. They do not settle unrestricted deformation finiteness.

Continuation: [null incidence and ample-section transfer](general-null-incidence-selection.md) shows that the ample-section condition is preserved by a small morphism. In the singular terminal small-target setup, zero virtual Euler number gives a smooth source with positive Euler number, so the smooth selector applies after this transfer. The nodalization obstruction below therefore leaves no selector gap under the stated ample-section condition.

## Result

Let \(f:X\to Y\) be a nontrivial projective small crepant contraction from a smooth strict projective Calabi–Yau threefold. A deformation of the target to nodes need not lift to a deformation of this smooth resolution. In fact, even when \(Y\) is smoothable and

\[
\eta_{\mathrm{vir}}(Y)=0,
\tag{1}
\]

there need not be any global deformation of the morphism whose target is nodal. Consequently, [nodal Grassmannian selection](general-nodal-grassmann-selection.md) cannot be extended to the remaining terminal case by asserting universal nodal deformation of the source and contraction.

A sufficient positive condition is surjectivity of the localization map

\[
\lambda_f:H^1(X,T_X)\longrightarrow
\bigoplus_{p\in\operatorname{Sing}Y}
H^1(V_p,T_{V_p}),
\qquad V_p=f^{-1}(U_p),
\tag{2}
\]

where \(U_p\) are sufficiently small Stein neighborhoods. Under (2), there is an actual projective deformation of \(f\) with smooth projective source and a nonempty nodal general target. Thus the established nodal selector and specialization apply, including at (1), provided the nef Chern-zero class and ample-section hypotheses hold.

Surjectivity is sufficient, not necessary. The necessary geometric issue is whether the global deformation image reaches the simultaneous local splitting locus.

## What local splitting supplies

[Wilson, *Symplectic Deformations of Calabi–Yau threefolds*, Proposition 1.1 and its proof](https://arxiv.org/pdf/alg-geom/9707007#page=5) construct a holomorphic deformation of a neighborhood of a connected exceptional fiber into a positive number of disjoint \((-1,-1)\)-curves. The corresponding local target has only nodes. The proof uses the local smooth small resolution of a cDV singularity.

Wilson then patches the local structures by a smooth partition of unity. The resulting global structure is almost complex, integrable near the exceptional curves; it is not asserted to be globally holomorphic. The opening of his §2 explicitly distinguishes the proposed global holomorphic splitting from the proved local statement. The local deformation and its Gromov–Witten count therefore do not by themselves produce the projective family required for specialization of algebraic divisor classes.

## Obstruction at virtual Euler number zero

The following established facts are from [Rossi, *A small and non-simple geometric transition*, Proposition 4, Theorems 4–5 and §4](https://arxiv.org/pdf/1211.6329).

* The self-fiber product \(Y=S\times_{\mathbf P^1}S\), for the rational elliptic surface \(S\) with six cuspidal fibers, has six singularities locally of the form \(xy=z^3-t^3\).
* It has a smooth strict projective small resolution \(X\). Each exceptional fiber consists of two intersecting rational curves. Its Hodge numbers are \((h^{1,1},h^{2,1})=(21,3)\), and \(Y\) smooths projectively to a threefold with Hodge numbers \((19,19)\).
* Every global deformation of \(X\) induces a trivial deformation of each exceptional neighborhood. The local splitting direction exists, but is absent from the global image.

The source therefore has

\[
e(X)=2(21-3)=36.
\tag{3}
\]

For the local equation \(xy-z^3+t^3=0\), the Jacobian algebra is

\[
\mathbf C[z,t]/(z^2,t^2),
\]

so the Milnor number is four. A union of two projective lines meeting once has Euler characteristic three. The [virtual defect formula](general-terminal-deformation-selection.md#the-virtual-sign) consequently gives

\[
\eta_{\mathrm{vir}}(Y)
=36-6\bigl(4+3-1\bigr)=0.
\tag{4}
\]

The obstruction thus occurs at the exact Euler value left over by the terminal deformation argument. It is not removed by the smoothability of \(Y\), by projectivity of the original resolution, or by the existence of positive local splitting counts.

Indeed, a deformation of the morphism is in particular a deformation of \(X\). Local triviality leaves the intersecting exceptional configuration in place. The contracted local target remains the original cusp, so it cannot be a node or a disjoint collection of nodes. Equivalently, the contraction of the exceptional neighborhood is its local Remmert reduction, which is preserved by the local trivialization.

This example refutes the universal deformation mechanism. No assertion is made that it violates the rational-selection conclusion, satisfies its ample-section hypothesis, or yields an infinite family of deformation classes. Its elliptic fibration already places it in the fibered collection.

## A sufficient localization criterion

**Proposition.** If (2) is surjective, then, after shrinking to an analytic curve through the origin, there is a diagram of projective families

\[
\mathcal X\xrightarrow{F}\mathcal Y\longrightarrow\Delta,
\qquad F|_{X_0}=f,
\tag{5}
\]

with central morphism \(f\), smooth strict projective fibers \(X_t\), and, for general \(t\ne0\), a small crepant morphism \(f_t:X_t\to Y_t\) whose target has a positive finite number of nodes and no other singularities.

**Proof.** The global deformation base of \(X\) is smooth by Bogomolov–Tian–Todorov. Each local deformation base of \(V_p\) is smooth as well: the proper map to the Stein space \(U_p\) has fibers of dimension at most one, hence

\[
H^2(V_p,T_{V_p})=0
\tag{6}
\]

by the Leray spectral sequence and coherent cohomology on a Stein space. This kills the local obstruction group. The restriction map of deformation germs

\[
\operatorname{Def}(X)\longrightarrow
\prod_p\operatorname{Def}(V_p)
\tag{7}
\]

has differential (2); the tangent identification is the localization map in the Friedman diagram. Surjectivity makes (7) a holomorphic submersion near the origin. It therefore lifts a product of local nodal-splitting arcs. Each local arc has a positive number of nodes, so the selected local product has a nonempty exceptional locus.

The source deformation extends to a deformation of \(f\). To justify this independently of any claim about local splitting, use [Kollár, *Deformations of elliptic Calabi–Yau manifolds*, Theorem 35](https://arxiv.org/pdf/1206.5721#page=14): a proper morphism with \(f_*\mathcal O_X=\mathcal O_Y\) and \(\operatorname{Hom}(\Omega_Y,R^1f_*\mathcal O_X)=0\) extends over every small source deformation. Here \(Y\) has rational singularities, so \(R^1f_*\mathcal O_X=0\). The restriction of the extended morphism to each deformed exceptional neighborhood is the corresponding local contraction.

These families can be taken projective. The vanishings \(H^2(X,\mathcal O_X)=H^2(Y,\mathcal O_Y)=0\) extend ample line bundles on both central fibers after shrinking the base. Relative ampleness is open. The morphism between these projective families is projective. Equivalently, for an ample bundle \(A\) on \(Y\), its pullback extends as \(F^*\mathcal A\); sufficiently divisible multiples remain generated and have their original positive cube. This is the actual contraction polarization, not a choice of a new nearby nef chamber.

The central morphism is an isomorphism away from the exceptional fibers. This remains so off their small neighborhoods after shrinking, by openness of the isomorphism locus and properness. The local choices give precisely the nodal small resolutions inside the neighborhoods. Thus the general morphism is small and its target has no additional singularity. Triviality of the canonical bundle and vanishing of the first two structure-sheaf cohomology groups persist in the Calabi–Yau deformation family. Smallness then gives crepancy. This proves the proposition.

## Nonemptiness and selection

The preceding proof ensures nonemptiness directly from the local splitting arcs. There is also a useful independent numerical check for any actual simultaneous small deformation in this setup. The Picard ranks of the smooth source and the isolated hypersurface target are separately constant, as in the [Cartier-lattice transport argument](general-terminal-deformation-selection.md#transport-of-the-divisor-data). Since the original projective contraction is nontrivial,

\[
\rho(X_t)-\rho(Y_t)=\rho(X)-\rho(Y)>0.
\tag{8}
\]

A small birational morphism from a smooth threefold to a smooth target is an isomorphism. Thus a simultaneous small family cannot have a smooth target while retaining this positive relative Picard number. The hard issue is obtaining nodes, rather than disappearance of the exceptional locus, once a simultaneous small family has been constructed.

Under the proposition and the original ample-section and Chern-zero hypotheses, apply the [nodal Grassmannian theorem](general-nodal-grassmann-selection.md) on a sufficiently very general fiber. Its nonempty node set gives a rational nef span at every virtual Euler value. The Picard transport, Hilbert specialization and smooth fixed-part selection of the [terminal deformation proof](general-terminal-deformation-selection.md) return that span to \(Y\), preserving every original null-curve equation. Tangency supplies the same fibered endpoint under the accepted numerical-semiampleness input.

The example above shows that (2) cannot be supplied merely by citing local cDV deformation or source unobstructedness: its source localization map vanishes. A weaker condition that the actual global image meets the product of local nodal loci would suffice, but that incidence is not automatic. The unrestricted smoothable nonnodal Euler-zero branch remains open.
