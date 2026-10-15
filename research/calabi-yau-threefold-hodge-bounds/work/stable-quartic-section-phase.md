# Stable quartic section phase

Research date: 2026-10-16. Status: new result, pending independent mathematical review. This note continues only the two-curve wall of the final rank-three chamber in [stable-quartic-cover-closure.md](stable-quartic-cover-closure.md). It determines the resulting section phase and its complete nef cone. The earlier accepted branch and its closed lower-rank exits are unchanged.

## Result

Retain the general $(3,46)$ Calabi–Yau threefold $C_q$ and its divisor notation from the preceding note. Thus $N=\operatorname{Bl}_p\mathbf P^3$, $B$ is pulled back from the plane base of $N$, $H$ is pulled back from $\mathbf P^3$, and

\[
L=H+B,\qquad D=L-A,\qquad J=2L-A=D+H+B.
\tag{1}
\]

On $C_q$, the divisor $D$ is $T=\operatorname{Bl}_2\mathbf P^2_B$. Its restrictions are

\[
B|_T=l,\qquad H|_T=2l-e_1-e_2,\qquad J|_T=0.
\tag{2}
\]

The facet $\langle B,J\rangle$ contracts the two disjoint $(-1,-1)$ curves $e_1,e_2$. Flop them, and call the resulting smooth projective threefold $R$. Then $D\subset R$ is a regular section $\mathbf P^2_B$ of an elliptic fibration $\pi:R\to\mathbf P^2_B$. Put

\[
\zeta=D+3B=J-H+2B.
\tag{3}
\]

The exact nef cone and the complete list of its small faces are

\[
\boxed{\operatorname{Nef}(R)=\langle B,J,\zeta\rangle_{\geq0}}.
\tag{4}
\]

| Nef facet | Contraction | Flop or smoothing |
| --- | --- | --- |
| $\langle B,J\rangle$ | The two reverse-flop curves, two ordinary nodes | Flop to $C_q$; smoothing class $\mathcal D(U)$, with Hodge pair $(2,47)$ |
| $\langle B,\zeta\rangle$ | The small Weierstrass morphism | Actual self-flop of the abstract $R$; smoothing to the known plane Weierstrass class $(2,272)$ |
| $\langle J,\zeta\rangle$ | Contracts the section plane $D$ | Divisorial |

The Weierstrass self-flop acts on the marked divisor lattice by

\[
B\longmapsto B,\qquad \zeta\longmapsto\zeta,
\qquad J\longmapsto10\zeta-J.
\tag{5}
\]

The class $\mathcal D(U)$ is different from the previously reached $(2,47)$ complete intersection in $V_5\times\mathbf P^2$. Its remaining nef cone and small-transition closure are not determined here. The reverse edge to $C_q$ also remains part of the larger, unfinished rank-three graph; (4) is a complete statement about this phase, not a closure claim for that graph.

## Fiber control

The point needing proof is that $\pi$ has no reducible fiber over the generic point of any base curve. This can be checked before the flops, on

\[
C=Z(\mathcal O_N(L)\boxtimes E)\subset N\times\mathbf P^2_A,
\qquad
0\longrightarrow\mathcal O_A(-1)
\xrightarrow{(x_0,x_1^2,x_2^2)}
\mathcal O_A\oplus\mathcal O_A(1)^2
\longrightarrow E\longrightarrow0.
\tag{6}
\]

Here $h^0(E)=7$. Over a fixed point of the plane $B$, a section defining $C$ restricts to a general pair $u,v\in H^0(E)$ on $\mathbf P^1\times\mathbf P^2_A$. Evaluation from the global coefficient space onto this 14-dimensional pair space is surjective: $\mathcal O_B(1)\oplus\mathcal O_B(2)$ is globally generated, and $L$ restricts to $\mathcal O_{\mathbf P^1}(1)$.

The fiber incidence projects to the plane cubic

\[
F=\det\bigl[(x_0,x_1^2,x_2^2),u,v\bigr]=0.
\tag{7}
\]

Where the pair has rank one this projection is an isomorphism; over a rank-zero point its fiber is $\mathbf P^1$. We establish three bounds in pair space.

First, having a rank-zero point has codimension at least two. For each fixed point of $\mathbf P^2_A$, the conditions $u=v=0$ impose four independent linear equations, because $E$ is globally generated. Varying that point introduces two parameters.

Rank zero along an entire curve has codimension at least eight. Indeed, a section with nonzero constant component can be normalized to $(1,a,b)$, with $a,b$ linear. Its zero scheme is given by

\[
x_1^2=x_0a,\qquad x_2^2=x_0b.
\tag{8}
\]

