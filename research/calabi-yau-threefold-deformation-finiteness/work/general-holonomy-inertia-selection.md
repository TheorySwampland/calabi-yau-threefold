# Holonomy, singular product cover and inertia selection

Date: 2026-10-25. Status: a proposed extension of rational selection to positive augmented irregularity, a finite-flat index criterion, and structural restrictions on the zero-index inertia geometry. The new deductions await independent review. Vanishing tensor indices do not presently imply positive augmented irregularity, and unrestricted deformation finiteness remains unresolved.

Continuation: [fixed-degree tensor selection](general-fixed-degree-tensor-selection.md) gives a degree-36 symmetric-differential test for positive augmented irregularity in the stated threefold setting. [Deformation and inertia reduction](general-deformation-inertia-reduction.md) bounds every singular-curve normalization genus by one under the full-null-free Chern-null hypotheses, for numerical dimension two or irrational numerical dimension one with \(W^3=0\). Its separate smooth Euler-zero reduction retains the zero-index assumption and closed uniform ADE components without enhancements.

## Result

Let \(Y\) be a normal projective Gorenstein canonical threefold with \(\omega_Y\simeq\mathcal O_Y\) and a smooth strict projective crepant resolution \(f:X\to Y\). Let
\[
0\ne\beta\in\operatorname{Nef}(Y),
\qquad c_Y(\beta):=c_2(X)f^*\beta=0.
\tag{HI1}
\]
Write \(\widetilde q(Y)\) for the maximum irregularity among finite quasi-étale covers of \(Y\).

**Theorem.** If \(\widetilde q(Y)>0\), then \(Y\) has quotient singularities, and there is a nonzero rational semiample class \(M\) on \(Y\) satisfying
\[
\boxed{
c_Y(M)=0,
\qquad
\beta C=0\Longrightarrow MC=0
\quad\text{for every integral curve }C\subset Y.
}
\tag{HI2}
\]
If \(\widetilde q(Y)=1\), then \(M^3=0\); if also \(\nu(\beta)=2\), one can take \(\nu(M)=2\). If \(\widetilde q(Y)=3\), the abelian-cover conclusion of the [earlier product-cover theorem](general-product-cover-selection.md) applies: \(M\) can be nonbig when \(\beta\) has a null curve, while an ample selector is allowed when there is no null curve. The alternative \(\widetilde q(Y)=2\) does not occur.

