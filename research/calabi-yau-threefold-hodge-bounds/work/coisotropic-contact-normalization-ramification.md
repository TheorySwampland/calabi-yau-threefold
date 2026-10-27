# Coisotropic contact normalization and ramification

Date: 2026-10-27. Status: new bounded branch and sharper remaining contact condition, pending separate mathematical review. A nonnormal contact surface is also Hodge bounded when its normalization is immersive at the generic point of every curve that maps to a curve. More generally, vanishing of the actual source correction defined below suffices. A conductor alone is therefore not the remaining obstruction; a nonzero tangent-line common-zero correction must survive on the source.

## Result

Use the actual nonfibred minimum-selector setting of [the coisotropic spinor image theorem](coisotropic-spinor-image-bound.md#result). Thus $X$ is a smooth strict projective Calabi–Yau threefold, $H$ is its integral nef-big minimum positive closed-movable-volume class, and six independent sections of $H$ define a generically finite rational map onto a three-dimensional coisotropic image

$$
f:X\dashrightarrow Y=\operatorname{Hur}(S)
\subset\operatorname{Gr}(1,\mathbf P^3).
\tag{1}
$$

Here $S\subset\mathbf P^3$ is an integral surface of degree $d\ge2$. Let $\nu:\overline S\to S$ be its normalization. Suppose that, for every prime curve $C\subset\overline S$, the differential of the map $\overline S\to\mathbf P^3$ has rank two at the generic point of $C$. This differential is defined there because a normal surface is smooth in codimension one. Equivalently, on a smooth resolution $\rho:B\to S$ factoring through the normalization, require

$$
\boxed{\operatorname{rank}(d\rho)=2
\text{ at the generic point of every curve }C\subset B
\text{ with }\dim\rho(C)=1.}
\tag{2}
$$

Then

$$
\boxed{h^{1,1}(X)+h^{2,1}(X)\le42.}
\tag{3}
$$

The hypothesis allows a conductor curve, including an ordinary double curve where the normalization separates immersed local branches. It does not allow a divisorial rank drop of the normalization differential over a curve. No assumption is made on the curve or point structure of the six-coordinate base.

There is also a condition on the actual source that is weaker than (2). After contracting the $\rho^*\mathcal O_S(1)$-null $(-1)$-curves on $B$, define the effective correction $R$ by (11) below. Then

$$
\boxed{R=0\quad\Longrightarrow\quad
h^{1,1}(X)+h^{2,1}(X)\le42.}
\tag{4}
$$

Condition (2) implies $R=0$. The proof retains the full canonical class of the smooth normalization resolution and the full source correction. It does not replace $K_B$ by hypersurface adjunction on the singular surface.

## Divisor transfer and contact incidence

Put $V=H^3$. The accepted minimum-selector consequences are

$$
h^0(X,H-E)\le1\quad(E>0\text{ effective}),
\tag{5}
$$

and

$$
M\ne0\text{ integral closed movable}
\quad\Longrightarrow\quad
M\text{ big},\qquad
H^2M\ge V^{2/3}\operatorname{vol}(M)^{1/3}\ge V.
\tag{6}
$$

In particular, no source prime divisor has coordinate image in a projective plane: its three independent linear equations would contradict (5). This is [the plane exclusion](coisotropic-spinor-image-bound.md#no-source-prime-has-plane-coordinate-image).

Let $g:X\dashrightarrow B$ be the lifted rational contact map, and put

$$
h=\rho^*\mathcal O_S(1),\qquad h^2=d.
\tag{7}
$$

The line bundle $h$ is integral, free, nef and big. For a common smooth resolution $\pi:W\to X$ and $a:W\to B$, define

$$
\psi(L)=\pi_*a^*L\in\operatorname{Pic}(X).
\tag{8}
$$

This agrees with extending $g^*L$ from a big open set where $g$ is a morphism. It is independent of the chosen common resolution and is a group homomorphism on divisor classes. If $L$ is effective, then $\psi(L)$ is effective, possibly zero. Pullback of rational functions and pushforward of effective zero divisors inject sections of $L$ into sections of $\psi(L)$.

If $L$ is integral, semiample and numerically nonzero, then $\psi(L)$ is a nonzero integral closed-movable class. A free multiple gives a system on $X$ without a fixed divisor. A sufficiently divisible such multiple has at least two sections, so $\psi(L)$ cannot be numerically trivial: a numerically trivial line bundle with a nonzero section is trivial and has only one section. This is the same divisor transfer used in [the surface-projection theorem](minimum-selector-surface-projection-bound.md#source-exclusion-and-divisor-transfer).

The contact point belongs to the parametrized line, also on the closure of the contact graph. Consequently, a source prime whose contact image is a fixed point $p\in S$ would have coordinate image in the plane of lines through $p$, which is impossible. Two useful consequences are

$$
\boxed{\psi(C)=0\text{ if }C\subset B\text{ is contracted to a point by }\rho,}
\tag{9}
$$

and the absence of a source prime whose image under $g$ is a point of $B$.

## The exact source correction

Use the convention that $\mathbf P(T_B)$ parametrizes tangent lines, with tautological subbundle $\mathcal O(-1)\subset p^*T_B$ and $\zeta=c_1\mathcal O(1)$. Over the open set where $\rho$ is an immersion, a tangent line to $S$ gives a unique tangent direction on $B$. Thus (1) gives a rational lift

$$
\widehat g:X\dashrightarrow\mathbf P(T_B).
\tag{10}
$$

The target is proper, so this lift and $g$ are morphisms on a big open set of $X$. Extend the pullback of $\mathcal O(1)$ to a line bundle $Z$ on $X$.

The differential $d\rho$ applied to the tautological direction gives six Plücker sections of $\mathcal O(\zeta+2p^*h)$ on $\mathbf P(T_B)$. Their pullbacks to $X$ are global sections of $Z+2\psi(h)$. Remove their divisorial common-zero divisor and call it $R$. The remaining rational map is exactly the original six-coordinate map, whose coordinate system has no fixed divisor. Therefore

$$
\boxed{R\ge0,\qquad H=Z+2\psi(h)-R.}
\tag{11}
$$

This definition includes a source prime mapping to a codimension-two base locus of the tangent-line map on $\mathbf P(T_B)$. It is not restricted to divisorial base components already visible on that projective bundle.

The annihilator of the tautological tangent direction is the line subbundle

$$
\mathcal O(p^*K_B-\zeta)\longrightarrow p^*\Omega_B^1.
\tag{12}
$$

Pulling back along (10), then applying the differential of the dominant contact map, gives a generically nonzero morphism to $\Omega_X^1$. Extend across codimension two and use (11). The exact global conclusion is

$$
\boxed{\mathcal O_X\bigl(\psi(K_B+2h)-H-R\bigr)
\hookrightarrow\Omega_X^1.}
\tag{13}
$$

No cancellation of $R$ or of a normalization conductor is implicit in (13).

To locate $R$, take a source prime $E$ with positive coefficient in it. Its contact image cannot be a point, by plane exclusion. If $g(E)$ dominates $B$, the generic differential $d\rho$ is injective and cannot annihilate a nonzero tautological direction. If $g(E)$ is a curve at whose generic point $d\rho$ has rank two, the same conclusion holds. Finally, $\rho(g(E))$ cannot be a point, again by plane exclusion. Thus every component of $R$ lies over a curve $C\subset B$ satisfying

$$
\boxed{\dim\rho(C)=1,\qquad
\operatorname{rank}(d\rho)_{\eta_C}<2.}
\tag{14}
$$

At the generic point of the source component, its lifted tangent direction lies in the kernel of that differential. In particular, (2) implies $R=0$.

## The nef adjoint

Contract all $h$-null $(-1)$-curves on $B$. The line bundle $h$ descends integrally and remains free, nef and big; its morphism to $S$ also descends. Retain the notation $B,\rho,h,g,\psi$. These contractions do not change the generic-point immersion condition for curves mapping to curves. Their exceptional curves have zero transfer by (9).

Set

$$
A=K_B+2h.
\tag{15}
$$

We claim that $A$ is nef. If it were not, the surface cone theorem would give an $A$-negative, $K_B$-negative extremal ray, since $2h$ is nef. The classification of contractions of a smooth surface gives the following possibilities.

* For a birational contraction, its exceptional curve $C$ is a $(-1)$-curve. Then $AC=2hC-1<0$ forces $hC=0$, contrary to the contraction step.
* For a contraction to a curve, a general fibre $F$ is a smooth rational curve with $F^2=0$ and $K_BF=-2$. Since $h$ is nef and big, $hF$ is a positive integer: otherwise the Hodge index theorem would contradict $F^2=0$. Thus $AF=2hF-2\ge0$.
* For a contraction to a point, $B\simeq\mathbf P^2$. Write $h=m\ell$ with $m>0$. Negativity gives $2m-3<0$, hence $m=1$. But then $d=h^2=1$, contrary to $d\ge2$.

This proves

$$
\boxed{A\text{ is nef}.}
\tag{16}
$$

Moreover, $A-K_B=2h$ is nef and big. The base-point-free theorem makes $A$ semiample; one can apply [Fujino, *On Kawamata's theorem*, Theorem 2.1](https://www.math.nagoya-u.ac.jp/~fujino/kawamata7.pdf#page=3) to the smooth pair $(B,0)$ with $r=1$.

## The zero-adjoint case

Suppose $A\equiv0$, so $-K_B\equiv2h$ is nef and big. Pullback of holomorphic one-forms under the dominant rational contact map gives $q(B)=0$. Since $K_Bh=-2h^2<0$, the Kodaira dimension of $B$ is negative. The classification of smooth projective surfaces therefore makes $B$ rational.

Numerical and linear equivalence agree on the Picard group of a smooth rational surface, so

$$
-K_B\sim2h,\qquad K_B^2=4d\ge8.
\tag{17}
$$

For a rational surface $K_B^2\le9$, and $d$ is an integer at least two. Hence $d=2$ and $K_B^2=8$. There is no $(-1)$-curve: its intersection with $-K_B$ would be one, contradicting the even intersection of $2h$ with an integral curve. Thus $B$ is a minimal rational surface. It cannot be $\mathbf P^2$, whose canonical square is nine, and it is a Hirzebruch surface $\mathbf F_e$.

Write its negative section as $C_0$ and its fibre as $F$. Since

$$
-K_{\mathbf F_e}=2C_0+(e+2)F,
\tag{18}
$$

divisibility by two requires $e$ to be even. Nefness of $-K_B$ requires $e\le2$. Therefore the only possibilities are

$$
(B,h)=\bigl(\mathbf F_0,C_0+F\bigr)
\quad\text{or}\quad
\bigl(\mathbf F_2,C_0+2F\bigr).
\tag{19}
$$

In particular, $\mathbf F_1$ is excluded by parity. Both line bundles in (19) have four sections, so the four independent point coordinates give their complete systems. Their images are respectively a smooth quadric and a quadric cone. Both Hurwitz images have the forbidden rank-three quadratic relation established in [the quadric contact calculation](coisotropic-spinor-image-bound.md#the-quadric-contact-case-has-a-forbidden-rank-three-relation). Thus the zero-adjoint case is impossible here.

## Equality when the source correction vanishes

Assume now $R=0$. The preceding argument makes $A$ integral, semiample and numerically nonzero. Hence

$$
M=\psi(A)
\tag{20}
$$

is a nonzero integral closed-movable class. The cotangent bundle of $X$ is slope polystable of slope zero for every ample polarization by the Ricci-flat metric. Apply this to (13), then take the nef limit to $H$. Together with (6), this gives

$$
V\le H^2M\le V.
\tag{21}
$$

The minimum-volume inequality also gives $\operatorname{vol}(M)=V$. Equality in the movable Khovanskii–Teissier inequality now implies

$$
M\equiv H;
\tag{22}
$$

see [Lehmann–Xiao, *Correspondences between convex geometry and complex geometry*, Theorem 7.5](https://epiga.episciences.org/3779/pdf#page=21), or the equality argument in [the existing coisotropic note](coisotropic-spinor-image-bound.md#the-degree-and-equality-alternatives).

The line bundle $M-H$ in (13) is numerically trivial. Since $q(X)=0$, it is torsion. Its cyclic finite étale cover trivializes it and has a nonzero holomorphic one-form. The accepted [Beauville decomposition argument](coisotropic-spinor-image-bound.md#the-degree-and-equality-alternatives) gives a further finite étale cover that is an abelian threefold or a K3 surface times an elliptic curve. Their Hodge sums are respectively $18$ and $42$, and finite étale pullback injects the Hodge spaces of $X$. This proves (4), and (2) then proves (3).

## The remaining ramified contact

The conductor changes $K_B$ from hypersurface adjunction, but the nef adjoint $K_B+2h$ incorporates that change without requiring an estimate for it. The remaining loss in (13) is the actual effective divisor $R$. In general the available inequality is only

$$
H^2\psi(K_B+2h)\le V+H^2R.
\tag{23}
$$

No bound for $R$ follows here. In particular, $H^2R=0$ is not identified with $R=0$, and no numerical equality argument discards an effective divisor of zero $H$-degree.

Apply the argument also to the dual contact description from [Kohn's duality theorem](https://arxiv.org/pdf/1607.05932#page=14). A dual curve is already excluded by the Chow argument. Consequently, a coisotropic image with Hodge sum greater than $42$ requires two nonnormal dual contact surfaces such that, in each description, a nonzero source correction survives over a curve where the normalization differential drops rank. A singular contact curve with immersed normalization branches does not suffice.

The argument does not yet exclude these genuinely ramified normalization cases, cancel their two source corrections, or establish an absolute source deficit bound.
