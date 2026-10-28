# Global existence and the elliptic suspension

Date: 2026-10-28. Status: direct geometric interface deductions and a targeted primary-source update; awaiting independent review. The unrestricted deformation-finiteness proposition is not proved or disproved here.

## Result

The 2026 uniform moduli-index theorem of Filipazzi–Xu supplies genuinely new uniform data for fibrations with Calabi–Yau threefold fibers. It does not supply a uniformly small integral polarization. An actual compact construction makes the distinction exact: for every target threefold \(X\) and a fixed elliptic curve \(E\),

\[
\eta_4(X\times E)=4\eta(X),
\qquad
\mathbf B_{X\times E/E}=\mathbf M_{X\times E/E}=0.
\tag{1}
\]

Thus the moduli b-divisor already has Cartier index one while the entire unknown minimum-cube invariant survives in the product's minimum fourth power. Actual boundedness of these products is equivalent to the original uniform selector problem.

Two further geometric obstructions prevent immediate dimensional shortcuts. A Calabi–Yau fourfold with vanishing intermediate reflexive forms cannot dominate \(X\), even rationally, because the map would produce a holomorphic three-form. At the other end, a Picard-rank-one \(X\) cannot acquire an effective generalized anti-nef fibration over a positive-dimensional smaller base on any normal projective birational model, when its b-part is absolute nef. The latter extension uses the inherited Amerik–Campana theorem; it does not assume that a crepant boundary remains effective after resolution.

No bounded source, finite cubic-type list, diameter bound, or ideal kernel is assumed in these deductions. Failure of these specific interfaces is not a proof that every other universal production mechanism fails.

## New primary quantifier

