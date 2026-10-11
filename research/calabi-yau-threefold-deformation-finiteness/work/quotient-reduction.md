# Fundamental-group reduction

Date: 2026-10-12. Status: established source theorem plus elementary deductions; this does not settle the unrestricted conjecture.

## Scope

Write \(\mathcal C\) for the exact class in the [input](../input/56-calabi-yau-threefold-deformation-finiteness.md). In particular, simple connectedness is not assumed. The condition \(H^2(X,\mathcal O_X)=0\) follows from \(H^1(X,\mathcal O_X)=0\) and \(K_X\simeq\mathcal O_X\) by Serre duality in dimension three.

## Infinite fundamental group

[Hashimoto–Kanazawa, *Calabi–Yau Threefolds of Type K (I): Classification*, arXiv:1409.7601v3](https://arxiv.org/html/1409.7601v3), Theorem 1.2 / 6.4, establishes exactly fourteen deformation classes with infinite fundamental group: eight of type K and six of type A. Their definition agrees with \(\mathcal C\). Type K has a finite étale cover by a K3 surface times an elliptic curve; type A has a finite étale cover by an abelian threefold. Two possible groups for the minimal type-A cover do **not** mean two deformation classes.

There is also a direct way to place this whole sector within the fibered theorem. For type K, projection of the product cover to the elliptic curve descends to its quotient by the induced finite action. For type A, the explicit presentation in Proposition 6.2 uses \(E_1\times E_2\times E_3\), followed by finite quotients. Every displayed affine transformation preserves the first elliptic coordinate up to an affine transformation of that coordinate. Projection therefore descends to a nonconstant morphism onto a finite quotient of \(E_1\). In either case Stein factorization gives a surjective morphism with connected fibers to a projective curve. Thus every member with infinite fundamental group is actually fibered and lies in the algebraically bounded class of [Engel–Filipazzi–Greer–Mauri–Svaldi, Corollary 8.3](https://arxiv.org/html/2507.00973v1#S8).

**Consequence.** A hypothetical infinite collection of distinct deformation classes must contain infinitely many classes with finite fundamental group. More sharply, after discarding the finitely many classes which have a fibered representative, every remaining class has finite fundamental group at every point.

## Compatibility of the deformation relation

The input permits chains of smooth projective families over connected smooth complex quasi-projective bases. An analytic deformation statement should not be silently substituted for this relation.

For the present class, small analytic deformations can be realized in precisely the needed algebraic families. Choose an ample line bundle \(L\) on \(X\), and a sufficiently large power embedding \(X\) in projective space. The vanishing of \(H^2(\mathcal O_X)\) allows \(L\) to extend over the Kuranishi germ; ampleness persists locally. The Bogomolov–Tian–Todorov theorem makes the deformation germ smooth. The Hilbert scheme at the chosen embedding is smooth and maps submersively to the abstract deformation germ, so nearby deformations are fibers of its universal family. Restrict to the connected smooth locus containing the point of \(X\). It is quasi-projective, the universal family is projective and smooth, and its fibers are in \(\mathcal C\).

The needed algebraic statements are recorded in [Szendrői, *Some finiteness results for Calabi–Yau threefolds*, Proposition 1.2, Theorem 1.3 and Lemma 1.4](https://people.maths.ox.ac.uk/szendroi/finite_JLMS.pdf). A compact path through a smooth analytic family of members of \(\mathcal C\) is covered by finitely many such neighborhoods, giving a finite chain of the allowed algebraic families. This supplies the relation-level bridge when using connected deformation families in the classification above. It does not assert that one polarization persists throughout an arbitrary large deformation.

## Finite cover

A separate [very ample polarization argument](quotient-polarization.md) gives a useful test without assuming a fibration or Picard number: if \(L\) is very ample and \(c_2(X)\cdot L=12\), then \(\pi_1(X)\) is finite. Type A has intersection zero; every type K has intersection at least \(18\). This applies to a hypothetical projective smoothing of the low-Chern-degree Stanley–Reisner family because its hyperplane bundle extends and remains very ample.

If \(X\in\mathcal C\) has finite fundamental group, its universal cover \(Y\to X\) is a finite étale morphism of smooth projective varieties. The pullback of the canonical bundle is trivial. Since \(Y\) is simply connected, \(H^1(Y,\mathcal O_Y)=0\); Serre duality gives \(H^2(Y,\mathcal O_Y)=0\). Thus \(Y\in\mathcal C\).

The [finite-quotient argument](finite-quotient.md) now gives a group-order bound depending only on the covering deformation class, including when \(e(Y)=0\). Define the deformation-invariant Euler index
\[
\iota_\chi(Y)=\gcd\{\chi(Y,L):L\in\operatorname{Pic}(Y)\}>0.
\]
Every free finite group \(G\) on \(Y\) satisfies
\[
|G|\mid \iota_\chi(Y)^2
\bigl|\operatorname{GL}_{b_2(Y)}(\mathbb F_3)\bigr|.
\]
For the kernel of the action on \(H^2(Y,\mathbb Z)\), the key divisibility follows by descending \(L\boxtimes L^\vee\) through the free diagonal action on \(Y\times Y\); the cohomological image is bounded by reduction modulo three.

Consequently, finitely many simply connected covering deformation classes imply bounded orders for all finite fundamental groups arising from their free quotients. Arithmetic conjugacy and integral transfer further give finitely many quotient cubic intersection forms and \(c_2\)-pairings. For quotients of Picard rank one, these data bound the primitive ample cube and give algebraic boundedness, hence finitely many deformation classes in the input's exact sense. The covers themselves need not have Picard rank one.

The full reduction in arbitrary Picard rank still requires equivariant or ample-cone control. The finite numerical list does not yet provide bounded ample polarizations on all higher-rank quotients.

There is a useful numerical restriction. If a group \(G\) acts freely on \(Y\), with quotient \(X\in\mathcal C\), Euler characteristic multiplicativity gives

\[
h^{1,1}(Y)-h^{2,1}(Y)
=|G|\bigl(h^{1,1}(X)-h^{2,1}(X)\bigr).
\]

Consequently, if \(e(Y)\ne0\), then

\[
|G|\mid |h^{1,1}(Y)-h^{2,1}(Y)|,
\qquad
|G|\le |h^{1,1}(Y)-h^{2,1}(Y)|.
\]

This elementary Euler restriction can sharpen the general bound when \(e(Y)\ne0\). When \(e(Y)=0\), the Euler equation is vacuous, but the Euler-index bound above still applies. Bounded group order alone does not establish equivariant deformation finiteness; the rank-one quotient conclusion additionally uses the finite numerical forms and the primitive ample generator.

## Next direction

The infinite-fundamental-group sector is already finite. The finite-cover route now controls free group orders even for zero-Euler-characteristic covers and gives a complete conditional reduction for rank-one quotients.

Assuming finitely many simply connected deformation classes, the remaining quotient problem is confined to Picard rank at least two, with bounded group order and finitely many cubic/\(c_2\) forms. A useful next theorem would supply invariant ample classes of bounded volume, or finitely many equivariant families, in that setting. Averaging a covering polarization gives a quotient polarization of bounded \(c_2\)-degree but does not control its cubic because mixed intersections remain unbounded by the present argument. See [the finite-quotient note](finite-quotient.md) for the precise obstruction and [the numerical route](numerical-route.md) for the resulting scalar target.
