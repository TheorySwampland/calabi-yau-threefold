# Complete-intersection route to a double octic

Research date: 2026-10-14. The new deductions in this note and the linked reachability construction are pending independent review. This proves two explicit projective small transitions, including their morphisms, singularities, and smoothings. Combined with the geometric identification in [schoen-two-block-serre-model.md](schoen-two-block-serre-model.md), they give an actual route from a general Schoen threefold to a smooth double octic, allowing projective flops before the transitions.

## Result

Let $P=\operatorname{Bl}_p\mathbf P^3$, with $H$ the pullback of a hyperplane and $E$ the exceptional divisor. Let $V$ denote a hyperplane class on $\mathbf P^2$. A general complete intersection

\[
\widetilde X\subset P\times\mathbf P^2,
\qquad
[\widetilde X]=(2H-E+V)(2H-E+2V),
\tag{1}
\]

is a smooth strict Calabi–Yau threefold of Hodge pair $(3,56)$. There are projective small transitions

\[
\boxed{
\widetilde X^{3,56}\longrightarrow X_0\rightsquigarrow X^{2,62}
\longrightarrow W\rightsquigarrow Y^{1,149},
}
\tag{2}
\]

where

\[
X=
\left[
\begin{array}{c|cc}
\mathbf P^3&2&2\\
\mathbf P^2&1&2
\end{array}
\right]
\tag{3}
\]

is general and $Y$ is a general double cover of $\mathbf P^3$ branched along an octic surface. The first contraction has seven ordinary double points and relative Picard rank one. The second has 88 ordinary double points and relative Picard rank one. Its exceptional locus consists of 80 lines and eight conics in fibers of the projection $X\to\mathbf P^3$.

The two transitions are independently constructed below. The companion [Serre-model construction](schoen-two-block-serre-model.md) reaches the general smooth deformation class of (1) from a general Schoen threefold by 14 projective flops, followed by a 53-node contraction of relative Picard rank 16 and a projective smoothing. It identifies the actual nearby incidence complete intersection, including its ambient divisor classes. Thus (2) extends that construction, rather than relying on matching Hodge numbers.

## Seven-node contraction

The divisor $2H-E$ is ample on $P$. Hence the two divisors in (1) are ample, and a general complete intersection is smooth by Bertini. Their sum is

\[
4H-2E+3V=-K_{P\times\mathbf P^2},
\]

so adjunction and Lefschetz give the strict Calabi–Yau condition and $\rho(\widetilde X)=3$.

Blow down the first factor. The image $X_0\subset\mathbf P^3\times\mathbf P^2$ is a complete intersection of bidegrees $(2,1)$ and $(2,2)$, both equations vanishing on

\[
R=\{p\}\times\mathbf P^2.
\]

In local normal coordinates $x_1,x_2,x_3$ at $p$, write the equations as

\[
F_i=\sum_{j=1}^3 a_{ij}(u)x_j+O(x^2),\qquad i=1,2,
\]

where the rows of $A=(a_{ij})$ have degrees one and two on $\mathbf P^2$. The coefficients of these first-order terms can be chosen independently. The rank-at-most-one locus of the general map

\[
\mathcal O_{\mathbf P^2}^{\oplus3}\longrightarrow
\mathcal O_{\mathbf P^2}(1)\oplus\mathcal O_{\mathbf P^2}(2)
\]

is transverse and consists of

\[
c_1^2-c_2=(3^2-2)V^2=7V^2
\tag{4}
\]

points, by the Porteous formula. There are no rank-zero points. Away from these seven points, $X_0$ is smooth along $R$. Near a rank-one point, eliminate one normal coordinate using the first equation. Transversality of the rank drop makes the remaining equation have quadratic part

\[
t_1x+t_2y+q(x,y),
\]

where $t_1,t_2$ are coordinates on $R$. This quadratic form is nondegenerate, so the singularity is an ordinary double point. Outside $R$ the ambient blowdown is an isomorphism and the source is smooth. Thus these are all singularities of $X_0$; in particular, $X_0$ is normal.

On the exceptional divisor $E\times\mathbf P^2$, the strict-transform equations are $A(u)w=0$, with $w\in\mathbf P^2$ the normal direction at $p$. The kernel gives one point over every rank-two point and a $\mathbf P^1$ over each rank-one point. Thus $\widetilde X\to X_0$ is a projective small resolution of exactly the seven nodes. Its exceptional curves have $H$- and $V$-degrees zero and $E$-degree $-1$, so they span one numerical ray.

Vary the two defining polynomials in their full bidegree spaces, removing the condition of vanishing on $R$. This is a projective flat complete-intersection smoothing of $X_0$ to a general member (3). Flatness follows locally from the relative complete-intersection construction with constant fiber dimension. The smooth locus of the full coefficient parameter space is connected, so all general smoothings used here lie in the indicated complete-intersection family.

## Double-cover equation

Use coordinates $v$ on $\mathbf P^3$ and $u=(u_0,u_1,u_2)$ on $\mathbf P^2$. The equations of a general $X$ in (3) have the form

