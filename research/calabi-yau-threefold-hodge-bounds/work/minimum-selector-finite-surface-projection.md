# Finite surface projection of a minimum-volume selector

Date: 2026-10-23. Status: new deduction, pending separate mathematical review. The unresolved rational-surface image in the finite-base selector argument is Hodge bounded. The new input is the exact identity $f_*((\pi^*H)^2)=sA$, where $s$ is the integral degree of $H$ on a general projection fibre. Surface adjunction and equality in the movable-volume inequality then produce a torsion differential determinant and an étale cover with a holomorphic two-form. No rational-surface residual-pencil theorem is assumed.

## Result

Let $X$ be a smooth strict projective Calabi–Yau threefold with no fibred smooth flop model. Let $H$ be an integral nef divisor attaining the minimum positive integral closed-movable volume, and put

$$
d=H^3>0.
\tag{1}
$$

Suppose that a six-dimensional subspace $W\subset H^0(X,H)$ has finite base scheme and that its rational map has a surface image $T\subset\mathbf P^5$. Then

$$
\boxed{h^{1,1}(X)+h^{2,1}(X)\le42.}
\tag{2}
$$

This result does not require global generation of $H$, birationality of its complete map, a quadratic relation on $W$, or an inequality involving $c_2(X)H$. The minimum-volume and nonfibred assumptions supply the two selector inequalities used below. The dimension six supplies $h^0(S,A)\ge6$ and $A^2\ge4$ on a rational surface model of $T$.

