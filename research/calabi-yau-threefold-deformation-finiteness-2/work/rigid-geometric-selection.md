# Rigid threefold and canonical degeneration

Date: 2026-10-28. Status: a geometric deduction with a complete argument at the algebraic curve scope below, awaiting independent review. No boundedness theorem for all rigid Calabi–Yau threefolds is claimed.

## Result

Let \(\mathcal C\) be the exact class in the [problem](../input/56-calabi-yau-threefold-deformation-finiteness.md). Here **rigid** means \(h^{2,1}(X)=0\); there is no assumption on \(\rho(X)\).

**Theorem A.** Let \(f:\mathcal X\to C\) be a flat projective morphism to a smooth connected complex algebraic curve with a marked point \(0\), and let \(\mathcal L\) be a relatively ample line bundle. Suppose that, after shrinking around \(0\), every fiber over \(C\setminus\{0\}\) belongs to \(\mathcal C\) and is rigid. Suppose that the scheme-theoretic central fiber \(X_0\) is an integral normal projective variety with canonical singularities and \(K_{X_0}\sim_{\mathbf Q}0\). Then \(X_0\) is smooth and isomorphic to the general fiber. After a finite base change and localizing at a point above \(0\), the polarized family is a product.

Consequently, a genuinely singular normal canonical Calabi–Yau threefold which has a projective algebraic smoothing by members of \(\mathcal C\) satisfies

\[
\boxed{h^{2,1}(X_t)\geq1\qquad(t\ne0).}
\tag{1}
\]

This requires neither isolated singularities nor a small resolution. It is a geometric obstruction to obtaining a rigid threefold as the smooth side of such a degeneration. It does not exclude rigid crepant resolutions of smoothable singular threefolds: a resolution and a smoothing play different roles in that situation.

