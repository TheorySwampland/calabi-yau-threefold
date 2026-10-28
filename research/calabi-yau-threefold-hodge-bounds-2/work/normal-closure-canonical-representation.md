# Canonical representation of a normal closure

Date: 2026-10-28. Status: new structural deductions, pending separate mathematical review. They constrain a general-type normal closure but do not bound its canonical volume or resolve the unrestricted Hodge problem.

## Setting and result

Let $X$ be a smooth strict projective Calabi–Yau threefold, let $F=\mathbf C(X)$, and let $K\subset F$ have finite degree $e$. Assume that $K$ has a smooth projective rationally connected model. Let $L/K$ be the normal closure, with

$$
G=\operatorname{Gal}(L/K),\qquad H=\operatorname{Gal}(L/F).
$$

Choose a smooth projective $G$-model $Y$ resolving all conjugate maps to $X$. Let $\Omega$ be the pullback of a nowhere-zero three-form on $X$, and put

$$
V=H^0(Y,K_Y),\qquad W=\operatorname{span}_{\mathbf C}\{g\Omega:g\in G\}.
$$

The following conclusions hold.

* $W$ is one irreducible $G$-representation, with $\dim W^H=1$ and $1\le\dim W\le e-1$. Every other irreducible constituent of $V$ has no $H$-fixed vector.
* If $F/K$ is primitive and non-Galois, then the representation on $W$ is faithful and projectively faithful. Here primitive means that there is no proper intermediate field between $K$ and $F$.
* Resolve the canonical subsystem $W$ and take its connected Stein base $T$. In the projectively faithful case,

$$
\boxed{L=F\mathbf C(T),\qquad F\cap\mathbf C(T)=\mathbf C(T)^H.}
\tag{1}
$$

Thus the whole cover of $X$ is obtained by finite base change of the rational map $X\dashrightarrow T/H$.
* If $1\le\dim T\le2$ and the **full fixed divisor after resolving the subsystem** is vertical over $T$, then $X$ has a fibred smooth Calabi–Yau flop model.
* If $\kappa(L)=3$ and $1\le\dim T\le2$, that fixed divisor is big on the generic fiber. In the projectively faithful case the generic fiber of $X\dashrightarrow T/H$ is also of general type. For $\dim T=2$ it is a curve of genus at least two; for $\dim T=1$ it is a surface of general type.

The first four statements need no bound on $e$. For primitive non-Galois extensions of degree at most four, $2\le\dim W\le3$, so the canonical-orbit image necessarily has dimension one or two. The remaining general-type branch then has the generic-fiber and horizontal-fixed-divisor obstruction described below.

## Invariant top forms and irreducibility

There are exact equalities

$$
V^H=\mathbf C\Omega,\qquad V^G=0.
\tag{2}
$$

Here is a valuative proof that avoids a singular quotient issue. An $H$-invariant rational top form descends to $F$ and can be written $a\Omega_X$ for $a\in F$. For a prime divisor $D$ of smooth $X$, and any extension of its valuation to $L$ of ramification index $r$, the order of its pullback is

$$
r\operatorname{ord}_D(a)+(r-1).
$$

Regularity on $Y$, and then on a higher smooth model realizing that valuation, makes this number nonnegative. Integrality forces $\operatorname{ord}_D(a)\ge0$. Thus $a$ has no divisorial pole on normal projective $X$ and is constant. Conversely, $\Omega$ is regular. The same argument for $G$-invariants gives a regular top form on a smooth model of $K$, whose geometric genus is zero by rational connectedness.

The orbit map is a surjective homomorphism

$$
\mathbf C[G/H]\longrightarrow W,
\qquad [gH]\longmapsto g\Omega.
\tag{3}
$$

The sum of its basis vectors maps to a $G$-invariant top form and hence to zero, giving $\dim W\le e-1$.

By semisimplicity and Frobenius reciprocity, every irreducible constituent of $W$ has a nonzero $H$-fixed subspace: the multiplicity of an irreducible $U$ in $\mathbf C[G/H]$ is $\dim U^H$. But $W^H$ is one-dimensional by (2). Therefore $W$ has exactly one irreducible constituent, with multiplicity one and one-dimensional fixed space. The same equality shows that all remaining constituents of $V$ have $U^H=0$.

This is stronger than the dimension estimate alone. It also identifies a limitation: if an irreducible representation $U$ has $U^H=0$, the invariant-space equalities in (2) place no upper bound on its multiplicity in $V$. This is a statement about the information in those equalities, not a construction of varieties realizing arbitrary multiplicities.

## Primitive monodromy gives projective faithfulness

Assume $F/K$ is primitive and non-Galois. The faithful permutation action of $G$ on $G/H$ is primitive and nonregular.

Let $N$ be the kernel of $G\to\operatorname{GL}(W)$. Its orbits on $G/H$ form a block system. If they are singletons, faithfulness of the permutation action gives $N=1$. Otherwise $N$ is transitive, so $NH=G$. Both $N$ and $H$ fix $\Omega$, which would make $\Omega$ $G$-invariant, contradicting (2). Thus the representation on $W$ is faithful.