It avoids the line $\ell=(x_0=0)$, so it cannot contain a projective curve. If both constant components vanish, write the pair as $(0,a,b),(0,c,d)$. Away from $\ell$, a common zero curve forces all four linear forms to be multiples of one linear form. For $\ell$ itself to be a common zero curve, the identities $\bar a x_2^2-\bar b x_1^2=\bar c x_2^2-\bar d x_1^2=0$ force all four forms to be multiples of $x_0$, giving the same description. The locus of four proportional linear forms has dimension at most $4+3-1=6$, inside the 14-dimensional pair space.

Second, the locus where $F$ is reducible or nonreduced has codimension at least two. The locus where both constant components vanish already has codimension two. On its complement, a change of basis of the pair gives

\[
u=(1,a,b),\quad v=(0,c,d),\qquad
F=cx_2^2-dx_1^2+x_0(ad-bc),
\tag{9}
\]

with four arbitrary linear forms. The omitted normalization parameters are smooth free factors and do not affect codimension. Dependent $c,d$ form a codimension-two locus. For independent $c,d$, set $p=(c=d=0)$.

If $p\notin\ell$, then $\bar c,\bar d$ are independent on $\ell$. The linear map

\[
(\bar c,\bar d)\longmapsto\bar c x_2^2-\bar d x_1^2
\tag{10}
\]

is an isomorphism from four coefficients to binary cubics. For a fixed $F$, its restriction to $\ell$ therefore determines $\bar c,\bar d$. Choosing $p\in(F=0)\setminus\ell$ then determines $c,d$ uniquely. The residual equation for $a,b$ is solvable precisely because the residual quadratic vanishes at $p$; its solutions form an affine line, since the kernel of $(a,b)\mapsto ad-bc$ is one-dimensional. Consequently the determinant map in this open set has fibers of dimension two. Nonintegral ternary cubics have codimension two in the ten-dimensional affine cubic space: the largest locus is the product of a line and a conic, of dimension $3+6-1=8$. Its inverse image therefore has codimension at least two.

If $p\in\ell$, the condition $\det(\bar c,\bar d)=0$ is an irreducible divisor in the independent-pair locus. Nonintegrality is a proper closed condition there: the choice $c=x_0,d=x_1,a=b=0$ gives the integral cubic $x_0x_2^2-x_1^3$. Thus the nonintegral locus again has codimension at least two in the full pair space.

Third, $F\equiv0$ has codimension at least three. On the normalized open set (9), equation (10) first forces $c,d$ to be multiples of $x_0$. The remaining coefficients of $x_1^2,x_2^2$ then force $c=d=0$, which imposes six conditions. On the locus where both constant components vanish, $F=x_0(ad-bc)$, and its identical vanishing is a proper closed condition on an already codimension-two locus. These alternatives prove the bound.

If $F\ne0$ and the rank-zero locus is finite, the incidence fiber is purely one-dimensional. Its nonintegrality is contained in the union of the two codimension-two loci just estimated. A surface fiber requires either $F\equiv0$ or a rank-zero curve; their codimensions are at least three and eight. Since evaluation is surjective over every point of the two-dimensional base, the standard incidence dimension estimate now gives, for general global coefficients:

* No fiber of $C\to B$ has dimension two.
* The fiber is geometrically integral over the generic point of every base curve; all possible nonintegral fibers lie over finitely many points.
* The general fiber is a smooth plane cubic.

The source and base are smooth, so equidimensionality implies flatness. Generic connectedness and the normality of $B$ give connected fibers by Stein factorization. The 21 quartic flops and the two subsequent surface flops are all over finitely many points of $B$. They preserve the fibers over the generic points of base curves. They also cannot create a surface fiber: such a surface would be a divisor, whose strict transform before the flops would already be a surface fiber. Thus $R\to B$ is flat with connected genus-one fibers and with no reducible or nonreduced fiber in codimension one.

## Section and Weierstrass morphism

The two flopped curves are the exceptional curves of $D_q\simeq\operatorname{Bl}_2B\to B$. The strict transform $D\subset R$ is therefore a regular section isomorphic to $B$. Adjunction gives

\[
D|_D=K_D=-3B|_D,\qquad J|_D=0.
\tag{11}
\]

The classes $B,J$ remain nef because they descend to the common two-node target. The class $\zeta=D+3B$ is nef: it is zero on curves in $D$, and outside $D$ both the effective divisor $D$ and the nef divisor $3B$ have nonnegative degree.

The relative linear series $|3D|$ defines the Weierstrass morphism

\[
f:R\longrightarrow W\longrightarrow B.
\tag{12}
\]