The argument is a version of the Matsusaka–Mumford extension mechanism. The classical [Matsusaka–Mumford theorem, Theorem 2](https://www.dam.brown.edu/people/mumford/alg_geom/papers/1964a--2FundTh-Matsusaka-JS.pdf), assumes smooth special fibers. The lemma below supplies the particular normal special-fiber extension needed here, rather than applying that smooth statement outside its hypotheses.

## Polarized extension lemma

Let \(R\) be the local ring of a smooth complex algebraic curve at a closed point, let \(t\) be a uniformizer, and write \(\eta=\operatorname{Spec}\operatorname{Frac}(R)\). Let \(X\) be a smooth connected projective variety with an ample line bundle \(A\). Suppose

\[
g:\mathcal Y\longrightarrow\operatorname{Spec}R
\]

is flat and projective, with relatively ample line bundle \(\mathcal L\), and that

\[
(\mathcal Y_\eta,\mathcal L_\eta)
\simeq(X,A)\times\eta.
\tag{2}
\]

Assume the scheme-theoretic special fiber \(Y_0\) is integral, normal and not uniruled.

**Lemma 1.** The isomorphism in (2) extends to an isomorphism

\[
(\mathcal Y,\mathcal L)
\simeq(X,A)\times\operatorname{Spec}R.
\tag{3}
\]

For the line-bundle identification, multiplication of the generic identification by a power of \(t\) is permitted. It does not change the underlying generic-fiber isomorphism.

**Proof.** The total space \(\mathcal Y\) is normal: the base is normal, the morphism is flat, and both fibers over the trait are geometrically normal. This is the normality-ascent statement [Stacks Project, Tag 0C22](https://stacks.math.columbia.edu/tag/0C22). The same argument applies after a finite base change between smooth curve germs. In particular, no normalization altering the central fiber is needed.

Put \(\mathcal P=X\times\operatorname{Spec}R\). Resolve the birational map \(\mathcal P\dashrightarrow\mathcal Y\) from (2) by a sequence of blowups of smooth centers in the smooth variety \(\mathcal P\). This gives morphisms

\[
\mathcal P\xleftarrow{q}\mathcal Z\xrightarrow{p}\mathcal Y.
\tag{4}
\]

The centers may be taken over the special point, since the map is already an isomorphism on the generic fiber. Let \(D\subset\mathcal Z\) be the strict transform of \(Y_0\). The morphism \(p\) is birational over the generic point of the prime divisor \(Y_0\), so \(D\) is birational to \(Y_0\).

If \(D\) were exceptional for \(q\), it would be uniruled. Indeed, each exceptional prime of a sequence of smooth blowups first appears as the projectivized normal bundle of a smooth center of codimension at least two; its later strict transforms remain birational to that projective-space bundle. This contradicts the non-uniruledness of \(Y_0\). Thus \(q(D)\) is the sole prime divisor of \(\mathcal P\) over the special point, namely \(X\times\{0\}\).

The map (2) therefore identifies the special prime divisors, and it already identifies every horizontal prime divisor. Hence it is an isomorphism in codimension one. There are open subsets

\[
U\subset\mathcal P,\qquad V\subset\mathcal Y,
\qquad U\simeq V,
\tag{5}
\]

whose complements have codimension at least two and which contain the entire generic fibers.

On this common open subset, the two line bundles agree on the generic fiber. The divisor of a rational identification between them is therefore supported on the one special prime divisor. It is \(a\operatorname{div}(t)\) for some integer \(a\). Rescaling by \(t^a\) gives an isomorphism of the two line bundles throughout the common open subset.

Normality and extension of reflexive sheaves across codimension two now identify every section module, compatibly with multiplication:

\[
H^0(\mathcal P,\operatorname{pr}_X^*A^m)
\simeq H^0(\mathcal Y,\mathcal L^m)
\qquad(m\geq0).
\tag{6}
\]

The extension statement used here is [Stacks Project, Tag 0EBJ](https://stacks.math.columbia.edu/tag/0EBJ). Since both line bundles are relatively ample and both families are projective, their relative section rings recover the total spaces by relative \(\operatorname{Proj}\). Equivalently, apply the ample section-ring immersion of [Stacks Project, Tag 01VJ](https://stacks.math.columbia.edu/tag/01VJ); projectivity makes it the usual section-ring presentation. The graded identification (6) gives (3). Its restriction is the original isomorphism of varieties in (2). ∎

The normality and irreducibility of the scheme-theoretic special fiber matter. Multiple fibers and reducible fibers supply additional vertical behavior which the divisor argument does not absorb into one principal divisor. The lemma also uses relative ampleness: equality of a generic section ring is being used to reconstruct the given models themselves.

## Rigidity and finite trivialization

For \(X\in\mathcal C\), contraction with a nonzero holomorphic three-form gives

\[
H^1(X,T_X)\simeq H^1(X,\Omega_X^2)
\simeq H^{2,1}(X).
\tag{7}
\]

Thus a rigid member has a trivial local deformation germ. Also

\[
H^0(X,T_X)\simeq H^{2,0}(X)=0.
\tag{8}
\]

For any ample \(A\), the algebraic group \(\operatorname{Aut}(X,A)\) is finite: it embeds into a projective linear group after taking a very ample power of \(A\), and its Lie algebra is contained in (8). The vanishing of \(H^1(X,\mathcal O_X)\) makes the line bundle locally constant along a trivial deformation of the variety.

Restrict the given polarized family to the smooth locus \(C^*=C\setminus\{0\}\). Every polarized fiber is locally constant in moduli. Since \(C^*\) is connected, all are isomorphic to one fixed polarized pair \((X,A)\). The relative scheme of isomorphisms preserving the line-bundle class, without a chosen scalar identification of line bundles, is then a torsor under the finite group \(\operatorname{Aut}(X,A)\). A finite étale cover of \(C^*\) trivializes this torsor. On that cover the line bundle may differ from the product line bundle by a line bundle from the base; this difference disappears on the generic fiber and on a local trait. No uniform degree for the finite cover is asserted.

Normalize \(C\) in the function field of a component of that cover and localize at a point above \(0\). The resulting base is a smooth curve trait. Its pulled-back family has the constant polarized generic fiber required by (2), and its special fiber is still \(X_0\). Flatness and normality of the fibers give normality of this actual fiber product by Tag 0C22; there is no replacement of its special fiber by a different birational model.

Finally, \(X_0\) is not uniruled. On a projective resolution \(r:\widetilde X_0\to X_0\), canonical singularities give

\[
K_{\widetilde X_0}
\sim_{\mathbf Q}r^*K_{X_0}+\sum a_jE_j,
\qquad a_j\geq0.
\tag{9}
\]

Since \(K_{X_0}\sim_{\mathbf Q}0\), some positive pluricanonical power on \(\widetilde X_0\) has a nonzero section. A smooth projective uniruled variety has no such section: a generically finite rational parametrization by \(\mathbf P^1\times Z\), after resolving its indeterminacy, would pull it back to a nonzero pluricanonical section on a variety birational to \(\mathbf P^1\times Z\). All those section spaces vanish. Uniruledness is birationally invariant, so \(X_0\) is not uniruled either.

Lemma 1 now proves Theorem A. In particular, \(X_0\simeq X\) before any change of its residue field, which remains \(\mathbf C\). The original morphism is therefore smooth near \(0\); its analytic germ is locally a product by rigidity. The argument did not require a \(\mathbf Q\)-Gorenstein hypothesis on the total space or an MMP in its dimension.

## Consequence for geometric selection

The theorem closes a particular possible selection mechanism. Starting from a rigid smooth threefold, moving its complex structure in a flat projective family cannot reach a different normal canonical \(K\)-trivial central fiber. In particular, a singular canonical model cannot be produced in this way and then used as a simpler boundary representative of the same rigid smoothing sector.

There are three relevant scope distinctions.

* A singular canonical threefold may have both a rigid crepant resolution and a nonrigid smoothing. The theorem restricts the smoothing side.
* A projective degeneration of a rigid member may have a nonnormal, reducible or nonreduced central fiber. The theorem does not classify these degenerations or identify an arbitrary semistable model with a product.
* A birational contraction of a rigid member is not asserted to be a flat degeneration of that member. The theorem does not prohibit contractions, flops, or changes of the ample chamber.

Rigidity also leaves the real Kähler class free to vary on the fixed complex threefold. When \(\rho(X)>1\), even volume-normalized classes may vary in a positive-dimensional slice of the Kähler cone. Such a variation is not a flat algebraic degeneration with one given relatively ample line bundle, and the theorem imposes no diameter or noncollapse estimate on it. The normal canonical central-fiber hypotheses are not replaced by an lc cone or an arbitrary analytic cap.

For the exact smooth deformation relation of the problem, a rigid member has only its own isomorphism class in its deformation class. Indeed, Hodge numbers are constant in a smooth projective connected family, so every fiber of a family through a rigid member remains rigid; local triviality then makes all its fibers isomorphic. Apply this along each finite chain in the specified relation. Therefore finiteness of rigid deformation classes is exactly finiteness of their ordinary complex isomorphism classes.

The canonical-boundary obstruction does not bound that number. It produces no uniform ample degree, no bound on \(h^{1,1}\), and no bound on the minimum integral nef-big cube \(\eta\). Isolated rigid moduli points can still occur in different polarization components, and this argument supplies no uniform bound on the components that occur. The separate [arithmetic realization note](rigid-arithmetic-realization.md) records a different limitation on extracting such a bound from their rank-two third-cohomology Hodge structures.
