# Finite cover and absolute flop chamber

## Result

This note supplies a geometric condition that controls the **entire absolute** birational orbit of a rank-two Calabi–Yau threefold. It does not assume the movable-cone conjecture and does not count only flops over a fixed fibration.

Let \(X\) be a smooth projective strict Calabi–Yau threefold with \(\rho(X)=2\).

**Finite-cover criterion.** Suppose that there is a finite surjective morphism \(f:X\to Y\), where \(Y\) is a projective \(\mathbb Q\)-factorial Mori dream space and \(\rho(Y)=2\). Then \(X\) is a Mori dream space. Pullback identifies the complete Mori fans and the movable chamber decompositions of \(X\) and \(Y\).

**Toric consequence.** If \(Y\) is a projective \(\mathbb Q\)-factorial toric threefold of Picard number two, \(X\) has at most **two marked movable chambers**, hence at most two smooth projective birational models up to isomorphism. Every non-backtracking projective flop chain starting from \(X\) has length at most one.

The covering need not be cyclic, Galois, or étale. There is no bound on its degree in this statement. Equal Picard number and an everywhere finite morphism are essential hypotheses.

Two class-level consequences follow.

* Let \(\mathcal T\) consist of all such \(X\) with a **smooth** toric target \(Y\). The full closure \(\mathcal C(\mathcal T)\) under arbitrary finite alternations of smooth deformation and smooth projective birational equivalence has finitely many deformation classes and is algebraically bounded.
* Let \(\mathcal D\) consist of all smooth rank-two Calabi–Yau double covers of \(\mathbb P^2\)-bundles over \(\mathbb P^1\), branched in a smooth divisor in \(|-2K_Y|\). Then \(\mathcal C(\mathcal D)\) contains **at most six** smooth deformation classes; all are simply connected, and their union is bounded. Six is an upper bound here, not a claim of pairwise distinctness or sharpness.

## Finite-cover criterion

