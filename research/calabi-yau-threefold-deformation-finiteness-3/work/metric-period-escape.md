# Global period escape and the missing thick point

Date: 2026-11-01. Status: two global period exclusions and a prospective route; new deductions await independent review. No uniform Ricci-flat thick point or diameter selector is obtained.

## Global family

Let \(f:\mathcal X\to S\) be a smooth projective family of members of the [specified class](../input/56-calabi-yau-threefold-deformation-finiteness.md), where \(S\) is smooth, connected and quasi-projective. Write \(\Phi:S^{\rm an}\to\Gamma\backslash D\) for its weight-three period map. A finite level cover may be taken when needed to work with an ordinary period quotient rather than orbifold stabilizers.

Assume the family is locally complete in complex-structure directions at some point, and \(h^{2,1}>0\). Local Torelli then makes \(\Phi\) nonconstant: contraction with the nowhere-zero holomorphic three-form identifies the infinitesimal deformation space with \(H^{2,1}\), which is the infinitesimal variation of \(F^3\). Polarization imposes no additional local complex-structure condition here because \(H^2(X,\mathcal O_X)=0\). One can use a suitable smooth open part of a Hilbert parameter space; no globally fine unpolarized moduli space is needed.

The global algebraic base is essential below. A small analytic deformation disk is not a replacement for \(S\). The [whole-class collapse condition](metric-class-collapse.md) concerns every member of a deformation class, so it would in particular apply to every member of any such algebraic family contained in that class.

## Escape from a bounded chart

**Proposition 1.** Let \(\Phi:S^{\rm an}\to Q\) be a nonconstant holomorphic map from a smooth connected quasi-projective variety. Its entire image cannot lie in an open region \(W\subset Q\) admitting a finite étale analytic cover \(W'\to W\) and a holomorphic embedding of \(W'\) into a bounded domain in \(\mathbf C^N\).

