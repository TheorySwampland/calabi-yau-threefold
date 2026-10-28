# Finite-cover Hodge transfer and the remaining geometric datum

Date: 2026-10-28. Status: general conditional deduction, pending separate mathematical review. No uniform bound for the unrestricted Calabi–Yau class is proved. The argument applies when the normal closure has general type as well as in the previously controlled case.

## Result

Let $X$ be a smooth connected complex projective threefold with $K_X\simeq\mathcal O_X$ and $H^1(X,\mathcal O_X)=H^2(X,\mathcal O_X)=0$. Suppose

$$
f:X\dashrightarrow S
$$

is a dominant rational map of degree $e$ to a smooth projective rationally connected threefold.

There is a dense open $U\subset S$ such that the corresponding open $V\subset X$ is finite étale of degree $e$ over $U$. Write $D_1,\ldots,D_r$ for the divisorial components of $X\setminus V$ and $\widetilde D_i$ for their smooth projective resolutions. The open can be made smaller so that

$$
\operatorname{Gr}^W_2H^2(U,\mathbf Q)
=\operatorname{Gr}^W_3H^3(U,\mathbf Q)=0.
\tag{1}
$$

Let $\mathbb L_0$ be the trace-zero summand of the rank-$e$ permutation local system associated with $V\to U$. It has rank $e-1$. Define

$$
\rho_D=\dim\operatorname{span}_{\mathbf Q}\{[D_1],\ldots,[D_r]\},
\qquad
\gamma_D=
h^{2,1}\!\left(
\sum_i\operatorname{im}\left[
H^1(\widetilde D_i,\mathbf Q)(-1)\longrightarrow H^3(X,\mathbf Q)
\right]\right).
\tag{2}
$$

Then the following are exact identities:

$$
\boxed{
\begin{aligned}
h^{1,1}(X)
&=\rho_D+h^{1,1}\operatorname{Gr}^W_2H^2(U,\mathbb L_0),\\
h^{2,1}(X)
&=\gamma_D+h^{2,1}\operatorname{Gr}^W_3H^3(U,\mathbb L_0).
\end{aligned}}
\tag{3}
$$

In particular $\rho_D\le r$ and $\gamma_D\le\sum_i q(\widetilde D_i)$. If $U$ has the homotopy type of a finite CW complex with $c_2$ two-cells and $c_3$ three-cells, then

$$
\boxed{
h^{1,1}(X)+h^{2,1}(X)
\le r+\sum_iq(\widetilde D_i)
 +(e-1)\left(c_2+\frac{c_3}{2}\right)-1.}
\tag{4}
$$

Thus bounded degree, bounded topology of a suitable finite-cover locus, and bounded boundary divisor count and irregularity suffice directly. Neither a polarization volume nor the Betti numbers of an arbitrary smooth normal-closure model occur in this criterion.

There is also a model-independent descent statement. For any smooth projective threefold $T$ put

$$
\mathcal T^3(T)=H^3(T,\mathbf Q)/N^1H^3(T,\mathbf Q),
\tag{5}
$$

where $N^1$ is geometric coniveau one. If $L/\mathbf C(S)$ is the normal closure, $G=\operatorname{Gal}(L/\mathbf C(S))$, $H=\operatorname{Gal}(L/\mathbf C(X))$, and $Y$ is any smooth projective model of $L$, then

$$
\boxed{\mathcal T^3(X)\simeq\mathcal T^3(Y)^H,\qquad
\mathcal T^3(Y)^G=0.}
\tag{6}
$$

The $G$-action in (6) can be defined through birational correspondences, or on a smooth equivariant model. The group satisfies $|G|\le e!$. Equation (6) removes every blowup correction, but the removed summand still contributes to $h^{2,1}(X)$. Moreover, bounded group order, (6), polarizability, and the single invariant holomorphic three-form do not by themselves bound the remaining $(2,1)$ dimension.

