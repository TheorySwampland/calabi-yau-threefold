# The genus contribution and the remaining crepant charge

Date: 2026-10-28. Starting state: `bc34ea1`. Status: new Hodge-compatible accounting and one actual noncompact quotient construction, with the arguments below; these deductions await separate mathematical review. The construction is **not** a projective Calabi–Yau counterexample. No frozen endpoint note or shared summary is changed.

## Result

Let $F:X\to Z$ be a projective crepant resolution of a normal projective canonical Gorenstein threefold, where $X$ is smooth strict Calabi–Yau and $\rho(Z)\le13$. Retain the intrinsic class-group defect

$$
\operatorname{def}_{\rm Cl}(Z)
=\dim_{\mathbf Q}\bigl((\operatorname{Cl}(Z)/\operatorname{Pic}(Z))\otimes\mathbf Q\bigr)
$$

from [the actual Wilson endpoint](picard-theorem-bridge.md). Divide the exceptional prime divisors into those mapping to curves and those mapping to points. Let $t_{m pt}$ count the latter. For every curve-centred prime $E_i$, take a smooth projective resolution of its normalization and its Stein factorization over its image. Denote the resulting smooth connected projective curve by $C_i$. Thus $C_i$ records any finite permutation of the generic ADE components; it need not equal the normalization of the image curve.

**Proposition.** There are isomorphisms of pure rational Hodge structures

$$
\boxed{
H^2(X)\simeq IH^2(Z)\oplus\mathbf Q(-1)^{t(F)},
\qquad
ih^{1,1}(Z)=\rho(Z)+\operatorname{def}_{\rm Cl}(Z),
}
\tag{1}
$$

and

$$
\boxed{
H^3(X)\simeq IH^3(Z)
\oplus\bigoplus_i H^1(C_i)(-1)\oplus P,
}
\tag{2}
$$

where $P$ is a pure Hodge structure coming from summands supported at finitely many points. In particular, writing $\epsilon=h^{2,1}(P)\ge0$,

$$
\boxed{
h^{2,1}(X)=ih^{2,1}(Z)+\sum_i g(C_i)+\epsilon.
}
\tag{3}
$$

Let $t_0$ count the curve-centred exceptional primes for which $g(C_i)=0$, and set

$$
R(F)=\operatorname{def}_{\rm Cl}(Z)+t_{m pt}+t_0.
\tag{4}
$$

Each remaining curve-centred prime contributes at least one to the genus sum. The exact Picard accounting and (3) therefore give

$$
\boxed{
h^{1,1}(X)\le
13+R(F)+h^{2,1}(X)-ih^{2,1}(Z)-\epsilon.
}
\tag{5}
$$

Thus positive-genus Stein bases have an actual middle-Hodge cost. The residual terms are the non-Cartier defect, point-centred crepant divisors, and divisors whose Stein bases are rational. An absolute $h^{2,1}$ bound alone would leave $R(F)$ to control.

## The intrinsic divisor inventory

The number $t(F)$ does not depend on the smooth crepant resolution of the fixed target. More precisely, it is the number of divisorial valuations exceptional over $Z$ with discrepancy zero, using the convention

$$
K_X=F^*K_Z+\sum_E a(E,Z)E.
$$

Every exceptional prime of a crepant resolution has $a(E,Z)=0$. Conversely, if such a valuation were still exceptional over smooth $X$, then

$$
a(E,Z)=a(E,X)>0,
$$

because a smooth variety is terminal. Hence every discrepancy-zero valuation is represented by a prime on $X$. Choosing a different smooth crepant resolution of the same $Z$ cannot remove this inventory. The class-group defect is likewise intrinsic to $Z$.

## Proof of the Hodge decomposition