The pullback of \(M\) annihilates every \(f^*\beta\)-null curve on \(X\), and the established [null-flop transport](general-product-cover-selection.md#transport-through-a-null-flop) preserves semiampleness and Chern-zero pairing through the preceding history. The theorem imposes neither an ample-section condition nor an identically zero cubic on the rational envelope. It selects a class preserving the actual null curves; it does not assert membership in the minimal rational envelope.

The new point relative to the earlier theorem is that the K3 factor in the covering product may be singular; quotient singularities downstairs are a consequence. This includes the [elliptic zero-correction example](general-local-symmetric-defect-selection.md#actual-elliptic-zero-example), without requiring a finite cover by a smooth product.

A global tensor supplies a sufficient hypothesis:
\[
H^0\!\left(Y,\operatorname{Sym}^{[m]}\Omega_Y^1\right)\ne0
\quad\text{for some }m>0
\quad\Longrightarrow\quad\text{(HI2)}.
\tag{HI3}
\]
Here and below symmetric powers on a singular variety are reflexive. Conversely, outside this product-cover branch, the restricted holonomy is \(\mathrm{SU}_3\), the tangent sheaf is strongly stable, and every positive symmetric differential vanishes. This is a precise global residual; the local orthogonal stabilizers found by the [representation-index test](general-representation-orbifold-selection.md) do not exclude it.

## Quotient descent

**Lemma.** If \(Z\to Y\) is a finite quasi-étale surjection of normal complex varieties and \(Z\) has quotient singularities, then so does \(Y\).

Fix a point \(z\) above \(y\), and choose a finite quasi-étale quotient chart from a smooth germ \((B,0)\to(Z,z)\). Its composite with \(Z\to Y\) is a finite quasi-étale map of analytic germs. Take its normal Galois closure \(W\to B\to Y\). The map \(W\to B\) is étale outside a subset of codimension at least two, because the Galois closure remains étale over the étale locus of the composite. Purity of branch locus makes \(W\to B\) étale everywhere, so \(W\) is smooth. The germ \((Y,y)\) is the quotient of a smooth germ \((W,w)\) by its decomposition group, which proves the lemma. This Galois-closure and purity argument is also used in [Graf, proof of Corollary 1.7](https://arxiv.org/pdf/1405.1244v3#page=13).

Only a local smooth chart above \(z\) is used. A global smooth finite cover of \(Z\) is not required.

## The singular product factor

The holonomy-cover theorem gives a finite quasi-étale cover
\[
\pi:Z=A\times B\longrightarrow Y,
\qquad \dim A=\widetilde q(Y),
\tag{HI4}
\]
where \(A\) is abelian, while \(B\) has canonical singularities, trivial canonical bundle and \(\widetilde q(B)=0\). The equivalence between positive augmented irregularity and (HI3) is also known. These are [Greb–Guenancia–Kebekus, Theorem 7.1 and Theorem 11.1](https://arxiv.org/pdf/1704.01408#page=23).

In dimension three, a one-dimensional \(B\) would be elliptic and would contradict \(\widetilde q(B)=0\). Thus positive augmented irregularity is either three, when the cover is abelian, or one, when
\[
Z=S_0\times E
\tag{HI5}
\]
for an elliptic curve \(E\) and a canonical K3 surface \(S_0\). Let \(r:S\to S_0\) be its minimal resolution. The surface \(S\) is a smooth K3 surface, and \(S_0\) has only Du Val singularities.

In either case the cover \(Z\) has quotient singularities. The quotient-descent lemma therefore proves that \(Y\) has quotient singularities as well, so all orbifold Chern comparisons below apply without an additional hypothesis on \(Y\).

The existing [intrinsic/orbifold Chern comparison](general-canonical-null-selection.md#the-singular-curve-correction) expresses
\[
c_Y(D)=\widehat c_2(Y)D+\sum_i\gamma_i DC_i,
\qquad \gamma_i>0,
\tag{HI6}
\]
where the \(C_i\) are the singular curves. Both terms are nonnegative for nef \(D\). Consequently (HI1) gives
\[
\widehat c_2(Y)\beta=0,
\qquad \beta C_i=0\quad\text{for all }i.
\tag{HI7}
\]

Put \(\beta_Z=\pi^*\beta\). Orbifold second Chern numbers pull back through finite quasi-étale covers. Furthermore, every singular curve of \(Z\) maps into \(\operatorname{Sing}Y\): a finite quasi-étale map over a smooth open set is étale by purity. Hence (HI7) gives
\[
\widehat c_2(Z)\beta_Z=0,
\qquad
\beta_Z C'=0\quad(C'\subset\operatorname{Sing}Z).
\tag{HI8}
\]
Apply the same intrinsic/orbifold comparison to the explicit smooth crepant resolution
\[
r\times1:S\times E\longrightarrow S_0\times E.
\]
All its curve corrections vanish by (HI8), so
\[
c_2(S\times E)(r\times1)^*\beta_Z=0.
\tag{HI9}
\]

Since \(H^1(S,\mathcal O_S)=0\), the numerical divisor space of \(S\times E\) splits into those of its factors. Write
\[
(r\times1)^*\beta_Z
=p_S^*L+\lambda p_E^*[\mathrm{point}],
\qquad L\text{ nef},\quad\lambda\ge0.
\tag{HI10}
\]
The left side of (HI9) is \(24\lambda\). Therefore
\[
\lambda=0,\qquad L\ne0,
\qquad \beta_Z=p_{S_0}^*L_0,
\quad L=r^*L_0.
\tag{HI11}
\]
In particular, the images in \(Y\) of the elliptic fibers form a covering family of \(\beta\)-null curves. Thus the product branch has nef dimension at most two even before the rational selector is constructed.

## Selection and descent

Apply the [surface null-curve selection](general-product-cover-selection.md#a-curve-face-on-a-surface) to \(L\) on \(S\). It gives a nonzero rational nef semiample class \(H\) annihilating every \(L\)-null curve. In particular it annihilates every exceptional curve of \(r\). Its semiample morphism contracts every fiber of \(r\), and therefore factors through \(S_0\). After taking a multiple, this gives a semiample line bundle on \(S_0\), with numerical class \(H_0\), such that
\[
H=r^*H_0.
\tag{HI12}
\]
Set
\[
M_Z=p_{S_0}^*H_0.
\tag{HI13}
\]
It is nonzero, rational, nef and semiample. It annihilates every \(\beta_Z\)-null curve: a curve with nonconstant projection to \(S_0\) projects to an \(L_0\)-null curve, while a vertical curve has zero \(M_Z\)-degree automatically. Also
\[
M_Z^3=0,
\qquad \widehat c_2(Z)M_Z=0.
\tag{HI14}
\]
The last identity follows directly from the product: both the divisor and the second Chern class come from the surface. If \(\nu(\beta)=2\), then \(L^2>0\). The surface construction can in that case choose \(H\) big, so \(M_Z^2\ne0\).

The product cover (HI5) need not be Galois. Take its normal Galois closure
\[
Z'\overset{q}{\longrightarrow}Z\overset{\pi}{\longrightarrow}Y,
\qquad \rho=\pi q,
\qquad G=\operatorname{Gal}(Z'/Y).
\tag{HI15}
\]
These maps are finite quasi-étale; their local covers are again quotient spaces. No smooth crepant resolution of \(Z'\) is required. Put \(N=q^*M_Z\), and average its line bundle over the deck group:
\[
N_G=\sum_{g\in G}g^*N.
\tag{HI16}
\]
The class \(N_G\) is nonzero, rational, nef and semiample. Every \(\rho^*\beta\)-null curve is killed by \(N\), hence by every summand in (HI16). The tensor product of all translates has a natural \(G\)-linearization; a further power kills its finite stabilizer characters. It descends to a semiample line bundle on \(Y\), giving a rational class \(M\) with
\[
\rho^*M=N_G
\tag{HI17}
\]
after harmless positive rescaling.

Finite pullback detects nefness and the null-curve condition, so \(M\) satisfies the second condition in (HI2). Orbifold Chern functoriality and (HI14) give \(\widehat c_2(Z')N=0\), and invariance under \(G\) gives the same for \(N_G\). Thus \(\widehat c_2(Y)M=0\). Since every singular curve of \(Y\) is \(\beta\)-null, its \(M\)-degree is zero. Equation (HI6) proves \(c_Y(M)=0\).

The elliptic fibers in \(Z\) lift to a covering family of curves in \(Z'\). They are \(\rho^*\beta\)-null, so every summand of (HI16) annihilates them. The semiample morphism of \(N_G\) therefore has image dimension at most two, proving \(M^3=0\). When \(M_Z^2\ne0\), nefness and the presence of \(N\) as a summand give \(N_G^2\ne0\), so \(\nu(M)=2\). This proves the theorem for the singular-product case. The abelian case is exactly the earlier product-cover argument.

## Holonomy boundary

Assume now that the positive-augmented-irregularity branch does not apply. The restricted holonomy decomposition has no flat factor. Its nonflat summands have ranks at least three of type \(\mathrm{SU}\), or even ranks at least two of type \(\mathrm{Sp}\). In total rank three the only possibility is the standard \(\mathrm{SU}_3\) representation. Because \(\omega_Y\) is trivial, full holonomy lies in \(\mathrm{SU}_3\); it contains its restricted holonomy, so the two groups coincide. Strong stability and the vanishing of symmetric differentials follow from [GGK, Corollary 7.4, Proposition 7.9 and Theorem 11.1](https://arxiv.org/pdf/1704.01408#page=24).

Continuation: [the equidimensional Chern-cover theorem](general-equidimensional-chern-cover.md) makes this residual more restrictive. Suppose \(Y\) has no fully \(\beta\)-null prime and \(\beta\) has numerical dimension two, or has numerical dimension one and an irrational ray. If rational nef Chern-zero classes span its minimal rational envelope \(W\), that theorem gives \(\widetilde q(Y)>0\). Hence the \(\widetilde q(Y)=0\) residual cannot admit such a rational nef span. The spanning requirement matters: the selector in (HI2) was only required to preserve null curves, and was not asserted to lie in \(W\).

There is a useful local diagnostic. Suppose one quotient chart \(B^3/H\) has an irreducible tangent representation. Then \(T_Y\) is indecomposable. Indeed, a reflexive splitting \(T_Y=\mathcal F\oplus\mathcal G\) would pull back reflexively to
\[
\mathcal O_{B^3}^{\oplus3}
=\pi^{[*]}\mathcal F\oplus\pi^{[*]}\mathcal G.
\tag{HI18}
\]
Both summands are locally free as direct summands of a free bundle. Evaluating at the origin gives a proper \(H\)-invariant decomposition, contrary to irreducibility. Polystability of \(T_Y\) for every ample polarization then gives stability; the polystability input is [GGK, Proposition 6.6](https://arxiv.org/pdf/1704.01408#page=21).

If such a chart also admits a nonzero global symmetric differential, \(Y\) has an abelian quasi-étale cover by [GGK, Corollary 11.4](https://arxiv.org/pdf/1704.01408#page=39). Thus an irreducible orthogonal point group leaves two global branches: an abelian cover, or strongly stable \(\mathrm{SU}_3\) holonomy. The chart alone does not imply strong stability; finite abelian quotients with irreducible finite holonomy supply the other branch.

A global nondegenerate holomorphic conformal tensor would force the abelian alternative even without this chart. For
\[
q\in H^0\!\left(Y_{\mathrm{reg}},\operatorname{Sym}^2\Omega^1\otimes A\right)
\]
nondegenerate, determinants give \(A^3\simeq\mathcal O\). Kill this torsion by a finite cover. Bochner makes \(q\) parallel. Neither the standard \(\mathrm{SU}_3\) representation nor the nonflat \(\mathrm{SU}_2\oplus1\) representation has a nondegenerate invariant symmetric form, so only flat holonomy remains.

This is stronger than what local orthogonality supplies. In the [nodal-Enriques example](general-local-symmetric-defect-selection.md#actual-elliptic-zero-example), all tangent-representation Euler indices vanish and the singular elliptic curve has local group \(\langle\operatorname{diag}(-1,-1,1)\rangle\subset\mathrm{SO}_3\). Nevertheless its K3 factor has
\[
\widehat c_2(S_0)=24-2\left(2-\frac12\right)=21,
\tag{HI19}
\]
so the orbifold is not flat. No global nondegenerate conformal tensor exists. The descended tensor \(dz^2\) has rank one and is enough for (HI3). Thus local invariant quadratic forms do not automatically globalize to a nondegenerate form, even under the full nef and ample-section hypotheses.

## A finite-flat index refinement

In this section assume that \(Y\) has quotient singularities, \(\nu(\beta)=2\), ample restriction to a general sufficiently ample surface, and \(W^3\equiv0\) for the minimal rational envelope \(W\). Let \(\mathcal Y\) be the smooth canonical orbifold of \(Y\), let \(R\) be an algebraic representation of \(\mathrm{SL}_3\), and let \(F\) be a flat bundle on \(\mathcal Y\) with finite monodromy. Define
\[
q_{R,F}=\chi\bigl(\mathcal Y,R(T_{\mathcal Y})\otimes F\bigr).
\tag{HI20}
\]

**Proposition.** If \(q_{R,F}\ne0\) for one such pair, rational nef Chern-zero classes span \(W\), retaining all original null-curve equations and null-flop constraints.

Here is the extension of the [fixed-representation proof](general-representation-orbifold-selection.md#vanishing-for-a-fixed-representation). Put \(\mathcal B=R(T_{\mathcal Y})\otimes F\). Its determinant is torsion, so the coarse projective-bundle canonical formula is still numerically \(-\operatorname{rank}(\mathcal B)\theta\). The same fixed-rank Kawamata–Viehweg and thickened-surface argument gives
\[
H^{i\ge2}(\mathcal Y,\mathcal B\otimes L_j)=0,
\qquad L_j=t_j\beta+O(1),\quad t_j\to\infty,
\tag{HI21}
\]
and the corresponding vanishing for \(\mathcal B^*\).

A finite étale orbifold cover trivializes \(F\). A nonzero section of \(\mathcal B\otimes L\) pulls back to a nonzero tangent tensor twisted by the pullback of \(L\). On a resolution of that canonical cover, the canonical divisor is pseudoeffective. The existing tensor-determinant and exceptional-pole descent argument therefore makes the pulled-back class pseudoeffective. Finite pushforward then makes \(L\) pseudoeffective. Consequently the degree-zero vanishing for nonpseudoeffective \(L\) is unchanged.

On the identity sector, \(F\) has Chern character equal to its rank. On a curve sector its eigensubbundles remain flat and have degree zero. The existing equations \(\widehat c_2(Y)W=0\) and \(WC_i=0\) therefore give
\[
\chi(\mathcal Y,\mathcal B\otimes L)
=\operatorname{rank}(\mathcal B)\frac{L^3}{6}+q_{R,F}
=q_{R,F}\qquad(L\in W).
\tag{HI22}
\]
The dual bundle has opposite constant by Serre duality. Nonpseudoeffective lattice approximants would make both constants nonpositive by (HI21) and the section obstruction. This contradiction proves the proposition, followed by the established small-fixed-part selection.

If a finite étale orbifold cover \(\mathcal Z\to\mathcal Y\) has a nonzero untwisted representation index, projection formula gives a nonzero index of the form (HI20), using the finite-flat bundle \(p_*\mathcal O_{\mathcal Z}\). Thus a residual left by this refinement must have zero representation indices on every such cover as well. The untwisted finite test on \(Y\) alone does not prove this stronger vanishing. No cover with a nonzero index is constructed here.

## Inertia-curve restriction

Assume \(Y\) has quotient singularities and every untwisted representation index on \(\mathcal Y\) vanishes. Use the established [finite representation-index test](general-representation-orbifold-selection.md#a-finite-test-for-every-representation) as an input. It says that the weighted Euler coefficient \(\mu_t\) at every tangent trace \(t\) is zero, and that every zero-dimensional full-stabilizer stratum has a tangent group conjugate into \(\mathrm{SO}_3\). This does not say that a generic curve stabilizer is orthogonal: a representation \(1\oplus V\), with \(V\) a noncyclic binary subgroup representation in \(\mathrm{SL}_2\), is still possible along a curve.

Two consequences follow from the actual inertia geometry.

* A generic singular-curve stabilizer that specializes to a zero-dimensional stratum is cyclic. It fixes the curve axis pointwise inside the point's \(\mathrm{SO}_3\), and a finite subgroup of the pointwise axis stabilizer is cyclic. Thus generic transverse \(D/E\) curves have no isolated stabilizer jump or intersection with another singular branch.
* For an inertia curve labelled by a nonidentity element \(h\), its effective orbifold markings are absent if \(\operatorname{ord}(h)>2\). If \(h\) is an involution, every effective marking has order two.

For the second assertion, work in a chart at a possible marking. Its group \(H\subset\mathrm{SO}_3\) acts on the fixed line of \(h\), and the effective inertia stabilizer is the image of \(C_H(h)\) on that line. When \(h\) has order greater than two, its eigenvalues \(1,\zeta,\zeta^{-1}\) are distinct. A commuting orthogonal determinant-one transformation acts trivially on the fixed line. When \(h\) is an involution, the centralizer preserves the splitting \(1\oplus(-1)^{\oplus2}\), and its action on the line is at most \(\{\pm1\}\).

After rigidifying the generic ineffective stabilizer, let \(\mathcal C\) be an effective inertia curve with coarse genus \(g\) and \(k\) order-two markings. Its orbifold Euler characteristic is
\[
e_{\mathrm{orb}}(\mathcal C)=2-2g-\frac k2,
\tag{HI23}
\]
with \(k=0\) for sectors of order greater than two. For a fixed nonidentity trace, \(\mu_t\) is a sum of these characteristics with positive weights given by inverse generic ineffective-stabilizer orders.

Consequently, **if hyperbolic inertia components can independently be excluded**, meaning every characteristic in (HI23) is nonnegative, zero trace balance forces each to vanish separately. Every higher-order sector is then elliptic; an involution sector is elliptic with no markings or has coarse curve \(\mathbf P^1\) and exactly four order-two markings. The needed nonnegativity has not been proved from \(\beta\)-nullness. This is a conditional reduction of the missing geometry, not a genus classification under the current hypotheses.

## Two boundaries of an Euler argument

Compact cancellation between positive and negative curve Euler characteristics occurs. For a concrete example, let \(S\) resolve
\[
x^2+y^4+z^8+w^8=0\subset\mathbf P(4,2,1,1),
\qquad \sigma(y)=-y.
\tag{HI24}
\]
The invariants are \((r,a)=(10,6)\), and the fixed locus is a genus-three curve \(C_3\) and two rational curves. The Borcea–Voisin quotient
\[
Y=(S\times E)/\langle(\sigma,-1_E)\rangle
\tag{HI25}
\]
has four copies of \(C_3\) and eight rational singular curves, all transverse \(A_1\). These facts and the smooth crepant construction are recorded in [Goto–Livné–Yui, Proposition 2.2, Proposition 4.1 and Table 9](https://arxiv.org/pdf/1212.3399#page=58). The total fixed-curve Euler characteristic is \(4(-4+4)=0\), while the product cover has Euler characteristic zero. The accepted sector criterion therefore makes every representation index zero.

This example does not satisfy the full numerical-dimension-two package. If the singular curves are \(\beta\)-null, write
\[
p^*\beta=p_S^*D+a\,p_E^*[\mathrm{point}],
\qquad D\text{ nef},\quad a\ge0.
\]
Then \(DC_3=0\), but adjunction gives \(C_3^2=4\). Hodge index forces \(D\equiv0\), and hence \(\nu(\beta)\le1\). Thus the nef geometry excludes this compact cancellation example; the index balance alone does not.

Even an elliptic zero-Euler sector need not move locally. Let \(E\) be elliptic and \(L\in\operatorname{Pic}^0(E)\) non-torsion. Consider
\[
Y_{\mathrm{loc}}=\operatorname{Tot}(L\oplus L^{-1})/\{\pm1\}.
\tag{HI26}
\]
Its canonical bundle is trivial, and its singular zero section is a transverse \(A_1\) curve. In invariant fiber coordinates it is
\[
xy=z^2,
\qquad x\in L^2,\quad y\in L^{-2},\quad z\in\mathcal O_E.
\tag{HI27}
\]
Since \(H^0(E,L^{\pm2})=0\), a nearby section has \(x=y=0\) and \(z^2=0\). Every sufficiently small infinitesimal embedded deformation of the zero section is a section: its finite degree-one projection to \(E\) is an isomorphism. Thus the reduced Hilbert germ is isolated, although its first-order tangent space is nonzero.

In fact every complete irreducible curve in (HI26) has support \(E\). Its projection to \(E\) must be finite and surjective, since the fibers are affine. On its normalization, the pullback of \(L^{\pm2}\) remains nontrivial of degree zero by the norm map, so both coordinates \(x,y\) vanish; (HI27) then gives \(z=0\). This is a local noncompact obstruction, not a projective counterexample to selection. Zero sector Euler characteristic and a degree-zero normal determinant do not by themselves generate a moving null curve.

## Remaining step

Positive augmented irregularity now gives the required all-null rational semiample selector even when the covering K3 factor is singular. One global symmetric differential suffices for that branch. A finite-flat tensor index supplies a separate conditional selector in the cubic-zero, ample-section setup.

What remains is to produce such global information from the all-zero-index geometry. Local MCM behavior and orthogonal point representations supply neither a global symmetric differential nor positive augmented irregularity. After the product branch is removed, the three-dimensional target has full \(\mathrm{SU}_3\) holonomy. Inertia curves have the restricted markings above, but their zero Euler balance can still involve hyperbolic components, and an elliptic component can be locally rigid. A successful continuation must use the global Chern-null nef class to overcome one of these two geometric obstacles.
