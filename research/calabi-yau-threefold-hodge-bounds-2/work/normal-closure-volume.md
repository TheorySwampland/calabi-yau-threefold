# Canonical volume of a general-type normal closure

Date: 2026-10-28. Status: new structural obstruction and conditional boundedness deduction, with proofs below, pending separate mathematical review. This note concerns a family of rational maps from one fixed Calabi–Yau threefold; it does not compute any new Calabi–Yau Hodge number.

## Result

Write $\operatorname{vol}(L)$ for the canonical volume of a smooth projective model of a function field $L/\mathbf C$ of transcendence degree three. This is a birational invariant. When $L$ is of general type it also equals $K_{Y_{\mathrm{can}}}^3$ on its canonical model.

**Theorem A.** There is one smooth projective strict Calabi–Yau threefold $X$, with $F=\mathbf C(X)$, and a sequence of rational subfields $K_m\subset F$ such that

$$
[F:K_m]=4,\qquad
\operatorname{Gal}(L_m/K_m)\simeq D_8,\qquad
[L_m:F]=2,
\tag{1}
$$

where $L_m$ is the normal closure of $F/K_m$ and $D_8$ denotes the dihedral group of order eight, while

$$
\boxed{\operatorname{vol}(L_m)\longrightarrow\infty.}
\tag{2}
$$

In particular, fixed extension degree, bounded normal-closure group, a strict Calabi–Yau intermediate field, and a rational lower field do **not** bound the canonical volume of every general-type normal closure. The intermediate threefold can remain fixed throughout.

**Theorem B.** Fix $V>0$. Consider smooth projective strict Calabi–Yau threefolds $X$ whose function field $F$ admits a finite Galois extension $L/F$ of general type satisfying

$$
\frac{\operatorname{vol}(L)}{[L:F]}\le V.
\tag{3}
$$

These $X$ are birationally bounded and have uniformly bounded Hodge numbers. No upper bound on $[L:F]$ and no lower rationally connected quotient are needed for this implication.

Thus a suitably **selected** normal closure with bounded normalized canonical volume would suffice. Theorem A prevents deriving that selection statement merely by bounding the degrees of arbitrary rational maps. Its fixed $X$ is already elliptically fibred, so this obstruction does not exclude a stronger selection theorem confined to the remaining nonfibred class.

## Source and model convention

The source problem and its precise strict Calabi–Yau condition are those in [the input](../input/02-calabi-yau-threefold-hodge-bounds.md). The non-general-type normal-closure branch is established separately in [non-general-type-normal-closure.md](non-general-type-normal-closure.md); this note does not repeat its minimal-model construction.