For the existence and contraction description, use [Cattaneo, *On elliptic Calabi–Yau threefolds in $\mathbf P^2$-bundles*, Proposition 2.4 and Remark 2.5](https://arxiv.org/abs/1307.7997): the morphism contracts exactly the fiber components not meeting the section. The fiber control above implies that its exceptional locus is a finite union of curves. Hence $f$ is projective and small.

The normal bundle of the section identifies the fundamental line bundle with $\mathcal O_B(3)$. Thus $W$ has the usual short Weierstrass equation with coefficients

\[
f_{12}\in H^0(B,\mathcal O(12)),\qquad
g_{18}\in H^0(B,\mathcal O(18)).
\tag{13}
\]

Cattaneo's Remark 2.7 gives $K_W=0$. Its small resolution by the smooth $R$ is crepant, so $W$ is Gorenstein terminal: any divisor exceptional over $W$ is also exceptional over a smooth model and has positive discrepancy. In particular its singularities are isolated. No ordinary-node count is asserted for (12).

The map $f$ is nontrivial. Otherwise $R$ would itself be a smooth standard Weierstrass model, hence would lie in the connected smooth open of the full coefficient family (13). That family has Picard rank two, whereas $\rho(R)=3$. The full smooth family and its Hodge pair $(2,272)$ were established in [weierstrass-plane-terminal.md](weierstrass-plane-terminal.md). Varying (13) therefore gives an actual small smoothing of $W$ to that known class.

Every curve contracted by $f$ has $B=\zeta=0$. Its $J$ degree is strictly positive: a curve with $B=J=0$ is one of the two reverse-flop curves, on which $\zeta=1$. Since $\rho(R)=3$, the Weierstrass exceptional curves span a single numerical ray.

## Nef cone and face

There are three curve tests in the coordinates $(B,J,\zeta)$:

\[
\begin{array}{c|ccc}
 & B & J & \zeta\\ \hline
\text{line in }D & 1 & 0 & 0\\
\text{Weierstrass exceptional curve} & 0 & >0 & 0\\
\text{reverse two-curve flop} & 0 & 0 & 1
\end{array}
\tag{14}
\]

The three divisor classes are independent and nef. The tests (14) give the reverse inclusion in (4), proving the exact cone. The facet $\langle B,J\rangle$ is precisely the reverse two-node contraction. A class in the relative interior of $\langle B,\zeta\rangle$ contracts precisely the Weierstrass ray, and therefore defines (12) up to the ample polarization of its image.

The remaining facet contracts the whole plane $D$, because both $J$ and $\zeta$ restrict trivially to it. It is big: $J^3=35$ and $\zeta^3=9$. It is consequently divisorial. The edges $J$ and $\zeta$ still contract $D$, while $B$ gives the elliptic fibration and is not big. Thus there is no further small face of any rank. In particular the two small rays cannot be contracted together by a big divisor: their common supporting face is the nonbig ray $B$.

## Actual inversion flop

The Weierstrass involution $(x,y)\mapsto(x,-y)$ induces a birational self-map $\iota$ of $R$, which is an isomorphism in codimension one. It fixes $B$, the section $D$, and $\zeta$. It is regular near the section.

The degree of $J$ on the generic elliptic fiber is five. For any line bundle of degree $d$ on an elliptic curve with origin $O$, its tensor product with its inverse-involution pullback is $\mathcal O(2dO)$. Hence

\[
\iota^*J+J-10D
\tag{15}
\]

is a vertical divisor class. There are no reducible fibers over base curves, and the section excludes multiple fibers there. Consequently every vertical divisor class is pulled back from $B$, so (15) equals $cB$. Restricting to $D$ and using (11) gives $c=30$. This proves (5).

The transform $10\zeta-J$ is negative on every Weierstrass exceptional curve. Since $f$ has relative Picard number one, $\iota$ is its flop followed by the involution of the target. Thus the flop exists as an actual projective model and returns the same abstract $R$. This conclusion does not require a nodal description of $W$ and does not identify $\mathcal D(R)$ with the deformation class of $C_q$.

## The new two-node smoothing class

The two exceptional curves in the common target have the same nonzero numerical class. Their relation $[e_1]-[e_2]=0$ has both coefficients nonzero, so the nodal relation criterion supplies a smoothing. The target's smoothing class is unique by [small-smoothing-class.md](small-smoothing-class.md). Its Hodge pair is

\[
(h^{1,1},h^{2,1})(U)=(3-1,46+2-1)=(2,47).
\tag{16}
\]

It is essential to retain this as a separate class label. We compute its cubic form using the divisors $J,B$, which descend to the nodal target and span its real divisor space. On the original model $C$, for $p=hH+bB$ one has

\[
(p+aA)^3=4p^3+9a\,p^2L+3a^2pL^2,
\qquad
H^3=H^2B=HB^2=1,\quad B^3=0
\tag{17}
\]

in the intersection ring of $N$. The 21-curve quartic flop subtracts $21a^3$. Substituting $J=2L-A$ gives

\[
(J^3,J^2B,JB^2,B^3)=(35,15,5,0).
\tag{18}
\]

These intersections do not change at the two-curve flop or its smoothing, since both $J$ and $B$ have degree zero on the two contracted curves. The cubic of $U$ is therefore

\[
F_U(j,b)=35j^3+45j^2b+15jb^2
=5j(7j^2+9jb+3b^2).
\tag{19}
\]

Its quadratic factor has discriminant $-3$, so it has exactly one real projective zero. In contrast, the previously reached complete intersection

\[
X=(H+B)\cap(H+2B)\subset V_5\times\mathbf P^2
\tag{20}
\]

has cubic $F_X(h,b)=5h(2h^2+9hb+3b^2)$, whose quadratic discriminant is $57$. It has three distinct real projective zeros. The known class and its own closure were established in [quintic-del-pezzo-ci-small-closure.md](quintic-del-pezzo-ci-small-closure.md). The number of real projective zeros is invariant under every invertible real change of divisor basis, and smooth deformation preserves the cup-product form. Therefore

\[
\boxed{\mathcal D(U)\ne\mathcal D(X)}.
\tag{21}
\]

This argument does not require $J,B$ to be a primitive integral basis: they span the real divisor space, which already suffices to obstruct equivalence.

The nef cone of $U$ is a concrete remaining gap. On $R$, the $J$ boundary collapses the section plane, but the plane's image is non-Cartier at the two-node target: its strict transform has nonzero degree on the reverse-flop curves. Its persistence in a smoothing has not been proved. Thus the boundary status of $J$ need not follow from the old plane, and neither the old orthant nor an actual additional wall can be asserted for $U$.

## Deformation scope

The accepted source family in [nodal-quintic-host-small-branch.md](nodal-quintic-host-small-branch.md) is locally complete. The successive determinant, quartic, and two-curve flops transport the full Kuranishi germ, by the flop-germ result recorded in [birational-deformation-transport.md](birational-deformation-transport.md). The generality used in the fiber argument is therefore generality in a full local deformation family, not merely in an unexplained special subfamily.

This provides a complete general section phase, its two small facets, an actual self-flop, and two actual smoothing classes. It does not identify the deformation classes on opposite sides of a flop, nor supply the unfinished outgoing graph after the reverse passage to $C_q$ or after smoothing to $U$. Whole-class closure cannot be inferred until those exits are handled.

## Bounded contribution of the base

The section mechanism has a useful conditional extension. Let $R_T\to T$ be a flat elliptic Calabi–Yau threefold over a smooth del Pezzo surface, with regular section $D_T$, no reducible fiber in codimension one, and

\[
\rho(R_T)=\rho(T)+2.
\tag{22}
\]

Assume a nef divisor $J_T$ restricts trivially to $D_T$ and has positive fiber degree $d$. Then

\[
\zeta_T=D_T-\pi^*K_T
\tag{23}
\]

is nef by the same effective-divisor argument. Whenever the Weierstrass contraction is nontrivial and small, its fiber inversion satisfies

\[
\iota^*J_T=2d\zeta_T-J_T.
\tag{24}
\]

The proof is exactly the generic-fiber identity and vertical-divisor argument of (15). If, in addition, there is a reverse-flop curve annihilated by $J_T$ and by all base divisors but positive against $\zeta_T$, then base curves in the section, this reverse curve, and a Weierstrass exceptional curve give

\[
\operatorname{Nef}(R_T)
=\pi^*\operatorname{Nef}(T)
+\mathbf R_{\geq0}J_T+\mathbf R_{\geq0}\zeta_T.
\tag{25}
\]

This statement is conditional; it does not classify the additional surface walls when $\rho(T)>1$. Since a smooth del Pezzo surface has $\rho(T)\leq9$, hypothesis (22) bounds the rank in this mechanism by eleven. It controls the base contribution and the two displayed relative directions. It does not prove that arbitrary starting Calabi–Yau threefolds have only those two directions, nor bound additional Mordell–Weil or reducible-fiber contributions.

In the present plane case the starting rank is three, and every displayed small smoothing drops it by one. The 23 preceding flops preserve that rank. Although the two small rays in (4) span a two-dimensional space, their common nef support is the elliptic-fibration ray and is not big. This explicitly prevents their simultaneous contraction by a higher-rank small morphism in this phase. It supplies a bounded local mechanism, but does not settle the global problem of cumulative nodal span along routes with growing starting Picard rank.
