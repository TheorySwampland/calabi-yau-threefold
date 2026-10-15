# Global Chern selection on the movable cone

Date: 2026-10-16. Status: new conditional theorem and global necessary condition, with proof; not independently reviewed. This note does not prove the unrestricted Hodge bound or the existence of a transition.

Batch-thirty-three update: [strict exceptional Chern selection](strict-chern-exceptional-prime.md) strengthens the nonnegative pairing below to c2E>0 at any positive local maximum. A neutral elliptic scroll cannot be the selected prime. For a single point-exceptional prime with initial chi(O_E)=1, ordinary directed flops have intersection one and end with cube between one and five. A compact nonprimitive degree-five target is nevertheless globally nonsmoothable; the fibred example does not disprove the compact big-movable escape sought here.

The question is whether a threefold can remain blocked on every flop model when every small contraction consists of independent ordinary nodes. The result below selects a contraction globally, rather than analyzing the flop cube above a previously chosen target. It also identifies two precise places where primitive-contraction constraints do not yet close the argument: a movable class of volume zero that is not nef on a finite model, and an exceptional prime with nonnegative Chern pairing. Calling that prime nonprimitive requires the additional exclusion of neutral smoothings specified below.

## Hypothesis

Let \(X\) be a smooth projective Calabi–Yau threefold with \(c_2(X)\not\equiv0\) and \(\rho=\rho(X)>1\). Identify divisor spaces of all marked smooth minimal models by strict transform. Suppose every flop between them is ordinary. The stronger obstruction hypothesis used later is

\[
\tag{S}
\text{every projective small contraction on every model has only nodes,
and its exceptional curve classes are linearly independent.}
\]

In particular, under (S), an elementary flop contracts exactly one ordinary \((-1,-1)\)-curve. The lattice functional of that curve need not be primitive; independence is over \(\mathbb R\).

Write \(\mathcal M=\overline{\operatorname{Mov}}(X)\). The compact case considered first is

\[
\tag{B}
\mathcal M\setminus\{0\}\subset\operatorname{Big}(X).
\]

This is stronger than saying that no currently chosen model has a nef class of cube zero. It is equivalent to the conjunction of finitely many marked nef chambers and absence of a nonzero nef cube-zero class on every one of those models. Here finiteness means finiteness in the common marked divisor space, not merely finiteness of isomorphism classes modulo birational automorphisms.

