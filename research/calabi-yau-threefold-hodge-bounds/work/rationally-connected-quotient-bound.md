# Hodge bound from a rationally connected quotient

Date: 2026-10-14. Status: new deduction, pending independent review. This extends [the Fano-quotient theorem](fano-quotient-bound.md) by transporting the finite cover through the quotient's bounded model in codimension one. It does not assert algebraic boundedness of every original smooth model.

## Result

Let $X$ be a smooth strict complex projective Calabi–Yau threefold, and let $G$ be a finite group acting faithfully on $X$.

**Theorem.** If $X/G$ is rationally connected, the Hodge sum of $X$ is uniformly bounded, without a bound on $G$, a polarization, or the Picard number as input. Among the members with finite fundamental group, both $|G|$ and $|\pi_1(X)|$ are uniformly bounded. The Picard-rank-one, finite-fundamental-group subclass is algebraically bounded, with uniformly bounded primitive ample cube and second-Chern pairing.

The same Hodge conclusion holds if the finite quotient is merely uniruled. In particular it holds for every $X$ admitting a finite-order nonsymplectic automorphism with a positive-dimensional fixed locus. This includes a nonidentity finite-order automorphism fixing a divisor, without a Picard-rank restriction.

The conclusions extend to the smooth-deformation and smooth-Calabi–Yau-birational saturation of these classes. A finite-order nonsymplectic action with only isolated fixed points does not automatically satisfy the hypothesis.

The two new ingredients beyond the previous quotient note are:

* Normalizing a quotient model isomorphic in codimension one preserves a smooth small crepant model of the cover, so the exact orbifold-group argument still bounds its full degree.
* [Finite-cover intersection boundedness](finite-cover-intersection-bound.md) controls the cohomology of that small resolution using bounded quotient pairs and bounded-degree permutation local systems. It does not require a bounded polarization on the original smooth model.

## A bounded quotient pair in codimension one

Write $f:X\to Y=X/G$ and
\[
B=\sum_i(1-1/e_i)B_i
\]
for its branch boundary. The finite ramification formula gives a klt pair with $K_Y+B\sim_{\mathbf Q}0$. All coefficients are standard.