[Filipazzi–Xu, arXiv:2607.27048v1](https://arxiv.org/html/2607.27048v1), posted 2026-07-29, is an ordinary additional primary source. Its Theorem 4.4 starts with an **actual lc-trivial fibration** \(f:(V,\Delta)\to B\) of relative dimension three, with rational boundary effective and log canonical over the generic point of \(B\). It gives an integer \(I\), depending only on the horizontal boundary multiplicities, for which \(I\mathbf M\) is b-Cartier. In the zero-boundary case this is uniform without a supplied Betti-number bound.

Theorem 1.1 bounds elliptic Calabi–Yau fourfolds outside product type. The strengthened Theorem 4.1 still excludes the stated orbibundle sector with vanishing augmented irregularity. Definition 2.4 requires intermediate reflexive-form vanishing on every quasi-étale cover; this is stronger than merely assuming a trivial canonical bundle. The proof below already uses the identity cover to rule out its applicability to a lift dominating \(X\). The [source companion](global-primary-boundedness-scan.md) records the remaining examined sources and the broader K-trivial orbibundle conclusion.

## Exact compact product

Let \(X\) belong to the class in the [problem](../input/56-calabi-yau-threefold-deformation-finiteness.md), and let \(E\) be a fixed smooth projective elliptic curve. Define

\[
\eta_4(Y)=\min\{A^4:A\text{ is an integral nef-big line bundle on }Y\}
\]

for a smooth projective fourfold \(Y\). This minimum exists because ample line bundles exist and the positive fourth powers form a nonempty subset of the positive integers.

**Proposition.** One has

\[
\boxed{\eta_4(X\times E)=4\eta(X).}
\tag{2}
\]

**Proof.** Since \(H^1(X,\mathcal O_X)=0\), the integral Künneth decomposition and the Lefschetz \((1,1)\) theorem identify the numerical divisor lattice of \(X\times E\) with the direct sum of those of the two factors. In particular, every integral numerical divisor class has the form

\[
A\equiv p_X^*L+p_E^*M,
\qquad L\in\operatorname{Pic}(X),\quad M\in\operatorname{Pic}(E).
\tag{3}
\]

The possible torsion in \(H^2(X,\mathbf Z)\) does not change numerical intersection. There is no mixed \(H^1(X)\otimes H^1(E)\) term, because \(H^1(X,\mathbf Z)=0\).

Restriction to the factors proves that a nef \(A\) requires \(L\) nef and \(\deg M\ge0\). Conversely these two conditions imply nefness, since every curve has nonnegative degree against both pullbacks. The intersection formula is

\[
A^4=4L^3\deg M.
\tag{4}
\]

For a nef class, bigness is equivalent to positivity of its top self-intersection. Hence a nef-big integral \(A\) has \(L^3>0\) and the positive integer \(\deg M\ge1\), giving \(A^4\ge4\eta(X)\). Conversely choose \(L\) attaining \(\eta(X)\) and any degree-one line bundle \(M\) on \(E\). Their sum of pullbacks is nef-big and attains equality. ∎

For the smooth product fibration \(f:X\times E\to E\), the canonical bundle formula has zero discriminant: there is no singular or multiple fiber. Moreover

\[
f_*\omega_{X\times E/E}
=H^0(X,\omega_X)\otimes\mathcal O_E
\simeq\mathcal O_E.
\tag{5}
\]

Using the constant fiberwise volume form gives the moduli b-divisor identically zero, not merely a numerically trivial divisor with an unspecified torsion order. Its Cartier index is one for every \(X\).

**Corollary.** For this fixed \(E\), actual algebraic boundedness of the collection \(\{X\times E:X\in\mathcal C\}\) is equivalent to a uniform upper bound for \(\eta(X)\), and therefore to the original exact deformation-finiteness statement under the retained spectrum and boundedness result.

**Proof.** A bounded family carries relative ample line bundles after a finite stratification, so its fibers have uniformly bounded ample fourth powers. Equation (2) gives a uniform bound on \(\eta(X)\). Conversely the retained minimum-cube boundedness theorem bounds the original \(X\); taking products with fixed \(E\) preserves algebraic boundedness. The equivalence with the exact smooth projective deformation relation is the pinned predecessor input recorded in [source](../source.md), not a new assertion about arbitrary fourfold deformation relations. ∎

The construction is universal in \(X\), and compact. It is not an infinite counterexample family: no unbounded sequence of \(\eta(X)\) has been produced. It shows that the new uniform index input can hold in its strongest possible numerical form without reducing the missing invariant through this construction.

## A strict lift cannot dominate

**Proposition.** Let \(Y\) be a normal projective variety. If there is a dominant rational map \(Y\dashrightarrow X\), then

\[
H^0(Y,\Omega_Y^{[3]})\ne0.
\tag{6}
\]

Here \(\Omega_Y^{[3]}\) denotes the reflexive extension of the sheaf of holomorphic three-forms from the smooth locus. In particular, no strict Calabi–Yau fourfold with vanishing intermediate reflexive forms admits such a map.

**Proof.** Properness of \(X\) and normality of \(Y\) imply that the rational map is defined at every codimension-one point. On the smooth locus where it is defined, pull back a nonzero holomorphic volume form \(\Omega_X\). Dominance in characteristic zero implies that the pullback is nonzero at the generic point. The omitted subset of \(Y\) has codimension at least two, so reflexivity extends it uniquely to a global section of \(\Omega_Y^{[3]}\). ∎

This obstruction applies to a proposed elliptic lift over any base birational to \(X\), and survives birational changes of its total space. It does not depend on a product decomposition or on a bound for an automorphism group. The identity cover is already enough to violate a definition requiring intermediate reflexive-form vanishing on every finite quasi-étale cover.

The broader K-trivial, product-type exclusion in the recent fourfold boundedness theorem is treated by its orbibundle lemma in the [primary-source companion](global-primary-boundedness-scan.md). The product (2) explains quantitatively why admitting the excluded arbitrary threefold factor would reintroduce the original problem.

## Lower-dimensional production

The [generalized fibration companion](global-boundary-production.md) first proves a complementary obstruction on a smooth birational model \(p:W\to X\) when \(\rho(X)=1\). With an effective boundary \(B\) and an absolute nef divisor \(P\), a fibration over \(0<\dim S<3\) cannot satisfy

\[
(K_W+B+P)|_{F}\equiv0
\tag{7}
\]

on a general fiber \(F\). The same holds when the negative of this adjoint is relatively nef. The effective relative canonical divisor would force every \(p\)-exceptional divisor to be vertical. Pulling back an ample divisor on \(S\) and pushing to \(X\) then gives a positive multiple of its unique ample direction whose restriction to a general fiber is simultaneously trivial and positive.

The extension to an arbitrary normal projective \(Z\) birational to \(X\) is separate. Suppose \(\Delta_Z\ge0\), \(\mathbf M\) is an absolute nef b-divisor, \(D_Z=K_Z+\Delta_Z+M_Z\) is real Cartier and \(-D_Z\) is nef over a positive-dimensional smaller base. The inherited [Amerik–Campana Theorem 2.1](https://arxiv.org/pdf/math/0510299v6) says that the smooth general fiber \(F\) of a resolved rational fibration from Picard-one \(X\) is of general type. Write \(q:F\to V\) for its map to the normal general fiber of \(Z\). On a smooth resolution determining the nef part,

\[
K_F+\Delta_F^{\mathrm{str}}+P_F=q^*(D_Z|_V)+E,
\tag{8}
\]

where the strict transform \(\Delta_F^{\mathrm{str}}\) is effective, \(P_F\) is nef and \(E\) is exceptional **with no sign assumption**. For an ample divisor \(A_V\), intersection with \((q^*A_V)^{\dim F-1}\) kills \(E\). The left side is strictly positive because \(K_F\) is big; the right side is nonpositive by relative anti-nefness. This is the contradiction. No effective crepant boundary on \(F\) is asserted.

For an actual compact example, blowing up the smooth base curve of a general hyperplane pencil on a smooth quintic threefold gives surface fibers with \(K_F^2=5\). More generally, a smooth pencil fiber in a sufficiently large very ample \(|mH|\) satisfies \(K_F^2=m^3H^3>0\). The companion gives the calculation and explains why effective boundary and absolute nef corrections cannot turn these fibers into generalized Calabi–Yau fibers, even after birational replacement.

This result concerns production of the missing fibration, rather than the consequences of an already supplied rational nef nonbig class. It does not say that Picard-rank-one threefolds are the only remaining class, or that a bound in that sector would settle all higher ranks.

## Source and provenance

The [primary-source companion](global-primary-boundedness-scan.md) records the exact 2026 Filipazzi–Xu statement and its exceptional product sector, together with the limited additional recent statements examined. The search establishes only those theorem interfaces; it is not an exhaustive certification of the literature's open status.

The three supplied manuscripts remain usable under the authority and hypotheses in [input](../input/README.md). They can make a supplied rational nef class numerically semiample and run the stated rational generalized programs. None of the deductions here substitutes a uniform production theorem for the geometric data required by those statements.

A targeted retrieval at predecessor commit `8fd695b` found that the generic finite-projection route was already treated in `work/general-ramification-index.md`, section “Intrinsic projection obstruction,” and `work/general-finite-branch-volume.md`. The former records the mixed-ramification defect and the trace coefficient \(1/\deg f\); the latter gives a bounded-degree finite-cover criterion and the discrepancy obstruction on a graph. Those calculations are retained as provenance and are not claimed as new here.

The new packet consists of this note, the exact primary-source companion, and the generalized fibration companion. It supplies concrete failures of two universal dimensional interfaces and the exact invariant retained by a third compact construction. It supplies neither a universal selector nor an actual infinite sequence of compact smooth deformation classes.