For this equivalence and the arguments below, the cone input is [Kawamata, Theorems 1.9, 2.3 and 2.6](https://arxiv.org/pdf/alg-geom/9701006): big movable classes become nef after flops; the nef cone is locally rational polyhedral in the big cone; and the nef-chamber decomposition is locally finite there. A compact section of (B) therefore meets only finitely many chambers. Conversely, a finite union of closed nef cones covers the closed movable cone, and positivity of the cube on each nonzero nef class gives (B).

The nonzero Chern assumption loses no high-rank case here. If \(c_2(X)\equiv0\), the Ricci-flat Chern–Weil identity makes the metric flat. A finite étale abelian threefold cover then gives \(h^{1,1}(X)\leq9\) by cohomological injection. Alternatively, the statements below can simply retain \(c_2\not\equiv0\) as an explicit hypothesis.

## Chern function

For a big movable class \(D\), choose a model \(X_i\) on which it is nef and put

\[
\mathcal C(D)=c_2(X_i)D_i,
\qquad
\mathcal V(D)=\operatorname{vol}(D)=D_i^3.
\tag{1}
\]

Both expressions are independent of that choice. Models on which \(D\) is nef are connected by \(D\)-trivial flops, and the flop formulas have no contribution when \(DC=0\).

For one ordinary flop \(X_i\dashrightarrow X_j\) of \(C\), using the class of \(C\) on the initial model, the formulas are

\[
c_2(X_j)D_j=c_2(X_i)D_i+2D_iC,
\qquad
D_j^3=D_i^3-(D_iC)^3.
\tag{2}
\]

These are the ordinary specialization of [Wilson, §2, equations (2.1.1)–(2.1.2)](https://arxiv.org/pdf/alg-geom/9707008#page=4). The formulas use the actual integral curve functional; no divisibility assumption is needed.

**Lemma.** The function \(\mathcal C\) is continuous, homogeneous, piecewise linear and concave on the big movable cone. If \(b_i(D)=c_2(X_i)D_i\), then

\[
\boxed{\mathcal C(D)=\inf_i b_i(D).}
\tag{3}
\]

The infimum is attained by any model on which \(D\) is nef. In the compact case it is a finite minimum.

**Proof.** Along a generic line crossing from the \(X_i\)-chamber to the \(X_j\)-chamber, \(D(t)C\) passes from positive to negative. Equation (2) says that the derivative of \(\mathcal C\) decreases by \(2C\dot D<0\). A compact segment inside the big cone crosses only finitely many chambers, so this proves concavity on generic segments. Continuity extends it to all segments. A linear function agreeing with a concave function on an open chamber supports it from above everywhere. Thus every \(b_i\) is an upper support, and one of them gives equality at each \(D\), proving (3). ∎

Nef Chern nonnegativity gives \(\mathcal C\geq0\), and it is positive somewhere because \(c_2(X)\not\equiv0\). Equation (3) also gives the useful global consequence

\[
c_2(X_i)D_i\geq0
\quad\text{for every big movable }D\text{ and every marked model }X_i,
\tag{4}
\]

even when \(D_i\) is not nef on that model.

For finitely many chambers, their Chern functionals form a finite polytope in the dual divisor space. Its lower support function is \(\mathcal C\); restricted to the movable cone, its linearity chambers are exactly the nef chambers. Indeed, there is a strict change of slope at every ordinary flop wall. This is a global compatibility condition on the chamber collection, beyond the existence of each individual node cube.

## Selection theorem

**Theorem.** Assume (B). There are a marked model \(X_0\), a big nef rational ray \(\mathbb R_{\geq0}D\), and its birational contraction

\[
f_0:X_0\longrightarrow Y,
\qquad \rho(Y)=1,
\tag{5}
\]

with the following property. If \(f_0\) has an exceptional divisor, then some smooth model \(f_j:X_j\to Y\), related to \(X_0\) by flops over \(Y\), has an \(f_j\)-exceptional prime \(E_j\) such that

\[
\boxed{c_2(X_j)E_j\geq0.}
\tag{6}
\]

Consequently, under (S), one of the following occurs:

* A projective small contraction to a Picard-one threefold contracts exactly \(\rho-1\) independent ordinary curves.
* A birational contraction to a Picard-one threefold has, on one smooth model over its target, an exceptional prime satisfying (6).

The theorem does not assert that the prime in the second alternative is the exceptional divisor of a primitive contraction.

**Proof.** Choose a linear functional \(\ell\) strictly positive on \(\mathcal M\setminus\{0\}\), so that

\[
K=\{D\in\mathcal M:\ell(D)=1\}
\]

is compact. Such a functional exists since the absolute pseudo-effective cone, hence \(\mathcal M\), is closed and pointed. Under (B), \(\mathcal V\) is positive on \(K\). Thus the continuous degree-zero function

\[
R(D)=\frac{\mathcal C(D)}{\mathcal V(D)^{1/3}}
\tag{7}
\]

has a positive maximum. Choose a maximizer \(D\), and a nef chamber containing it.

Let \(F\) be the smallest face of that nef cone containing \(D\). Suppose \(\dim F\geq2\). Since \(b_0(D)>0\), choose a nonzero \(v\in\operatorname{span}F\) with \(b_0(v)=0\), so that \(D\pm tv\in F\) for small positive \(t\). These two classes are big, nef and nonproportional. Strict concavity of \(\operatorname{vol}^{1/3}\) on the big nef cone implies

\[
\mathcal V(D)^{1/3}
>
\frac{\mathcal V(D+tv)^{1/3}+\mathcal V(D-tv)^{1/3}}2.
\]

Hence one endpoint has smaller volume root than \(D\), while its Chern numerator is unchanged. This contradicts maximality. The strictness used here is the equality characterization in [Boucksom–Favre–Jonsson, Theorem D and Corollary E](https://arxiv.org/pdf/math/0608260#page=3); it remains valid for big nef boundary classes.

Thus \(F\) is a one-dimensional rational face. Big nef semiampleness gives (5): the face is the pullback of the nef cone of \(Y\), and its dimension is \(\rho(Y)=1\). Scale \(D\) so that \(D=f_0^*A\) for an ample Cartier divisor \(A\) on \(Y\).

Suppose there are exceptional prime divisors \(E_1,\ldots,E_s\). Let \(I\) be the ideal of the union of their centers on \(Y\). Choose \(m\) so that \(I(mA)\) is globally generated. Pull back its section system to \(X_0\), and write its divisorial fixed part as

\[
G=\sum_{k=1}^s a_kE_k,
\qquad a_k>0.
\tag{8}
\]

There are no other fixed divisors: outside the exceptional divisor locus the center has codimension at least two. Every \(a_k\) is positive because the center ideal has positive order along its exceptional valuation. After subtracting the fixed part, the remaining system has no divisorial base locus. Therefore \(mD-G\) is movable, and

\[
D-tG\in\mathcal M
\quad\text{for sufficiently small }t>0.
\tag{9}
\]

Choose a chamber containing this segment near \(D\), and call its model \(X_j\). Its closure contains \(D\), so it is a model over the same target \(Y\). The transform \(G_j\) is still a positive combination of the exceptional prime divisors. Because their images have dimension at most one,

\[
D_j^2G_j=0.
\tag{10}
\]

Along this segment the derivative of the volume vanishes at \(t=0\), whereas the derivative of the numerator is \(-c_2(X_j)G_j\). Maximality of (7) consequently gives

\[
0\geq \left.\frac{d}{dt}\right|_{0+}R(D-tG)
=-\frac{c_2(X_j)G_j}{\mathcal V(D)^{1/3}}.
\]

Thus \(c_2(X_j)G_j\geq0\). At least one positive-weight component satisfies (6).

If instead \(f_0\) is small, (S) gives \(N\) independent ordinary exceptional curves. Their span is \(N_1(X_0/Y)\), so

\[
N=\rho(X_0/Y)=\rho-\rho(Y)=\rho-1.
\]

This proves the alternatives. ∎

## Primitive obstruction

In [Gross, Definition 0.2](https://arxiv.org/pdf/alg-geom/9512002#page=2), a smooth Calabi–Yau is primitive if no birational contraction has a target smoothable to a Calabi–Yau **not deformation equivalent to the source**. Smoothings back into the same deformation class are allowed. The paragraph following [Definition 0.1 of his earlier paper](https://arxiv.org/pdf/alg-geom/9506022#page=2) explicitly identifies contraction of an elliptic scroll as the reason for this qualification.

Consequently, this note does not infer strict Chern negativity from Gross primitivity alone. For example, a smooth \(\mathbf P^1\)-bundle \(E\) over an elliptic curve satisfies

\[
\chi(\mathcal O_E)=0,\qquad E^3=K_E^2=0,
\qquad c_2(X_i)E=12\chi(\mathcal O_E)-2E^3=0.
\]

Such a primitive divisorial contraction can have a neutral smoothing. This calculation identifies the missing case; it does not assert that a particular ambient example is birationally primitive. Neither (S) nor the selection theorem supplies an argument excluding this case. The proof of Gross's Theorem 2.2 works under the additional absence of small contractions and nef cube-zero classes; its negative-Chern step is not used here as a theorem for arbitrary models with small rays. No deformation-persistence assumption removing elliptic scrolls has been imposed on these models.

A sufficient stronger exclusion for the following corollary is

\[
\tag{N}
\text{on every relevant smooth model, no primitive divisorial target
admits any smoothing, even to the source's deformation class.}
\]

Under (N), the primitive-contraction smoothability results leave the rational exceptional candidates with \(\chi(\mathcal O_E)=1\) and \(E^3\geq7\): use [Gross, Theorem 0.4](https://arxiv.org/pdf/alg-geom/9512002#page=4) for type III and [Theorem 5.8 of the earlier paper](https://arxiv.org/pdf/alg-geom/9506022#page=43) for type II. These necessary conditions give

\[
c_2(X_i)E=12-2E^3<0.
\tag{11}
\]

Thus **under (N)** the exceptional prime produced by (6) cannot be primitive-exceptional on that model. Without (N), the unconditional conclusion remains exactly (6). In particular, Gross birational primitivity alone does not justify the word “nonprimitive” in this conclusion; a primitive contraction with a deformation-equivalent smoothing must also be allowed.

In particular, the following additional hypothesis would force the first alternative of the selection theorem:

\[
\tag{P}
\text{on every model over a Picard-one birational target,
every exceptional prime has negative }c_2\text{ pairing.}
\]

Condition (P) is an independent negativity hypothesis, not a consequence of Gross birational primitivity or of (N). It concerns all exceptional primes, including those not arising from primitive contractions. The theorem shows exactly why this hypothesis is useful: the fixed-part variation (8) would otherwise strictly increase (7).

The Picard-one small target in the first alternative remains obstructed under (S). Its \(\rho-1\) independent node classes have no nonzero relation, so the nodal smoothing criterion gives no smoothing and the node-preserving deformation map is an isomorphism. This consequence uses the already established [nodal coloop criterion](nodal-coloop-flop-obstruction.md); the new step here is the global selection of a maximal-rank target. The existence of this target does not prove that its obstruction persists on all other birational targets.

For context, Gross's Theorem 2.2 already says that a primitive threefold of rank greater than one must have either a small contraction or a nonzero real nef class of cube zero. His Question 2.5 asks whether a birationally primitive threefold can have more than one minimal model. This note obtains a conditional necessary structure, not a solution of that question.

## Single exceptional prime

There is a numerical strengthening when the maximizing contraction (5) has just one exceptional prime \(E\). Then (8) is a positive multiple of \(E\), so \(D-\varepsilon E\) is movable. Run a \((-E)\)-directed sequence of flops over \(Y\), ending on a model where \(-E\) is relatively nef. Every flop in this sequence satisfies

\[
k_j=E_jC_j>0.
\]

Under (S), each step flops one ordinary curve. The maximum argument gives \(c_2(X_\ast)E_\ast\geq0\). If on the initial model \(E\) is primitive-exceptional with the explicit numerical assumptions \(E^3=d\) and \(c_2(X_0)E=12-2d\), equation (2) yields

\[
\sum_j k_j\geq d-6,
\qquad
E_\ast^3=d-\sum_jk_j^3\leq6.
\tag{12}
\]

Each \(k_j\) is a positive integer, even when the curve functional is divisible. Thus, under those numerical assumptions, the degree-seven, degree-eight and degree-nine primitive obstructions require respectively at least one, two and three units of positive intersection along this directed path before the Chern maximum condition can be met. The assumptions hold for the unsmoothable candidates under (N); they are not inferred from Gross primitivity when neutral smoothings are allowed.

The endpoint surface need not be normal, and its contraction need not be primitive. Equation (12) is consequently a forced low-cube exceptional model, not an automatic legal divisorial transition. Proving that this endpoint supplies a smoothing is a specific remaining geometric problem.

## Movable boundary

If there are infinitely many distinct marked nef chambers, choose normalized interior classes from distinct chambers and take an accumulation point \(L\) in the compact section of \(\mathcal M\). Local finiteness in the big cone implies

\[
\boxed{L\neq0,\qquad L\in\mathcal M,
\qquad \operatorname{vol}(L)=0.}
\tag{13}
\]

Otherwise a small compact neighborhood of the big limit would meet infinitely many chambers, contradicting local finiteness. If there are only finitely many chambers but (B) fails, such an \(L\) lies in one of their nef cones and has cube zero there.

Thus, under (S), a global obstruction with \(\rho>1\) and nonzero Chern class must exhibit at least one of these structures:

* A nonzero movable class of volume zero. With infinitely many marked chambers, it need not be nef on any finite model.
* A projective contraction to Picard number one with exactly \(\rho-1\) independent nodes.
* A projective contraction to Picard number one with an exceptional prime of nonnegative Chern pairing on a smooth model over that target. Under the additional hypothesis (N), this prime cannot be primitive-exceptional on that model.

The first structure is not already a fibration: neither rationality, semiampleness, nor attainment in a finite nef chamber follows from the limiting argument. The second is not a smoothing. In the third structure, primitive contraction classifications require attention both to neutral smoothings and to exceptional primes that are not primitive-exceptional.

This leaves concrete next targets: rule out the nonattained movable zero-volume limit in the relevant nonfibered class; control the exceptional prime forced by (6), distinguishing neutral primitive contractions from nonprimitive exceptional behavior, particularly at the endpoint (12); or bound Picard-one nodal targets whose entire node set is globally deformation-persistent. None of these missing statements is supplied by the rank-40 nef theorem or by fixed-target flop cubes alone.
