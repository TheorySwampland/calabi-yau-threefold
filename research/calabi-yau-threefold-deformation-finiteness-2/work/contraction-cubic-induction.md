# Contraction walls and cubic reflection selection

Date: 2026-10-28. Status: a cubic-only boundedness criterion allowing actual divisorial contractions, with complete arguments at the explicit reflection hypotheses; awaiting independent review.

## Result

The [contraction-free criterion](finite-action-position.md#cubic-only-selector-without-birational-contraction) admits a positive extension. Fix finitely many integral cubic types for strict smooth projective CY threefolds. Such a collection is bounded if every elementary big contraction wall is one of the following:

* A divisor-to-point wall, with no additional hypothesis on the exceptional surface.
* A divisor-to-curve wall with exceptional prime \(E\), satisfying \(E^3=0\), and carrying an integral cubic reflection as specified below.

Small-contraction walls and divisor-to-curve walls with nonzero exceptional cube remain outside this theorem. No second-Chern bound, simple-connectedness assumption, cone conjecture, or bounded polarization on a singular target is used.

A sufficient geometric certificate for the reflection integrality is an actual contracted integral curve \(C\) with

\[
E\cdot C\in\{-1,-2\}.
\tag{1}
\]

This certificate holds in the usual generic conic-ruling situation. Its use here is explicit; no assertion that every nonnormal exceptional divisor has globally classical conic geometry is made. The [divisorial lattice note](contraction-divisorial-lattice.md) records the precise actual ruling and descent inputs. In particular, the withdrawn unrestricted bound \(c_2E\ge-6\) is not used.

The proof does not induct through uncontrolled singular targets. It samples chambers in the smooth source's integral cubic. Point walls are excluded from the nondegenerate Hodge-index domain, and the remaining permitted walls are mirrors of actual integral cubic symmetries. Properness alone would not count chambers; the reflection crossing argument below supplies the missing transitivity.

The properness, local mirror finiteness, and mirror-avoiding selection mechanism is retained from the predecessor's [cone-action note](../../calabi-yau-threefold-deformation-finiteness/work/quotient-cone-action.md), where order intervals in one known generic nef cone were combined with actual small Wilson folding. The extension here is the finite-cubic statement across unrelated threefolds, positive-form properness on the Hodge-index domain, the point-wall treatment, and a full mirror-chamber transitivity argument for the larger reflective type-III sector. The elementary proofs expose these changed domains and hypotheses.

## Cubic domain

Let \(\Lambda\) be the numerical divisor lattice of a smooth projective threefold, let \(V=\Lambda\otimes\mathbf R\), and write

\[
F(v)=B(v,v,v),\qquad B_h(u,v)=B(h,u,v).
\]

Define

\[
\mathscr P(F)=
\{h\in V:F(h)>0,\ B_h\text{ has signature }(1,\dim V-1)\}.
\tag{2}
\]

This is an open semialgebraic cone with finitely many connected components. The ample cone lies inside one component by Hodge index. Set

\[
\Gamma_F=\{g\in\operatorname{GL}(\Lambda):F(gv)=F(v)\}.
\tag{3}
\]

For \(h\in\mathscr P(F)\), the form

\[
Q_h(u,v)=
\frac{2B(h,h,u)B(h,h,v)}{F(h)}-B(h,u,v)
\tag{4}
\]

is positive definite. This follows by splitting off \(\mathbf Rh\), on which its value is \(F(h)>0\), and using the negative-definite orthogonal complement for \(B_h\).

**Lemma 1.** The action of \(\Gamma_F\) on \(\mathscr P(F)\) is proper: for every compact subset \(K\), only finitely many \(g\in\Gamma_F\) satisfy \(gK\cap K\ne\varnothing\).

**Proof.** Cubic invariance gives

\[
Q_{gh}(gu,gv)=Q_h(u,v).
\tag{5}
\]

On \(K\), the eigenvalues of \(Q_h\) in a fixed lattice basis have a common positive lower bound \(a\) and a common upper bound \(b\). If \(h,gh\in K\), then

\[
a\|gu\|^2\le Q_{gh}(gu,gu)=Q_h(u,u)\le b\|u\|^2.
\]

Thus the matrix norm of \(g\) is bounded. There are only finitely many integral matrices within that bound. ∎

This is properness on the domain (2), not on all of \(\{F>0\}\). Degenerate Hessian points are deliberately excluded.

## Point-divisorial wall

Let \(f:X\to Z\) be an elementary projective birational contraction with exceptional prime \(E\) mapping to a point. Put

\[
W=f^*N^1(Z)_{\mathbf R}\subset N^1(X)_{\mathbf R}.
\]

The space \(W\) has codimension one. Restriction of its members to \(E\) is numerically trivial, so

\[
B(E,W,V)=0.
\tag{6}
\]

Since \(EH^2>0\) for an ample \(H\), the polar form \(B_E\) is nonzero. Equation (6) therefore gives

\[
\operatorname{rank}B_E=1,\qquad W=\ker B_E.
\tag{7}
\]

For every \(D\in W\), symmetry gives \(B_D(E,-)=0\). Hence the entire point wall is contained in the Hessian degeneracy locus and does not meet \(\mathscr P(F)\).

There is also a finite intrinsic description of all possible rank-one polar directions.

**Lemma 2.** Suppose \(h\in\mathscr P(F)\), and write \(Q=B_h\). Distinct real projective directions \([e]\) with \(\operatorname{rank}B_e=1\) are pairwise \(Q\)-orthogonal. There are at most \(\dim V\) such directions.

**Proof.** The polar map is injective, since \(B_e(h,-)=Q(e,-)\) and \(Q\) is nondegenerate. If \(B_e\) has rank one, write it as a nonzero scalar times \(\ell^2\). Evaluating one input at \(h\) shows that \(\ell(h)\ne0\), and gives

\[
B_e(u,v)=\frac{Q(e,u)Q(e,v)}{Q(e,h)}.
\tag{8}
\]

For two such directions, symmetry of \(B(e,f,u)\) yields

\[
Q(e,f)\left(
\frac{Q(e,u)}{Q(e,h)}-
\frac{Q(f,u)}{Q(f,h)}\right)=0
\quad\text{for every }u.
\]

If the directions are distinct, nondegeneracy forces \(Q(e,f)=0\). Nonisotropic pairwise orthogonal directions are linearly independent. A Lorentz space has at most one isotropic direction in a pairwise orthogonal collection; if it occurs, the other directions are negative and independent in its negative-definite orthogonal quotient. The total number is therefore at most \(\dim V\). ∎

No classification or bound for \(E^3\) was needed. In particular, finitely many source cubic types already give finitely many possible point-wall hyperplanes in lattice coordinates.

## Curve-divisorial reflection

Now let \(f:X\to Z\) be elementary divisorial with exceptional prime \(E\) mapping to a curve. Let \(W=f^*N^1(Z)_{\mathbf R}\), and choose a primitive integral covector \(\ell\) with \(W=\ker\ell\). Exceptional negativity gives \(\ell(E)\ne0\), and projection formula gives

\[
B(E,W,W)=0.
\tag{9}
\]

The linear involution fixing \(W\) and negating \(E\) is

\[
r_E(D)=D-\frac{2\ell(D)}{\ell(E)}E.
\tag{10}
\]

Writing \(D=p+tE\), with \(p\in W\) and \(t=\ell(D)/\ell(E)\), equation (9) gives the exact identity

\[
F(r_ED)-F(D)=-2E^3
\left(\frac{\ell(D)}{\ell(E)}\right)^3.
\tag{11}
\]

Thus \(E^3=0\) makes \(r_E\) a real cubic reflection. We call the wall **integrally reflective** if additionally \(r_E\Lambda=\Lambda\). This is the precise arithmetic assumption used by the theorem.

Condition (1) implies this assumption. The intersection functional of a contracted integral curve is an integral multiple \(m\ell\), after fixing the sign of \(\ell\), with \(m\ge1\). Therefore

\[
m\,|\ell(E)|\in\{1,2\},
\]

so \(|\ell(E)|\) divides two. Formula (10) is integral, and its square is the identity. This argument retains curve multiplicity in \(m\); it does not assume the ruling curve is primitive in homology.

The integrally reflective condition can also hold without the particular certificate (1). The abstract criterion below uses (10), rather than a global classification of the exceptional divisor.

## Reflection chamber lemma

For a connected component \(U\) of \(\mathscr P(F)\), consider all integral cubic reflections

\[
r\in\Gamma_F,\qquad r^2=1,\qquad
\operatorname{rank}(r-1)=1,
\]

whose fixed hyperplanes meet \(U\). Let \(\mathscr H_U\) be the collection of those hyperplanes, and let \(R_U\) be the subgroup generated by their reflections.

**Lemma 3.** The arrangement \(\mathscr H_U\) is locally finite in \(U\). Every generating reflection preserves \(U\) and the entire arrangement. The group \(R_U\) acts transitively on the connected components of

\[
U\setminus\bigcup_{H\in\mathscr H_U}H.
\tag{12}
\]

**Proof.** If a mirror meets a compact set \(K\subset U\), its reflection fixes a point in \(K\), hence \(rK\cap K\ne\varnothing\). Lemma 1 leaves only finitely many such reflections, proving local finiteness. A reflection whose mirror meets \(U\) fixes a point of that component, so it preserves the component. Conjugating any reflection by a cubic isometry again gives an integral cubic reflection. Hence each generator permutes the mirrors meeting \(U\).

Take points in two components of (12). Since \(U\) is open and connected, they can be joined by a compact path in \(U\). Local finiteness permits a perturbation crossing only finitely many mirrors, transversely and away from intersections of distinct mirrors. At each crossing, choose the reflection in that mirror. It fixes the crossing point and interchanges the two local sides. Because it preserves the whole arrangement and \(U\), it carries the entire preceding chamber to the following chamber. Multiplying the finitely many crossing reflections carries the first chamber to the second. ∎

This transitivity is stronger than properness. It depends on using the full conjugation-stable mirror arrangement, not only an arbitrary list of walls observed on one threefold. The reflection matrices need not be induced by automorphisms of that threefold.

## Bounded selector theorem

**Theorem.** Let \(\mathcal A\subset\mathcal C\) have finitely many integral cubic types. Suppose that for every member, each elementary facet of its nef cone meeting the big locus is either point-divisorial or an integrally reflective curve-divisorial wall with \(E^3=0\). Then \(\mathcal A\) is algebraically bounded and has finitely many of the specified smooth projective deformation classes.

**Proof.** Fix one source cubic \((\Lambda,F)\), and let \(U\) be a component of (2) containing a realized ample cone \(C\). Any point of \(\partial C\cap U\) is nef and big. The local rational polyhedrality of the big nef cone supplies an elementary facet through that point. A point-divisorial facet is impossible there by (6)–(7); the other allowed facet is a mirror in \(\mathscr H_U\). Thus

\[
\partial C\cap U\subseteq\bigcup_{H\in\mathscr H_U}H.
\tag{13}
\]

The open ample cone contains a point away from the locally finite mirror arrangement. Let \(\Omega\) be its chamber in (12). The set \(C\cap\Omega\) is nonempty and open in \(\Omega\). It is also closed there: a limit point in \(\Omega\) is nef, has positive cube, and could fail to be ample only on the boundary in (13), which \(\Omega\) avoids. Therefore \(\Omega\subset C\).

Choose once and for all one chamber \(\Omega_0\) of (12) and a rational point in it. The arrangement and the domain are homogeneous cones, so clearing denominators gives an integral class \(v_U\in\Omega_0\). By Lemma 3, some \(r\in R_U\) carries \(\Omega_0\) to \(\Omega\). The integral class \(rv_U\) is then ample on the actual threefold, and

\[
F(rv_U)=F(v_U)>0.
\tag{14}
\]

There are finitely many \(U\), because (2) is semialgebraic, and finitely many source cubic types. The finite maximum of the cubes in (14) is a uniform ample-cube bound. The retained bounded-volume theorem and finite smooth projective stratification give the conclusion. ∎

In the special case where every big facet is point-divisorial, there are no actual boundary points inside \(U\), so the ample cone is all of \(U\). This already extends the contraction-free theorem. The reflection argument permits infinitely many curve-divisorial mirrors and does not replace their transitivity proof with a claim of finitely many walls.

## Relation to contraction induction

The preceding theorem avoids two losses in a direct induction through singular targets. It neither needs a finite list of restricted target cubics nor transfers a small ample class from a target back across an arbitrary modification. Instead, the actual contraction walls determine which arithmetic chambers can occur on the smooth source.

For completeness, the [divisorial lattice note](contraction-divisorial-lattice.md) gives exact Cartier descent in this setting: for a projective crepant birational morphism from smooth \(X\), an integral divisor numerically trivial on all fibers descends to an actual Cartier divisor on the normal target. Consecutive sufficiently large relatively generated powers remove the apparent index loss. Thus, in a proposed induction, the remaining issue is the position of the annihilator sublattice and the restricted cubic, rather than an arbitrary Cartier multiple of a fixed annihilator class.

Small contractions still obstruct the current chamber proof. Their walls have no exceptional prime supplying (10), and the cubic generally changes across the flop. Even a finite list of source cubics does not supply a finite list after arbitrary flop length. The [small-contraction note](contraction-small-lattice.md) treats the available positive sector and the remaining wall-position issue; the frozen nodal results are used there at their existing scope.

When \(E^3\ne0\), equation (11) gives the precise failure of the divisorial reflection to preserve the cubic. The type-III conductor correction is not bypassed by replacing this cubic defect with a universal Chern lower bound. No bound for all such nonreflective walls is obtained here.

## Equivariant interpretation

The reflection chamber proof also applies directly to an invariant numerical lattice, provided its actual fixed ample cone has boundary only on the degeneracy locus of its restricted cubic or on mirrors of integral symmetries of that restricted cubic. The restricted Hodge form has the required Lorentz signature because the invariant space contains an invariant ample class.

For an equivariant divisor-to-point contraction, the sum of its contracted exceptional primes is invariant and is in the radical of the Hessian at the invariant support class. Such a boundary is therefore outside the restricted nondegenerate domain.

A concrete curve-divisorial sufficient case is a single group orbit of pairwise disjoint exceptional primes, each satisfying the zero-cube integral-reflection condition. Their reflections commute and the group permutes the factors. Their product commutes with the finite action, and its restriction to the invariant space negates the one-dimensional invariant exceptional direction while fixing the contraction hyperplane. It is consequently an integral reflection of the restricted cubic. The needed absence of other boundary types remains a hypothesis.

The [finite-action fixed-cone note](finite-action-fixed-cone.md) already gives finitely many integral restricted cubics for actions on a bounded source collection. Under the present boundary condition, the same chamber sampling gives a uniform invariant ample cube. For free actions the norm bundle then bounds the quotient. No arithmetic conjugator is asserted to be an actual automorphism; only the transported class's membership in the actual ample cone is used.

## Source and boundary

* [Kawamata, *On the cone of divisors of Calabi–Yau fiber spaces*, Theorem 1.9 and Proposition 1.10](https://arxiv.org/pdf/alg-geom/9701006v1): local rational polyhedrality and contraction faces in the big nef locus.
* [Finite-action position](finite-action-position.md) and [fixed cone](finite-action-fixed-cone.md): the retained contraction-free and invariant-cone starting points.
* [Type-III Euler correction](../../calabi-yau-threefold-deformation-finiteness/work/general-type-iii-euler-correction.md): the exact predecessor warning; no unrestricted \(c_2E\ge-6\) claim is used.
* [Predecessor cone action](../../calabi-yau-threefold-deformation-finiteness/work/quotient-cone-action.md), “Properness in the cone interior” and proof of Theorem A: retained cone-order properness, local mirror finiteness, and small Wilson folding inside one generic nef cone. [Rational boundary descent](../../calabi-yau-threefold-deformation-finiteness/work/general-semiample-reduction.md) is a related retained descent inside that known cone; it does not give the present finite-cubic wall criterion.
* [Divisorial lattice](contraction-divisorial-lattice.md) and [small-contraction lattice](contraction-small-lattice.md): the disjoint delegated contraction calculations for this batch.

The new boundedness statement retains its contraction-wall hypotheses. It does not show that every strict CY3 lies in this sector, bound all source cubic types, or control the nonreflective and small-contraction residual.
