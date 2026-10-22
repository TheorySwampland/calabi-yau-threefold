# Geometric selection by an ample tensor functor

Date: 2026-10-23. Status: a positive selection theorem with a complete argument, including a stronger extension of the periodic-point criterion. The deductions await independent review. No infinite family of distinct Fourier–Mukai partners is constructed.

## Main theorem

Let \(X,Y\) be smooth connected projective varieties over \(\mathbf C\), let

\[
F:D^b(Y)\xrightarrow{\sim}D^b(X)
\]

be an equivalence, and let \(A\) be an ample line bundle on \(Y\). Write

\[
a=F\circ\mu_A\circ F^{-1},
\qquad
\mu_A(E)=E\otimes A.
\tag{1}
\]

Call an equivalence **geometric on an open set** if, on nonempty open subsets of its source and target, it sends skyscraper sheaves to the corresponding skyscraper sheaves under an isomorphism, with one common shift. A line bundle factor on that open set is allowed.

**Theorem 1.** The following conditions are equivalent.

* For some \(m>0\), some \(x,z\in X\), and some \(s\in\mathbf Z\),

    \[
    a^m(\mathcal O_x)\simeq\mathcal O_z[s].
    \tag{2}
    \]

* The equivalence \(F\) is geometric on an open set.
* The functor \(a\) fixes every skyscraper sheaf on some nonempty open subset of \(X\), with no shift.

In particular, (2) implies that \(X\) and \(Y\) are birational. If they are smooth projective strict Calabi–Yau threefolds and \(\rho(X)=1\), then \(Y\simeq X\).

Thus a periodic skyscraper is sufficient, but periodicity is unnecessary: one point-to-point image under one positive power of the transported ample tensor already suffices.

The proof uses boundedness of the fibers of one perfect complex and elementary Hilbert-polynomial growth. It does not require a stability condition, a finite cohomological kernel, or a nilpotent categorical lift.

## Recognition of a point object

We first record two standard point-recognition facts, including the details needed below.

**Lemma 2.** Suppose \(E\in D^b(Y)\) is nonzero, all its cohomology sheaves have zero-dimensional support, and

\[
\operatorname{Hom}(E,E)=\mathbf C,
\qquad
\operatorname{Ext}^{i}(E,E)=0\quad(i<0).
\tag{3}
\]

Then \(E\simeq\mathcal O_y[t]\) for some closed point \(y\) and integer \(t\).

**Proof.** A complex with finite support decomposes according to its support points. Simplicity therefore puts all its nonzero cohomology at a single point \(y\).

Let \(u\) and \(v\) be its lowest and highest nonzero cohomology degrees. If \(u<v\), then

\[
\operatorname{Hom}\bigl(\mathcal H^v(E),\mathcal H^u(E)\bigr)\ne0.
\]

Indeed, a nonzero finite-length module over the local ring at \(y\) has a quotient \(k(y)\), and another nonzero finite-length module has a socle inclusion \(k(y)\). Their composite supplies a nonzero homomorphism.

This group is the extreme term in bidegree \((0,u-v)\) of the cohomology-sheaf hyper-Ext spectral sequence. It has no incoming differential, and an outgoing differential would land below the lowest possible cohomology-degree difference. It survives to \(\operatorname{Ext}^{u-v}(E,E)\), contradicting (3). Thus \(u=v\).

The resulting finite-length sheaf is simple. Its local-ring action takes values in its scalar endomorphisms, so the maximal ideal acts by zero. Its vector-space dimension must then be one. \(\square\)

**Lemma 3.** If an equivalence between smooth connected projective varieties sends one skyscraper sheaf to a shifted skyscraper sheaf, it is geometric on an open set.

**Proof.** Represent the equivalence by a perfect Fourier–Mukai kernel. Near the parameter whose fiber is a shifted skyscraper, openness of fiberwise Tor-amplitude makes the kernel a flat sheaf in one degree. Its Hilbert polynomial is locally constant and equals one. Shrinking to a connected open parameter subset, all fibers are therefore length-one skyscraper sheaves.

The family defines a morphism to the other variety, together with a line bundle on the parameter. Full faithfulness makes the morphism injective on geometric points. Its differential is the isomorphism on \(\operatorname{Ext}^1\) of the corresponding skyscrapers, so it is étale. An injective étale morphism over \(\mathbf C\) is an open immersion. This gives the asserted geometric description. \(\square\)