\[
a(v)\cdot u=0,
\qquad u^{\mathsf T}Q(v)u=0,
\tag{5}
\]

where the three entries of $a$ are quadrics and $Q$ is a symmetric $3\times3$ matrix of quadrics. The first equation cuts a line in $\mathbf P^2$ whenever $a(v)\ne0$; the second meets that line in two points for general $v$. Hence $X\to\mathbf P^3$ is generically of degree two.

Set

\[
\Delta(v)=-a(v)^{\mathsf T}\operatorname{adj}(Q(v))a(v)
\in H^0(\mathbf P^3,\mathcal O(8)).
\tag{6}
\]

On the chart $a_0\ne0$, eliminate $u_0$ from (5). The discriminant of the resulting binary quadratic, up to a nonzero constant square, is $\Delta/a_0^2$. Thus the degree-two function field is $\mathbf C(\mathbf P^3)(\sqrt\Delta)$.

The global double cover

\[
W=\operatorname{Spec}_{\mathbf P^3}
\left(\mathcal O\oplus\mathcal O(-4)\right),
\qquad z^2=\Delta,
\tag{7}
\]

is finite flat of degree two. The multiplication on the second summand is prescribed by (6). It is projective because it is finite over $\mathbf P^3$, and its dualizing bundle is trivial by the double-cover canonical-bundle formula. The next two sections prove that $W$ is normal with precisely 88 nodes and identify it with the Stein target of $X\to\mathbf P^3$.

## Conic fiber

The common zero locus $A=\{a_0=a_1=a_2=0\}$ consists of eight transverse points. For general $Q$, the matrix $Q(v)$ is nonsingular at every point of $A$. The fiber of (5) at such a point is a smooth plane conic.

Near $v_0\in A$, the functions $a_0,a_1,a_2$ are local coordinates. The quadratic term of $\Delta$ is the nondegenerate quadratic form

\[
-a^{\mathsf T}\operatorname{adj}(Q(v_0))a.
\]

Consequently $z^2=\Delta$ has an ordinary double point at the unique point above $v_0$.

## Line fiber

Away from $A$, let $K$ be the two-dimensional kernel of the linear form $a$. Locally write the restriction of $Q$ to this kernel as

\[
q|_K=As^2+2Bst+Ct^2.
\]

The fiber of $X\to\mathbf P^3$ is positive-dimensional precisely when $A=B=C=0$, in which case it is the whole line $\mathbf P(K)$. The three coefficients vanish transversely for general $Q$. The local double-cover equation is

\[
z^2=B^2-AC,
\]

so each such point gives a node. At points where the coefficient triple is nonzero, the discriminant hypersurface is smooth for general $Q$ by transversality to the smooth locus of the binary-quadratic discriminant. Thus there are no other singularities away from $A$.

Here is a global count of these line fibers which also handles the excluded set $A$. Blow up the eight points:

\[
\sigma:T=\operatorname{Bl}_A\mathbf P^3\longrightarrow\mathbf P^3,
\qquad L=2H-\sum_{i=1}^8E_i.
\]

The quadrics $a_i$ give a surjection $\mathcal O_T^{\oplus3}\to\mathcal O_T(L)$ with rank-two kernel $K$. Therefore

\[
c_1(K^*)=L,\qquad c_2(K^*)=L^2.
\]

The restriction of $Q$ is a section of the globally generated rank-three bundle

\[
\operatorname{Sym}^2K^*\otimes\mathcal O_T(2H).
\]

The matrix-quadratic parameter space generates every fiber of this bundle, so a general section from that space has transverse zero locus. It has no zero on any exceptional $E_i$: such a zero would be a line contained in the nonsingular conic defined by $Q(\sigma(E_i))$.

If $x,y$ are the Chern roots of $K^*$, its top Chern class is

\[
\begin{aligned}
(2x+2H)(x+y+2H)(2y+2H)
&=4(L^2+HL+H^2)(L+2H)\\
&=4(L^3+3HL^2+3H^2L+2H^3).
\end{aligned}
\]

Since $H^3=1$, $H^2L=2$, $HL^2=4$, and $L^3=8-8=0$, the number of zeros is

\[
4(0+12+6+2)=80.
\tag{8}
\]

Together with the eight conic fibers, this proves the claimed 88-node description of $W$. In particular $W$ is a normal Gorenstein terminal threefold.

## Stein factor and smoothing

The Stein factorization of the projective morphism $X\to\mathbf P^3$ has normal finite target with function field $\mathbf C(\mathbf P^3)(\sqrt\Delta)$. By (7) and normality, $W$ is the normalization of $\mathbf P^3$ in precisely this field. It is therefore that Stein target. Consequently

\[
X\longrightarrow W\longrightarrow\mathbf P^3
\]

is an actual projective factorization; its first map is birational and contracts exactly the 80 lines and eight conics already identified. It is a small resolution of all the nodes. In particular, finite flatness of the second map is proved by the explicit algebra (7), without assuming a canonical-bundle formula for an unidentified target.