In the setting of [the free-selector finite-vertex theorem](free-selector-finite-vertex-bound.md#result), every finite rank-six coordinate base therefore has one of the following outcomes:

* If its image has dimension three, then $d\le C_{\mathrm{env}}(48,91125)$ by that theorem.
* If its image has dimension two, then (2) holds.

Both outcomes are uniformly Hodge bounded. The finite-base projection-dimension gap is consequently removed from that free-selector branch. Positive-dimensional coordinate bases remain outside the statement.

## Selector inequality

The accepted minimum-volume arguments give

$$
h^0(X,H-E)\le1
\quad\text{for every nonzero effective divisor }E,
\tag{3}
$$

and, for every nonzero integral closed-movable class $M$,

$$
M\text{ is big},
\qquad
H^2M\ge d^{2/3}\operatorname{vol}(M)^{1/3}\ge d.
\tag{4}
$$

Equation (3) is the [divisor-section exclusion](free-minimum-reduced-vertex-bound.md#divisor-section-exclusion). Equation (4) is the [mixed-intersection minimum inequality](minimum-volume-birationality.md#a-mixed-intersection-bound-from-the-actual-minimum). The absence of a fibred smooth flop model makes every nonzero rational closed-movable class big; the inequality then follows from volume differentiability and the supporting tangent of $\operatorname{vol}^{1/3}$ at the nef big class $H$.

These statements apply to the actual minimum, at arbitrary Picard rank. They do not identify every divisor class with a multiple of $H$.

## Rational surface model

Take the normalized graph of the subsystem,

$$
\pi_0:Y_0\longrightarrow X,
\qquad f_0:Y_0\longrightarrow T.
\tag{5}
$$

The base is nonempty: if it were empty, the morphism to a surface would give $H^3=0$. Every $\pi_0$-exceptional prime divisor maps finitely onto a surface in $\mathbf P^5$. Indeed, the ordinary graph is the blowup of the base ideal, its fibre over a base point embeds in the generator projective space, and normalization is finite. Since the image has dimension two, every such exceptional prime dominates $T$.

On a smooth principalization, the strict transform of such an exceptional prime is birational to a plane or to a ruled surface introduced by a smooth-centre blowup. Its generically finite map to $T$ makes $T$ uniruled. Let $\rho:S\to T$ be a smooth projective resolution, factoring through the normalization, and resolve the induced rational map to obtain

$$
\pi:Y\longrightarrow X,
\qquad f:Y\longrightarrow S.
\tag{6}
$$

Dominant pullback of holomorphic one-forms injects $H^0(S,\Omega_S^1)$ into $H^0(Y,\Omega_Y^1)=0$. Thus $q(S)=0$. A smooth uniruled surface of irregularity zero is rational. This is the same rationality argument as in the [earlier finite-base projection theorem](finite-base-primitive-projection-dimension.md#rational-surface-model).

Set

$$
A=\rho^*\mathcal O_T(1),
\qquad \widetilde H=\pi^*H.
\tag{7}
$$

The divisor $A$ is integral, nef and big, and

$$
h^0(S,A)\ge6,
\qquad A^2=\deg T\ge4.
\tag{8}
$$

The degree bound is the usual degree-codimension inequality for a nondegenerate surface in $\mathbf P^5$. The resolved subsystem gives an effective divisor $D_I$ with

$$
f^*A=\widetilde H-D_I,
\qquad \operatorname{Supp}D_I\subset\pi^{-1}(\operatorname{Bs}W).
\tag{9}
$$

This support remains over finitely many points even if resolving the map to $S$ introduces additional exceptional divisors elsewhere.

For any divisor $B$ on $S$, define the integral divisor class

$$
\psi(B)=\pi_*f^*B\in\operatorname{Pic}(X).
\tag{10}
$$

Pushforward respects principal divisors, so this gives a homomorphism on Picard groups. Equation (9) implies $\psi(A)=H$.

## Exact descended intersection

The finite support in (9) gives

$$
\widetilde H\cdot D_I\equiv0
\quad\text{as a numerical one-cycle on }Y.
\tag{11}
$$

In fact, the restriction of the pullback line bundle $\pi^*H$ to every component of $D_I$ is numerically trivial, since that component maps to a point of $X$. Consequently

$$
\widetilde H^2\equiv\widetilde H\cdot f^*A.
\tag{12}
$$

Let $s$ be the degree of $\widetilde H$ on a general fibre of $f$, counting all components if the general fibre is disconnected. Equivalently,

$$
f_*\widetilde H=s[S]
\tag{13}
$$

as a numerical two-cycle. This is an integer and is nonnegative by nefness. Applying the projection formula to (12) gives the exact identity

$$
\boxed{P_0:=f_*(\widetilde H^2)\equiv sA.}
\tag{14}
$$

Moreover, $\widetilde H^2D_I=0$ and (9) give

$$
\boxed{d=sA^2,
\qquad H^2\psi(B)=s(A\cdot B)\text{ for every divisor }B.}
\tag{15}
$$

In particular $s>0$. Thus the descended integral nef class from the earlier reduction is proportional to the hyperplane class for a geometric reason. No Picard-rank-one scalar functional is required.

Let $B$ now be any numerically nonzero integral semiample divisor on $S$. Since $A$ is nef and big, $A\cdot B>0$. A free multiple of $B$ pulls back to a free system on $Y$ and pushes to a system on $X$ with no fixed divisor. Hence $\psi(B)$ is an integral closed-movable class. Equation (15) makes it numerically nonzero. Applying (4) gives

$$
\boxed{A\cdot B\ge A^2
\quad\text{for every semiample integral }B\not\equiv0.}
\tag{16}
$$

Only a multiple of $B$ needs to be free. The minimum is taken over integral classes in the closed movable cone, so no section of $B$ itself is required.

## Residual section exclusion

One further consequence of (3) will handle the zero-adjoint case:

$$
\boxed{B>0\text{ effective},\quad A\cdot B>0
\quad\Longrightarrow\quad h^0(S,A-B)\le1.}
\tag{17}
$$

Here is the surviving-divisor point in this implication. A component $C$ of $B$ has curve image in $T$. On the normalization of $T$, its image has a discrete valuation ring at its generic point. Proper surjectivity of the graph map supplies a divisorial inverse image of that curve. It is not $\pi_0$-exceptional, because all such exceptional primes dominate $T$. Its strict transform contributes positively to $\psi(B)$. Thus $\psi(B)$ is a nonzero effective divisor on $X$.

Sections of $A-B$ pull back, multiply by the fixed section defining $D_I$, and descend to independent sections of $H-\psi(B)$. Equation (3) proves (17). This is precisely the [residual section exclusion](free-selector-finite-vertex-bound.md#residual-finite-projection), now used together with (16).

## Differential inequality

The dominant rational map $g:X\dashrightarrow S$ is defined outside a subset of codimension at least two. On that open set, the determinant of its differential gives a nonzero morphism

$$
g^*K_S\longrightarrow\Omega_X^2.
\tag{18}
$$

The line bundle extending $g^*K_S$ across the omitted subset is

$$
L=\mathcal O_X(\psi(K_S)).
\tag{19}
$$

Since $\Omega_X^2\otimes L^{-1}$ is locally free, the morphism extends across codimension two and remains nonzero. For every ample polarization, the Ricci-flat metric with that Kähler class makes $\Omega_X^2$ polystable of slope zero. In particular, any line subsheaf has nonpositive degree. Applying this to (18), with polarizations $H+\epsilon P$ for a fixed ample $P$ and $\epsilon>0$, and then taking $\epsilon\to0$, gives

$$
H^2\psi(K_S)\le0.
\tag{20}
$$

By (15),

$$
\boxed{A\cdot K_S\le0.}
\tag{21}
$$

This uses semistability, not strict stability at the boundary nef polarization. The Ricci-flat and holonomy input is the one underlying [Beauville's decomposition theorem, introduction and §1](https://math.univ-cotedazur.fr/~beauvill/pubs/jdg.pdf).

## Surface adjunction

Contract every $A$-null $(-1)$-curve on $S$. This process terminates, and $A$ descends to an integral nef big divisor: for the blowdown of a $(-1)$-curve, intersection zero is exactly the condition for a line bundle to descend. The morphism $\rho$ descends as well, since it contracts each such curve. Retain the notation $S,A,f,\psi$ for the resulting smooth rational surface and maps. Equations (8)–(21) remain valid by their same proofs.

We first show

$$
D:=A+K_S\text{ is nef}.
\tag{22}
$$

Otherwise a $K_S$-negative extremal ray has negative intersection with $A+K_S$, since $A$ is nef. The surface contraction classification has three possibilities.

* A birational contraction contracts a $(-1)$-curve $E$. Then $(A+K_S)E=AE-1<0$, so integrality and nefness give $AE=0$, contrary to the preceding contraction step.
* A contraction onto a curve is a ruled-surface contraction. Its fibre class $F$ is integral and semiample, with $K_SF=-2$. Negativity gives $AF\le1$, while bigness and nefness of $A$ give $AF>0$. Thus $AF=1<A^2$, contradicting (16).
* A contraction to a point has $S\cong\mathbf P^2$. Write $A=m\ell$ for the line class. Negativity gives $m\le2$, and (8) gives $m=2$. But the semiample class $\ell$ has $A\ell=2<A^2=4$, again contradicting (16).

This proves (22).

Next $D\not\equiv0$. If $D\equiv0$, numerical equivalence detects line bundles on a smooth rational surface, so $A\sim-K_S$. Any $(-1)$-curve $E$ then has $AE=1$ and

$$
h^0(S,A-E)\ge h^0(S,A)-h^0(E,\mathcal O_E(1))\ge6-2=4,
\tag{23}
$$

contradicting (17). If there is no $(-1)$-curve, the rational surface is minimal, hence is $\mathbf P^2$ or a Hirzebruch surface. In the first case $A=-K_S$ has square nine and line degree three. In the second it has square eight and ruling-fibre degree two. Each gives a semiample integral class of $A$-degree strictly smaller than $A^2$, contradicting (16).

Thus $D$ is nef and numerically nonzero. The base-point-free theorem applies because

$$
D-K_S=A\text{ is nef and big};
\tag{24}
$$

it makes $D$ semiample. One can use [Fujino, *On Kawamata's theorem*, Theorem 2.1](https://www.math.nagoya-u.ac.jp/~fujino/kawamata7.pdf), with the smooth pair $(S,0)$ and $r=1$; its discrepancy condition is automatic here. Equation (16) now gives

$$
A^2+A K_S=A D\ge A^2.
\tag{25}
$$

Together with (21), this proves

$$
\boxed{A K_S=0,
\qquad A D=A^2.}
\tag{26}
$$

Only elementary surface contractions, the base-point-free theorem and the two explicit selector inequalities were used. There is no assumed general decomposition of a nef rational-surface class into cheaper pencils.

## Equality and the étale cover

Put $M=\psi(D)$. It is a nonzero integral closed-movable class, and (15) and (26) give

$$
H^2M=d.
\tag{27}
$$

Equation (4) therefore forces $\operatorname{vol}(M)=d$. There is also equality in the volume inequality for $H+M$: concavity and homogeneity give the lower bound, while the supporting tangent at $H$ gives the upper bound,

$$
2d^{1/3}
\le\operatorname{vol}(H+M)^{1/3}
\le\frac{H^2(H+M)}{d^{2/3}}
=2d^{1/3}.
\tag{28}
$$

Strict log concavity on big movable classes implies that $M$ and $H$ are numerically proportional; see [Lehmann–Xiao, *Positivity functions for curves on algebraic varieties*, Theorem 1.6](https://msp.org/ant/2019/13-6/ant-v13-n6-p01-s.pdf#page=5). Their equal volume makes the proportionality factor one. Since $\psi(A)=H$,

$$
\boxed{\psi(K_S)=\psi(D)-\psi(A)\equiv0.}
\tag{29}
$$

The line bundle $L$ in (19) is consequently numerically trivial. Strictness gives $\operatorname{Pic}^0(X)=0$, so $L$ has finite order. Its associated cyclic étale cover trivializes $L$, and pulling back the nonzero morphism (18) produces a nonzero holomorphic two-form on that cover.

By [Beauville's decomposition theorem](https://math.univ-cotedazur.fr/~beauvill/pubs/jdg.pdf), a further finite étale cover is a product of a torus, irreducible Calabi–Yau factors and irreducible holomorphic symplectic factors. In dimension three, the presence of a nonzero holomorphic two-form leaves just an abelian threefold or a product of a K3 surface and an elliptic curve. Their Hodge sums are respectively

$$
9+9=18,
\qquad 21+21=42.
\tag{30}
$$

Pullback in cohomology under a finite étale cover is injective and preserves Hodge type. Thus the same sum for $X$ is at most $42$, proving (2).

## Scope of the closure

The argument controls the original threefold, rather than merely the surface image or its projection degree. It accepts disconnected general projection fibres and nonnormal $T$. It also allows all six coordinate generators to have zero differential at every finite base point.

For the free birational selector in the Chern range $c_2(X)H\ge2H^3$, the [existing finite-vertex envelope](free-selector-finite-vertex-bound.md#numerical-envelope-without-picard-rank-one) and (2) now cover every finite coordinate base of a genuine rank-six relation. A sufficiently large unbounded-Hodge family in this branch cannot have such a finite base. This changes the remaining incidence alternative: the coordinate base must be positive-dimensional, rather than a finite family of six-generator, zero-Jacobian vertices.

No existence of a rank-six relation, no uniform control of positive-dimensional coordinate bases, and no freeness theorem for the general minimum selector follows from this note. Those remain separate implications in the unrestricted Hodge problem.

## Current extension

The [surface-projection theorem without a base restriction](minimum-selector-surface-projection-bound.md) now proves the same Hodge-sum bound for every six-section surface projection of the actual minimum nef selector. Moving-divisor arguments on the rational surface replace the identity $P_0=sA$ and handle the zero-adjoint case. The remaining rank-six projection branch has three-dimensional image and a positive-dimensional base; the [integral lci theorem](minimum-selector-integral-curve-vertex-bound.md) bounds its volume by $123$ when the entire base is a reduced integral lci curve.
