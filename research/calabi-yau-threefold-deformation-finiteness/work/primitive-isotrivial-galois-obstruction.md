# A Galois obstruction to an isotrivial elliptic cover

Author: Lacia. Date: 2026-10-14. Status: complete arguments under the stated hypotheses, not independently reviewed.

Continuation: an [explicit cyclic \((3,3)\) example](primitive-isotrivial-cyclic-web.md) realizes a non-Galois isotrivial elliptic web on a smooth simply connected Picard-one CY. Its product cover has a general-type Galois closure as required here. Thus the remaining non-Galois case is nonempty; this example has \(c_2H=54\), rather than the primitive target value twelve.

## Result

Let \(X\) be a smooth projective complex threefold with

\[
K_X\simeq\mathcal O_X,\qquad \rho(X)=1,\qquad |\pi_1(X)|<\infty.
\tag{1}
\]

**Theorem.** Every smooth projective irregular threefold \(Y\) admitting a dominant Galois rational map to \(X\) is of general type.

Consequently, there is no dominant Galois rational map \(E\times S\dashrightarrow X\), where \(E\) is an elliptic curve and \(S\) is a smooth projective surface. An arbitrary product cover arising by trivializing an isotrivial elliptic covering family has degree at least three, is non-Galois, and its Galois closure has a smooth projective model \(Z\) satisfying

\[
\kappa(Z)=3.
\tag{2}
\]

Here irregular means \(q(Y)=h^0(Y,\Omega_Y^1)>0\), and Galois refers to the finite extension of function fields. No regular deck action on the original model is assumed.

This complements the [Mumford–Tate obstruction](primitive-isotrivial-hodge-obstruction.md): no assumption on \(H^3(X)\) or its Mumford–Tate group is used. The result does not exclude arbitrary isotrivial elliptic webs, and it does not establish persistence of an elliptic curve in an analytic bubble deformation.

## Fibration input