The bounded-quotient input for Theorem B is [Hacon–McKernan–Xu, *On the birational automorphisms of varieties of general type*, arXiv:1011.1464v2, Theorem 1.4 and Lemma 2.4.2(2)](https://arxiv.org/pdf/1011.1464). Their global-quotient theorem supplies a dimension-dependent birational plurilogcanonical multiple; the lemma converts a birational system of bounded volume into birational boundedness. The implication from birationally bounded smooth strict Calabi–Yau threefolds to bounded smooth flop representatives and Hodge numbers is the accepted earlier [bounded-birational-model result](../../calabi-yau-threefold-hodge-bounds/work/bounded-birational-cy-model.md), at source-unit commit `8fd695b`.

The proof of Theorem A uses ordinary double-cover adjunction, local equations for ordinary double points, Bertini, and a relative version of the elementary big-divisor criterion. The relevant cover formulas are derived in the proof; the standard abelian-cover Hurwitz formula is also recorded by [Pardini, *Abelian covers and complete moduli of varieties of general type*, “The canonical divisor”](https://pagine.dm.unipi.it/pardini/files/UGA10B.pdf). No supplied 2026 theorem is audited or required for this obstruction.

Three different objects must remain distinct:

* A smooth equivariant model is available for ordinary adjunction and for the global-quotient theorem.
* The canonical model has ample canonical class and computes canonical volume by its canonical cube.
* The finite normalization over the original smooth $X$ need not be canonical. Its ramification expression cannot automatically be used as the canonical volume of its resolution.

## A fixed Calabi–Yau source

Let

$$
P=\mathbf P^1_u\times\mathbf P^1_v\times\mathbf P^1_w,
\qquad B_0=\mathbf P^1_u\times\mathbf P^1_v.
$$

Choose one sufficiently general smooth divisor

$$
\mathcal B\in|\mathcal O_P(4,4,4)|
$$

and let $p:X\to P$ be the associated double cover. Its construction is

$$
p_*\mathcal O_X
=\mathcal O_P\oplus\mathcal O_P(-2,-2,-2).
\tag{4}
$$

Locally it has equation $s^2=b$. Smoothness of $\mathcal B$ makes $X$ smooth. Double-cover adjunction gives

$$
K_X=p^*\bigl(K_P+\mathcal O_P(2,2,2)\bigr)=0.
\tag{5}
$$

Künneth applied to (4) gives $H^1(X,\mathcal O_X)=H^2(X,\mathcal O_X)=0$: the negative summand has cohomology only in degree three. Hence $X$ is strict Calabi–Yau.

For general $u$, its surface fibre $S_u$ is the double cover of $\mathbf P^1_v\times\mathbf P^1_w$ branched in a smooth $(4,4)$ curve. It is a K3 surface. Its genus-one fibration over $\mathbf P^1_v$ has only irreducible nodal singular fibres when the branch curve is general: the projection of that branch curve has only simple ramification, with distinct critical values. These are open conditions, satisfied by the restrictions of one sufficiently general $\mathcal B$ for general $u$.

Set

$$
R=\mathbf C(u,v,w),\qquad F=R(\sqrt{b(u,v,w)}).
$$

The notation $b$ denotes a rational equation after trivializing the square root line bundle. Its square class, and hence the extension $F/R$, is independent of that trivialization.

## The degree-four field extension

For a rational function $a(u)$, define the involution

$$
\tau_a(u,v,w)=(u,v,a(u)-w)
$$

of $R$. Its fixed field is rational:

$$
K_a=R^{\tau_a}
=\mathbf C\!\left(u,v,\left(w-\frac{a(u)}2\right)^2\right).
\tag{6}
$$

Therefore $[F:K_a]=4$. For general $a$, the branch divisors of $b$ and $b\circ\tau_a$ are distinct, so their square classes in $R^*/R^{*2}$ are linearly independent. Put

$$
L_a=R\!\left(\sqrt{b(u,v,w)},
\sqrt{b(u,v,a(u)-w)}\right).
\tag{7}
$$

The two independent sign changes generate a subgroup $(\mathbf Z/2)^2$. The involution $\tau_a$ extends by exchanging the two square roots. Consequently

$$
\operatorname{Gal}(L_a/K_a)
\simeq(\mathbf Z/2)^2\rtimes\mathbf Z/2=D_8.
\tag{8}
$$

The stabilizer of $F$ is the sign change of the second square root. Its conjugate under the exchange is the sign change of the first square root, and these two order-two subgroups intersect trivially. Its core in $D_8$ is therefore trivial. Thus (7) is exactly the normal closure of $F/K_a$, rather than merely a Galois extension containing it.

The rational field (6) can be represented by a smooth rational projective threefold, so every resulting lower quotient is rationally connected.

## One ambient fourfold for every closure

Form the integral projective fibre product

$$
Z=X\times_{B_0}X.
\tag{9}
$$

Its generic fibre over $B_0$ is the product of a smooth genus-one curve with itself, so it is geometrically integral. Write $w_1,w_2$ for the two rational coordinates. The rational map

$$
(u,t):Z\dashrightarrow\mathbf P^1_u\times\mathbf P^1_t,
\qquad t=w_1+w_2,
\tag{10}
$$

is invariant under both double-cover involutions and exchange of the two factors. Choose a projective smooth equivariant resolution of $Z$ and of (10), obtaining a fixed fourfold

$$
\psi:Y\longrightarrow\mathbf P^1_u\times\mathbf P^1_t.
$$

Let $U$ and $T$ be the pullbacks of a point on the first and second factors. In particular,

$$
U^2=T^2=0.
\tag{11}
$$

A general curve $\Gamma_m$ of bidegree $(m,1)$ in the target of $\psi$ is the graph $t=a_m(u)$ of a degree-$m$ rational map $\mathbf P^1_u\to\mathbf P^1_t$. Indeed its equation is $t_0q_m(u)-t_1p_m(u)=0$, with $p_m,q_m$ general and without common zeros. For $m\ge1$, the pullback linear system is generated. Bertini gives a smooth general member

$$
Y_m=\psi^{-1}(\Gamma_m)\in|T+mU|.
\tag{12}
$$

The generic fibre of $\psi$ is geometrically integral, as is also explicit in the biquadratic-cover description below. A general graph avoids the finite locus of three-dimensional fibres and contains no exceptional image curve. Hence $Y_m$ is integral. Its function field is (7) with $a=a_m$. Thus each $Y_m$ is a smooth projective model of the required normal closure, while its intermediate field remains the same fixed $F$.

This fixed smooth ambient model is what allows the canonical-volume calculation to include every resolution correction at once.

## Bigness on a general ambient fibre

For general $u$, the threefold $Z_u$ is

$$
Z_u=S_u\times_{\mathbf P^1_v}S_u.
$$

It is smooth except where both factors have a node in the same genus-one fibre. At such a point its local equation is

$$
xy-zw=0.
\tag{13}
$$

These are ordinary threefold double points, hence canonical. The fibre-product dualizing formula follows either from relative dualizing sheaves or from viewing $Z_u$ as the pullback of the diagonal in $\mathbf P^1_v\times\mathbf P^1_v$:

$$
K_{Z_u}=\pi_v^*\mathcal O_{\mathbf P^1_v}(2).
\tag{14}
$$

Since the general fibre $Y_u$ of $Y\to\mathbf P^1_u$ resolves $Z_u$, canonicality and (14) show that $K_{Y_u}$ is pseudoeffective.

Consider now the resolved addition map $Y_u\to\mathbf P^1_t$. For general finite $t$, its surface fibre is birational to the degree-four biquadratic cover of $\mathbf P^1_v\times\mathbf P^1_w$ with branch curves

$$
\mathcal B_u(v,w),\qquad\mathcal B_u(v,t-w).
\tag{15}
$$

Both have class $(4,4)$, are smooth, and intersect transversely for general $\mathcal B_u,t$. Transversality also holds at the fixed point $w=\infty$ of the involution: with $z=1/w$, the transformed coordinate is $-z-tz^2+\cdots$, so at a zero of the leading branch coefficient the two gradients have opposite nonzero $dz$ components and a common nonzero $dv$ component. The same elementary gradient calculation applies at $w=t/2$; away from the fixed locus generic transversality applies.

The cover in (15) is smooth. At an intersection of the branch curves its equations are locally $s_1^2=x$, $s_2^2=y$, which provide smooth coordinates. Its canonical divisor is

$$
K=\pi^*\left(K_{\mathbf P^1\times\mathbf P^1}
+\frac12(\mathcal B_u+\tau_t\mathcal B_u)\right)
=\pi^*\mathcal O(2,2),
\tag{16}
$$

and is ample. In particular the general fibre of $Y_u\to\mathbf P^1_t$ is of general type.

It follows that $K_{Y_u}$ is big relative to $\mathbf P^1_t$: its restriction to a general fibre is that fibre's canonical divisor. Thus $K_{Y_u}+cT|_{Y_u}$ is big for some $c\ge1$. One elementary proof is to choose an ample divisor, choose a canonical section after subtracting a small ample multiple on the generic fibre, extend that rational section over the total space, and absorb its finitely many vertical poles into a multiple of $T$.

Since $K_{Y_u}$ is pseudoeffective, convexity of the big cone gives

$$
K_{Y_u}+T|_{Y_u}
=\frac1c\bigl(K_{Y_u}+cT|_{Y_u}\bigr)
+\left(1-\frac1c\right)K_{Y_u}
\quad\text{big}.
\tag{17}
$$

Adjunction for the fibre $Y_u$ identifies this with $(K_Y+T)|_{Y_u}$.

## The canonical-volume growth lemma

Here is the general mechanism used in the construction.

**Lemma.** Let $Y$ be a smooth projective fourfold with a morphism to $\mathbf P^1_u\times\mathbf P^1_t$, and let $U,T$ be the two fibre classes. Suppose $(K_Y+T)|_{Y_u}$ is big for a general fibre of the first projection. If general members $Y_m\in|T+mU|$ are smooth and integral, then there are constants $c_0>0$ and $c_1$, independent of $m$, such that

$$
\operatorname{vol}(Y_m,K_{Y_m})\ge c_0m-c_1
\tag{18}
$$

for all sufficiently large $m$.

**Proof.** Put $D=K_Y+T$. Bigness on the generic fibre gives a fixed $c\ge0$ such that $D+cU$ is big. The generic-section extension argument just used proves this statement directly. By the big-divisor criterion, choose a fixed ample Cartier divisor $A$, integer $k>0$, and effective divisor $E$ such that

$$
k(D+cU)\sim A+E.
\tag{19}
$$

Enlarging and clearing denominators permits $c$ to be integral. Choose $Y_m$ general so that it is not a component of $E$. Adjunction gives

$$
K_{Y_m}\sim_{\mathbf Q}
\left(\frac Ak+(m-c)U\right)\Big|_{Y_m}
+\frac1kE|_{Y_m}.
\tag{20}
$$

For $m\ge c$, the first summand is nef and big, and the second is effective. Monotonicity of volume and (11) therefore yield

$$
\begin{aligned}
\operatorname{vol}(Y_m,K_{Y_m})
&\ge\left(\frac Ak+(m-c)U\right)^3\cdot(T+mU)\\
&=m\left(\frac{A^3U}{k^3}
+\frac{3A^2UT}{k^2}\right)
+\frac{A^3T}{k^3}-\frac{3cA^2UT}{k^2}.
\end{aligned}
\tag{21}
$$

The coefficient of $m$ is positive because $A^3U>0$. This proves the lemma. $\square$

Apply the lemma using (17). Equations (7)–(12) identify the resulting canonical volumes with $\operatorname{vol}(L_m)$, proving Theorem A. In particular $L_m$ is of general type for all sufficiently large $m$.

The calculation uses a nef lower bound on the actual smooth $K_{Y_m}$. It does not identify that volume with an uncorrected ramification cube on a singular finite normalization, nor with the cube of an arbitrary nonnef smooth canonical divisor.

## Bounded normalized volume does bound the intermediate source

We prove Theorem B directly through a smooth global quotient, avoiding any assumption that the quotient of a canonical model is a crepant Calabi–Yau model.

Let $H=\operatorname{Gal}(L/F)$ and choose a smooth projective $H$-model $W$ of $L$. Form the finite quotient

$$
q:W\longrightarrow Q=W/H.
$$

Its branch boundary $\Delta_H$ has coefficient $1-1/r$ at a prime with inertia order $r$, and

$$
K_W=q^*(K_Q+\Delta_H),\qquad
\operatorname{vol}(Q,K_Q+\Delta_H)
=\frac{\operatorname{vol}(L)}{|H|}\le V.
\tag{22}
$$

The pair is a global quotient in the precise sense of the cited Hacon–McKernan–Xu theorem. Let $b=b(3)$ be its uniform birational multiple. For

$$
D_Q=\left\lfloor b(K_Q+\Delta_H)\right\rfloor
$$

the rational map $\phi_{D_Q}$ is birational and

$$
\operatorname{vol}(Q,D_Q)\le b^3V.
\tag{23}
$$

The cited boundedness lemma now makes the underlying $Q$ birationally bounded. Since $\mathbf C(Q)=F$, the original smooth Calabi–Yau threefolds $X$ are birationally bounded too. The earlier bounded-birational-model theorem supplies bounded smooth flop representatives. Hodge numbers are constant in each smooth connected family and invariant under Calabi–Yau flops, proving Theorem B.

This proof uses neither the Betti numbers of an arbitrary resolution of $W$ nor an identification of the cohomology of a singular quotient with that of its smooth Calabi–Yau model. Arbitrary blowups of a smooth model can increase its Betti numbers while leaving its canonical volume unchanged.

For comparison, [Hacon–McKernan, *Boundedness Results in Birational Geometry*, Theorem 3.9](https://www.math.utah.edu/~hacon/Boundedness.pdf#page=17) bounds canonical models in fixed dimension and with a canonical-volume upper bound. That theorem is compatible with this argument, but the global-quotient formulation (22)–(23) is sufficient and exposes the useful normalized volume directly.

## Comparison with birational boundedness

There is also a converse to Theorem B when the auxiliary cover is allowed to be chosen freely, without requiring a further rationally connected quotient.

**Corollary.** For a collection of smooth projective strict Calabi–Yau threefolds, the following conditions are equivalent:

* The collection is birationally bounded.
* Each function field admits a finite Galois extension of general type, with normalized canonical volumes uniformly bounded as in (3).
* Each function field admits such a degree-two extension, with normalized canonical volumes uniformly bounded.

Only the first implication needs explanation beyond Theorem B. The earlier bounded-birational-model result supplies smooth Calabi–Yau flop representatives $X'$ with very ample divisors $A$ and uniformly bounded $A^3$. Take the double cover $q:W\to X'$ branched in a general smooth member of $|2A|$. It is smooth, its canonical divisor is $q^*A$, and

$$
\frac{\operatorname{vol}(W,K_W)}2=A^3.
$$

The function field of $X'$ is the original one. This proves the converse and the degree-two formulation.

Consequently, existence of a bounded-volume general-type cover with no additional structure is a reformulation of birational boundedness for this class. Producing the volume bound remains a substantive geometric problem. No equivalence with the weaker Hodge-number bound is asserted.

## Ramification on the canonical quotient

For clarity, let $Y_{\mathrm{can}}$ be the canonical model of $L$, and put $X_c=Y_{\mathrm{can}}/H$. A nowhere-zero volume form $\Omega_X$ on smooth $X$ defines a rational top form on $X_c$. If $v$ is the valuation of a prime of $X_c$, its order is

$$
\operatorname{ord}_v\Omega_X=A_X(v)-1\ge0.
$$

Thus, with $E=\operatorname{div}_{X_c}\Omega_X$, one has

$$
E\ge0,
\qquad \operatorname{Supp}E
=\{\text{prime divisors of }X_c\text{ exceptional over }X\}.
\tag{24}
$$

The quotient branch pair is klt and its adjoint is $\mathbf Q$-Cartier. Writing $R_H$ for the ramification divisor and $\Delta_H$ for the quotient branch boundary gives compatible divisor identities

$$
K_{Y_{\mathrm{can}}}
=q^*E+R_H
=q^*(E+\Delta_H).
\tag{25}
$$

The first equality uses the valuation-defined pullback of a Weil divisor under a finite morphism. The last uses the $\mathbf Q$-Cartier adjoint; no separate $\mathbf Q$-Cartier claim for $E$ is needed.

At a prime upstairs with ramification index $r$ over $v$, the coefficient is exactly

$$
rA_X(v)-1=r\bigl(A_X(v)-1\bigr)+(r-1).
\tag{26}
$$

Equation (25) displays two sources of positive canonical volume: divisors extracted over the smooth Calabi–Yau source and the divisorial branch boundary. Bounding the group bounds the possible branch coefficients, but it bounds neither the divisor classes nor their volume. Theorem A realizes failure of the resulting volume bound inside the required geometric class.

The automorphism estimate in [Hacon–McKernan–Xu, Theorem 1.1](https://arxiv.org/pdf/1011.1464) has the direction $|\operatorname{Bir}(L)|\le C_3\operatorname{vol}(L)$. It consequently supplies no canonical-volume upper bound from an upper bound on $|G|$.

## Remaining selection problem

The general-type normal-closure route now has a sharp separation of its two tasks.

* A bound for the normalized canonical volume of one selected closure is sufficient for birational and Hodge boundedness of the intermediate smooth Calabi–Yau source.
* The existence of a bounded-degree rational map to a rationally connected target does not, by itself, control the volume of its closure. Even all source Hodge numbers can be fixed while the closure volume tends to infinity.

Therefore further progress must constrain the selected map, its branch or extraction divisor, or its position in a minimum construction. A claim that every closure attached to a bounded-degree map has bounded canonical volume is false. The unrestricted Hodge-bound proposition is not resolved by this note.