Its projective kernel consists of elements acting as scalars on $W$, and hence lies in $Z(G)$. A primitive nonregular permutation group has trivial center. Indeed, a nontrivial center would be transitive by primitivity; as an abelian transitive subgroup it would be regular, and its centralizer in the symmetric group is itself. The whole group would then be abelian regular, contrary to nonregularity. The projective kernel is therefore trivial.

In particular $\dim W\ge2$ in this case. More generally, $\dim W=1$ forces the stabilizer $H$ into the kernel of a nontrivial character of $G$, exhibiting a nontrivial cyclic Galois intermediate extension of $K$ inside $F$. Thus the one-dimensional orbit representation is confined to an imprimitive or Galois field situation.

## The resolved canonical subsystem

After a further smooth projective $G$-equivariant resolution, the pulled-back subsystem $W\subset H^0(Y,K_Y)$ has a generated moving part. Write

$$
K_Y\sim F_W+M,
\qquad F_W\ge0,
\qquad M=h^*A_T,
\qquad h:Y\longrightarrow T,
\tag{4}
$$

where $h$ has connected fibers, $A_T$ is ample, and $T$ is the normal Stein base of the map to the projective image of $W$. Put $r=\dim T$. Then

$$
0\le r\le\min\{3,\dim W-1\}.
\tag{5}
$$

The divisor $F_W$ includes the common zeros created when the original base ideal is resolved. The assertion that the original subsystem has no fixed prime is weaker than $F_W=0$ in (4). In particular, resolving a base curve can create a horizontal component of $F_W$.

Every nonzero section of $W$ has divisor

$$
F_W+h^*B_s
$$

for an effective member of $|A_T|$. Therefore at every prime $P$ horizontal over $T$, the order of every nonzero section in $W$ is exactly the same integer

$$
f_P=\operatorname{coeff}_P F_W.
\tag{6}
$$

The projective image of $W$ is nondegenerate, so a nonzero section cannot vanish identically on that image. This justifies the equality for every section, rather than only for a general member.

If $F_W$ is vertical and $r\in\{1,2\}$, every rational section of a pluricanonical multiple is regular on the proper normal generic fiber after dividing by a fixed pluriform. It is constant there. Consequently $\kappa(Y)\le r$. The inclusion of the moving section ring gives $\kappa(Y)\ge r$, so

$$
\kappa(L)=r.
\tag{7}
$$