We use [Amerik–Campana, Theorem 2.1, pp. 6–7 of the author manuscript](https://www.imo.universite-paris-saclay.fr/~ekaterina.amerik/articles/fibrat-final.pdf): a nontrivial rational fibration of a smooth projective variety with trivial canonical bundle and cyclic Néron–Severi group has general fiber of general type. Their proof applies unchanged to Picard number one: its numerical input is that a nonzero effective divisor is ample, which remains true when the Néron–Severi group has torsion.

In particular, under the first two assumptions of (1), a rational fibration of \(X\) cannot have general fiber generically finitely dominated by a positive-dimensional smooth projective variety of Kodaira dimension zero. Pullback of pluricanonical forms under a dominant generically finite rational map would make the source general type as well.

## Galois cover of intermediate Kodaira dimension

**Lemma.** Let \(Y\dashrightarrow X\) be a dominant Galois rational map, where \(Y\) is a smooth projective threefold and \(X\) satisfies the first two assumptions of (1). Then \(\kappa(Y)\) cannot equal one or two.

Write \(G=\operatorname{Gal}(\mathbf C(Y)/\mathbf C(X))\), so \(X\) is birational to \(Y/G\). Suppose \(r=\kappa(Y)\in\{1,2\}\). The birational action of \(G\) preserves the pluricanonical ring, and therefore preserves the Iitaka fibration

\[
Y\dashrightarrow B,\qquad \dim B=r.
\]

Choose an equivariant projective resolution of the action and of this fibration. Its general connected fiber \(F\) has dimension \(3-r>0\) and Kodaira dimension zero. The induced rational map

\[
X\dashrightarrow B/G
\]

has, after Stein factorization, positive-dimensional base of dimension \(r\). A general connected fiber is generically finitely dominated by one of the general fibers \(F\) upstairs. This contradicts the fibration input. Notice that neither regularity of the original deck transformations nor an almost holomorphic map on \(X\) was assumed.

Every generically finite rational cover of \(X\) has a nonzero holomorphic three-form, obtained by pullback on a resolution and birational invariance. Hence it has nonnegative Kodaira dimension. The lemma leaves only zero and three; the zero case for an irregular source is excluded below.

## Picard-one birational rigidity for a canonical model

We need a separate elementary observation for an abelian source.

**Lemma.** Suppose \(X\) is smooth projective, \(K_X\simeq\mathcal O_X\), and \(\rho(X)=1\). Let \(Q\) be a normal projective variety birational to \(X\), with canonical singularities and trivial canonical sheaf. Then the given birational map extends to an isomorphism \(X\simeq Q\).

Take a common smooth resolution

\[
X\xleftarrow{p}W\xrightarrow{q}Q.
\]

The nonzero volume forms of \(X\) and \(Q\) pull back to scalar multiples on \(W\). Their common divisor has strictly positive coefficient on every \(p\)-exceptional prime, because \(X\) is smooth, and has coefficient zero on every prime that is not \(q\)-exceptional. Thus every \(p\)-exceptional prime is \(q\)-exceptional.

Choose a sufficiently divisible very ample Cartier divisor \(A\) on \(Q\), and let \(D=p_*q^*A\) on \(X\). Choose a general member when interpreting these as divisors. Since every \(p\)-exceptional prime is \(q\)-exceptional, a general \(q^*A\) contains no \(p\)-exceptional prime. Consequently

\[
p^*D=q^*A+F
\tag{3}
\]

for an effective \(p\)-exceptional divisor \(F\), which is also \(q\)-exceptional. The divisor \(D\) is nonzero and effective, hence ample by \(\rho(X)=1\).

For every \(m\geq0\), (3) and normality give

\[
H^0(X,mD)
=H^0(W,mq^*A+mF)
=H^0(Q,mA).
\tag{4}
\]

The second equality is Hartogs extension across the codimension-at-least-two images of \(F\): a rational section with possible poles only along a \(q\)-exceptional divisor is already a regular section downstairs. Conversely, a section of \(mA\) pulls back and remains a section after adding the effective \(mF\). These identifications respect multiplication. Taking Proj of the common section ring, with both \(D\) and \(A\) ample, proves the lemma. This proof requires neither a flop factorization nor a smooth model of \(Q\) with trivial canonical bundle.

## Irregular cover of Kodaira dimension zero

Suppose \(Y\dashrightarrow X\) is Galois, \(\kappa(Y)=0\), and \(q(Y)>0\). By [Kawamata, *Characterization of abelian varieties*, Theorem 1 and Corollary 2](https://www.numdam.org/item/CM_1981__43_2_253_0.pdf), the Albanese morphism

\[
\alpha:Y\longrightarrow A=\operatorname{Alb}(Y)
\]

is surjective with connected fibers, \(1\leq\dim A\leq3\), and it is birational if \(\dim A=3\).

First suppose \(\dim A=1\) or two. For its smooth general fiber \(F\), subadditivity over an abelian variety gives

\[
0=\kappa(Y)\geq\kappa(F).
\]

The precise input is [Hacon–Popa–Schnell, Theorem 1.1](https://people.math.harvard.edu/~mpopa/papers/HPS.pdf), proving the Cao–Păun inequality. Every birational deck transformation induces an affine automorphism of the Albanese variety, so the Albanese fibration descends to a nontrivial rational map \(X\dashrightarrow A/G_A\), where \(G_A\) is the induced finite group. After Stein factorization, a general connected fiber is generically finitely dominated by \(F\). The fibration input would force \(F\) to be of general type, contradicting the displayed inequality. Resolving the action does not change the Albanese variety or the birational type of a general fiber.

If \(\dim A=3\), replace \(Y\) birationally by \(A\). Birational self-maps of an abelian variety are regular automorphisms, so the deck group acts regularly on \(A\). The pullback of the volume form of \(X\) is a nonzero, and therefore nowhere vanishing, volume form on \(A\). It is invariant under the deck group. At each fixed point the linear action thus has determinant one. In particular, there are no nontrivial pseudoreflections, the finite quotient

\[
Q=A/G
\]

has Gorenstein canonical quotient singularities, and its canonical sheaf is trivial. The preceding lemma gives \(Q\simeq X\). The finite morphism \(A\to X\) between smooth varieties is étale: its Jacobian is the ratio of two nowhere vanishing volume forms, so has no zero. This is incompatible with finite \(\pi_1(X)\), because \(\pi_1(A)\simeq\mathbf Z^6\) would be a finite-index subgroup. This excludes the remaining zero-Kodaira-dimension case and proves the theorem.

## Product cover and its closure

The threefold \(E\times S\) is irregular and has Kodaira dimension at most two. It therefore cannot be a Galois rational cover of \(X\). Since degree two extensions in characteristic zero are Galois, and degree one is Galois as well, any such product cover has degree at least three.

Now let \(Z\) be a smooth projective model of its Galois closure. The dominant rational map \(Z\dashrightarrow E\times S\) pulls back the nonzero holomorphic one-form on \(E\). It remains nonzero because the map is generically finite. Holomorphic one-forms extend under the birational resolution used to define this pullback, so \(q(Z)>0\). The theorem applies to the Galois map \(Z\dashrightarrow X\) and gives (2).

## Ramification along the elliptic fiber

There is a geometric consequence of (2). Let \(W\to E\times S\) be the normalization in the Galois-closure field. For general \(s\in S\), every connected smooth model \(C\) of the inverse image of \(E\times\{s\}\) has genus at least two. Indeed, resolve \(W\) and the map to \(S\), then take its Stein factorization. A general fiber is a curve, and the canonical bundle of the smooth general-type total space restricts to its canonical bundle. This restriction is big: a big divisor is an ample rational divisor plus an effective rational divisor, and a general fiber is not contained in the latter. Hence \(K_C\) is big. The finite map \(C\to E\) must therefore ramify, by Riemann–Hurwitz.

In contrast, the original product rational map \(f:E\times S\dashrightarrow X\) is étale along the whole general elliptic fiber. Its indeterminacy has dimension at most one and therefore misses a general fiber. The pullback three-form is

\[
f^*\Omega_X=\eta_E\wedge\sigma_S,
\qquad 0\ne\sigma_S\in H^0(S,K_S),
\]

so its Jacobian has no zero along \(E\times\{s\}\) when \(\sigma_S(s)\ne0\).

Thus the ramification of the closure along a general elliptic fiber occurs above a sheet on which the original map is locally unramified. In valuation terms, the inertia group \(I\) is nontrivial but fixes that sheet of the original permutation representation. Since the action of the Galois group on the original sheets is faithful, the same inertia group acts nontrivially on another sheet. Some branch divisor therefore has both an unramified sheet and a ramified sheet. This is a necessary mixed ramification phenomenon; replacing the original cover by its closure cannot preserve its elliptic fibers as unramified covers.

## Remaining issue

An isotrivial algebraic covering family gives a product rational cover after finite base change, but this cover need not be Galois. Its Galois closure necessarily loses the product's low Kodaira dimension by (2). A general-type Galois closure is possible for a finite extension and gives no contradiction by itself. The normality of the original product extension cannot be inserted without proof.

This distinction is also emphasized by [Verni, *Galois covers of Calabi–Yau manifolds*, Definition 1.6 and Corollary 1.18](https://arxiv.org/html/2507.14359v3): even rational covers between varieties with trivial canonical bundle need not have a Galois closure of Kodaira dimension zero. The hyper-Kähler branch-divisor theorem in that paper is not being applied to a Calabi–Yau threefold.

Thus the remaining compact geometric possibility is a genuinely non-Galois elliptic web in the special Hodge locus left by the earlier Mumford–Tate criterion. No unrestricted primitive-degree or deformation-finiteness bound follows yet.
