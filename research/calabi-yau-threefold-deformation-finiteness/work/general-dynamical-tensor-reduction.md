# A Chern-null eigenclass and tangent-specific tensor production

Date: 2026-10-25. Status: a deduction producing an actual symmetric differential from a numerical-dimension-two automorphism eigenclass after full null divisors have been excluded, and an actual rank-three bundle counterexample to a more general stability-based bridge. Independent mathematical review remains pending. Tensor production without the dynamical hypothesis remains unresolved.

Continuation: [tangent tensor rigidity](general-tangent-tensor-rigidity.md) proves a uniform twist gap near a smooth full-holonomy fiber and classifies holomorphic differential operators between symmetric cotangent powers with a common line twist. Its explicit compact rational \(A_1/V_4\) quotient has all tangent-representation indices zero and no symmetric tensor, but every nonzero nef target class has positive ordinary Chern pairing on a crepant resolution. Thus the graph alone does not supply the tensor, while the finite-birational-group Chern-null residual remains open.

## Positive reduction

Let \(X\) be a smooth projective threefold with \(\omega_X\simeq\mathcal O_X\). Suppose that an actual automorphism \(f\in\operatorname{Aut}(X)\) and a nonzero nef real divisor class \(\beta\) satisfy

\[
f^*\beta=\lambda\beta,
\qquad \lambda>1,
\qquad \beta^2\ne0.
\tag{DT1}
\]

Then there is an \(\operatorname{Aut}(X)\)-equivariant birational contraction

\[
\sigma:X\longrightarrow Y=T/G,
\tag{DT2}
\]

where \(T\) is an abelian threefold and \(G\) acts freely outside a finite set. Every exceptional prime of \(\sigma\) is fully \(\beta\)-null: the pullback of \(\beta\) to a resolution of its normalization is numerically trivial.

In particular, if \(X\) has no fully \(\beta\)-null prime, then \(\sigma\) is an isomorphism, \(T\to X\) is étale, and

\[
\widetilde q(X)=3,
\qquad
H^0\!\left(X,\operatorname{Sym}^{18}\Omega_X^1\right)\ne0.
\tag{DT3}
\]

Consequently the smooth full-null-free, full-\(\mathrm{SU}_3\) residual cannot carry the eigenclass in (DT1). This is a positive tensor-production result with an additional geometric hypothesis, rather than a replacement of the general sublinear-twist problem. It uses the actual tangent Chern class and the geometry of its contraction.

### Two nef eigenclasses produce a big class

The action of \(f^*\) preserves the nef cone and the integral numerical divisor lattice. Since it has an eigenvalue greater than one, its inverse has spectral radius \(\mu>1\). Perron–Frobenius theory for the nef cone supplies a nonzero nef class \(\gamma\) with

\[
f^*\gamma=\mu^{-1}\gamma.
\tag{DT4}
\]

The two nef classes are not proportional, and \(\beta\gamma\ne0\). The latter also follows by restricting the intersection form to an ample surface: \(\beta^2H>0\), so Hodge index excludes a nonzero nef class orthogonal to \(\beta\).

The nonzero products \(\beta^2\) and \(\beta\gamma\) are eigenvectors with distinct eigenvalues \(\lambda^2\) and \(\lambda\mu^{-1}\). The nef wedge lemma therefore gives

\[
\beta^2\gamma>0.
\tag{DT5}
\]

