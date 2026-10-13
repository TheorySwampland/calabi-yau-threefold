# Stable quartic-cover branch

Research date: 2026-10-14. Status: new result, pending independent mathematical review. This note continues the actual $(3,46)$ Schoen branch of [nodal-quintic-host-small-branch.md](nodal-quintic-host-small-branch.md). It closes two new lower-rank branches and distinguishes the two deformation classes of a new flop pair. It does not classify all rank-three models.

## Result

Let $E$ be the general globally generated plane bundle with presentation

\[
0\longrightarrow\mathcal O_{\mathbf P^2}(-1)
\xrightarrow{(y_0,y_1^2,y_2^2)}
\mathcal O\oplus\mathcal O(1)^2
\longrightarrow E\longrightarrow0.
\tag{1}
\]

Thus $\det E=\mathcal O(3)$ and $c_2(E)=4$. Put $N=\operatorname{Bl}_p\mathbf P^3=\mathbf P_{\mathbf P^2_B}(\mathcal O(1)\oplus\mathcal O(2))$, let $H$ be the hyperplane pullback, and write $L=H+B=2H-E_p$. The opposite determinant-incidence model already reached in the preceding note is

\[
C=Z(\mathcal O_N(L)\boxtimes E)
\subset N\times\mathbf P^2_A,
\qquad (h^{1,1},h^{2,1})(C)=(3,46).
\tag{2}
\]

Its projection to $N$ is a 21-node small contraction followed by a finite cover of degree four. Its smoothing is

\[
Z=(2\eta)\cap(2\eta)
\subset\mathbf P_{\mathbf P^2_B}
(\mathcal O^2\oplus\mathcal O(1)\oplus\mathcal O(2)),
\qquad (h^{1,1},h^{2,1})(Z)=(2,66).
\tag{3}
\]

The whole smooth projective deformation class of $Z$ admits no projective small contraction and no projective flop.

The five-node host contraction of $C$ has a smoothing

\[
X=Z(\mathcal O_{\mathbf P^3}(2)\boxtimes E)
\subset\mathbf P^3\times\mathbf P^2_A,
\qquad (h^{1,1},h^{2,1})(X)=(2,50).
\tag{4}
\]

The exact closure of its whole deformation class under arbitrary smooth projective deformation, projective flops, and forward small smoothings is

\[
\boxed{\{\mathcal D(X),\mathcal D(X^+),\mathcal D(W)\}},
\qquad
W=(4,4)\subset\mathbf P(1,1,1,1,2,2),
\tag{5}
\]

where $X^+$ is the 24-curve flop of $X$, and $W$ is a general smooth weighted complete intersection with Hodge pair $(1,73)$. All three deformation classes in (5) are distinct. In particular, equality of the Hodge pair $(2,50)$ does not identify $X$ and $X^+$.

## Quartic elimination

This construction works over either $(M,L)=(N,H+B)$ or $(\mathbf P^3,2H)$. A section of $\mathcal O_M(L)\boxtimes E$ has a unique lift through (1), because the first cohomology of its kernel vanishes. Write the lift as

\[
(s_0,\ s_{10}y_0+s_{11}y_1+s_{12}y_2,\
s_{20}y_0+s_{21}y_1+s_{22}y_2),
\qquad s_0,s_{ij}\in H^0(M,L).
\tag{6}
\]

On its zero scheme the lift is $t(y_0,y_1^2,y_2^2)$, for a section $t$ of $L-A$. The functions $w_1=ty_1$ and $w_2=ty_2$ are therefore sections of $L$, and $s_0=ty_0$. They satisfy

\[
\begin{aligned}
w_1^2&=s_{10}s_0+s_{11}w_1+s_{12}w_2,\\
w_2^2&=s_{20}s_0+s_{21}w_1+s_{22}w_2.
\end{aligned}
\tag{7}
\]