The three-dimensional log-index theorem supplies a fixed integer $I$ with
\[
I(K_Y+B)\sim0,\qquad e_i\mid I.
\]
As explained in [the quotient-pair argument](fano-quotient-bound.md#the-quotient-pair), the log discrepancies belong to $I^{-1}\mathbf Z_{>0}$. Thus $(Y,B)$ is uniformly $I^{-1}$-lc. This uses [Xu, Theorem 1.13 and Conjecture 1.1](https://arxiv.org/pdf/1905.00297#page=3), not Hodge boundedness.

Assume $Y$ rationally connected. If $B>0$, apply [Chen–Di Cerbo–Han–Jiang–Svaldi, Theorem 1.6 / Corollary 4.2](https://arxiv.org/pdf/1804.09127#page=3) with $\epsilon=1/I$ and $\delta=1/2$. The pairs are log bounded modulo flops. If $B=0$, use the same paper's [Corollary 5.2](https://arxiv.org/pdf/1804.09127#page=22), since $IK_Y\sim0$.

The precise meaning, given in [their §2.4](https://arxiv.org/pdf/1804.09127#page=6), is the existence of a bounded family of normal projective pairs $(Y',B')$ and birational maps
\[
\phi:Y\dashrightarrow Y'
\tag{1}
\]
which are isomorphisms in codimension one, with $B'$ the strict transform of $B$ and $K_{Y'}+B'$ $\mathbf Q$-Cartier. These pairs are again klt log Calabi–Yau and crepant to the originals. The notation “modulo flops” does not require us to choose a factorization into individual lower flops, nor require $Y'$ to be $\mathbf Q$-factorial.

The finite list of possible indices $e_i\mid I$ refines the bounded support family to a bounded labeled family. To make this explicit, in a bounded projective embedding take the union of components carrying each label $e$. Their degrees are bounded by the degree of the total support; their incidence families are finite type. After stratification the fiber singular loci, branch support, and label subsets are algebraic families. Therefore the topological stratification used in the earlier quotient proof applies to these labeled models.

## Normalizing the transported cover

Let $X'$ be the normalization of $Y'$ in the function field $\mathbf C(X)$. Since varieties over $\mathbf C$ have finite normalization in finite field extensions,
\[
f':X'\longrightarrow Y'
\tag{2}
\]
is finite. It inherits the faithful $G$-action with quotient $Y'$. On the common open set of (1), (2) is the original cover. Finite maps preserve codimension, so the resulting birational map
\[
X\dashrightarrow X'
\tag{3}
\]
is an isomorphism in codimension one. Its divisorial ramification indices are exactly the labels of $B'$.

A fixed nowhere-zero volume form on $X$ is a rational top form on $X'$ with zero divisor, because every prime on either side of (3) corresponds to a prime on the other. Consequently
\[
K_{X'}=0
\]
as a Cartier Weil divisor. On a common resolution the pullbacks of these compatible canonical divisors are both zero. Thus (3) is crepant. Every divisorial valuation exceptional over $X'$ is also exceptional over $X$, since (3) neither extracts nor contracts a prime. Smoothness of $X$ then makes its discrepancy strictly positive. Hence $X'$ is terminal and Gorenstein. In particular its singular locus is finite.

The source $X'$ need not be smooth, and no equivariant smooth resolution is assumed.

## Smooth small resolution by directed flops

There is a projective smooth small crepant resolution
\[
h:Z\longrightarrow X'
\tag{4}
\]
with $Z$ connected to $X$ by finitely many smooth projective flops.

Here is the construction. Let $A'$ be sufficiently ample on $X'$ and let $M$ be the trace on $X$ of a general member of $|A'|$. Because (3) is an isomorphism in codimension one, $M$ is movable and big, and normality gives equality of section rings
\[
R(X,M)=R(X',A').
\tag{5}
\]
Indeed a rational section satisfies its divisor inequality on one side if and only if it does at all the corresponding prime divisors on the other.

Run the program directed by a small effective klt multiple of $M$. No step can contract a divisor: a negative extremal contraction would sweep that divisor with curves, whereas movability supplies an effective member avoiding it. All steps are therefore $K$-trivial flops. A fiber-type outcome is excluded because the big class $M$ is pseudoeffective and its section ring has a three-dimensional ample model. Directed threefold termination and preservation of smoothness under terminal threefold flops give a smooth terminal model $Z$ with the transform of $M$ nef and big. Basepoint-freeness and (5) identify its ample model with $X'$ and give (4).

These are precisely the movable-trace, termination, and section-ring arguments, with their primary Kollár references, in [canonical-small-flop-lifting.md](canonical-small-flop-lifting.md#the-movable-trace). The present argument is absolute and does not impose the former note's lower $\mathbf Q$-factorial-model hypothesis.

The morphism $h$ is small. Any prime it contracted would correspond through the upper flop sequence to a prime of $X$ contracted by (3), and there is none. It is crepant because both compatible canonical divisors are zero. Thus this construction does not introduce an uncontrolled exceptional divisor or Picard-rank increase.

In particular,
\[
h^{p,q}(Z)=h^{p,q}(X),\qquad \pi_1(Z)\simeq\pi_1(X).
\tag{6}
\]
For the fundamental group, each flop is an isomorphism after removing complex-codimension-two subsets from its two smooth sides, and removal of such a subset preserves $\pi_1$. The Hodge equality is the established smooth Calabi–Yau flop invariance.

## The orbifold group still equals the deck group

Assume first that $X$ is simply connected. Put
\[
T=\operatorname{Sing}Y'\cup\operatorname{Sing}(B'_{\mathrm{red}}),
\qquad
Y^\circ=Y'\setminus T,\qquad
U=Y^\circ\setminus B'_{\mathrm{red}}.
\tag{7}
\]
The set $T$ has codimension at least two; $Y^\circ$ is smooth and its branch components are disjoint smooth divisors.

The inverse image $X^\circ=(f')^{-1}(Y^\circ)$ is smooth. Away from the branch this follows from purity over the smooth base. Near a point on one branch component, a small analytic neighborhood is a polydisc with branch $\{z_1=0\}$. Its punctured complement has fundamental group $\mathbf Z$; every connected finite cover is cyclic. Its normal extension is locally
\[
(w,z_2,z_3)\longmapsto(w^e,z_2,z_3),
\]
which is smooth. Uniqueness of normalization identifies this with (2) locally.

The small resolution $h$ is an isomorphism over $X^\circ$. Moreover $Z\setminus X^\circ$ has codimension at least two: a divisor there would have to be contracted by the small morphism $h$, because $(f')^{-1}(T)$ has codimension at least two. Therefore (6) gives
\[
\pi_1(X^\circ)=\pi_1(Z)=1.
\tag{8}
\]

Now put $V=(f')^{-1}(U)$. It is a connected étale Galois cover of $U$. Filling the smooth ramification divisors in $V$ gives $X^\circ$, so van Kampen gives exactly
\[
\boxed{
G\simeq
\pi_1(U)\Big/
\left\langle\!\left\langle
\mu_i^{e_i}\ \text{for all branch components}
\right\rangle\!\right\rangle.
}
\tag{9}
\]
The proof is identical to [the full-deck-group argument](fano-quotient-bound.md#the-orbifold-group-recovers-the-full-covering-degree); (8) is the new justification after passage to the bounded quotient model.

The bounded labeled family has only finitely many topological pair types by [Parusiński–Păunescu, Theorem 9.3](https://math.univ-cotedazur.fr/~parus/publis/WhitneyFibrationArx3e.pdf). Its homeomorphisms preserve a meridian up to conjugacy and inversion, hence preserve the relations in (9). Thus the groups in (9) have finitely many isomorphism types. Taking the maximum order of the finite ones gives
\[
|G|\le M
\tag{10}
\]
for a universal constant in this quotient class.

The equality in (9) is essential. A finite list of fundamental groups by itself would not bound the orders of their arbitrary finite quotients.

## Intersection cohomology bounds the smooth cover

The finite morphism $f'$ has degree at most $M$, and its restriction over
\[
Y'\setminus\bigl(\operatorname{Sing}Y'\cup B'_{\mathrm{red}}\bigr)
\]
is étale. Apply [finite-cover-intersection-bound.md](finite-cover-intersection-bound.md) to the bounded pair family and the degree bound (10).

Concretely, the composite $f'\circ h:Z\to Y'$ is a small proper generically finite map. Its pushforward of the constant sheaf, shifted by three, is the intersection complex of the permutation local system on the étale locus. A fixed complement has finitely generated fundamental group, so it has only finitely many permutation local systems of rank at most $M$. Finite topological stratification of the pair family therefore gives a uniform bound for every Betti number of $Z$. Since $Z$ is strict Calabi–Yau,
\[
h^{1,1}(Z)=b_2(Z),\qquad
h^{2,1}(Z)=\frac{b_3(Z)-2}{2}.
\tag{11}
\]
Equations (6) and (11) prove the desired bound for simply connected $X$.

No ample class on $Z$ of bounded cube has been produced. The argument controls its cohomology through the small map, which is sufficient for the present objective.

## Finite and infinite fundamental group

If $\pi_1(X)$ is finite, its universal cover $\widetilde X$ is again a smooth simply connected strict Calabi–Yau threefold. The lifts of $G$ form a finite group $\widetilde G$ with
\[
1\longrightarrow\pi_1(X)\longrightarrow\widetilde G
\longrightarrow G\longrightarrow1,\qquad
\widetilde X/\widetilde G=Y.
\tag{12}
\]
The quotient is the same rationally connected $Y$ and has the same branch pair. Thus (10) gives
\[
|\pi_1(X)|\,|G|=|\widetilde G|\le M.
\]
The cohomology of $X$ injects into that of its finite étale cover, so the simply connected Hodge bound applies.

If $\pi_1(X)$ is infinite, the established [type K/A reduction](geometric-reduction.md#infinite-fundamental-group) already bounds its Hodge sum by $22$. This completes the theorem.

## Rank-one polarization

Suppose $\rho(X)=1$ and $\pi_1(X)$ is finite. The preceding argument bounds $|G|$ and produces a bounded quotient pair $(Y',B')$. Normalize it in the original field $\mathbf C(X)$, rather than the universal cover's field. The resulting $X'$ is isomorphic in codimension one to $X$.

In rank one this map is an isomorphism. The trace $M$ of an ample divisor on $X'$ is big and therefore a positive numerical multiple of the ample ray on $X$. It is ample itself. Equality of the section rings (5) then identifies $X'$ with $X$ directly; no flop or small contraction is possible.

Choose a very ample Cartier divisor $H_{Y'}$ of bounded cube from the bounded family. Its pullback $L$ to $X$ is ample and satisfies
\[
L^3=|G|H_{Y'}^3\le C.
\]
The established uniform very-ampleness theorem makes $8L$ very ample. Bounded degree and the ambient-dimension bound place these $X$ in a bounded embedded family. Its Hilbert polynomials bound $c_2(X)L$ as well. If $H$ generates the free part of the rank-one Picard group, write $L=mH+T$ with $m\ge1$ and $T$ torsion. Then
\[
H^3=\frac{L^3}{m^3}\le C,\qquad
0\le c_2(X)H=\frac{c_2(X)L}{m}.
\]
This proves the primitive polarization bounds in the statement. They follow from quotient geometry, not from an arbitrary bound on Hodge numbers.

## Uniruled quotient and fixed locus

Suppose the quotient is uniruled. In the finite-fundamental-group case pass to (12). The simply connected threefold $\widetilde X$ cannot be a nontrivial product of Calabi–Yau varieties: a decomposition in dimension three would require a one-dimensional factor, contradicting simple connectivity. By [Kollár–Larsen, Corollary 4](https://math.nyu.edu/~tschinke/.manin/final/kollar/kollar.pdf#page=2), its uniruled finite quotient is rationally connected. The theorem applies. The infinite-fundamental-group case is already bounded by $22$.

The same source identifies uniruledness with failure of the global Reid–Tai condition. This gives the stated fixed-locus consequence directly. At a general point of a fixed divisor, a nonidentity finite-order automorphism has eigenvalues
\[
(1,1,\exp(2\pi i a)),\qquad 0<a<1,
\]
so its age is less than one. If a nonsymplectic automorphism fixes a curve and no divisor locally, its eigenvalues are
\[
(1,\exp(2\pi i a),\exp(2\pi i b)),
\qquad 0<a,b<1.
\]
Nonsymplecticity says $a+b\ne1$. The ages of this element and its inverse are $a+b$ and $2-a-b$; one is less than one. In either case the cyclic quotient is uniruled.

This argument does not treat an arbitrary isolated fixed point. For example the local involution $(-1,-1,-1)$ has age $3/2$, and its quotient is terminal. Nontrivial action on the volume form alone remains insufficient.

## Scope

The bounded-modulo-flops input is now sufficient because the normalized cover has a smooth small crepant model, and the orbifold equality survives on its smooth open subset. The earlier missing cover-transport step is thereby supplied.

The proof gives no bound for arbitrary strict threefolds having no such quotient, and no universal finite-order automorphism. It also does not replace a group quotient by an arbitrary rational or generically finite map to a rationally connected variety. The unrestricted Hodge-bound proposition remains unresolved.

[birational-quotient-regularization.md](birational-quotient-regularization.md) extends the Hodge and finite-group conclusions to a finite subgroup of the birational automorphism group with uniruled invariant field. Its separate proof regularizes the group on a terminal model with a smooth small resolution.