Lefschetz gives $\operatorname{Pic}(X)=\mathbf ZH\oplus\mathbf ZV$. The exceptional lines have degrees $(H,V)=(0,1)$, and the conics have degrees $(0,2)$. Hence their numerical span has rank one. Although all 88 local singularities are ordinary double points, the eight conics represent twice the class of an exceptional line.

For a general octic $F_8$, the equation

\[
z^2=\Delta+tF_8
\tag{9}
\]

defines a projective flat family: its algebra remains locally free of rank two over $\mathbf P^3\times\mathbf A^1$. Its general branch surface is smooth, so (9) smooths $W$ to a smooth double octic $Y$.

## Hodge calculation and scope

For (3), the intersection and Chern calculations give

\[
[X]=4H^2+6HV+2V^2,
\quad c_2(X)=2H^2+6HV+V^2,
\quad e(X)=-120.
\]

Thus $h^{1,1}(X)=2$ and $h^{2,1}(X)=62$. For a smooth double octic, $h^{1,1}(Y)=1$ and $h^{2,1}(Y)=149$; an explicit primary statement is [Cynk–van Straten, *Calabi–Yau Conifold Expansions*, §3](https://download.uni-mainz.de/mathematik/Algebraische%20Geometrie/DvS-Publikationen/Calabi-Yau%20Conifold%20Expansions.pdf). Its Euler number is also immediate from the branched-cover formula:

\[
e(Y)=2e(\mathbf P^3)-e(R_8)
=8-8(8^2-4\cdot8+6)=-296.
\]

Replacing a node by its small-resolution $\mathbf P^1$ rather than its smoothing adds two to the Euler number. Therefore the seven-node first step gives $e(\widetilde X)=-120+14=-106$ and Hodge pair $(3,56)$; the second step satisfies $-120-(-296)=2\cdot88$. These agree with the direct geometric counts (4) and (8).

## Multisection degree and loss of the fibration

The source (3) is genus-one fibered over $\mathbf P^2$: its general fiber $G$ is the intersection of two quadrics in $\mathbf P^3$. It has $H\cdot G=4$ and $V\cdot G=0$. Since $\operatorname{Pic}(X)=\mathbf ZH\oplus\mathbf ZV$, every multisection has degree divisible by four. A general divisor of class $H$ is an irreducible multisection of degree four. Thus the exact multisection index, and also the minimum multisection degree, is four.

In contrast, the divisor $E\cap\widetilde X$ in (1) maps birationally to $\mathbf P^2$: its fiber is the projectivized kernel of the two independent normal linear terms, and this is one point away from the seven rank-drop points. It defines a rational section, so that fibration has index one. It need not be a regular section: its map to the base has seven exceptional curves. Therefore the seven-node transition in (2) preserves the genus-one fibration while increasing its minimum multisection degree from one to four. This gives a concrete failure of preservation for a proposed bound of three on multisection degree.

The second transition destroys the only genus-one fibration ray on the presented $X$. For $D=hH+vV$, testing the general fiber $G$ gives $h\geq0$, and testing an exceptional line of $X\to W$ gives $v\geq0$. Both generators are nef. Thus

\[
\operatorname{Nef}(X)=\mathbf R_{\geq0}H+\mathbf R_{\geq0}V,
\qquad
D^3=2h^3+18h^2v+12hv^2.
\]

The unique nonzero nef ray of cube zero is $\mathbf R_{>0}V$, with $V^2\not\equiv0$. Its degree is one on each exceptional line and two on each exceptional conic, so it does not descend to $W$.

The final smooth double octic has Picard rank one, so it has no genus-one morphism. The argument in [genus-one-small-transition.md, “Birational nonexistence on the quintic”](genus-one-small-transition.md#birational-nonexistence-on-the-quintic) applies unchanged to any smooth projective Calabi–Yau threefold of Picard rank one, and therefore also excludes rational genus-one fibrations on all projective models birational to $Y$.

## Schoen reachability

Combining (2) with [schoen-two-block-serre-model.md](schoen-two-block-serre-model.md) gives the directed chain

\[
\boxed{
\mathrm{Schoen}^{19,19}
\ \xrightarrow{14\ \mathrm{flops}}\ \mathrm{Schoen}^{+}
\ \longrightarrow Z\ \rightsquigarrow\ \widetilde X^{3,56}
\ \longrightarrow X_0\ \rightsquigarrow\ X^{2,62}
\ \longrightarrow W\ \rightsquigarrow\ Y^{1,149}.
}
\]

The three small contractions have respective node counts $53,7,88$ and relative Picard ranks $16,1,1$. All arrows are projective; all degeneration arrows are actual smoothings. Smooth projective deformation within the complete-intersection class permits the generality assumptions used in the two endpoint contractions.

Therefore the Schoen closure allowing flops and forward small transitions reaches a threefold that is not birationally genus-one fibered. Along this same route, the minimum multisection degree first increases from one to four before the fibration disappears. This closes the reachability gap for the double-octic endpoint; it does not prove reachability of the separate quintic example in [genus-one-small-transition.md](genus-one-small-transition.md), or classify the entire enlarged closure.
