# A Hodge criterion for finite quotient families

Date: 2026-10-12. Status: derived sufficient theorem with a complete argument below, pending independent review. This uses Cattani–Deligne–Kaplan and local Torelli, and does not assume the cone conjecture.

## Result

**Theorem.** Let \(f:\mathcal Y\to S\) be a smooth projective family of strict Calabi–Yau threefolds over a smooth complex algebraic variety of finite type. Assume that the geometric generic fiber over each irreducible component of \(S\) has finite automorphism group. Then:

* The relative automorphism scheme \(\operatorname{Aut}_S(\mathcal Y)\) is of finite type over \(S\), and every fiber has finite automorphism group.
* There are finitely many algebraic families of faithful finite group actions on the fibers which contain all such actions. Restricting to free actions gives finitely many smooth projective quotient families.
* In particular, all finite free strict Calabi–Yau quotients of the fibers are algebraically bounded.

It is sufficient to assume that every geometric fiber has finite automorphism group. For an arbitrary finite-type bounding family, a finite smooth stratification of the base reduces to that version of the theorem.

The generic hypothesis is imposed on every irreducible parameter component. Finiteness of the automorphism group of one special fiber does not replace it. The proof permits an automorphism to cease to extend at another fiber; it establishes finite type, not properness of the relative automorphism scheme.

## A finite space of Hodge isometries