The original input is [Dinh–Sibony, Lemma 4.3 in the linked preprint](https://arxiv.org/pdf/math/0212081#page=11); the exact formulation used here is also [Cantat–Zeghib, Proposition 6.3(2)](https://www.numdam.org/item/10.24033/asens.2170.pdf#page=29). Invariance of the top intersection in (DT5) additionally forces \(\mu=\lambda^2\).

Naturality of the actual tangent Chern class gives

\[
c_2(X)\beta=\lambda\,c_2(X)\beta,
\qquad
c_2(X)\gamma=\mu^{-1}c_2(X)\gamma.
\]

Both pairings vanish. Thus

\[
\theta=\beta+\gamma\text{ is nef and big},
\qquad c_2(X)\theta=0.
\tag{DT6}
\]

The original class automatically satisfies \(\beta^3=0\), by the same eigenvalue argument. Hence (DT1) is exactly the numerical-dimension-two expanding-eigenclass branch.

### The maximal Chern contraction

By [Campana–Wang–Zhang, Theorem 4.1(1)](https://arxiv.org/pdf/1203.5665#page=14), (DT6) gives (DT2). The construction in its proof uses

\[
\mathcal N=\operatorname{Nef}(X)\cap c_2(X)^\perp,
\qquad
\mathcal C=\overline{\operatorname{NE}}(X)\cap\mathcal N^\perp,
\tag{DT7}
\]

and contracts precisely the curves whose classes lie in \(\mathcal C\). In particular every contracted curve is \(\beta\)-null, since \(\beta\in\mathcal N\).

The quotient \(Y=T/G\) has isolated singularities and is \(\mathbb Q\)-factorial. The contraction is crepant: its source and target have numerically trivial canonical divisors, and the exceptional discrepancy divisor vanishes by the negativity lemma. An exceptional divisor cannot dominate a subvariety of the smooth locus of \(Y\), because a smooth germ has strictly positive divisorial discrepancies. Thus every exceptional prime maps to one of the isolated quotient points. Every curve on its resolved normalization maps to either a contracted curve or a point, proving full \(\beta\)-nullness.

If fully \(\beta\)-null primes have been excluded, \(\sigma\) has no exceptional divisor. A nontrivial projective birational morphism to a \(\mathbb Q\)-factorial target cannot be small: a relatively ample divisor would be the pullback of its \(\mathbb Q\)-Cartier pushforward and would have degree zero on every contracted curve. Hence \(\sigma\) is an isomorphism. Purity then makes the quasi-étale abelian cover of the smooth \(X\) étale. The degree-\(18\) invariant construction in the [finite-group tensor lemma](general-fixed-degree-tensor-selection.md#finite-group-lemma) proves (DT3).

## A bundle-theoretic obstruction

There is an actual projective example showing that boundary Chern equality, stable symmetric powers and absence of fully null divisors do not suffice for arbitrary rank-three bundles. This identifies why the tangent-specific input in the preceding contraction argument cannot simply be replaced by general stability theory.

Choose a polarized projective K3 surface \((S,H)\). By [Li–Qin, Theorem 1.1](https://arxiv.org/pdf/math/9411233#page=1), for every sufficiently large integer \(n\) there is an \(H\)-slope-stable locally free bundle \(V\) with

\[
\operatorname{rank}V=3,
\qquad \det V\simeq\mathcal O_S,
\qquad c_2(V)=n.
\tag{DT8}
\]

Choose \(n\) odd. Stability gives \(H^0(V)=H^0(V^*)=0\), while Riemann–Roch and Serre duality give \(h^1(V)=n-6\), an odd number. If \(V\simeq V^*\), simplicity makes the self-duality symmetric or alternating; odd rank excludes the alternating case. A symmetric self-duality would induce a nondegenerate alternating pairing on \(H^1(V)\), contradicting its odd dimension. Thus \(V\) is not self-dual.

The simply connected K3 base makes the irreducible Hermitian–Einstein holonomy connected. In rank three with trivial determinant, the proper irreducible alternative to \(\mathrm{SU}_3\) is \(\mathrm{SO}_3\), which would give self-duality. See the algebraic version in [Balaji–Kollár, Proposition 7 and Section 45](https://www.cmi.ac.in/~balaji/Publications/HolonomyGroupsOfStableVectorBundles.pdf#page=25). Therefore \(V\) has full \(\mathrm{SU}_3\) holonomy, and every \(\operatorname{Sym}^mV\) is stable.

Let \(E\) be elliptic and put

\[
X=S\times E,
\qquad \beta=p_S^*H,
\qquad F=p_S^*V,
\qquad \eta=[\mathrm{point}]\times E.
\tag{DT9}
\]

Then \(F\) and all its symmetric powers remain stable for product polarizations whose K3 part is proportional to \(H\), and

\[
\nu(\beta)=2,
\qquad
\beta^2=H^2\eta,
\qquad
c_2(X)=24\eta,
\qquad
c_2(F)=n\eta,
\tag{DT10}
\]

\[
c_2(X)\beta=c_2(F)\beta=0,
\qquad
c_3(X)=c_3(F)=0.
\tag{DT11}
\]

No prime divisor is fully \(\beta\)-null: every prime in \(S\times E\) has positive-dimensional image in \(S\), on which \(H\) is ample. The ample-section condition can also hold. Choose a sufficiently ample multiple \(H'\) of \(H\) and a line bundle \(M\) of degree at least three on \(E\). A general member \(A\in|p_S^*H'\otimes p_E^*M|\) contains no elliptic fiber, since at least three general coefficient sections on the surface have no common zero. Thus \(A\to S\) is finite and \(\beta|_A\) is ample.

Nevertheless \(F\) is not weakly pseudoeffective. Otherwise [Gachet, Theorem 1.3](https://arxiv.org/pdf/2009.10044v2#page=2), applied to \(F\) and a stable symmetric power, would force its second Chern class to pair trivially with an ample divisor. Its pairing with \(p_S^*H'+p_E^*[\mathrm{point}]\) is instead \(n>0\). Consequently \(F\) admits no sequence of symmetric-tensor sections with sublinear numerical twisting.

The same example retains full bundle holonomy along a collapsing metric family. For product Ricci-flat forms

\[
\omega_t=p_S^*\omega_S+t\,p_E^*\omega_E,
\]

the fixed pulled-back Hermitian–Einstein connection on \(F\) has curvature entirely in the K3 directions. Its squared curvature integral is proportional to \(t\), while its holonomy remains \(\mathrm{SU}_3\). Thus vanishing unnormalized curvature energy and the proportionality \(\beta^2\propto c_2(F)\) do not repair this auxiliary-bundle bridge.

This example has an elliptic factor and \(F\ne\Omega_X^1\). It is not a counterexample to tensor production for the actual tangent bundle of a strict full-\(\mathrm{SU}_3\) threefold. The torsion-free identification of the tangent connection with the collapsing metric, or equivalent global geometry, is an essential additional input.

## Remaining branch

The automorphism argument supplies an actual symmetric differential in the full-null-free numerical-dimension-two eigenclass branch. It does not apply to a merely birational transformation, to finite birational group, or to an expanding nef class with square zero: in that last case the wedge argument starts with a vanishing product. No sublinear-twist construction for those residual cases is obtained here. The auxiliary-bundle example rules out a general stability-and-Chern-class shortcut, while leaving a tangent-specific analytic or algebraic estimate possible.
