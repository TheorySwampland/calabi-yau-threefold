# Anticanonical pentagon completion

Research date: 2026-10-13. The $a=1$ interface of [cremona-pentagon-interface.md](cremona-pentagon-interface.md) occurs, with its surface, boundary, and two ambient normal bundles unchanged, in a complete projective semistable degeneration of strict Calabi–Yau threefolds. The construction uses a cubic pencil in a projective-plane bundle over the degree-five del Pezzo surface and an explicit ordered resolution of its base locus.

This supplies an actual completion outside the fixed-predecessor, jointly disjoint modification class. The third initial horizontal component is another projective-line bundle over the non-toric surface; its membership in the original toric boundary-curve blowup class is not asserted. The general fibre is genus-one fibered over the del Pezzo surface. Neither an unbounded-Hodge family nor a realization of the mapping-torus exterior follows.

The construction and derivation below are new deductions, pending independent review. Ordered boundary-curve corrections of an anticanonical pencil also appear in [Sukjoo Lee, *Semistable degenerations of Calabi–Yau manifolds and mirror P=W conjectures*, Example 4.5](https://www.cambridge.org/core/journals/forum-of-mathematics-sigma/article/semistable-degenerations-of-calabiyau-manifolds-and-mirror-pw-conjectures/9A7E93052B2CB9C09A02C48DACF2620D). The local calculation below proves the version used here directly.

The smooth fibre's invariants are computed in [pentagon-cubic-completion-invariant.md](pentagon-cubic-completion-invariant.md): $\chi=-84$, $(h^{1,1},h^{2,1})=(6,48)$, and the displayed ample polarization has cube $99$ and second Chern pairing $114$.

## Ambient construction

Use the surface and divisor notation from the Cremona interface note:

\[
S=\operatorname{Bl}_{p_1,p_2,p_3,p_4}\mathbb P^2,
\qquad
C=E_1+L_{12}+E_2+L_{23}+L_{14}=-K_S,
\]

\[
H'=2H-E_1-E_3-E_4,
\qquad
A=H-E_2,
\qquad
B=H'.
\tag{1}
\]

The pencil of lines through $p_2$ makes $A$ globally generated. The second plane presentation makes $B$ globally generated. In particular, both are nef, and

\[
A+B=C.
\tag{2}
\]

Use the quotient convention and put

\[
\pi:W=\mathbb P_S(\mathcal O\oplus\mathcal O(A)\oplus\mathcal O(B))\longrightarrow S,
\qquad
\xi=c_1\mathcal O_W(1).
\tag{3}
\]

The projective-bundle canonical formula and (2) give

\[
K_W=-3\xi+\pi^*(K_S+A+B)=-3\xi.
\tag{4}
\]

The tautological bundle is globally generated, so $|-K_W|=|3\xi|$ is basepoint free. Write $x_0,x_A,x_B$ for the tautological coordinate sections, of line bundles $\mathcal O_W(1)$, $\mathcal O_W(1)\otimes\pi^*\mathcal O(-A)$, and $\mathcal O_W(1)\otimes\pi^*\mathcal O(-B)$, respectively. If $s_C$ defines $C$, the section

\[
s_0=x_0x_Ax_B\,\pi^*s_C\in H^0(W,\mathcal O_W(3))
\tag{5}
\]

has reduced SNC zero divisor

\[
D_0=D^{(0)}+D^{(A)}+D^{(B)}+\sum_{j=1}^5T_j.
\tag{6}
\]

Here

\[
\begin{aligned}
D^{(0)}&=\mathbb P_S(\mathcal O(A)\oplus\mathcal O(B)),\\
D^{(A)}&=\mathbb P_S(\mathcal O\oplus\mathcal O(B)),\\
D^{(B)}&=\mathbb P_S(\mathcal O\oplus\mathcal O(A)),\\
T_j&=\pi^{-1}(C_j).
\end{aligned}
\tag{7}
\]

There are eight smooth projective components. The SNC assertion can be checked in a local trivialization of the split bundle: the divisor is the union of the three coordinate lines in each projective plane and the pullback of the SNC pentagon. Each pair consisting of a component and its intersection with the other components is log Calabi–Yau by adjunction.

The five vertical pairs are toric. Indeed the degrees of $A$ on the displayed cyclic boundary are $(0,0,1,0,1)$, and the degrees of $B$ are $(1,1,0,1,0)$. Thus every $T_j$ is isomorphic to $\mathbb P_{\mathbb P^1}(\mathcal O\oplus\mathcal O\oplus\mathcal O(1))$, with its full toric boundary.

## Preserved interface

The two components $D^{(B)}$ and $D^{(A)}$ meet along the quotient-$\mathcal O$ section $S_0\simeq S$. Their normals along it are

\[
N_{S_0/D^{(B)}}=-A=-H+E_2,
\qquad
N_{S_0/D^{(A)}}=-B=-H'.
\tag{8}
\]

These are exactly the $a=1$ pair in the Cremona interface construction, and their sum is $-C$. The third horizontal component $D^{(0)}$ is disjoint from $S_0$; the five vertical components induce exactly the pentagon $C$ on $S_0$.

Choose a general section $s\in H^0(W,\mathcal O_W(3))$, with nonzero coefficient of $x_0^3$, and let $G=(s=0)$. Since $\mathcal O_W(3)|_{S_0}\simeq\mathcal O_S$ and $s|_{S_0}$ is this nonzero constant,

\[
G\cap S_0=\varnothing.
\tag{9}
\]

General basepoint-free Bertini, applied to $W$ and to the finitely many smooth strata of $D_0$, makes $G$ smooth and transverse to every positive-dimensional stratum it meets. It avoids the zero-dimensional strata. This remains true when the linear system contracts a stratum: a general member either misses that stratum or has a smooth transverse zero locus there.

Consider the pencil $s_0=t s$. Every base-locus resolution centre below lies over $G$, so the resolution is an isomorphism on $W\setminus G$, an open neighborhood of the entire $S_0$. Thus (8), its boundary curves, and their neighborhoods are unchanged in the completed model. In particular, the rank-three boundary transport from the Cremona note remains the order-six matrix $T\oplus1$.

## Ordered resolution

The following elementary construction works for any smooth projective fourfold $W$, reduced SNC anticanonical divisor $D_0=\sum_{i=1}^nD_i$, and smooth anticanonical $G$ transverse to every stratum of $D_0$.

Choose an ordering of the $D_i$. Successively blow up

\[
Z_i=G^{(i-1)}\cap D_i^{(i-1)},
\tag{10}
\]

where superscripts denote strict transforms after the earlier operations; omit an empty centre. The centres are smooth codimension-two subvarieties. At each step the strict transform of $G$ remains isomorphic to $G$, because its centre is a Cartier divisor on $G$. The strict transforms of $G$ and the component just processed become disjoint. The remaining divisor and its intersection strata stay SNC and transverse to $G$.

Here is the full local calculation. At a point of $G\cap D_0$, choose local coordinates with

\[
D_0=(x_1\cdots x_r=0),\qquad G=(z=0),\qquad
t=\frac{x_1\cdots x_r}{z}.
\tag{11}
\]

Transversality gives $r\le3$ at such a point. The first blowup is that of $(x_1,z)$. On the chart $x_1=zu$, the pencil is already a morphism,

\[
t=u x_2\cdots x_r.
\tag{12}
\]

On the chart $z=x_1v$, its residual expression is

\[
t=\frac{x_2\cdots x_r}{v}.
\tag{13}
\]

This is the same problem with one fewer boundary variable. Iterating proves that every chart over $t=0$ has the form $t=y_1\cdots y_k$ in smooth coordinates. Outside $G$ the pencil is already of that form, up to a unit. The last residual chart maps to a neighborhood of $t=\infty$ and has no point over $t=0$.

Consequently the resulting smooth projective fourfold $\widetilde W$ has a morphism

\[
f:\widetilde W\longrightarrow\mathbb P^1,
\qquad f^{-1}(0)=\sum_{i=1}^nV_i,
\tag{14}
\]

whose central fibre is reduced SNC and has precisely the original $n$ strict-transform components. The exceptional divisors of (10) are horizontal, rather than additional central-fibre components. After restricting to a sufficiently small disk $\Delta$ around zero, the morphism is a projective semistable degeneration with smooth fibres away from zero.

Every centre is generically contained in exactly one current component. For the strict central boundary, the blowup formula gives

\[
K_{\widetilde W}+\sum_iV_i
\sim\rho^*(K_W+D_0)\sim0.
\tag{15}
\]

Thus all final component pairs satisfy $K_{V_i}+B_i\sim0$. Over $\Delta$, the central fibre is principal, so the total-space canonical bundle is trivial as well. The semistable structure has been constructed explicitly; no separate assertion that normal matching alone implies smoothability is used.

On the threefold components, (10) induces actual sequential curve blowups. A centre hosted by $D_i$ is Cartier in $D_i$ and leaves that component unchanged at that step; it blows up an unprocessed $D_j$ along the smooth curve $G\cap D_i\cap D_j$. The curves may meet earlier exceptional divisors and their images in the original component need not be jointly disjoint. Each such curve lies in one current boundary face, crosses other faces transversely, and avoids their pairwise intersections. Exceptional divisors of the component blowups are excluded from the component boundary. The local coordinate argument proves compatibility at all triple curves and quadruple points simultaneously.

Applying this construction to (6) gives the claimed eight-component completion, with the two faces meeting along $S_0$ modified only away from $S_0$.

## Strict Calabi–Yau fibre

For a smooth member $Y$ of the pencil, adjunction gives $K_Y\simeq\mathcal O_Y$. The projective-bundle projection and rationality of $S$ give

\[
H^i(W,\mathcal O_W)=0\quad(i>0),
\qquad H^0(W,\mathcal O_W)=\mathbb C.
\]

Serre duality on the fourfold and the exact sequence

\[
0\longrightarrow K_W\longrightarrow\mathcal O_W
\longrightarrow\mathcal O_Y\longrightarrow0
\tag{16}
\]

therefore show

\[
H^0(Y,\mathcal O_Y)=\mathbb C,
\qquad H^1(Y,\mathcal O_Y)=H^2(Y,\mathcal O_Y)=0.
\tag{17}
\]

Thus $Y$ is connected and is a strict Calabi–Yau threefold in the input's exact sense. Every blowup in (10) restricts to the blowup of a Cartier divisor on a smooth noncentral pencil member, hence leaves that member isomorphic to $Y$. The semistable model has these same general fibres.

The restriction $\pi|_Y:Y\to S$ has plane cubic fibres. For a general chosen section its generic fibre is smooth: evaluation of the globally generated summands of $\operatorname{Sym}^3(\mathcal O\oplus\mathcal O(A)\oplus\mathcal O(B))$ at any fixed base point supplies every cubic in that projective plane. Thus the example lies in the genus-one-fibered class.

## Global polarization and finite charge

The pullback of an ample divisor on $W$ is generally only nef after resolution. An ample extension can nevertheless be supplied without changing a chosen general-fibre polarization except for a fixed tensor power.

Let $E_i$ denote the total transform of the exceptional divisor from the $i$th nonempty blowup, and choose positive integers $k_i$ such that

\[
R=\mathcal O_{\widetilde W}\left(-\sum_i k_iE_i\right)
\tag{18}
\]

is $\rho$-ample. Such integers exist by induction for a composite of projective blowups, using a sufficiently high power of the earlier relative ample bundle at each step. Let $L$ be any fixed ample integral divisor on $W$. Since each original $D_i$ contains its own centre and no other centre generically, and subsequent centres avoid its processed strict transform,

\[
V_i=\rho^*D_i-E_i.
\tag{19}
\]

For large enough $m$, the line bundle

\[
\begin{aligned}
\mathcal H_m
&=\rho^*\left(mL+\sum_i k_iD_i\right)-\sum_i k_iE_i\\
&=m\rho^*L+\sum_i k_iV_i
\end{aligned}
\tag{20}
\]

is globally ample. Indeed it is the relative ample bundle (18), twisted by the pullback of a fixed divisor and a sufficiently high power of the ample $L$. On any noncentral fibre, all $V_i$ restrict trivially, so

\[
\mathcal H_m|_{Y_t}\simeq(mL)|_{Y_t}.
\tag{21}
\]

This is one line bundle on the complete smooth total space; its restrictions therefore agree automatically on every double stratum, not only on the designated pentagon interface. A fixed further tensor power makes it very ample. All choices can be made once for this finite model.

The charge specialization in [log-chern-degeneration.md](log-chern-degeneration.md) consequently gives the exact identity

\[
\sum_i c_2\bigl(T_{V_i}(-\log B_i)\bigr)\cdot\mathcal H_m|_{V_i}
=m\,c_2(Y)\cdot L|_Y<\infty.
\tag{22}
\]

No equality between this ample charge and the charge of the merely nef pullback $\rho^*L$ is asserted. In particular the construction supplies no pairing-twelve model.

## Scope of the completion

The exact pentagon interface has now been completed, with its finite-order boundary transport intact. This does not contradict the obstruction for extra centres that are jointly disjoint in fixed toric predecessors: the pencil resolves intersecting centres sequentially and also introduces a third non-toric horizontal component.

That third component cannot simply be assumed to be another original two-fibre toric construction. After twisting, its projective-bundle datum is $B-A=H-E_1+E_2-E_3-E_4$. Its degrees on the five internal $(-1)$-curves $(E_3,E_4,L_{13},L_{24},L_{34})$ are $(1,1,-1,1,-1)$. In particular it does not descend through any contraction of two of these internal curves by the same criterion used for the two original components. No stronger classification of its possible toric predecessors is needed or claimed here.

The completed degeneration also supplies no identification of its actual complementary region with the mapping-torus exterior, no growing supported logarithmic cohomology, and no unbounded sequence of smooth-fibre Hodge numbers. Its role is to show that global projectivity, strict Calabi–Yau smoothing, sequential normal repair, and preservation of the nonaligned finite-order pentagon interface are compatible.