Use the projective decomposition theorem with its Hodge-compatible splitting and relative hard Lefschetz; the Hodge compatibility is [de Cataldo–Migliorini, *Hodge-theoretic aspects of the Decomposition Theorem*, Theorem 2.8.1](https://arxiv.org/pdf/0710.2708).

At a general point of a one-dimensional singular component, the transverse surface singularity is Du Val. The crepant resolution restricts to its minimal resolution, so the fibre has an ADE tree of rational curves. Their classes form a basis of $H^2$ of that fibre. Monodromy permutes these effective components. The resulting finite permutation local system is therefore the sum of the pushforwards of the constant local systems from the finite covers represented by the curves $C_i$.

The transverse ADE intersection matrix is nondegenerate. Thus the entire local system occurs in the curve-supported degree-zero perverse summand, with Tate twist $(-1)$. Its intermediate extension to the complete image curve is the finite pushforward of $\mathbf Q_{C_i}[1](-1)$. Its global contributions in degrees two, three, and four are respectively

$$
H^0(C_i)(-1),\qquad H^1(C_i)(-1),\qquad H^2(C_i)(-1).
\tag{6}
$$

This retains ramification and permutation monodromy at the exceptional parameter values; replacing $C_i$ by the image curve would generally lose that information.

The only nonzero shifted perverse summands away from the middle perverse degree are supported at points with two-dimensional fibres, and their shifts are $1$ and $-1$. At such a point $p$, let $t_p$ be the number of irreducible surface components of $F^{-1}(p)$. The top fibre group is

$$
H^4(F^{-1}(p),\mathbf Q)=\mathbf Q(-2)^{t_p}.
$$

It identifies the point-supported perverse degree-one summand. Relative hard Lefschetz gives the corresponding degree-minus-one summand $\mathbf Q(-1)^{t_p}$, which contributes in global degree two. The remaining point-supported middle-perverse summands contribute only to global degree three; their sum is $P$ in (2).

Consequently, the curve terms contribute one degree-two Tate class per curve-centred exceptional prime, and the shifted point terms contribute one per point-centred exceptional prime. This proves the first part of (1) and (2). Since $H^2(X)$ is entirely of type $(1,1)$, the same holds for $IH^2(Z)$. The exact divisor-class sequence proved in [picard-theorem-bridge.md](picard-theorem-bridge.md) gives

$$
\rho(X)-t(F)=\operatorname{rank}\operatorname{Cl}(Z)
=\rho(Z)+\operatorname{def}_{\rm Cl}(Z),
$$

which proves the second part of (1). Taking the $(2,1)$ part of (2) proves (3), and the count of positive-genus $C_i$ gives (5).

There is also a polarization-dependent bound for all curve-centred exceptional primes. For any ample Cartier $B$ on $Z$, the [recorded orbifold second-Chern comparison and positivity](nef-model-hodge-transfer.md#the-exact-second-chern-correction), retaining their evidence status, give

$$
c_2(X)F^*B\ge
\sum_C\left(n_C+1-\frac1{|G_C|}\right)(B\cdot C)
\ge t_{m cur}.
\tag{7}
$$

Here $n_C$ is the generic transverse ADE rank, and $t_{m cur}$ counts curve-centred exceptional primes. A general hyperplane section avoids all point centres, so this comparison has no term counting $t_{m pt}$. The Wilson contraction supplies no absolute upper bound for the new pairing in (7).

## One noncompact construction with arbitrary point charge

The following family shows that the remaining point charge cannot be bounded using only local crepant geometry, Cartier rank, the number of singular points, and middle cohomology. It retains trivial canonical bundle but is explicitly noncompact.

Fix an odd integer $r=2m+1\ge3$ and put

$$
W=\operatorname{Tot}_{\mathbf P^1}
\bigl(\mathcal O(-1)\oplus\mathcal O(-1)\bigr).
$$

On the first base chart use coordinates $(t,x,y)$. On the second use

$$
s=t^{-1},\qquad x'=tx,\qquad y'=ty.
$$

For a primitive $r$th root $\zeta$, define a regular $\mu_r$ action by

$$
(t,x,y)\longmapsto(\zeta t,\zeta x,\zeta^{-2}y).
\tag{8}
$$

On the second chart it is

$$
(s,x',y')\longmapsto(\zeta^{-1}s,\zeta^2x',\zeta^{-1}y').
\tag{9}
$$

The local three-forms $dt\wedge dx\wedge dy$ and $-ds\wedge dx'\wedge dy'$ glue to a global nowhere-zero form. Equations (8)–(9) preserve it. Since $r$ is odd, every nonidentity subgroup acts nontrivially in all three tangent directions at either fixed point. The only nonfree orbits are the two origins over $0$ and $\infty$.

It follows that

$$
Z_r=W/\mu_r
$$

has exactly two isolated Gorenstein canonical quotient singularities, both analytically of type

$$
\frac1r(1,1,r-2),
\tag{10}
$$

and $K_{Z_r}\simeq\mathcal O_{Z_r}$. It is $\mathbf Q$-factorial, as a finite quotient of a smooth variety. Pullback injects $\operatorname{Pic}(Z_r)\otimes\mathbf Q$ into $\operatorname{Pic}(W)\otimes\mathbf Q\simeq\mathbf Q$ by the norm identity. A positive multiple of the base line bundle descends, and it has positive degree on the image of the zero section. Hence

$$
\boxed{\rho(Z_r)=1,\qquad\operatorname{def}_{\rm Cl}(Z_r)=0.}
\tag{11}
$$

There is an actual smooth projective-over-$Z_r$ crepant resolution

$$
F_r:X_r\longrightarrow Z_r.
$$

For example, [Bridgeland–King–Reid, Theorem 1.2 and the projectivity statement on p. 536](https://webhomes.maths.ed.ac.uk/cheltsov/quotient/pdf/BKR.pdf), applies to this smooth quasiprojective $W$ and its invariant volume form. Equivalently, use a regular unimodular triangulation of the height-one polygons of the quotient's toric fan.

At either singular point, the age of the element $\zeta^k$ is

$$
\operatorname{age}(\zeta^k)=
\begin{cases}
1,&1\le k\le m,\\
2,&m+1\le k\le2m.
\end{cases}
\tag{12}
$$

The [Ito–Reid correspondence, Theorem 1.4](https://arxiv.org/pdf/alg-geom/9411010v2), identifies the age-one conjugacy classes with crepant exceptional divisorial valuations. Thus each point has exactly $m$ such valuations, and all appear on any smooth crepant resolution. Every exceptional divisor here is compact because it lies over a point and $F_r$ is proper. Therefore

$$
\boxed{t(F_r)=2m=r-1.}
\tag{13}
$$

The resolution may be chosen toric and semiprojective: $W$ is projective over the affine conifold, and taking the finite torus quotient and then the toric resolution preserves projectivity over the resulting affine toric variety. For a smooth semiprojective toric variety, cohomology is generated by divisor classes and has no odd part; see [Hausel–Sturmfels, *Toric Hyperkähler Varieties*, Proposition 2.11](https://arxiv.org/pdf/math/0203096). The quotient fan has four original rays, and the crepant refinement adds $r-1$ rays, all over the two isolated points. The toric divisor sequence consequently gives

$$
\boxed{\rho(X_r)=r,\qquad H^3(X_r,\mathbf Q)=0.}
\tag{14}
$$

Thus Cartier rank one, two isolated singularities, trivial canonical bundle, zero class-group defect, and zero middle cohomology coexist with arbitrarily large point-centred crepant charge in this noncompact class.

## Remaining global step

The construction above does not provide a projective compactification with trivial canonical bundle, and it makes no claim about the existence of projective Calabi–Yau threefolds with unbounded Hodge numbers. It isolates why a local bound on discrepancy-zero valuations, even supplemented by these rank and cohomology data, cannot prove the required projective result.

For an actual projective Wilson endpoint, (3) controls positive-genus Stein bases. What remains is the global bound for (4), with the new polarization term in (7) available only when separately controlled. Neither choosing another crepant resolution nor invoking the separate conditional top-form rank theorem removes the rational-base, point-centred, or non-Cartier Tate contributions.
