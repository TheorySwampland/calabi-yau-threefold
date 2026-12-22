# Type-III deformation and cubic transport

Date: 2026-10-28. Status: a scoped geometric transport result and necessary moment conditions, awaiting independent review. No unrestricted type-III deformation or selector theorem is asserted.

## Result and source boundary

A nonzero exceptional cube does not always prevent useful volume transport. For an actual primitive contraction whose exceptional surface is a verified normal conic bundle over a smooth curve of positive genus, the elementary transformation of its deformation family returns to an isomorphic central fiber. Its generic flop outputs therefore remain in the original smooth projective deformation class, even though the strict-transform reflection does not preserve the original cup-product polynomial.

There is exact compensation:

\[
(F^+,c^+)=(F\circ r_E,c\circ r_E),
\tag{1}
\]

where the left side uses the strict-transform marking of the generic flop. Integral nef-big spectra, and hence the minimum cube \(\eta\), transport without enlargement through the resulting smooth families. The required family is part of the geometric hypothesis and theorem; an abstract integral reflection does not supply it.

The source inputs are [Wilson, *Flops, Type III contractions and Gromov–Witten invariants on Calabi–Yau threefolds*, arXiv:alg-geom/9707008v4](https://arxiv.org/pdf/alg-geom/9707008v4), Propositions 2.1 and 3.3, and [Lutz, *The Morrison cone conjecture under deformation*, arXiv:2410.05949v3](https://arxiv.org/html/2410.05949v3), Propositions 4.11–4.12 and 5.6–5.11. We use their conic-surface statements only where that geometry is established. Their general assertion that every type-III image curve is smooth is not imported; the [predecessor's correction](../../calabi-yau-threefold-deformation-finiteness/work/general-type-iii-euler-correction.md) remains in force.

The small-versus-big Wilson distinction and the finite action on the deformation base are retained primary results. The predecessor already discusses the latter in [general model realization](../../calabi-yau-threefold-deformation-finiteness/work/general-model-realization.md). This note records the exact cubic/Chern compensation, the generic section-volume consequence, and an additional obstruction from nonnegative flop moments.

Write \(\Lambda=H^2(X,\mathbf Z)/\operatorname{torsion}\), \(F(D)=D^3\), and \(c(D)=c_2(X)D\). The selector \(\eta(X)\) is the minimum of \(H^3\) over integral nef-big line bundles \(H\). The half-fiber class below is denoted \(\beta\) to distinguish it from that selector.

## Verified normal conic sector

Let \(f:X\to Z\) be primitive and crepant, with \(X\) in the problem's class. Assume its exceptional prime \(E\) is normal and that its established conic morphism is

\[
p:E\longrightarrow C,
\qquad C\text{ smooth of genus }g>0.
\]

The normal case is among the sectors whose conic geometry survives the predecessor's correction. Write \(\ell\) for the whole conic-fiber class, so \(E\ell=-2\), and put \(\beta=\ell/2\) as a rational curve class. The half-class need not be integral if \(E\) is a smooth ruled surface. Wilson's convention sets the corresponding half-class invariant to zero when the whole fiber is primitive.

Let \(N\ge0\) be the total discriminant weight in Wilson's Lemma 3.2. Then

\[
k:=E^3=8(1-g)-N,
\qquad a:=c_2(X)E=4(g-1)+2N.
\tag{2}
\]

The generic type-I contraction obtained by deforming the source has only the two relevant genus-zero weights

\[
n_1=2N,\qquad n_2=2g-2,
\tag{3}
\]

for classes \(\beta\) and \(2\beta=\ell\). These are nonnegative in the present \(g>0\) sector. They encode the ordinary rational-curve counts after the further local deformations used for the type-I flop formula; the undeformed generic small contraction need not already consist of disjoint ordinary flops.

For \(x=D\beta\), Wilson's formulas give

\[
F^+(D)=F(D)-(n_1+8n_2)x^3,
\qquad
c^+(D)=c(D)+2(n_1+2n_2)x.
\tag{4}
\]

Equations (2)–(3) imply

\[
n_1+8n_2=-2k,
\qquad n_1+2n_2=a.
\tag{5}
\]

On the original lattice the reflection is

\[
r_E(D)=D+(D\ell)E=D+2xE.
\tag{6}
\]

The contraction identity \(E\cdot(f^*N^1(Z))^2=0\) gives

\[
F(r_ED)=F(D)+2kx^3,
\qquad c(r_ED)=c(D)+2ax.
\tag{7}
\]

Substituting (5) into (4) proves (1). This is compensation between a flop correction and a change of marking. If \(k\ne0\), equation (7) still expressly says that \(r_E\) is not an isometry of \(F\).

For \(g>0\), one has \(k\le0\). Equality occurs only for \(g=1,N=0\), the elliptic ruled case with no surviving curves. The nonzero-cube sector treated here has \(k<0\) and a genuine generic flop. The small Wilson group corresponds to the curve-free generic case; the big Wilson group permits these nontrivial flops.

## Actual family and unchanged selector

Take a sufficiently small full deformation family of \(X\). The contraction polarization extends, and the source's conic divisor disappears generically in the positive-genus sector. Lutz's Proposition 4.11 supplies a flop of the total family with an isomorphic central fiber; Proposition 4.12 identifies its strict-transform action as (6). Proposition 5.6 realizes the other family by pullback along an automorphism of the Kuranishi base.

Consequently the two generic fibers are smoothly deformation equivalent to \(X\). The relation is the one in the problem: the small analytic projective families can be represented in algebraic polarized Hilbert families, and connected smooth neighborhoods are contained in the relevant smooth algebraic strata. No singular fiber is used to identify the smooth threefolds. The common contraction target may be singular, but it is not an intermediate member of the deformation chain.

If \(H\) is an integral nef-big class on the central \(X\), its extension to a very general fiber on either family is nef-big with

\[
(H_t)^3=H^3,
\qquad c_2(X_t)H_t=c_2(X)H.
\tag{8}
\]

In the strict-transform marking of the generic flop, the class on the other family is represented by \(r_EH\). Formula (1) then gives

\[
F^+(r_EH)=F(H),\qquad c^+(r_EH)=c(H).
\tag{9}
\]

The original polynomial value \(F(r_EH)\) should not be substituted for the left side of (9). It is generally different, and \(r_EH\) need not be nef on the original generic model.

The retained [deformation-spectrum theorem](https://github.com/TheorySwampland/research-atlas-cache/blob/3849a09b2b61bb6bf30c028093dedc8b27f6e213/problem/0056-calabi-yau-threefold-deformation-finiteness/attempt/20261027-contraction-and-flop-inertia/deformation-nef-spectrum.md), Theorem A, then gives equality of the minimum \(\eta\), including nongeneric members of these smooth families. This uses that retained research result at its recorded evidence status.

Finite words of such geometrically realized elementary transformations have no cumulative loss in \(\eta\). If the initial central sources form a bounded collection, their resulting smooth deformation saturation remains bounded. This closes that actual family-generated sector; it does not assert that every small flop on every threefold has this ancestry.

## The generic volume function is preserved

There is a useful numerical statement stronger than preservation of the big cone but different from preservation of one cup-product polynomial.

Let \(X^{\mathrm{gen}}\) be a very general deformation of \(X\), and let \(W\) be a subgroup generated by Wilson reflections whose family realizations have been established. Then

\[
\boxed{\operatorname{vol}_{X^{\mathrm{gen}}}(wD)
=\operatorname{vol}_{X^{\mathrm{gen}}}(D)}
\qquad(w\in W, D\text{ big real}).
\tag{10}
\]

For an integral divisor \(D\), choose a very general base point avoiding the jumping loci of the section dimensions of all multiples of \(D,wD\), and their translates under the relevant base automorphisms. Integral line bundles and words in \(W\) form countable sets, so one point can be chosen simultaneously for all of them. Lutz's family action gives an isomorphism in codimension one between the corresponding very general fibers. Normality identifies the section spaces of strict-transform line bundles, so

\[
h^0(X_s,mD_s)
=h^0(X_{\bar w(s)},m(wD)_{\bar w(s)})
=h^0(X_s,m(wD)_s)
\tag{11}
\]

for every positive integer \(m\). The last equality is constancy at very general points of the same full deformation family. Passing to asymptotic growth proves (10) for rational classes. Continuity of volume on the big cone gives the real statement. The family action preserves that cone by Lutz's Corollary 4.14.

Thus the relevant symmetry preserves the actual piecewise-cubic volume function. It can change the polynomial representing that function on a specified nef chamber. The fixed-polynomial reflection arrangement from [divisorial lattice transport](contraction-divisorial-lattice.md) cannot simply be enlarged by these nonzero-cube reflections.

There is also a finite-output statement within a fixed deformation family. Lutz's Proposition 5.11 makes the action on the Kuranishi base finite. For a point chosen very generally for all words, the unmarked output varieties of all these words are fibers over that finite base orbit. Their number is at most the finite image on \(H^3(X,\mathbf Z)/\operatorname{torsion}\), bounded by \(|\operatorname{GL}_{b_3(X)}(\mathbf F_3)|\), since reduction modulo three is injective on every finite subgroup of an integral general linear group. Infinitely many lattice markings therefore need not produce infinitely many varieties. This is a consequence of the retained family action, not a finiteness claim for all birational models.

## A necessary moment test for a proposed return

The following test applies without assuming a normal conic surface, but only conditionally on the proposed family flop and its marking actually existing.

Let \(E\) be a primitive type-III exceptional prime, let \(\lambda\in\Lambda^*\) be the primitive contracted functional, and assume its ruling certificate gives

\[
\lambda(E)=-\delta,\qquad\delta\in\{1,2\}.
\]

Suppose an actual generic type-I flop has central return isomorphic to \(X\), with strict-transform marking

\[
r_E(D)=D+\frac2\delta\lambda(D)E.
\]

Write \(n_j\ge0\) for its local ordinary-flop counts of classes \(j\lambda\), as in Wilson's Proposition 2.1. Comparing both cubic and Chern formulas forces

\[
\boxed{
M_3:=\sum_{j\ge1}n_jj^3=-\frac{2E^3}{\delta^3},
\qquad
M_1:=\sum_{j\ge1}n_jj=\frac{c_2E}{\delta}.
}
\tag{12}
\]

Hence

\[
M_3\ge M_1\ge0,
\qquad M_3-M_1\in6\mathbf Z_{\ge0}.
\tag{13}
\]

Use the corrected Euler identity

\[
2E^3+c_2E=12(1-p_a(C)),\qquad C=f(E)_{\rm red}.
\tag{14}
\]

If \(p_a(C)=0\), (12)–(14) are incompatible for either \(\delta\). For \(\delta=1\), they give \(M_3-M_1=-12\). For \(\delta=2\), putting \(k=E^3\le0\) from (12) gives \(M_3-M_1=3k/4-6<0\). Thus an arithmetic-genus-zero image cannot undergo this elementary return, even if its exceptional cube is negative.

For \(\delta=1\), the exact budget is

\[
\sum_jn_j(j^3-j)=12(p_a(C)-1).
\tag{15}
\]

In particular an arithmetic-genus-one return has only primitive-class flops. For \(\delta=2\), the congruence in (13) and (14) imply

\[
E^3+2c_2E\in24\mathbf Z,
\qquad\boxed{E^3\in8\mathbf Z.}
\tag{16}
\]

Moreover \(p_a(C)=1\) forces \(E^3=0\) and no generic flop in this index-two case. These are necessary conditions on an actual deformation-return mechanism. They do not construct that mechanism for a nonnormal surface or a singular image curve.

## Persistent and unhandled sector

For a normal conic bundle over \(\mathbf P^1\), the divisor persists under every sufficiently small ambient deformation. Indeed \(N_{E/X}\simeq\omega_E\), and surface duality gives \(H^1(E,N_{E/X})\simeq H^1(E,\mathcal O_E)^*=0\). The embedded obstruction to extending \(E\) through an ambient deformation therefore vanishes. This is the retained rigid-divisor distinction discussed in [quotient family](../../calabi-yau-threefold-deformation-finiteness/work/quotient-family.md). Wilson's virtual value \(n_2=-2\) in this case cannot be interpreted as a nonnegative count of isolated curves left by a global source deformation.

For arbitrary nonnormal type III, the arithmetic genus in (14) must not be replaced by the genus of the normalization. The normalization conductor can contribute to \(H^1(\mathcal O_E)\), and the normal-conic deformation theorem does not automatically supply the required global smoothing direction. Neither positive arithmetic genus nor the moment conditions (12)–(16) prove that the family exists.

Finally, even in the positive-genus normal sector, the family action controls only its geometrically realized Wilson modifications. The remaining selector problem includes persistent genus-zero walls, unverified nonnormal deformations, and small contractions with no demonstrated Wilson ancestry. Finite source cubics alone do not bound the entire piecewise-cubic volume function or provide a finite list of those remaining chambers.

For arbitrary directed flops of an integral big movable divisor \(D\), the predecessor's [Chern budget](../../calabi-yau-threefold-deformation-finiteness/work/general-polarization-reduction.md#flop-calculation) already gives \(S\le G\le S^3\), where \(G=\operatorname{vol}(D)-D^3\) and \(2S\) is the Chern-degree drop to its nef model. Only that numerical calculation is retained here; its separate boundedness bridge has dependencies discussed in [quotient Wilson extension](quotient-wilson-extension.md). The family-generated sector avoids any cumulative loss in \(\eta\), but supplies no new bound on \(S\) for the remaining arbitrary flop chains.