The stronger [intersection-cohomology comparison](#intersection-cohomology-comparison) retains the ordinary $H^2$ and $H^3$ of $X$ while canceling all common resolution divisors. On a source-saturated target it gives noncanonical split injections into the subgroup-invariant intersection cohomology of the normal-closure normalization. On the canonical model of a general-type closure, only the count and irregularity of source divisors contracted to its quotient remain as positive corrections.

## Input and scope

The full [entry](../ENTRY.md) and [input authority](../input/README.md) govern this note. The preceding [normal-closure result](non-general-type-normal-closure.md) already gives the required Hodge bound when the normal closure has Kodaira dimension at most two, under its stated degree and target hypotheses. That result is not re-proved here.

The standard cohomological inputs are:

* Deligne's mixed Hodge structure and the lowest-weight description for an open subvariety of a smooth projective variety; see [Théorie de Hodge II](https://doi.org/10.1007/BF02684692), especially the construction from a normal-crossing compactification.
* The blowup formula, including its Tate twists, from [Manin, Correspondences, motifs and monoidal transformations](https://doi.org/10.1070/SM1968v006n04ABEH001070), together with [Abramovich–Karu–Matsuki–Włodarczyk, Theorem 0.1.1](https://arxiv.org/abs/math/9904135), for comparison of smooth birational models.
* The rational decomposition of the diagonal for a smooth projective rationally connected variety, giving $H^3(S,\mathbf Q)=N^1H^3(S,\mathbf Q)$; this is the application of [Bloch–Srinivas, Remarks on correspondences and algebraic cycles](https://doi.org/10.2307/2374341).

All cohomology in this note has rational coefficients. For a group action, $h^{p,q}(Y)^H$ means $\dim H^{p,q}(Y)^H$. Only finite-monodromy local systems arising from algebraic finite étale covers are used, so their cohomology carries the corresponding mixed Hodge structure. No generalized Hodge conjecture is assumed: $N^1$ denotes geometric support, not all sub-Hodge structures of level one.

## Boundary formula on the original smooth source

Let $T$ be any smooth projective threefold, $V\subset T$ a dense open, and $D_i$ the prime divisors in $T\setminus V$. There are exact sequences of pure Hodge structures

$$
\bigoplus_i\mathbf Q(-1)[D_i]\longrightarrow H^2(T)
\longrightarrow\operatorname{Gr}^W_2H^2(V)\longrightarrow0,
\tag{7}
$$

$$
\bigoplus_iH^1(\widetilde D_i)(-1)\longrightarrow H^3(T)
\longrightarrow\operatorname{Gr}^W_3H^3(V)\longrightarrow0.
\tag{8}
$$

The first terms mean the indicated Gysin images; injectivity of either left-hand arrow is not asserted.

Here is the support argument, including singular boundary. The localization sequence identifies the kernel of $H^k(T)\to H^k(V)$ with the image of cohomology supported on $T\setminus V$. A component of complex codimension at least two contributes nothing to support cohomology in degree two or three. For a possibly singular divisor, the pure weight-two image is generated by its component classes. The pure weight-three image is generated by $H^1$ of resolutions of its components, with the twist $(-1)$. One way to see the last assertion is to use

$$
H^3_D(T)\simeq H_3(D)(-3).
$$

The lowest-weight part of $H_3(D)$ comes from the $H_3$ of the resolved surface components. The lower-dimensional terms of a proper resolution of the divisor have different weights. Poincaré duality on each resolved surface identifies its contribution with $H^1(\widetilde D_i)(-1)$. Strictness of morphisms of mixed Hodge structures then gives the asserted image in the pure group $H^3(T)$.

Finally, the image of $H^k(T)\to H^k(V)$ is $W_kH^k(V)=\operatorname{Gr}^W_kH^k(V)$. To apply the usual normal-crossing formulation, resolve the boundary by blowups with smooth centers in the boundary. Every extra blowup summand is supported in the new boundary and restricts to zero on $V$, so the image from the original $T$ is unchanged. This proves (7)–(8).

For the strict Calabi–Yau $X$, $H^2(X)$ has only type $(1,1)$. The left-hand image in (8) has only types $(2,1)$ and $(1,2)$, and its $(2,1)$ dimension is at most $\sum_iq(\widetilde D_i)$. Taking Hodge numbers gives

$$
\begin{aligned}
h^{1,1}(X)&=\rho_D+h^{1,1}\operatorname{Gr}^W_2H^2(V),\\
h^{2,1}(X)&=\gamma_D+h^{2,1}\operatorname{Gr}^W_3H^3(V).
\end{aligned}
\tag{9}
$$

In particular singularities and intersections of the boundary do not require an additional genus term in these two formulas. They can affect higher-weight open cohomology, which does not occur in (9).

## Trace-zero finite-cover formula

Normalize $S$ in $\mathbf C(X)$. Over a sufficiently small dense open, this normalization is étale over $S$ and its birational comparison with $X$ is an isomorphism. This produces the finite étale map $\pi:V\to U$ used above.

Pullback and trace split its local system:

$$
\pi_*\mathbf Q_V=\mathbf Q_U\oplus\mathbb L_0,
\qquad
\mathbb L_0=\ker(\operatorname{Tr}),
\qquad
\operatorname{rank}\mathbb L_0=e-1.
\tag{10}
$$

The splitting is the projector $e^{-1}\pi^*\operatorname{Tr}$ and respects mixed Hodge structures. Consequently

$$
H^k(V)=H^k(U)\oplus H^k(U,\mathbb L_0).
\tag{11}
$$

It remains to justify that (1) can be imposed. Rational connectedness gives $H^{2,0}(S)=0$, so divisor classes span $H^2(S,\mathbf Q)$. Remove the supports of finitely many effective divisors whose classes span that space. The rational decomposition of the diagonal gives $H^3(S)=N^1H^3(S)$; after removing a further finite union of supporting divisors, its restriction to $U$ is zero as well. Shrinking the original finite étale locus by these divisors preserves (10). The lowest-weight description then proves (1). The inverse images of these additional divisors must be included in the actual boundary $D$; they are not free additions to the hypothesis.

Equations (9)–(11) now prove (3).

The pure weight-three group in (3) has $h^{3,0}=h^{0,3}=1$: the boundary image in (8) has neither type, and the trace summand has been killed by (1). Therefore

$$
2\,h^{2,1}\operatorname{Gr}^W_3H^3(U,\mathbb L_0)
=\dim\operatorname{Gr}^W_3H^3(U,\mathbb L_0)-2.
\tag{12}
$$

For a rank-$e-1$ local system on a finite CW model of $U$, the degree-$k$ cellular cochain group has dimension $(e-1)c_k$. Hence

$$
\dim H^k(U,\mathbb L_0)\le(e-1)c_k.
\tag{13}
$$

Combining (3), (12), and (13) proves (4).

The point of (4) is the separation of two geometric inputs. The topology of the cover locus controls the cohomology that survives restriction. Irregular boundary surfaces control exactly the degree-three part that restriction can lose. A bound for monodromy rank or finite covering degree supplies neither bound automatically.

## Birational descent after removing divisor support

For a smooth projective threefold, geometric coniveau has the concrete form

$$
N^1H^3(T)=
\sum_{D\subset T}
\operatorname{im}\bigl[H^1(\widetilde D)(-1)\to H^3(T)\bigr],
\tag{14}
$$

with the sum over prime divisors. Only finitely many summands are needed to span this finite-dimensional space. It is a pure sub-Hodge structure of types $(2,1)$ and $(1,2)$.

For a blowup along a smooth curve $C$,

$$
H^3(\operatorname{Bl}_CT)
\simeq H^3(T)\oplus H^1(C)(-1);
\tag{15}
$$

a point blowup adds nothing in degree three. The new summand in (15) is supported on the exceptional divisor, and therefore vanishes in $\mathcal T^3$. Weak factorization gives birational invariance of (5).

There is also functorial pullback and trace for a dominant generically finite rational map

$$
p:Y\dashrightarrow X
$$

on these quotients. Use the graph correspondence. On suitable dense opens it is an honest finite étale map. The standard identities there imply

$$
p_*p^*=(\deg p)\operatorname{id}
\quad\text{on }\mathcal T^3(X).
\tag{16}
$$

Indeed, any difference after compactification restricts to zero on a dense open and hence lies in $N^1$. The same support observation shows that both maps preserve $N^1$ and that the construction is independent of resolution.

If $\mathbf C(Y)/\mathbf C(X)$ is Galois with group $H$, the other identity is

$$
p^*p_*=\sum_{h\in H}h^*
\quad\text{on }\mathcal T^3(Y).
\tag{17}
$$

The two identities prove $\mathcal T^3(X)\simeq\mathcal T^3(Y)^H$. Applying the same argument to $G$ and using $\mathcal T^3(S)=0$ proves (6).

For the original strict Calabi–Yau, put

$$
a(X)=\frac12\dim N^1H^3(X).
$$

The numerical consequence is precisely

$$
\boxed{h^{2,1}(X)=a(X)+h^{2,1}\mathcal T^3(Y)^H.}
\tag{18}
$$

Neither term on the right can be silently discarded. All of $H^2(X)$ is divisor-supported, so the analogous coniveau-zero quotient in degree two supplies no bound for $h^{1,1}(X)$.

If $Y$ is first chosen to resolve all conjugate maps to $X$, then the chosen map $p:Y\to X$ is a proper generically finite morphism. In that situation ordinary cohomology does have the split injection

$$
p^*:H^k(X)\hookrightarrow H^k(Y)^H,
\qquad
(\deg p)^{-1}p_*\text{ a left inverse}.
\tag{19}
$$

The qualification on the model is essential. An unresolved rational map does not supply (19) with arbitrary smooth models. Formula (6), unlike (19), is insensitive to that choice.

## Arbitrary inflation of a smooth closure model

Even a fixed field extension does not bound $h^{2,1}(Y)^H$ over all its smooth equivariant models. This holds in every Kodaira dimension and is a general construction, not a new Calabi–Yau example.

Choose a free $G$-orbit of smooth points on a smooth projective $G$-model $Y$; the action is generically free because it is faithful. Blow up that orbit. Its exceptional divisors form a free $G$-orbit of copies of $\mathbf P^2$. Choose a smooth plane curve $C$ of degree $d$ in one copy and blow up all its translates, which lie in pairwise disjoint exceptional planes. The result $Y'$ is again a smooth projective $G$-model of the same function field.

The second blowup adds the $G$-Hodge structure

$$
\mathbf Q[G]\otimes H^1(C)(-1)
$$

to $H^3$. Taking $H$-invariants gives

$$
\boxed{
h^{2,1}(Y')^H-h^{2,1}(Y)^H
=[G:H]\,g(C)
=[G:H]\frac{(d-1)(d-2)}2.}
\tag{20}
$$

The first point blowup contributes no degree-three cohomology. The field, covering degree, groups, and Kodaira dimension are unchanged. Thus a uniform bound for an unspecified smooth normal-closure model is impossible, even with $X$ fixed. A direct method must select a model, subtract exceptional contributions, or use a birational invariant such as (5).

## What finite-group characters do not control

Removing blowup corrections does not make the representation-theoretic constraints sufficient. Let $G=S_3$, let $H\subset G$ be a subgroup generated by a transposition, and let $W$ be the two-dimensional rational standard representation. Then

$$
\dim W^H=1,\qquad W^G=0,\qquad [G:H]=3.
\tag{21}
$$

For any $n\ge0$, take a polarizable rational Hodge structure $T_n$ of weight three with Hodge numbers $(1,n,n,1)$, and put

$$
V_n=W\otimes T_n,
\tag{22}
$$

with $W$ of type $(0,0)$ and equipped with a positive definite $G$-invariant rational form. This is polarizable and satisfies

$$
V_n^G=0,\qquad
V_n^H\simeq T_n,\qquad
h^{3,0}(V_n^H)=1,\qquad
h^{2,1}(V_n^H)=n.
\tag{23}
$$

Such $T_n$ exist directly: start with a polarized rank-two structure of types $(3,0),(0,3)$ and $n$ polarized rank-two structures of types $(2,1),(1,2)$, then take their direct sum. One can instead choose a very general period in the polarized period domain with the same Hodge numbers. For each specified nonzero proper rational subspace, the condition that it be a sub-Hodge structure is a proper closed period condition; it is not identically satisfied because the standard symplectic representation is irreducible. Avoiding the countable union of these loci gives a simple structure, hence one with no nonzero sub-Hodge structure of level one. Thus the phenomenon is not confined to adding a formally removable level-one summand.

Equations (21)–(23) are abstract Hodge data, not asserted to arise from normal closures or from Calabi–Yau threefolds. They prove the narrower and useful statement that finite group order, trace-zero invariants, polarization, and one invariant holomorphic top form do not imply the desired numerical bound. A geometric restriction on the multiplicity Hodge structure is still needed.

Equivariant Lefschetz formulas need additional geometric data as well: their fixed-locus terms involve the topology and normal-bundle characteristic classes of fixed divisors and curves. Bounded group order bounds the possible local eigenvalues, not those global terms. Moreover an Euler characteristic alone controls a difference such as $2(h^{1,1}-h^{2,1})$, which does not control the required sum.

## Intersection-cohomology comparison

The [complementary decomposition-theorem argument](decomposition-support-hodge.md) gives a stronger comparison than an estimate by an arbitrary resolved normal closure. Let $Z$ be any normal projective threefold birational to $X$. Let $\mathcal A$ be the finite set of prime divisors represented on $Z$ but not on $X$, and $\mathcal B$ those represented on $X$ but not on $Z$. Write $\widetilde A,\widetilde B$ for smooth projective resolutions of these divisors.

There are noncanonical split injections of polarizable pure Hodge structures

$$
\begin{aligned}
H^2(X)\oplus\mathbf Q(-1)^{|\mathcal A|}
&\hookrightarrow IH^2(Z)\oplus\mathbf Q(-1)^{|\mathcal B|},\\
H^3(X)\oplus\bigoplus_{A\in\mathcal A}H^1(\widetilde A)(-1)
&\hookrightarrow IH^3(Z)\oplus
\bigoplus_{B\in\mathcal B}H^1(\widetilde B)(-1).
\end{aligned}
\tag{24}
$$

The proof takes a common resolution obtained by smooth blowups of $X$. The decomposition-theorem complement to $IH^k(Z)$ restricts to zero away from the exceptional locus, so (7)–(8) bound it by the exceptional-divisor Gysin images. Semisimplicity of polarizable Hodge structures permits cancellation of the summands from divisors exceptional over both $X$ and $Z$. This leaves exactly (24), not a term for every resolution center.

For the [source-saturated target](extraction-production.md#source-divisor-saturation) $S_*$, let $Z_*$ be its finite normalization in $\mathbf C(X)$ and $\widehat Z_*$ its finite normalization in $L$. Every prime of $X$ is represented on $Z_*$, so $\mathcal B=\varnothing$. Finite-quotient intersection cohomology gives

$$
IH^k(Z_*)\simeq IH^k(\widehat Z_*)^H.
$$

Consequently

$$
\boxed{H^k(X)\hookrightarrow IH^k(\widehat Z_*)^H,
\qquad k=2,3,}
\tag{25}
$$

noncanonically as split Hodge substructures. This statement uses intersection cohomology of the specified singular normalization. It does not assert ordinary-cohomology injection for an arbitrary rational map.

There is a useful alternative specifically for the remaining general-type case. Take the $G$-equivariant canonical model $Y_{\rm can}$ of $L$ and put $Z_{\rm can}=Y_{\rm can}/H$. The model exists by taking the canonical model of the equivariant good model constructed in [non-general-type-normal-closure.md](non-general-type-normal-closure.md#a-finite-group-good-model-from-the-ordinary-pair-theorem). Its quotient is normal projective and birational to $X$, and

$$
IH^k(Z_{\rm can})\simeq IH^k(Y_{\rm can})^H.
\tag{26}
$$

Apply (24) with $\mathcal A_{\rm can},\mathcal B_{\rm can}$ defined by this quotient. If $ih^{p,q}$ denotes the Hodge number of projective intersection cohomology, then

$$
\begin{aligned}
h^{1,1}(X)+|\mathcal A_{\rm can}|
&\le ih^{1,1}(Y_{\rm can})^H+|\mathcal B_{\rm can}|,\\
h^{2,1}(X)+\sum_{A\in\mathcal A_{\rm can}}q(\widetilde A)
&\le ih^{2,1}(Y_{\rm can})^H+
\sum_{B\in\mathcal B_{\rm can}}q(\widetilde B).
\end{aligned}
\tag{27}
$$

Thus the canonical-model criterion needs only the relevant $H$-invariant intersection-Hodge dimensions and the count/irregularity of source divisors contracted by $X\dashrightarrow Z_{\rm can}$. It does not need all Betti numbers of the closure, all resolution centers, or a bound for its canonical volume. No bound for these more focused data in terms of $e$ has been established.

## Remaining datum

This note supplies three precise versions of the missing direct-Hodge input.

* In the finite-cover-locus formulation, produce bounded-degree maps and suitable opens satisfying (1) for which the degree-two/three cellular complexity of $U$, the number of source boundary divisors, and the sum of their irregularities are uniformly bounded. It is enough to bound the smaller actual terms $\rho_D$, $\gamma_D$, and the indicated lowest-weight local-system cohomology in (3).
* In the normal-closure formulation, bound the invariant multiplicity $h^{2,1}\mathcal T^3(Y)^H$, together with $a(X)$ and $h^{1,1}(X)$. Equations (6) and (18) explain exactly which parts transfer and which parts remain on the source.
* In the canonical-model formulation, bound $ih^{1,1}(Y_{\rm can})^H+ih^{2,1}(Y_{\rm can})^H$ and $|\mathcal B_{\rm can}|+\sum_{B\in\mathcal B_{\rm can}}q(\widetilde B)$. Equation (27) then gives the desired sum bound. Alternatively, (25) removes the divisor correction on a source-saturated target and asks for the corresponding invariant intersection-Hodge bound there.

No estimate obtained here bounds these data using $e$ alone, even when $e$ is bounded and the normal closure has general type. The advance is the explicit, resolution-correct transfer and its direct geometric criterion; the unrestricted proposition and the bounded-degree rational-map case remain unresolved.