These equations define a finite flat cover of degree four of $M$: the highest-degree fiber terms are $w_1^2,w_2^2$, which have no common projective zero at infinity. The incidence map to (7) is an isomorphism wherever $(s_0,w_1,w_2)\ne0$, with inverse $[y_0:y_1:y_2]=[s_0:w_1:w_2]$.

Let $T=(s_0=0)\subset M$. Over the divisor $D_0=\{s_0=w_1=w_2=0\}\simeq T$, the incidence is the kernel construction for

\[
\begin{pmatrix}s_{10}&s_{11}&s_{12}\\s_{20}&s_{21}&s_{22}\end{pmatrix}
:\mathcal O_T^3\longrightarrow L|_T^{\oplus2}.
\tag{8}
\]

The rank-zero locus is empty and the rank-one locus consists of

\[
\int_T\bigl(c_1(L^{\oplus2})^2-c_2(L^{\oplus2})\bigr)
=3\int_M L^3
\tag{9}
\]

reduced points. Global generation and general coefficients give transversality to these rank strata. The inverse-image divisor $D=(t=0)$ is $\operatorname{Bl}_{3L^3}T$. Locally at a rank-one point the kernel incidence is the blowup of the maximal ideal of a smooth surface point. Its exceptional curve has normal bundle $\mathcal O(-1)^2$ in the Calabi–Yau threefold: its normal line inside $D$ is $\mathcal O(-1)$, and the other normal line is $K_D$ restricted to that curve, also $\mathcal O(-1)$. The extension splits. Equivalently, eliminating the nonzero row in (8) gives the ordinary-node small-resolution chart. Thus (7) has exactly $3L^3$ ordinary nodes, and no other singularity, since the source is smooth and the map is otherwise an isomorphism.

Every exceptional curve has degree one against $A$ and degree zero against divisors from $M$. Their numerical rank is one. For $N$, $L^3=7$ gives 21 nodes; for $\mathbf P^3$, $(2H)^3=8$ gives 24 nodes. This is an actual compact quartic-cover construction, not a Galois-cover assertion; no deck involution of order four is used.

## The rank-two bundle endpoint

For $M=N$, compactify (7) in the projective bundle of (3). The two new quotient coordinates have class $\eta$ and the two old coordinates are those of $\mathcal O(1)\oplus\mathcal O(2)$. The equations are sections of $2\eta$. Varying their coefficients gives the full pair of quadric equations.

The center $\mathbf P_B(\mathcal O^2)$ of projection to $N$ is avoided by a general pair: the restrictions there are two constant binary quadratic forms with nonzero resultant. Hence the smooth complete intersection $Z$ has a finite degree-four morphism to $N$. Since the projective-bundle canonical class is $-4\eta$, adjunction gives $K_Z=0$. The 21-node transition from (2) gives

\[
(h^{1,1},h^{2,1})(Z)=(3-1,46+21-1)=(2,66).
\tag{10}
\]

Pullback identifies the real divisor spaces of $Z$ and $N$, and finite pullback preserves and reflects nefness. Therefore

\[
\operatorname{Nef}(Z)=\langle H,B\rangle_{\geq0}.
\tag{11}
\]

The $B$ boundary is a genus-one fibration: its general fiber is the intersection of two quadrics in $\mathbf P^3$. The $H$ boundary is divisorial: it contracts the inverse image of the exceptional plane of $N\to\mathbf P^3$. That inverse image is a smooth intersection of two quadrics in $\mathbf P^4$, hence a quartic del Pezzo surface. Thus there is no small boundary or initial projective flop.

The family (3) is locally complete. Put $V=\mathcal O^2\oplus\mathcal O(1)\oplus\mathcal O(2)$ and $P=\mathbf P_B(V)$. Then

\[
h^0(P,2\eta)=52,\qquad h^0(N_{Z/P})=2(52-2)=100.
\tag{12}
\]

All $H^1$ and $H^2$ of the summands of $\operatorname{End}(V)$ vanish, since their degrees lie between $-2$ and two. The relative Euler sequence gives $H^1(T_P)=0$ and