**Proof.** Pull back the cover to obtain a nonempty finite étale analytic cover \(S'\to S^{\rm an}\). The finite-cover form of the Riemann existence theorem algebraizes it to a smooth quasi-projective variety. Choose a connected component; it still surjects onto \(S\). The lifted map to \(W'\) has bounded holomorphic coordinate functions. Each extends across the boundary of a smooth projective SNC compactification of \(S'\), by the removable-singularity theorem for locally bounded holomorphic functions. The extended functions on the compact connected space are constant. The embedding then makes the lifted map constant, so \(\Phi\) is constant, a contradiction. ∎

Thus a genuinely varying full deformation family cannot have its entire period image inside one fixed bounded nilpotent-orbit chart, whenever that chart satisfies the stated finite-cover condition. The cover must be finite: a bounded universal covering domain does not yield the conclusion. For example, an infinite analytic covering of an algebraic base need not be quasi-projective, so its bounded holomorphic functions need not be constant.

This exclusion is about one specified region. Escaping it may lead into another thin region; neither a general higher-rank cusp neighborhood nor an arbitrary union of cusp sectors is asserted to satisfy the finite-cover hypothesis.

## Monodromy excludes a common parabolic flag

There is a related exclusion that does not require bounded coordinates. Let \(\rho\) denote the global monodromy on \(H^3\), and let \(H\) be the identity component of its rational Zariski closure.

**Proposition 2.** If the global monodromy is virtually unipotent, the geometric variation of Hodge structure becomes constant after a finite étale cover. In particular, this cannot occur for the locally complete nonrigid family above.

**Proof.** Pass to a finite étale cover whose monodromy lies in a unipotent algebraic group. Deligne's semisimplicity theorem makes the pure monodromy representation completely reducible; a completely reducible representation of a unipotent group in characteristic zero is trivial. The fixed-part theorem then makes the Hodge filtration constant as well. See [Deligne, *Théorie de Hodge II*, (4.1.2), (4.1.3.3), and (4.2.6)](https://www.numdam.org/item/PMIHES_1971__40__5_0.pdf). Local Torelli contradicts constancy when the locally complete family has \(h^{2,1}>0\). ∎

Suppose more strongly that the generic Mumford–Tate group has derived group equal to the full symplectic group on \(H^3\). For a nonconstant family, one then has

\[
H=\operatorname{Sp}(H^3_{\mathbf Q}).
\tag{1}
\]

Indeed, [André, *Mumford–Tate groups of mixed Hodge structures and the theorem of the fixed part*, §5, Theorem 1 and Corollary 1](https://www.numdam.org/item/CM_1992__82_1_1_0.pdf), makes \(H\) a connected normal subgroup of the generic derived group. A zero-dimensional monodromy closure would give finite monodromy and hence constant variation by the fixed-part theorem. Since the symplectic group is \(\mathbf Q\)-simple, the remaining possibility is (1).

**Corollary 3.** Under this full symplectic hypothesis, the global monodromy cannot be contained in a proper rational parabolic subgroup, even after a finite étale base cover. Consequently the whole period image cannot lie in a region whose induced period local system preserves one common proper rational isotropic flag.

The proof is immediate from (1); a finite-index subgroup has the same connected Zariski closure. The condition on the region's induced local system is part of the assertion. Different cusp sectors may carry different flags, and their union need not preserve a common one. Non-full generic Mumford–Tate groups also require separate treatment.

These statements distinguish global monodromy from the unipotent local monodromy near a degeneration. A punctured analytic polydisk can support the latter without violating any of the propositions.

## A global maximality lead

For a full symplectic generic period datum with CY-threefold Hodge numbers \((1,h,h,1)\), \(h\ge1\), [Khelifa, *Global variations of Hodge structures of maximal dimension*, arXiv:2412.07053v1, Theorem 1.5(b)](https://arxiv.org/html/2412.07053v1#S1.SS2), gives

\[
\dim\Phi(S)\le2(h+1)-2-h=h.
\tag{2}
\]

A full CY deformation family attains this dimension by local Torelli. Thus such families already sit at equality in a genuinely global quasi-projective bound, rather than merely an infinitesimal horizontal bound. The cited theorem supplies no equality-case classification, arithmetic-height bound, or metric-thickness conclusion. Studying the equality case is a possible new direction; it is not an additional proven selector. The full generic period-datum hypothesis is retained, and the formula is not applied to rigid \(h=0\) variations.

## The metric step still missing

To convert these exclusions into a thick point, one would need to prove that unavoidable whole-class Ricci-flat collapse forces containment in a region of Proposition 1, virtually unipotent global monodromy, or a common parabolic flag in the full symplectic sector. No such implication is established. Collapse at each parameter value can a priori involve different directions; global monodromy can transport them.

Weil–Petersson volume or local deformation unobstructedness does not fill this step. The Weil–Petersson norm is the \(L^2\) norm of harmonic Kodaira–Spencer tensors, equivalently of the corresponding metric variation up to normalization; see the defining integral in [Todorov, *The Weil–Petersson geometry of the moduli space of SU(n) manifolds I*, §0.1](https://archive.mpim-bonn.mpg.de/id/eprint/3095/1/preprint_1987_33.pdf#page=6). Controlling a diameter along a path instead requires pointwise control: for a differentiable metric path,

\[
\left|\frac{d}{dt}\log\operatorname{diam}(g_t)\right|
\le\frac12\|\dot g_t\|_{L^\infty(g_t)}
\]

at differentiability points, with the corresponding upper-derivative inequality otherwise. No uniform comparison of this supremum norm with Weil–Petersson speed is supplied here. Rigid classes have no complex-structure direction to exploit at all. The fixed-family result of [Tosatti, *Families of Calabi–Yau manifolds and canonical singularities*, Theorem 1.1](https://doi.org/10.1093/imrn/rnv001) relates finite Weil–Petersson distance and bounded diameter in its given polarized degeneration; it does not provide a constant across all deformation classes.

The present result therefore rules out specific global explanations of whole-class collapse and identifies a common-flag or equality-case mechanism worth pursuing. It does not prove that the classwise best unit-ball volume is uniformly positive, and does not settle unrestricted deformation finiteness.
