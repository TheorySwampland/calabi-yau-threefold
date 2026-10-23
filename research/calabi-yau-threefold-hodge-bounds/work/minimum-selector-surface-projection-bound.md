# Surface projection of a minimum-volume selector

Date: 2026-10-23. Status: new deduction, pending separate mathematical review. The finite-base restriction in the [surface-projection bound](minimum-selector-finite-surface-projection.md) can be removed. The replacement is an adjunction argument using moving divisors on the rational surface. It avoids both the finite-base identity $P_0=sA$ and the requirement that every target curve have a divisor surviving on the source.

## Result

Let $X$ be a smooth strict projective Calabi–Yau threefold with no fibred smooth flop model. Let $H$ be an integral nef divisor attaining the minimum positive integral closed-movable volume, and set

$$
d=H^3>0.
\tag{1}
$$

If a six-dimensional subspace $W\subset H^0(X,H)$ defines a rational map with surface image, then

$$
\boxed{h^{1,1}(X)+h^{2,1}(X)\le42.}
\tag{2}
$$

There is no restriction on the coordinate base scheme. In particular, it may have nonreduced curve components, singular or disconnected support, embedded points, or additional isolated points. Global generation of $H$, birationality of its complete map, a quadratic relation on $W$, and an inequality involving $c_2(X)H$ are unnecessary for (2).

For a genuine rank-six relation in the remaining free high-Chern selector branch, the only positive-dimensional coordinate bases still requiring a new bound are consequently those with three-dimensional projection image. The separate [integral curve-vertex theorem](minimum-selector-integral-curve-vertex-bound.md) bounds that branch when the entire coordinate base is a reduced integral local complete intersection.

## Source exclusion and divisor transfer

Two accepted consequences of the actual minimum are

$$
h^0(X,H-E)\le1
\quad\text{for every nonzero effective divisor }E,
\tag{3}
$$

and

$$
M\ne0\text{ integral closed movable}
\quad\Longrightarrow\quad
M\text{ big},\qquad
H^2M\ge d^{2/3}\operatorname{vol}(M)^{1/3}\ge d.
\tag{4}
$$