\[
h^0(T_P)=8+h^0(\operatorname{End}(V))-1=8+27-1=34.
\tag{13}
\]

The twist $T_P(-2\eta)$ is acyclic: in the relative Euler and base-tangent sequences its fiber terms on $\mathbf P^3$ have degrees $-1$ or $-2$. The last tangent-Koszul term is $T_P(-4\eta)=T_P\otimes K_P$, whose cohomology occurs only in degree four by Serre duality and the diagonal Hodge decomposition of $P$. Therefore $H^1(T_P|_Z)=0$, $h^0(T_P|_Z)=34$, and all 100 normal sections are induced by the two ambient equations. The Kodaira–Spencer map is surjective with rank $100-34=66$. Whole-class birational and successor transport from [birational-deformation-transport.md](birational-deformation-transport.md) now promotes (11) to the asserted terminality of the entire deformation class.

## The five-node smoothing

For completeness, the second route from (2) is geometric. Blow down $N\to\mathbf P^3$. A general section of $L=2H-E_p$ is a quadric through $p$, so the image of $C$ is the zero scheme of a section of $\mathcal O_{\mathbf P^3}(2)\boxtimes E$ which vanishes along $\{p\}\times\mathbf P^2_A$.

The first normal derivatives there form a general map $\mathcal O_A^3\to E$. Its rank-one locus has length

\[
c_1(E)^2-c_2(E)=9-4=5,
\tag{14}
\]

and its rank-zero locus is empty. At a rank-two point the image is smooth; at a rank-one point elimination of one normal coordinate leaves the nondegenerate node chart. The exceptional surface is the kernel incidence, which is $\operatorname{Bl}_5\mathbf P^2\to\mathbf P^2$, so precisely five curves are contracted. They have the same numerical class, dual to the missing host divisor. Allowing the missing quadratic coefficient at $p$ smooths to a general (4). This gives $(h^{1,1},h^{2,1})(X)=(2,50)$ and proves actual Schoen reachability of this branch.

## The weighted small transition

For $M=\mathbf P^3$, the variables $w_1,w_2$ in (7) have weight two. Thus its compact target is a $(4,4)$ complete intersection in $\mathbf P(1,1,1,1,2,2)$. Its 24-node small resolution is $X$.

A general pair of weighted quartics avoids the singular weighted line: their restrictions to that line are two binary quadratics without a common zero. Bertini on the remaining smooth locus and adjunction give a smooth projective Calabi–Yau threefold $W$. The connected full smooth coefficient open identifies one deformation class. The conifold formula gives

\[
(h^{1,1},h^{2,1})(W)=(2-1,50+24-1)=(1,73).
\tag{15}
\]

Picard rank one excludes every nontrivial projective small contraction and projective flop, on every smooth deformation of $W$.

## The complete flop graph of the rank-two source

The classes $H,A$ are nef on $X$. The 24 exceptional curves of (7) have degrees $(0,1)$, while a general fiber of $X\to\mathbf P^2_A$ is an intersection of two quadrics in $\mathbf P^3$ and has positive $H$ degree and zero $A$ degree. Since $\rho(X)=2$, these curves prove

\[
\operatorname{Nef}(X)=\langle H,A\rangle_{\geq0}.
\tag{16}
\]

Its only small boundary is $H$.

Here $T=(s_0=0)\subset\mathbf P^3$ is a smooth quadric, and $D=2H-A$ is its blowup at the 24 rank-drop points. Flop all 24 exceptional curves. The strict transform $D^+\subset X^+$ is the regular quadric $T\simeq\mathbf P^1\times\mathbf P^1$, with normal bundle $K_T$. Thus

\[
D^+|_{D^+}=-2H|_{D^+},\qquad
A|_{D^+}=4H|_{D^+}.
\tag{17}
\]

Consequently $J=4H-A=D^++2H$ is nef: it is zero on curves in $D^+$, while outside $D^+$ both its effective-divisor term and its nef term have nonnegative degree. A ruling line in $D^+$ has $(H,J)$ degrees $(1,0)$, and a reverse-flop curve has degrees $(0,1)$. Hence

