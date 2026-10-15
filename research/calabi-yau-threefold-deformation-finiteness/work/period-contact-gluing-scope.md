# What Legendrian approximation supplies for period gluing

Date: 2026-10-16. Status: a narrow theorem-scope result. Existing Legendrian approximation theorems do not turn the [Eisenstein leaf with its finite terminal collar](period-mum-eisenstein-leaf.md) into a polarized period map on the full glued curve. They provide contact approximation in an untwisted target, but the required fixed-bundle differential equation, positive flag on every connecting annulus, and infinite-cusp control are not supplied together. This identifies a missing step; it does not prove that a particular global gluing is impossible.

## Available theorem

[Alarcón–Forstnerič–Lárusson, Theorem 3.4](https://arxiv.org/html/1910.12996v3#S3.Thmtheorem4), fixes a connected Riemann surface \(M\), open or compact. A holomorphic Legendrian immersion into standard contact \(\mathbf P^3\), defined near any compact \(K\subset M\), can be approximated uniformly on \(K\) by global holomorphic Legendrian immersions \(M\to\mathbf P^3\), with prescribed finite jets at finitely many points of \(K\). No Runge hypothesis on \(K\) is required. Approximation on a slightly larger compact gives derivative control on an inner compact by Cauchy estimates. The theorem has no prescribed equivariance or bundle-section condition.

[Forstnerič, Theorem 1.2](https://arxiv.org/html/2001.04379v4#S1), permits an arbitrary complex contact target and an admissible compact set consisting of finitely many bordered domains and attached arcs or loops. An \(\mathscr A^{r+2}\) Legendrian immersion, \(r\ge2\), admits \(\mathscr C^r\) approximation by Legendrian immersions on some neighborhood of that set, with finite interpolation. Its Corollary 1.4 produces a surrounding annulus of unspecified width, not an annulus of prescribed large modulus. The general soft Oka theorem, Theorem 1.8, allows changing the source complex structure away from the approximation set. These are useful local statements, but none gives the prescribed plumbing geometry with controlled periods and polarization.

The “Calabi–Yau property” in these contact papers concerns completeness of immersed curves. It is not the Hodge-theoretic polarization condition used here.

## The fixed-bundle equation

Let \(U\) be the proposed glued punctured curve and let \((V_\rho,\nabla,Q)\) be its fixed real symplectic local system, complexified. Work with the leaf's convention

\[
H(v,w)=iQ(v,\overline w).
\]

A top Hodge line is a holomorphic section of \(\mathbf P(V_\rho)\), equivalently a \(\rho\)-equivariant map from the universal cover to \(\mathbf P^3\). For a local holomorphic lift \(\Omega\), its contact equation is

\[
Q(\Omega,\nabla\Omega)=0.
\tag{1}
\]

In a flat chart this is the standard projective contact equation. In a general holomorphic symplectic frame, however, \(\nabla=d+A(t)dt\), and (1) becomes

\[
Q(\Omega,\Omega')+Q(\Omega,A(t)\Omega)=0.
\tag{2}
\]

Holomorphic triviality of the underlying bundle does not remove the second term: a single-valued flat trivialization would trivialize the monodromy. Ordinary Legendrian approximation for maps \(U\to\mathbf P^3\) in a holomorphic frame imposes the first term alone, which is a different equation.

Geometrically, \(\mathbf P(V_\rho)\) has complex dimension four. The \(\mathcal O(2)\)-valued form induced by (1) defines an even-contact distribution, with the flat horizontal base direction as its characteristic line. It is not the odd-dimensional contact target of the cited theorem. A section must also retain its projection to \(U\). One can locally add a fifth coordinate and replace the form by \(\Theta+p\,dt\), obtaining a contact structure. But the original problem then requires \(p=0\); allowing arbitrary \(p\) merely absorbs the contact defect of an arbitrary section.

There is an important distinction here. [Oka approximation for sections, Forstnerič, Theorem 1.4](https://arxiv.org/html/0705.0591v5#S1.Thmtheorem4), can retain the fixed associated bundle with homogeneous projective or flag fiber. Such a section automatically retains the prescribed equivariance. That theorem does not impose (1). Conversely, the Legendrian map theorem imposes ordinary contact tangency but does not prescribe \(\rho\)-equivariance. These two conclusions cannot simply be combined.

## The flag depends on a derivative

Set \(v=\nabla_{\partial_t}\Omega\). Where the projective derivative is nonzero, define

\[
F^3=\mathbf C\Omega,
\qquad F^2=\langle\Omega,v\rangle,
\qquad F^1=(F^3)^{\perp_Q}.
\]

Equation (1) makes \(F^2\) Lagrangian. Differentiating it gives \(Q(\Omega,\nabla_{\partial_t}v)=0\), so the remaining Griffiths-transversality condition follows. The polarized CY flag is characterized by

\[
\boxed{H(\Omega,\Omega)>0,
\qquad
\det\begin{pmatrix}
H(\Omega,\Omega)&H(\Omega,v)\\
H(v,\Omega)&H(v,v)
\end{pmatrix}<0.}
\tag{3}
\]

These conditions give signature \((1,1)\) on \(F^2\), with positive top line and negative middle line. They are invariant under rescaling the lift and changing the source coordinate. Thus positivity of the top line alone is insufficient: polarization is an open condition on a first jet.

At a zero of the outer derivative, \(F^2\) is not determined by that jet. One must retain a holomorphic flag \(L\subset W\), with \(W\) Lagrangian, \(H|_W\) of signature \((1,1)\), \(H|_L>0\), and \(\nabla L\subset W\otimes K\). Differentiating \(Q(L,W)=0\) gives the other Griffiths condition. In particular, a constant-top-line component limit is not itself the Legendrian immersion required as input to the approximation theorem.

On a compact set where (3) has a uniform strict margin, sufficiently close \(C^1\) approximation preserves it. This gives a usable local consequence in a flat chart. It gives no positivity on a newly constructed portion outside that approximation set. A choice of Legendrian connecting arcs would itself need compatible polarized first jets; arbitrary contact arcs do not provide them.

There cannot be an unrestricted positive analogue of the global \(\mathbf P^3\) theorem. A nonconstant polarized horizontal period disk cannot be approximated by polarized horizontal maps from all of \(\mathbf C\): the [horizontal Schwarz estimate](period-component-energy.md#pointwise-energy-estimate), applied on disks of radius tending to infinity, makes every entire horizontal map into this period domain constant. This is a direct limitation of a general positive approximation principle, not an obstruction for the particular hyperbolic source under consideration.

## The original cusp is additional data

At a unipotent cusp write \(T=e^N\), \(\zeta=\log t/(2\pi i)\), and

\[
\Omega(\zeta)=e^{\zeta N}a(t).
\]

For a holomorphically extending untwisted top line, its local lift \(a\) extends to \(t=0\). Equation (1) becomes

\[
Q(a,Na)+2\pi i\,t\,Q(a,a')=0.
\tag{4}
\]

The full untwisted flag must also have the required extension and polarized limiting data; finite monodromy characters must be retained before descending from a unipotent cover. Preserving only \(T\) does not impose these conditions. Approximation on compact subsets away from the deleted point, or finite jet interpolation at interior points, does not control the whole infinite end. To preserve polarization there, errors must be controlled relative to its varying positivity margin. Exact agreement with a whole cusp germ on a fixed connected source instead invokes analytic continuation and supplies no independent gluing freedom.

This matters concretely for the leaf: every finite terminal truncation is polarized after choosing its constant \(R\), while the same formula eventually loses top positivity on the complete fourth end for every fixed \(R\). The compact approximation statement cannot remove that distinction.

## Missing statement

For this route to yield the requested gluing, one still needs a relative approximation or gluing theorem for **sections of the fixed flat flag bundle** which simultaneously solves (1), keeps the prescribed complex plumbing annuli or provides controlled changes of them, preserves (3) throughout the newly joined region, and controls the original cusp flags in a suitable weighted topology. Compatible positive connecting data would have to be supplied, not inferred from ordinary contact connectivity. Exact monodromy would then be automatic from the fixed-bundle section formulation.

The cited theorems establish neither this combined statement nor its hypotheses for the current patches. They therefore justify local contact approximation on controlled compact regions, but do not establish a polarized realization of the full tree or a counterexample to the global finiteness problem.

The [four-conifold double-pole construction](period-four-branch-pole-model.md) now realizes the actual larger branch with all original cusps infinite and an arbitrary finite indefinite boundary collar. Its exponential normalization cost and failure of the fixed vector to extend across the distinguished root keep that root gluing separate. The [whole-collar Eisenstein ratio obstruction](period-eisenstein-root-ratio.md) excludes a particular direct matching, while a [polarized sign-crossing example](period-fixed-vector-gauss.md) prevents interpreting it as a general quotient-sign obstruction. Any complete construction must also satisfy the [global weighted outer-flux lower bound](period-global-outer-flux.md), which is invisible to scalar top-line holonomy alone.

## Thirty-second-batch continuation

The [adjacent-conifold minor](period-adjacent-conifold-minor.md) now excludes every classified null-radical regular-MUM tree, with arbitrary retained markings, by controlling transport independently of the nested MUM length. The [finite-neck image estimate](period-finite-neck-image.md) and [exterior completion](period-exterior-finite-node-exclusion.md) also close all further subdivisions of the fixed crossing exterior. The local polarized constructions remain valid, but they no longer establish a viable gluing in these excluded patterns. Arbitrary ten-point stable decompositions remain outside this conclusion.

## Thirty-third-batch continuation

The [global carrier budget](period-global-carrier-budget.md) now treats arbitrary stable trees of the full ten-point base. The [finite-edge cluster containing the original MUM](period-finite-cluster-escape.md) has zero outer energy, using the [real-Lagrangian constant lemma](period-real-lagrangian-constant.md). Positive energy can therefore occur only in a single conifold branch of size five through eight or in branch pairs \((4,4)\) and \((4,5)\). The [generic four-conifold filter](period-four-conifold-generic-filter.md) fixes the possible C4 profiles, and the [TC3 budget](period-global-tc3-budget.md) restricts that complementary cut. A [six-conifold constant-carrier analysis](period-six-constant-carrier.md) leaves an unsplit profile admissible; forcing a five-plus-five cut needs an additional finite-connectivity condition. The [kernel twist](period-kernel-twist-geometry.md) and [stabilizer-curve obstruction](period-stabilizer-curve-obstruction.md) keep monodromy-subgroup repetition distinct from a Hurwitz realization or a prescribed separating curve. No global parameter bound follows yet.