The birational consequence of Lemma 3 is also the primary result of [Calabrese, *A note on derived equivalences and birational geometry*](https://doi.org/10.1112/blms.12039). The argument above specifies the open-set description used here.

## A bounded orbit cannot absorb ample growth

The central step is stronger than periodicity.

**Lemma 4.** Fix \(x\in X\). Suppose there are positive integers \(n_j\to\infty\), points \(x_j\in X\), and integers \(s_j\) such that

\[
a^{n_j}(\mathcal O_x)\simeq\mathcal O_{x_j}[s_j].
\tag{4}
\]

Then \(F^{-1}(\mathcal O_x)\) is a shifted skyscraper.

**Proof.** Put \(E=F^{-1}(\mathcal O_x)\) and \(G=F(\mathcal O_Y)\). The object \(G\) is perfect. Choose a bounded complex of vector bundles representing it. The sum of their ranks gives a constant \(B\) such that

\[
\sum_i\dim\operatorname{Ext}^i_X(G,\mathcal O_z)\le B
\qquad(z\in X).
\tag{5}
\]

Applying \(F^{-1}\) to (4) gives

\[
E\otimes A^{n_j}\simeq
F^{-1}(\mathcal O_{x_j})[s_j].
\]

Since shifts do not change the total dimension of cohomology, (5) implies

\[
\sum_i h^i(Y,E\otimes A^{n_j})
=
\sum_i\dim\operatorname{Ext}^i_X(G,\mathcal O_{x_j})
\le B.
\tag{6}
\]

There are only finitely many nonzero cohomology sheaves \(\mathcal H^q(E)\). Serre vanishing, applied to these fixed sheaves, makes the hypercohomology spectral sequence degenerate for sufficiently large \(n\), giving

\[
\sum_i h^i(Y,E\otimes A^n)
=
\sum_q h^0\bigl(Y,\mathcal H^q(E)\otimes A^n\bigr)
=
\sum_q P_{\mathcal H^q(E)}(n).
\tag{7}
\]

Every nonzero coherent sheaf of positive-dimensional support has a Hilbert polynomial of positive degree and positive leading coefficient. There is no alternating cancellation in (7). Boundedness along the unbounded sequence \(n_j\) therefore forces every \(\mathcal H^q(E)\) to have zero-dimensional support.

Full faithfulness gives (3) for \(E\). Lemma 2 finishes the proof. \(\square\)

This argument gives a concrete bound \(B\) from one perfect complex. It does not require a uniform bound on the classes or ranks of all pointlike objects in the category.

## Proof of the main theorem

Replace \(A\) by \(A^m\) if necessary. We may assume that \(a\) itself has the point-to-point image in (2).

By Lemma 3, there are nonempty open sets \(U,V\subset X\), an isomorphism \(f:U\to V\), and an integer \(s\) such that

\[
a(\mathcal O_u)\simeq\mathcal O_{f(u)}[s]
\qquad(u\in U).
\tag{8}
\]

View \(f\) as a birational self-map of \(X\). Over the uncountable field \(\mathbf C\), choose a very general point \(x\) whose entire forward orbit stays in the open set where (8) and all successive compositions are defined. This is possible by avoiding a countable union of proper closed subsets. Then

\[
a^n(\mathcal O_x)\simeq
\mathcal O_{f^n(x)}[ns]
\qquad(n\ge0).
\tag{9}
\]

Lemma 4 makes \(F^{-1}(\mathcal O_x)\) a shifted skyscraper. Lemma 3 now shows that \(F^{-1}\), and hence \(F\), is geometric on an open set.

On that open set, tensoring a skyscraper by \(A\) does not change its isomorphism class. Conjugating through \(F\), whose common shifts cancel, shows that \(a\) fixes generic skyscrapers without a shift. This proves all three equivalent conditions.

For smooth projective Calabi–Yau threefolds, a birational map between minimal models factors into projective flops. Picard rank one admits no nontrivial projective birational contraction: the pullback of an ample divisor from a three-dimensional contraction target would be a nonzero nef and big class on the boundary of the nef cone, whereas every such class in rank one is ample. Thus no first flop exists, and a birational partner is isomorphic to \(X\).

For the original periodic formulation, if

\[
a^m(\mathcal O_x)\simeq\mathcal O_x[r],
\]

then \(F^{-1}(\mathcal O_x)\otimes A^m\simeq F^{-1}(\mathcal O_x)[r]\). The finite, nonempty cohomological amplitude forces \(r=0\). This recovers the periodic-skyscraper criterion directly.

## Absorbing local spherical twists

Define

\[
\mathcal B(X)=
\left\{
\Psi\in\operatorname{Auteq}D^b(X):
\Psi(\mathcal O_x)\simeq\mathcal O_z[s]
\text{ for some }x,z,s
\right\}.
\tag{10}
\]

By Lemma 3, its elements are precisely the autoequivalences geometric on a nonempty open set. This is a subgroup: two open-set descriptions can be composed after shrinking, and the inverse description exists on the open image.

The subgroup contains all of the following.

* Tensoring by line bundles and shifts.
* Functors induced by automorphisms.
* Spherical twists and inverse twists around objects whose cohomology has proper support. They fix every skyscraper outside that support.
* More generally, autoequivalences that are the identity away from a proper closed subset.
* Autoequivalences obtained from projective flop equivalences and an identification of the final model with \(X\). Their kernels agree with the birational graph on a common open set.

For the fourth assertion, suppose a functor is the identity after restricting to \(X\setminus S\), where \(S\subsetneq X\) is closed. For \(x\notin S\), the image of \(\mathcal O_x\) has support contained in the disjoint union \(\{x\}\cup S\), and restricts to \(\mathcal O_x\) outside \(S\). The decomposition by disjoint supports and simplicity rule out an additional summand on \(S\). Thus it fixes \(\mathcal O_x\).

Theorem 1 consequently gives the following positive selection rule:

\[
\boxed{\quad
F\mu_A F^{-1}\in\mathcal B(X)
\ \Longrightarrow\
F\text{ is geometric on an open set}
\ \Longrightarrow\
Y\text{ is birational to }X.
\quad}
\tag{11}
\]

In particular, it applies whenever the transported ample tensor is a finite word in the operations listed above. Their invisible subgroup may be infinite and non-nilpotent. Neither property affects (11).

The \(\mathbf Z^{2874}\) subgroup constructed from quintic lines in [the preceding selection analysis](general-derived-selection.md) lies in \(\mathcal B(X)\). Formula (11) therefore handles that actual obstruction positively: any ample tensor represented using those local twists, line bundles, shifts, and other geometric open-set operations can only select the original birational class. For a Picard-rank-one threefold it selects \(X\) itself.

## Conjugacy, rather than a quotient group

The subgroup \(\mathcal B(X)\) need not be normal. On a strict Calabi–Yau threefold, let \(T=T_{\mathcal O_X}\), and let \(H\) be ample. The spherical-twist formula gives

\[
[T^{-1}(\mathcal O_x)]
=[\mathcal O_x]+[\mathcal O_X],
\qquad
\operatorname{rk}T^{-1}(\mathcal O_x)=1
\tag{12}
\]

for every \(x\). Thus \(T^{-1}\) is not geometric on an open set. Theorem 1, applied with \(F=T\), implies

\[
T\mu_H T^{-1}\notin\mathcal B(X),
\qquad
\mu_H\in\mathcal B(X).
\tag{13}
\]

One therefore cannot form a quotient group by \(\mathcal B(X)\) without an additional normality argument.

There is nevertheless an exact conjugacy formulation for smooth projective strict Calabi–Yau threefolds. Fix a partner \(Y\), an equivalence \(F\), and an ample \(A\). Then

\[
\boxed{\quad
Y\text{ is birational to }X
\ \Longleftrightarrow\
\text{the conjugacy class of }F\mu_A F^{-1}
\text{ meets }\mathcal B(X).
\quad}
\tag{14}
\]

The reverse implication is (11), applied after conjugation. For the forward implication, factor a birational map into flops and an isomorphism, and use the corresponding equivalence \(F_0:D^b(Y)\to D^b(X)\), geometric on a common open set. The autoequivalence \(F_0F^{-1}\) conjugates the given transported tensor to \(F_0\mu_AF_0^{-1}\), which fixes generic skyscrapers.

This distinguishes birational classes while allowing arbitrary changes of the chosen equivalence. It does not assert that all transported ample tensors can be brought into \(\mathcal B(X)\).

## Consequence and remaining scope

The selection theorem replaces a failed finiteness assumption on invisible autoequivalences by a geometric test on an actual transported ample tensor. It applies to the full subgroup of equivalences geometric on an open set, including all the local spherical-twist operations responsible for the explicit infinite kernel.

For a fixed \(X\) with finitely many smooth projective birational models, only finitely many partner varieties can satisfy (11). In Picard rank one there is exactly one possible partner isomorphism class in this branch.

A nonbirational partner has a different behavior: for every choice of \(F\), every ample \(A\), every \(m>0\), and every point \(x\), the object \((F\mu_AF^{-1})^m(\mathcal O_x)\) is not a shifted skyscraper. Such partners are genuinely realized by the Pfaffian–Grassmannian example, so the selected branch is not exhaustive.

No argument here bounds the remaining conjugacy classes of transported ample tensors, and no infinite sequence of distinct target geometries is produced. The advance is a positive geometric selector that remains valid in the presence of the large invisible local twist subgroup.