The source input is [Okawa, *On images of Mori dream spaces*](https://arxiv.org/html/1104.1326), Theorem 3.1: finite surjective morphisms preserve finite generation of pulled-back multisection rings, and the ring extension is finite. Theorem 1.2 identifies the target Mori fan with the restriction of the source fan to the target Picard space. Proposition 5.2 gives the equality of stable base loci under pullback.

Here is the deduction with the Picard hypotheses made explicit. Choose a free group of Cartier divisors \(\Gamma\) on \(Y\) whose rational span is \(\operatorname{Pic}(Y)_{\mathbb Q}\). A group is allowed as a finitely generated additive semigroup by taking both signs of its generators. Since \(Y\) is a Mori dream space,

\[
R(Y,\Gamma)=\bigoplus_{D\in\Gamma}H^0(Y,\mathcal O_Y(D))
\]

is finitely generated. The finite-cover theorem makes \(R(X,f^*\Gamma)\) finitely generated as well.

On the smooth strict Calabi–Yau \(X\), \(\operatorname{Pic}(X)_{\mathbb Q}=N^1(X)_{\mathbb Q}\). The same equality is part of the Mori dream space hypotheses on \(Y\). Finite pullback is injective on numerical divisor spaces. Equal Picard number therefore makes

\[
f^*: \operatorname{Pic}(Y)_{\mathbb Q}\xrightarrow{\sim}
\operatorname{Pic}(X)_{\mathbb Q}.
\]

Thus the pulled-back multisection ring is a Cox ring in the rational-basis sense. Its finite generation says that \(X\) is a Mori dream space. Finite torsion in a Picard group does not change this conclusion; an isomorphism of integral Picard groups is not required.

Effective cones coincide in the identified real vector space. One can see the nontrivial inclusion directly: if an effective divisor \(E\) on \(X\) has class \(f^*D\), then \(f_*E\) is effective and has numerical class \((\deg f)D\). Consequently

\[
f^*\operatorname{Eff}(Y)=\operatorname{Eff}(X).
\]

The fan restriction theorem is therefore an equality of the entire fans. Also

\[
\mathbf B(f^*D)=f^{-1}\mathbf B(D),
\]

and a finite morphism preserves the codimension of closed subsets. The movable cones agree, as do their chamber subdivisions. In particular, the statement does not merely compare the two original nef cones.

All smooth projective Calabi–Yau models birational to \(X\) are small modifications. Their ample cones are among these movable chambers. This converts finite generation into a statement about the full absolute orbit.

## Two-chamber bound

The numerical bound needs no classification of singular toric threefolds. A complete \(\mathbb Q\)-factorial toric threefold \(Y\) with \(\rho(Y)=2\) has five rays in its defining fan. Its Cox ring is a polynomial ring in five variables. Write their degrees, in angular order in the pointed effective cone, as

\[
w_1\leq w_2\leq w_3\leq w_4\leq w_5.
\]

The ordering includes repetitions when two variables have degrees on the same ray. Passing to the real divisor space removes any torsion in the class group.

For a polynomial Cox ring, the moving cone is

\[
\operatorname{Mov}(Y)
=\bigcap_{i=1}^5\operatorname{cone}(w_j:j\ne i)
=\operatorname{cone}(w_2,w_4).
\]

The GIT walls in rank two lie on variable-degree rays: every orbit cone is generated by the degrees of the nonzero coordinates, and intersections of such cones introduce no new boundary ray. Between \(w_2\) and \(w_4\), only the ray \(w_3\) can be an internal wall. There are consequently at most two full-dimensional movable chambers. This elementary count also handles repeated rays.

Combining the count with the preceding criterion proves the toric consequence. It is stronger than finiteness modulo birational automorphisms: the marked fan itself has at most two chambers.

For a smooth target one can describe the same count geometrically. A smooth projective toric threefold of Picard number two is either

\[
\mathbb P_{\mathbb P^1}(\mathcal O\oplus\mathcal O(a)\oplus\mathcal O(b)),
\qquad 0\leq a\leq b,
\]

or \(\mathbb P_{\mathbb P^2}(\mathcal O\oplus\mathcal O(a))\). This is the rank-two projective-bundle classification; see [Batyrev, Corollary 4.4](https://www.jstage.jst.go.jp/article/tmj1949/43/4/43_4_569/_article/-char/en). In the first presentation, with tautological class \(H\) and base class \(L\), the movable cone is \(\langle L,H-aL\rangle\), with possible internal wall \(H\). In the second presentation there is only one movable chamber.

## Bounded-source consequence

Every member of \(\mathcal T\) has an actual fibration: compose the finite cover with the toric projective-bundle projection and take the Stein factorization. Its base has positive dimension strictly less than three. Therefore \(\mathcal T\) is contained in the bounded class of fibered Calabi–Yau threefolds in [EFGMS, Corollary 8.3](https://arxiv.org/html/2507.00973v1); the relevant quantifier reduction is recorded in [rank-two-fibration.md](rank-two-fibration.md).

In particular, only finitely many smooth deformation classes meet \(\mathcal T\). Choose actual members \(X_1,\ldots,X_s\in\mathcal T\), one in each such class. Their absolute birational orbits have at most two isomorphism classes apiece by the preceding result. The deformation/birational commutation established in [rank-two-closure.md](rank-two-closure.md) gives

\[
\mathcal C(\mathcal T)
=\bigcup_{i=1}^s \mathcal D(\mathcal B(X_i)).
\]

Thus this **entire class**, with arbitrary covering degree and arbitrary toric bundle twists, has an alternating closure with at most \(2s\) deformation classes. The argument uses finite absolute orbits of the chosen seeds; boundedness of the source class alone would not give this conclusion.

Theorem A of [quotient-cone-action.md](quotient-cone-action.md) proves that each strict Calabi–Yau deformation class is algebraically bounded, without a Picard-number or fundamental-group hypothesis. Applying that result to this finite list bounds **all** of \(\mathcal C(\mathcal T)\). This last upgrade uses the new unit-level deduction recorded there, rather than a statement quoted from Okawa.

There is also a narrower independent boundedness route for the simply connected part: simple connectedness is preserved by deformation and smooth Calabi–Yau birational equivalence, and the finite list of integral cubic/\(c_2\) pairs can be fed to [Wilson, Theorem 0.3](https://arxiv.org/html/1706.01268v8).

The fixed-orbit two-chamber bound also holds for singular \(\mathbb Q\)-factorial toric targets. The bounded-source argument in this section uses smooth targets and their actual bundle projections; no analogous global boundedness assertion for arbitrary singular targets is made here.

## Double-plane subclass

An explicit source classification gives a numerical deformation bound without using the unknown number \(s\). Normalize

\[
Y=\mathbb P_{\mathbb P^1}(\mathcal O\oplus\mathcal O(a)\oplus\mathcal O(b)),
\qquad 0\leq a\leq b,
\qquad e=a+b.
\]

The double cover has branch divisor

\[
B\in|6H+(4-2e)L|.
\]

Only the splitting types

\[
(0,0,0),\quad(0,0,1),\quad(0,0,2),\quad(0,1,1),\quad(0,1,2)
\]

can have a smooth branch divisor. This is a necessary classification for smooth branch covers; the rank-two hypothesis remains part of the definition of \(\mathcal D\).

To prove the restriction, use fiber coordinates \(x,y,z\) of classes \(H,H-aL,H-bL\). If \(a=0\) and \(b>2\), every branch equation is divisible by \(z\). For \(b=3,4\), the residual divisor restricts to a nonzero divisor of bidegree \((5,4-b)\) on \(\{z=0\}\simeq\mathbb P^1\times\mathbb P^1\), so the two branch components meet and the branch is singular. If that restriction vanishes identically, or if \(b\geq5\), the equation is divisible by \(z^2\), which is also impossible for a smooth branch.

Now let \(a\geq1\) and \(e>2\). The minimal section \(C=\{y=z=0\}\) belongs to every branch divisor. The two possible first normal derivatives there have coefficient degrees

\[
4-a-2b,\qquad4-2a-b.
\]

If both degrees are negative the branch is singular along \(C\). Since \(b\geq a\), smoothness requires \(2a+b\leq4\). Together with \(a+b>2\), this leaves only \((a,b)=(1,2)\). The cases \(e\leq2\) give the other four types above.

For each fixed splitting, the smooth branch locus in its projective linear system is an open subset of an irreducible parameter space. The associated covers form one smooth deformation family; the Picard number is constant in such a family of strict Calabi–Yau threefolds.

The type \((0,0,2)\) deforms to \((0,1,1)\). Indeed deform \(\mathcal O\oplus\mathcal O(2)\) to \(\mathcal O(1)^{\oplus2}\) through a nonzero extension and add a trivial summand. The determinant degree stays two, so the branch system is always \(|6H|\). The groups

\[
H^1\bigl(\mathbb P^1,\operatorname{Sym}^6E_t\bigr)=0
\]

vanish at both splitting types. Every given branch section therefore extends locally in this bundle family, and smoothness of the branch and cover is open. There are at most four source deformation classes, represented by types \((0,0,0),(0,0,1),(0,1,1),(0,1,2)\) that occur with Picard number two.

The first two representatives have a single movable chamber: for \((0,0,0)\) the two nef boundaries are bundle projections, while for \((0,0,1)\) the \(H\)-contraction of the base is divisorial. Equivalently the toric formula above has \(a=0\). The latter two representatives have at most two movable chambers. Therefore

\[
\#\{\text{deformation classes in }\mathcal C(\mathcal D)\}
\leq1+1+2+2=6.
\]

This upper bound does not require identifying whether targets or source families become deformation equivalent to one another.

## Simple connectedness of the double-plane subclass

The generic fiber of \(X\to\mathbb P^1\) is a double plane branched over a smooth sextic, hence a K3 surface. Every fiber of this morphism has a point at which the morphism is smooth. To see the latter assertion, a smooth branch divisor cannot contain an entire fiber of \(Y\to\mathbb P^1\): its remaining component would restrict to a degree-six divisor on that plane and would meet the fiber component. Choose a point of the plane outside the branch. The double cover is étale there, and the composite map to \(\mathbb P^1\) is smooth there.

Remove the finitely many singular fiber values and write the remaining base as \(U\). The smooth K3 bundle \(X_U\to U\) induces \(\pi_1(X_U)\simeq\pi_1(U)\). The inclusion \(X_U\hookrightarrow X\) is surjective on fundamental groups. At every deleted value, a smooth point in the fiber supplies a local analytic section over a disk; thus its meridian loop dies in \(\pi_1(X)\). These meridians generate \(\pi_1(U)\), giving \(\pi_1(X)=1\).

Consequently all members of \(\mathcal C(\mathcal D)\) are simply connected. The six-class upper bound and Wilson's fixed-cubic/\(c_2\) theorem prove boundedness of the whole alternating closure. This is a boundedness statement for all its deformation members, not merely for the explicit cover presentations.

## Remaining geometric obstruction

The criterion does not follow from the existence of a K3, abelian, or genus-one fibration. A finite map from the generic surface fiber to \(\mathbb P^2\) can spread to a rational map of total spaces without extending to an everywhere finite morphism to a projective bundle. Resolving its indeterminacy can increase the Picard number. In that situation the pulled-back Picard space is a proper subspace of the new one, so fan restriction leaves additional chambers uncontrolled.

Likewise a generically finite map is insufficient: its Stein factorization may contain an exceptional birational morphism. The finite-ring theorem then does not make the original full Cox ring a finite extension of the base Cox ring.

Thus a concrete remaining route is to produce, on a smooth rank-two model of a general fibered seed, an everywhere finite cover of a rank-two Mori dream threefold. The note proves termination once that global presentation exists; it supplies no extension theorem producing the presentation for arbitrary fibered seeds.