These are the [divisor-section exclusion](free-minimum-reduced-vertex-bound.md#divisor-section-exclusion) and the [mixed-intersection minimum inequality](minimum-volume-birationality.md#a-mixed-intersection-bound-from-the-actual-minimum). The nonfibred assumption supplies bigness of every nonzero rational closed-movable class.

Equation (3) first removes a possible divisorial coordinate base. Any fixed prime divisor of $W$ would leave at least six sections of $H-E$, a contradiction. Thus the coordinate base has codimension at least two.

Let $T\subset\mathbf P^5$ be the image, let $\rho:S\to T$ be a smooth projective resolution factoring through the normalization, and choose a smooth common resolution

$$
\pi:Y\longrightarrow X,
\qquad f:Y\longrightarrow S.
\tag{5}
$$

Write

$$
A=\rho^*\mathcal O_T(1),
\qquad \widetilde H=\pi^*H,
\qquad f^*A=\widetilde H-D_I.
\tag{6}
$$

The divisor $D_I$ is effective and $\pi$-exceptional, because there was no fixed divisor on $X$. The target polarization is integral, free, nef and big, and nondegeneracy gives

$$
h^0(S,A)\ge6,
\qquad A^2=\deg T\ge4.
\tag{7}
$$

For a divisor class $B$ on $S$, put

$$
\psi(B)=\pi_*f^*B\in\operatorname{Pic}(X).
\tag{8}
$$

Pushforward of principal divisors shows that this is a group homomorphism. Equation (6) gives

$$
\boxed{\psi(A)=H.}
\tag{9}
$$

We will use three elementary properties of this transfer.

* If $B$ is effective, then $\psi(B)$ is effective, possibly zero.
* Pullback and divisorial pushforward inject $H^0(S,B)$ into $H^0(X,\psi(B))$. For each section, the pushforward of its effective zero divisor is effective; the inclusion of function fields preserves linear independence.
* If $B$ is integral and semiample with $B\not\equiv0$, then $\psi(B)$ is a nonzero integral closed-movable class. A free multiple of $B$ pushes to a system with no fixed divisor. It has at least two independent sections, so its pushforward cannot be numerically zero: a numerically trivial line bundle with a nonzero section is trivial, and then has only one section.

In particular,

$$
\boxed{H^2\psi(B)\ge d
\quad\text{for every integral semiample }B\not\equiv0.}
\tag{10}
$$

For any effective $B$, the second property applied to $A-B$ also gives

$$
h^0(X,H-\psi(B))\ge h^0(S,A-B).
\tag{11}
$$

Unlike the finite-base proof, we do not infer that $\psi(B)\ne0$ merely from $AB>0$. A target curve can be covered only by divisors exceptional over a coordinate base curve. Instead, all later uses of (11) take $B$ from a nonconstant moving system, where nonvanishing follows from the third property.

## Rationality with a curve base

Some component of $D_I$ dominates $S$. Otherwise a general complete fibre of $f$ is disjoint from $D_I$, and (6) makes $\widetilde H$ have degree zero on each of its curve components. Components through general points of $Y$ project to curves covering an open subset of $X$ and have $H$-degree zero.

This contradicts bigness and nefness of $H$. Indeed, write $H\equiv P+G$ with $P$ ample rational and $G$ effective rational. A member of a covering curve family is not contained in $\operatorname{Supp}G$, so its $H$-degree is strictly positive. This argument permits disconnected general fibres and does not require a chosen ample model of $H$.

Choose $\pi$ as a composition of blowups along smooth centres. Each $\pi$-exceptional prime is birational to a projective plane or a ruled surface: at its first appearance it is the projectivized normal bundle of a point or a curve. A component of $D_I$ dominating $S$ therefore maps generically finitely from a uniruled surface to $S$. Hence $S$ is uniruled.

Pullback under $f$ injects holomorphic one-forms on $S$ into those on $Y$, while $q(Y)=q(X)=0$. Thus $q(S)=0$, and the smooth uniruled surface $S$ is rational.

The new point is that an exceptional divisor over a curve can supply rationality just as an exceptional divisor over a point did. It need not map finitely to $T$, and no assertion about the images of the other exceptional divisors is needed.

## Differential inequality

The dominant rational map $g:X\dashrightarrow S$ is defined outside a subset of codimension at least two. The determinant of its differential gives a nonzero morphism there, and reflexive extension gives a nonzero regular morphism on $X$,

$$
L:=\mathcal O_X(\psi(K_S))\longrightarrow\Omega_X^2.
\tag{12}
$$

For every ample polarization, a Ricci-flat metric makes $\Omega_X^2$ polystable of degree zero. Its line subsheaf in (12) has nonpositive degree. Apply this with $H+\epsilon P$ for a fixed ample $P$ and positive rational $\epsilon$, then let $\epsilon\to0$. The result is

$$
\boxed{H^2\psi(K_S)\le0.}
\tag{13}
$$

This is the same semistability argument as in the [finite-base differential step](minimum-selector-finite-surface-projection.md#differential-inequality); it is unaffected by the dimension or multiplicity of the coordinate base.

## Adjoint nefness from moving divisors

Contract all $A$-null $(-1)$-curves on $S$. The line bundle $A$ descends integrally and remains free, nef and big. The morphism to $T$ also descends, because it contracts every such curve. Retain the notation $S,A,f,\psi$. All preceding assertions apply to this new smooth rational surface by the same proofs.

Set

$$
D=A+K_S.
\tag{14}
$$

Suppose $D$ is not nef. Since $A$ is nef, there is a $K_S$-negative extremal ray with negative $D$-intersection. The classification of smooth surface contractions gives three cases.

* For a birational contraction, its exceptional $(-1)$-curve $E$ has $DE=AE-1<0$. Thus $AE=0$, contrary to the contraction step.
* For a contraction to a curve, $S$ is a Hirzebruch surface $\mathbf F_e$, with ruling fibre $F$ and negative section $C_0$. Since $KF=-2$, negativity and bigness give $AF=1$. Write $A=C_0+bF$. Nefness gives $b\ge e\ge0$, and $A^2=2b-e\ge4$ gives $b\ge2$. Therefore

    $$
    A-2F\sim C_0+(b-2)F\ge0.
    \tag{15}
    $$

    The class $\psi(F)$ is nonzero integral movable. Pushing (15) down gives $H\ge2\psi(F)$ in the effective order, and hence

    $$
    d=\operatorname{vol}(H)\ge8\operatorname{vol}(\psi(F))\ge8d,
    \tag{16}
    $$

    a contradiction.
* For a contraction to a point, $S\cong\mathbf P^2$. Writing $A=m\ell$, negativity gives $m\le2$, while $h^0(A)\ge6$ gives $m=2$. Thus $H=2\psi(\ell)$, and the same volume contradiction applies.

It follows that $D$ is nef. The ruling argument replaces the finite proof's comparison $AF<A^2$: the actual moving divisor decomposition is available even when the descended intersection functional is no longer proportional to $A$.

## The zero-adjoint case

We also have $D\not\equiv0$. Otherwise rationality gives $A\sim-K_S$, since numerical equivalence detects line bundles on a smooth rational surface.

If $S\cong\mathbf P^2$, then $A=3\ell$, so $H=3\psi(\ell)$ contradicts minimum volume.

Every other smooth rational surface admits a morphism to $\mathbf P^1$ with smooth general fibre $F\cong\mathbf P^1$. To see this, choose a sequence of $(-1)$-curve contractions to a minimal rational surface. If that surface is Hirzebruch, compose with its ruling. If it is $\mathbf P^2$ and at least one blowup occurred, the sequence factors through the first blowup $\mathbf F_1\to\mathbf P^2$, which also has a ruling.

For this fibre class,

$$
F^2=0,
\qquad AF=-K_SF=2.
\tag{17}
$$

Restriction to a smooth general fibre therefore gives

$$
h^0(S,A-F)\ge h^0(S,A)-h^0(F,\mathcal O_{\mathbf P^1}(2))\ge6-3=3.
\tag{18}
$$

But $\psi(F)$ is a nonzero effective movable divisor, so (11) and (18) contradict (3). This proves $D\not\equiv0$.

This argument uses a moving fibre rather than a $(-1)$-curve. It therefore remains valid when every individual negative target curve is covered only by source-exceptional divisors, the obstruction to transferring the finite-base residual exclusion.

## Equality and the Hodge bound

The divisor $D$ is now integral, nef and numerically nonzero. Since

$$
D-K_S=A\text{ is nef and big},
\tag{19}
$$

the base-point-free theorem makes $D$ semiample. For example, apply [Fujino, *On Kawamata's theorem*, Theorem 2.1](https://www.math.nagoya-u.ac.jp/~fujino/kawamata7.pdf) to the smooth pair $(S,0)$ with $r=1$.

Put $M=\psi(D)$. Equation (10), together with (9) and (13), gives

$$
d\le H^2M=d+H^2\psi(K_S)\le d.
\tag{20}
$$

Thus $H^2M=d$, and (4) forces $\operatorname{vol}(M)=d$. Concavity and the supporting tangent of $\operatorname{vol}^{1/3}$ at $H$ then give

$$
2d^{1/3}\le\operatorname{vol}(H+M)^{1/3}
\le\frac{H^2(H+M)}{d^{2/3}}=2d^{1/3}.
\tag{21}
$$

By strict log concavity on big movable classes, $M$ is numerically proportional to $H$; see [Lehmann–Xiao, *Positivity functions for curves on algebraic varieties*, Theorem 1.6](https://msp.org/ant/2019/13-6/ant-v13-n6-p01-s.pdf#page=5). Their equal volume gives $M\equiv H$, and hence

$$
\boxed{\psi(K_S)=\psi(D)-\psi(A)\equiv0.}
\tag{22}
$$

Since $q(X)=0$, the numerically trivial line bundle $L$ in (12) is torsion. Its cyclic étale cover trivializes it, so the pullback of (12) gives a nonzero holomorphic two-form. [Beauville's decomposition theorem](https://math.univ-cotedazur.fr/~beauvill/pubs/jdg.pdf) supplies a further finite étale cover which, in dimension three with such a form, is either an abelian threefold or a K3 surface times an elliptic curve.

The respective pairs $(h^{1,1},h^{2,1})$ are $(9,9)$ and $(21,21)$. Finite étale pullback injects each Hodge space of $X$ into that of the cover, proving (2).

## The curve correction and the remaining branch

For comparison with the finite-base calculation, assume additionally that $H$ is free, as in the remaining high-Chern selector branch. Let $s$ be the integral degree of $\widetilde H$ on a general $f$-fibre. Intersecting (6) with $\widetilde H$ and pushing forward gives

$$
\boxed{P_0:=f_*(\widetilde H^2)=sA+R,
\qquad R:=f_*(\widetilde H D_I)\text{ effective}.}
\tag{23}
$$

A general member of $|H|$ meets the curve centres properly and misses the point centres, so it supplies the stated effective representative of $R$. Its contributions are weighted by the $H$-degrees of the base curves. Projection formula also gives

$$
d=P_0A=sA^2+RA.
\tag{24}
$$

Thus the old identity $P_0=sA$ generally does acquire a curve term. Neither its degree nor its intersection with $K_S$ is bounded by (23) alone. The proof above bypasses this correction: adjoint nefness comes from moving-divisor decompositions, and its numerical use takes place directly on $X$ through $H^2\psi(K_S)$.

No surface projection can therefore remain in an unbounded-Hodge family of the selected class. When a rank-six relation exists, the unresolved positive-dimensional-base branch has a generically finite three-dimensional projection. The new result does not bound the defect of a nonreduced curve base in that branch, nor prove that a relation can be selected with a finite or integral local-complete-intersection coordinate base.