The [non-general-type normal-closure theorem](non-general-type-normal-closure.md#positive-nonmaximal-kodaira-dimension) then supplies a fibred smooth flop model of $X$.

If instead $\kappa(L)=3$, the restriction of $K_Y$ to a general smooth fiber of $h$ is big. This follows by restricting a Kodaira decomposition $K_Y\sim_{\mathbf Q}A+E$ to a general fiber not contained in $\operatorname{Supp}E$. Adjunction identifies that restriction with the fiber's canonical divisor. Equation (4) gives

$$
\boxed{K_{Y_\eta}\sim F_W|_{Y_\eta}\text{ is big}.}
\tag{8}
$$

Thus the horizontal fixed part has substantive relative positivity. It cannot be omitted merely because it consists of divisorial valuations exceptional over the smooth source.

## The closure is a base change

Suppose the action on $W$ is projectively faithful. An element acting trivially on $\mathbf C(T)$ fixes the projective image of $W$ pointwise. Because that image is irreducible and nondegenerate, a linear map fixing all its projective points is scalar: the image lies in the union of its eigenspaces, hence in one of them, and nondegeneracy forces that eigenspace to be all of $W$. Projective faithfulness then makes the element trivial.

Thus $G$ acts faithfully on $C=\mathbf C(T)$. Galois theory inside $L$ gives

$$
F\cap C=C^H,
\qquad
\operatorname{Gal}(L/FC)
=\{h\in H:h|_C=1\}=1.
$$

This proves (1). Moreover

$$
[FC:F]=|H|=[C:C^H],
\tag{9}
$$

so $F$ and $C$ are linearly disjoint over $C^H$. Geometrically, the rational map $X\dashrightarrow T/H$ has generic fiber birational, after the finite base extension $C/C^H$, to the generic fiber of $Y\to T$.

When $\kappa(L)=3$ and $r\in\{1,2\}$, (8) therefore makes that source generic fiber of general type. This is an obstruction to interpreting the rational map as a Calabi–Yau fibration on a smooth flop model: such a morphism would instead have a $K$-trivial general fiber. The indeterminacy and its horizontal canonical fixed part are essential in this branch.

The same construction gives a rational map from a model of $K$ to $T/G$. Thus $T/G$ is rationally connected. No such conclusion is asserted for $T$ itself or for $T/H$.

## Horizontal inertia and the signed norm coefficient

Retain projective faithfulness and let $P$ be a horizontal prime on $Y$. Let $I_P\subset G$ be its inertia group. Inertia acts trivially on the residue field $\mathbf C(P)$. Since $P$ dominates $T$, the restriction of the base field $\mathbf C(T)$ embeds in this residue field. It follows that $I_P$ acts trivially on $\mathbf C(T)$, and hence

$$
\boxed{I_P=1.}
\tag{10}
$$

For any conjugate inclusion of $F$ into $L$, let $v_g$ be the restricted divisorial valuation, and let $r_g$ be its ramification index. The source-volume identity is

$$
\operatorname{ord}_P(g\Omega)=r_g A_X(v_g)-1.
\tag{11}
$$

By (10), all $r_g=1$. Equations (6) and (11) therefore give

$$
\boxed{A_X(v_g)=f_P+1\quad\text{for every conjugate }g.}
\tag{12}
$$

If $f_P>0$, every restricted valuation is exceptional over its smooth conjugate source. This is a statement about the restricted valuations. The divisor $P$ itself can be a nontrivial finite residue-field cover of a ruled exceptional surface; it need not be uniruled. Trivial inertia does not imply residue degree one.

There is also a useful sign consequence. Let $Q=Y/G$ and let $B$ be the prime image of $P$. Normalize $Q$ in $F$, and define the signed norm coefficient as in [volume-reduction.md](volume-reduction.md#norm-coefficient-and-discrepancy). All ramification indices above $B$ are one, all source discrepancies equal $f_P+1$, and the residue degrees sum to $e$. Therefore

$$
\boxed{\gamma_B=1-\frac1e\sum_i f_i A_X(v_i)=-f_P.}
\tag{13}
$$

Thus along horizontal primes of this canonical-orbit quotient, extraction has a strictly negative integer norm coefficient, with no averaging cancellation. Positive norm coefficients and divisorial ramification for the full $G$-cover are confined to vertical primes. The size of the negative integer remains an actual source discrepancy, and is not bounded by the representation dimension.

The companion [canonical-orbit base-support note](canonical-orbit-base-support.md) records the further residue-degree and decomposition-group obstruction when $T$ is a surface. Its conditions retain the residue extension; universal exceptionality alone does not justify contracting the fixed divisor or declaring it uniruled.

## Why higher canonical invariants remain uncontrolled

The one-dimensional equality $V^H=\mathbf C\Omega$ is specific to canonical degree one. For $m>1$, invariant pluriforms can descend to meromorphic pluriforms on $X$ with controlled poles along the branch support.

Let $B_H$ be the reduced branch divisor of the normalization of smooth $X$ in the finite Galois extension $L/F$. For a component $D$ with ramification index $r_D$, put

$$
\Delta_H=\sum_{D\subset B_H}\left(1-\frac1{r_D}\right)D.
$$

An invariant pluriform has the shape $a\Omega_X^m$ downstairs. At a prime $D$ of $X$, regularity upstairs gives

$$
r_D\operatorname{ord}_D(a)+m(r_D-1)\ge0,
$$

and hence an injection

$$
H^0(Y,mK_Y)^H
\hookrightarrow
H^0\!\left(X,\mathcal O_X(\lfloor m\Delta_H\rfloor)\right)\Omega_X^m.
\tag{14}
$$

At $m=1$ the divisor on the right is zero, recovering (2). At higher degree it can have many sections. The complete valuative condition, including valuations exceptional over $X$, is

$$
v(a)+mA_X(v)\ge\frac{m}{r(v)}
\qquad\text{for every divisorial valuation }v\text{ of }F,
\tag{15}
$$

where $r(v)$ is the common ramification index of its extensions in the Galois field $L/F$. These further conditions explain why (14) need not be equality degree by degree when the finite normalization is singular.

Nevertheless, in this precise Galois-over-smooth-$K$-trivial scope, the companion [orbifold tensor-descent argument](orbifold-tensor-descent.md) proves the Iitaka-dimension identity

$$
\kappa(L)=\kappa(X,B_H).
\tag{16}
$$

Its proof uses positivity of the pulled-back source form on the **full** pullback of the branch support, including divisors over codimension-two source centers. It does not assume canonical singularities of the finite normalization. Thus general type here is exactly bigness of the source branch support. The identity gives no uniform upper bound for that support's volume, for the actual discrepancies in (12), or for the canonical volume of $L$.

The representation theorem therefore gives a precise geometric alternative: a low-dimensional canonical-orbit image either has vertical resolved fixed part and enters the bounded fibred sector, or its generic fiber carries big horizontal fixed support. In the primitive case the latter support has trivial inertia, universally exceptional restricted valuations, and negative integer norm coefficients. Controlling its size remains the missing general step.

The companion [normal-closure volume result](normal-closure-volume.md#result) supplies an actual obstruction to a bound for arbitrary maps: one fixed fibred Calabi–Yau source has degree-four maps with group $D_8$ and unbounded normal-closure canonical volume. It also shows that a bound for the normalized volume $\operatorname{vol}(L)/[L:F]$ of a suitably selected Galois cover would suffice for the Hodge target. The primitive representation and fixed-support constraints above may help such a selection, but do not establish it.