\[
\operatorname{Nef}(X^+)=\langle H,J\rangle_{\geq0}.
\tag{18}
\]

The $J$ boundary is big and divisorial: $J^3=40$ and it contracts the whole quadric $D^+$. The other boundary is the reverse 24-curve contraction. There is no higher-rank small face at Picard rank two.

Thus crossing a projective small wall stays in the two-model list $X,X^+$. [Kawamata, *Flops connect minimal models*, Theorem 1](https://arxiv.org/abs/0704.1013) exhausts the projective minimal models of a general fixed member. This establishes the complete abstract flop graph, without assuming that the two models are smoothly deformation equivalent.

## Distinct deformation class

The original intersection numbers follow directly from

\[
[X]=c_2(\mathcal O(2)\boxtimes E)=4H^2+6HA+4A^2:
\quad
(H^3,H^2A,HA^2,A^3)=(4,6,4,0).
\tag{19}
\]

The 24-curve flop changes only $A^3$, by $-24$. The two binary cubic forms are therefore

\[
F(h,a)=4h^3+18h^2a+12ha^2,
\qquad
F^+(h,a)=4h^3+18h^2a+12ha^2-24a^3.
\tag{20}
\]

The first has three distinct real projective zeros: $F=2h(2h^2+9ha+6a^2)$ and the quadratic discriminant is 33. The second has just one real projective zero: the discriminant of $F^+(h,1)$ is $-43200$. The number of real projective zeros is invariant under every invertible real linear change of variables. Smooth deformation preserves the integral, and hence real, cup-product form. Thus $\mathcal D(X)\ne\mathcal D(X^+)$. Their Picard rank separates both from $\mathcal D(W)$.

## Full deformation scope

The family (4), allowing the presented bundle to vary as well as its section, fills the full Calabi–Yau deformation space. Here is a direct normal calculation which retains the bundle-deformation directions.

The bundle $E$ is stable: its normalization $E(-2)$ has first Chern class $-1$ and no sections, by (1). Therefore $h^0(\operatorname{End}E)=1$, $H^2(\operatorname{End}E)=0$ by stability and Serre duality, and Riemann–Roch gives

\[
\chi(\operatorname{End}E)=4+c_1(E)^2-4c_2(E)=-3,
\qquad h^1(\operatorname{End}E)=4.
\tag{21}
\]

These four first-order bundle deformations are unobstructed and remain in the open presentation type (1). To see explicitly that varying the presentation supplies them, put $F=\mathcal O\oplus\mathcal O(1)^2$. The presentation gives $H^1(E)=H^1(E(-1))=0$, hence $\operatorname{Ext}^1(F,E)=0$. Applying $\operatorname{Hom}(-,E)$ to (1) shows that $\operatorname{Hom}(\mathcal O(-1),E)$ surjects onto $\operatorname{Ext}^1(E,E)$. Every such map lifts to $F$, since $\operatorname{Ext}^1(\mathcal O(-1),\mathcal O(-1))=0$. Thus variations of the presentation matrix supply all four directions. General presentations are normalized to (1) by base and presentation automorphisms, as in [nodal-quintic-host-small-branch.md](nodal-quintic-host-small-branch.md).

On $P=\mathbf P^3\times\mathbf P^2$, put $\mathcal F=\mathcal O(2)\boxtimes E$. Its normal-Koszul sequence has first term $\mathcal O(-2)\boxtimes E(-3)$, which is acyclic, and middle ideal term $\operatorname{End}E$. Since $h^0(\mathcal F)=10\cdot7=70$, it yields

\[
0\longrightarrow\mathbf C\longrightarrow\mathbf C^{70}
\longrightarrow H^0(N_{X/P})\longrightarrow\mathbf C^4\longrightarrow0,
\qquad h^0(N_{X/P})=73.
\tag{22}
\]

Varying the section supplies the first 69 normal directions and varying $E$ supplies the four quotient directions. The latter assertion follows also from differentiating the defining regular section in a family of bundles; its connecting class in (22) is precisely the bundle Kodaira–Spencer class.

The tangent-Koszul term $T_P\otimes\mathcal F^*$ is acyclic: its two summands have factors $T_{\mathbf P^3}(-2)$ or $\mathcal O_{\mathbf P^3}(-2)$, both acyclic. The last term $T_P\otimes K_P$ has cohomology only in degree four. Thus $H^1(T_P|_X)=0$ and $h^0(T_P|_X)=15+8=23$. The family Kodaira–Spencer map is consequently surjective of rank $73-23=50$.

The simultaneous 24-curve flop is full over the Kuranishi germ of $X^+$, by the flop-germ theorem recorded in [birational-deformation-transport.md](birational-deformation-transport.md). This does not identify the global deformation-class labels, which are in fact different by (20). Apply that note's whole-class transport to the two enumerated models and their full families. Every flop model and every small-smoothing class available after arbitrary smooth projective deformation is detected on a sufficiently general representative. The sole small target has a unique smooth projective smoothing class by [small-smoothing-class.md](small-smoothing-class.md), explicitly realized by $W$. This proves (5), including arbitrary deformation and flop interleavings.

## A partial rank-three chamber

The quartic construction also determines one further chamber, without closing its later graph. On (2), $D=L-A$ is the blowup of $T\in|L|_N$ at 21 points. The surface $T$ is $\operatorname{Bl}_2\mathbf P^2_B$: a general section of $\mathcal O_B(1)\oplus\mathcal O_B(2)$ has two transverse zeros, and its quotient incidence is their blowup. Flop the 21 quartic curves. On the resulting $C_q$, the divisor $D_q$ is the regular del Pezzo surface $T$ of degree seven.

Put $J=2L-A=D_q+L$. Adjunction gives $D_q|_{D_q}=K_T=-L|_T$, so $J|_{D_q}=0$. Since $L$ remains nef and $D_q$ is effective, $J$ is nef both on and off $D_q$. If $l,e_1,e_2$ are the standard surface classes, then

\[
B|_{D_q}=l,\qquad H|_{D_q}=2l-e_1-e_2,
\qquad J|_{D_q}=0.
\tag{23}
\]

The two exceptional surface curves have $(H,B,J)$ degrees $(1,0,0)$, the strict transform of the line through the two points has degrees $(0,1,0)$, and a reverse quartic-flop curve has degrees $(0,0,1)$. Thus

\[
\operatorname{Nef}(C_q)=\langle H,B,J\rangle_{\geq0}.
\tag{24}
\]

Its three small facets contract respectively the 21 reverse-flop curves, the two curves $e_1,e_2$, and the single curve $l-e_1-e_2$. For the last two assertions, a curve outside $D_q$ with $J=0$ would have $L=0$, and hence $H=B=0$; the only curves with those degrees are the reverse-flop curves, on which $J$ is positive. Inside $D_q$, the contractions are exactly the elementary surface contractions indicated in (23). Each contracted surface curve is a $(-1)$-curve, and adjunction again gives threefold normal bundle $\mathcal O(-1)^2$. Thus these are ordinary-node small walls. The one-node wall has an independent exceptional class and cannot be smoothed, by the nodal relation criterion used in [schoen-flop-small-transition.md](schoen-flop-small-transition.md). It remains a valid projective flop wall.

The two-curve and one-curve flops replace the surface $D_q$ by $\mathbf P^2$ and $\mathbf P^1\times\mathbf P^1$, respectively. Their later chamber graphs, and any identification with other reached source models, are left open here. In particular, matching a smoothing Hodge pair would not identify its deformation class.

The remaining rank-three chamber graph of (2) is outside this note. The results above close its reached $(2,66)$ and $(2,50)$ branches without claiming that all exits from the original $(3,46)$ class have now been exhausted.