Set
\[
\mathbb V_{\mathbb Z}=(R^3f_*\mathbb Z)/\mathrm{torsion},
\qquad n=\operatorname{rank}\mathbb V_{\mathbb Z}.
\]
After treating connected components of \(S\) separately, \(n\) is constant. Since \(H^1(Y,\mathbb Q)=0\), all of \(H^3(Y,\mathbb Q)\) is primitive. The cup-product pairing \(Q\), with the conventional polarization sign, is therefore a polarization of the entire weight-three variation and does not depend on a choice of ample class. This is also the observation used in [Lutz, Proposition 5.11](https://arxiv.org/html/2410.05949v3#S5.SS4).

For an endomorphism \(A\), denote its \(Q\)-adjoint by \(A^\dagger\). The weight-zero variation \(\mathbb E=\operatorname{End}(\mathbb V)\) has the integral polarization
\[
q(A,B)=\operatorname{Tr}(AB^\dagger).
\tag{1}
\]
The free middle cohomology pairing is unimodular, so the adjoint preserves integral endomorphisms. One can instead clear a fixed denominator in (1), with no change to the argument.

The sign in (1) matters. For a real endomorphism of Hodge type \((0,0)\), \(A\) commutes with the Weil operator. Its \(Q\)-adjoint is then also its adjoint for the positive Hodge metric, so \(q(A,A)\) is its nonnegative squared Hilbert–Schmidt norm. More generally, applying the Weil operator on \(\operatorname{End}(\mathbb V)\) gives the usual positive metric, which verifies the polarization convention in (1).

If \(u\) is an integral Hodge isometry of \(\mathbb V_s\), then
\[
u^\dagger u=1,
\qquad q(u,u)=n.
\tag{2}
\]
Thus every possible action on \(H^3\), including the action of an automorphism of arbitrarily large graph degree, lies in one bounded-norm Hodge locus.

[Cattani–Deligne–Kaplan, *On the locus of Hodge classes*, Theorem 1.1, preprint p. 2](https://arxiv.org/pdf/alg-geom/9402009) states that integral type-\((0,0)\) classes of bounded polarization norm in a weight-zero variation form an algebraic variety finite over the base. Apply it to \(\mathbb E\), with bound \(n\). The condition \(u^\dagger u=1\) is locally constant on the resulting space of flat integral classes, so it selects an open-and-closed union of components. We obtain a reduced algebraic variety
\[
T\longrightarrow S
\tag{3}
\]
finite over \(S\), whose complex points over \(s\) are precisely the integral Hodge isometries of \(H^3(Y_s,\mathbb Z)/\mathrm{torsion}\). The identity is a distinguished open-and-closed section \(S\hookrightarrow T\).

The fiber \(T_s\) is finite. This also follows directly because Hodge isometries preserve a positive definite metric and an integral lattice. CDK supplies the additional global finite-type statement as \(s\) varies.

## The local comparison with automorphisms

Write
\[
\mathcal A=\operatorname{Aut}_S(\mathcal Y).
\]
It is a separated scheme locally of finite type, represented by the open graph locus in the relative Hilbert scheme of \(\mathcal Y\times_S\mathcal Y\). It need not initially be quasi-compact. It is unramified over \(S\), because \(H^0(Y_s,T_{Y_s})=0\). The latter follows by contraction with a holomorphic volume form and \(H^{2,0}(Y_s)=0\).

The action on degree-three cohomology gives a morphism
\[
\rho:\mathcal A_{\mathrm{red}}\longrightarrow T.
\tag{4}
\]
Use inverse pullback if a covariant group-action convention is desired. This does not affect (2) or the kernel.

Here is an algebraicity justification for (4). On each finite-type open part of \(\mathcal A_{\mathrm{red}}\), the universal automorphism gives its usual algebraic action on relative de Rham cohomology and the corresponding analytic lift to (3). An analytic lift of an algebraic morphism through a finite algebraic morphism is algebraic. Indeed, its graph is a section of a finite algebraic pullback; over a dense open where the relevant reduced components are étale, that section selects algebraic connected components of degree one. Their closures are algebraic, and the analytically isomorphic finite projection is algebraically an isomorphism. Applying this component by component also handles a reduced source which is not normal. These algebraic lifts agree on overlaps, giving (4).

**Local comparison.** The morphism (4) is étale.

**Proof.** Fix \(g\in\operatorname{Aut}(Y_s)\), and let \(U=\operatorname{Def}(Y_s)\) be a sufficiently small full Kuranishi neighborhood. Every automorphism induces an automorphism \(\alpha_g\) of this germ and an isomorphism of the universal families covering \(\alpha_g\); see [Lutz, Proposition 5.4](https://arxiv.org/html/2410.05949v3#S5.SS2). Let \(u\) be the induced degree-three isometry under a local flat marking.

The period map to the projective space of \(H^3\), recording \(H^{3,0}\), is a local embedding by infinitesimal Torelli. It is equivariant for \(\alpha_g\) and \(u\). Consequently, on \(U\),
\[
u\text{ is a Hodge isometry at }t
\quad\Longleftrightarrow\quad
\alpha_g(t)=t.
\tag{5}
\]
For the forward direction, preservation of \(H^{3,0}_t\), equivariance, and the local embedding already force equality of the two base points. For the reverse direction, the universal-family isomorphism restricts to an actual automorphism of \(Y_t\), which preserves its full Hodge structure.

The germ of the relative automorphism space at \(g\) represents the fixed locus of \(\alpha_g\). This follows from universality of the marked deformation and absence of infinitesimal automorphisms: deforming the chosen isomorphism \(g\) is exactly identifying the two universal deformations related by \(\alpha_g\). The germ of \(T\) at \(u\) is the same locus by (5). Thus (4) is locally an analytic isomorphism at this point.

For an arbitrary family \(\mathcal Y\to S\), pull back both descriptions along its local classifying map to \(U\). The inverse image can be nonreduced if the family meets the fixed locus nontransversely. Taking the reduced structures on both sides preserves the local analytic isomorphism. Analytic local isomorphisms of algebraic schemes locally of finite type over \(\mathbb C\) are étale. This proves the claim. \(\square\)

No assertion of surjectivity of \(\rho\) is made: a Hodge isometry need not be induced by an automorphism. Nor is the realization locus asserted to be closed.

Let \(\mathcal K\subset\mathcal A_{\mathrm{red}}\) be the inverse image of the identity section of \(T\). Then
\[
\mathcal K\longrightarrow S
\tag{6}
\]
is separated and étale. Its complex fiber is the kernel of the automorphism action on free \(H^3\). For any realized isometry \(u\in T_s\), the fiber \(\rho^{-1}(u)\) is a torsor under \(\mathcal K_s\) as a set. The same assertion holds after geometric base change, since the cohomological action, identity, and composition relations are algebraic.

## A finite-type lemma for an étale morphism

**Lemma.** Let \(B\) be a normal integral complex variety of finite type. Let \(E\to B\) be a separated étale morphism, not assumed quasi-compact. If its geometric generic fiber is finite, then \(E\to B\) is of finite type. In fact, each connected component of \(E\) is an open subscheme of a finite normalization of \(B\).

**Proof.** The source is locally Noetherian and normal. Its irreducible components are disjoint and open. Étaleness makes each component dominate \(B\), so the finite generic fiber permits only finitely many components.

Take one such component \(E_i\), with finite function-field extension \(L_i/\mathbb C(B)\). The normalization \(\overline B_i\) of \(B\) in \(L_i\) is finite over \(B\), because complex varieties are excellent. Normality of \(E_i\) gives a factorization \(E_i\to\overline B_i\): integral functions on the latter are integral over local functions on the former and hence regular there.

On any quasi-compact affine open in \(E_i\), this factorization is separated, quasi-finite, and birational onto the normal target. The usual finite-type Zariski Main Theorem therefore makes it an open immersion. For two such opens, the two inverses over the intersection of their images agree at the generic point; separatedness makes them agree everywhere on that integral intersection. They glue to a global open immersion
\[
E_i\hookrightarrow\overline B_i.
\]
An open subscheme of a Noetherian scheme is quasi-compact. Thus each \(E_i\), and then \(E\), is of finite type. \(\square\)

The standard ingredients are [the finite-type Zariski Main Theorem](https://stacks.math.columbia.edu/tag/02LQ) and [finiteness of normalization for Nagata schemes](https://stacks.math.columbia.edu/tag/035E). The proof uses the former only on quasi-compact affine opens; it does not assume the quasi-compactness it is proving.

**Corollary.** If \(B\) is any reduced finite-type complex variety and \(E\to B\) is separated étale with finite geometric fibers, then \(E\to B\) is of finite type.

**Proof.** Normalize the finitely many irreducible components of \(B\) and take their disjoint union \(B^\nu\to B\). This is finite and surjective. The base change \(E\times_B B^\nu\to B^\nu\) is étale, hence normal on each normal component, and has finite geometric generic fibers. Apply the lemma component by component. Its source is quasi-compact and maps surjectively to \(E\), so \(E\) is quasi-compact. Together with local finite presentation, this gives finite type. \(\square\)

This corollary does not discard components supported over a proper Hodge locus. Such components are handled as components of the target \(T\) itself after normalization.

## Proof of the theorem

Apply the lemma to (6), on each connected component of the smooth base \(S\). Its geometric generic fiber is finite because it is a subgroup of the assumed finite generic automorphism group. Hence \(\mathcal K\to S\) is of finite type; being étale, it has finite geometric fibers.

Every fiber of (4) is empty or a torsor under such a finite kernel. Thus (4) has finite geometric fibers. The finite space \(T\) is reduced and of finite type, so the corollary to the lemma makes \(\mathcal A_{\mathrm{red}}\to T\) of finite type. It follows that \(\mathcal A_{\mathrm{red}}\), and therefore the locally finite-type scheme \(\mathcal A\) with the same underlying topological space, is quasi-compact and of finite type over \(S\).

Every \(\operatorname{Aut}(Y_s)\) is finite: its image belongs to the finite set \(T_s\), and its kernel is finite. The finite-type unramified morphism \(\mathcal A\to S\) has a uniform bound on the cardinalities of its geometric fibers, by a finite stratification. Therefore the orders of all groups acting faithfully on these fibers are bounded. In particular, only finitely many abstract finite groups need be considered for free actions.

For a fixed finite group \(G\), impose its multiplication relations in the finite-type fiber product \(\mathcal A^{|G|}_S\). This gives a finite-type parameter scheme \(R_G\) with a universal \(G\)-action on \(\mathcal Y\times_S R_G\). For each \(g\ne1\), the fixed-point locus in the universal threefold is closed; its projection to \(R_G\) is proper and therefore has closed image. Removing these finitely many images gives the open free-action locus.

Over that locus the finite quotient exists and is smooth over the base. It is projective: the norm of a chosen relatively ample line bundle on the source has its canonical permutation linearization and descends to a relatively ample bundle. Thus a finite list of finite-type bases gives smooth projective quotient families containing every free quotient. The strict Calabi–Yau quotients are a subcollection and are therefore algebraically bounded as well. This proves the theorem.

In particular, the argument establishes bounded automorphism-graph Hilbert polynomials after the fact. It does not infer them from bounded group orders alone.

## A full deformation-class form

**Corollary.** Suppose the full very-general member of a strict Calabi–Yau threefold deformation class has finite automorphism group. Then all finite free strict quotients of members of that deformation class are algebraically bounded.

The word “full” refers to a full Kuranishi deformation, not to the general member of an arbitrarily restricted subfamily.

**Proof.** Finiteness of the full generic automorphism group transports through overlapping full versal neighborhoods. On a common open part, one can choose a fiber very general for both families, using countability of the relative Hilbert components and the Baire category theorem. Equivalently, the geometric generic fiber and a very general complex fiber have isomorphic automorphism groups; this is the initial generic-fiber comparison in [Lutz, Proposition 6.9](https://arxiv.org/html/2410.05949v3#S6.SS2). Hence a finite deformation chain transports the generic-finiteness property throughout the class.

For every member \(Y\), [Lutz, Proposition 5.11](https://arxiv.org/html/2410.05949v3#S5.SS4) makes the action of \(\operatorname{Aut}(Y)\) on \(H^3\) finite and places a finite-index subgroup among the automorphisms of a very general full deformation. Since the latter group is finite, \(\operatorname{Aut}(Y)\) itself is finite.

Theorem A of [quotient-cone-action.md](quotient-cone-action.md) supplies a finite-type bounding family for the whole deformation class. Restrict to its smooth strict Calabi–Yau locus and use a finite smooth stratification of the base. Every fiber now has finite automorphism group, so the theorem above applies on every stratum. \(\square\)

## The residual obstruction

The finite space \(T\) controls all possible actions on \(H^3\) in any bounded family, without a generic-finiteness assumption. Local Torelli also supplies the separated étale comparison (4) unconditionally. What can fail is finiteness of its fibers: the \(H^3\)-trivial automorphism kernel may be infinite and may act faithfully on \(H^2\).

The all-Euler kernel result in [quotient-cone-action.md](quotient-cone-action.md#the-cohomologically-trivial-kernel) concerns the kernel on \(H^2\), so it cannot be substituted for this \(H^3\)-kernel. Bounded order of a chosen deck group also does not make the full kernel finite or control the number of lifts of a given finite \(H^3\)-representation.

Thus this Hodge argument closes the finite-generic-automorphism case and isolates the remaining case as a full covering deformation class with infinite generic automorphism group, together with an unresolved problem about finite actions in its degree-three kernel. The cone criterion in [quotient-cone-criterion.md](quotient-cone-criterion.md) provides an independent way to close many such classes.
