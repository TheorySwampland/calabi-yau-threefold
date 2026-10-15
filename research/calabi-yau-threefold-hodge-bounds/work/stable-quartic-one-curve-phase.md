# One-curve phase of the stable quartic branch

Research date: 2026-10-16. Status: new deductions, pending independent mathematical review. This note continues the partial rank-three chamber in [stable-quartic-cover-closure.md](stable-quartic-cover-closure.md). It closes the branch obtained by its single-curve flop: the resulting model has just one small wall, returning to the preceding model, and has no small-smoothing successor.

## Starting chamber

Retain the notation of the accepted quartic construction. On the opposite determinant model $C$ with Hodge pair $(3,46)$, let $H$ be the hyperplane pullback from $\mathbf P^3$, let $B$ be the plane class on the base of $N=\operatorname{Bl}_p\mathbf P^3$, and let $A$ be the plane class carrying the stable rank-two bundle. Put $L=H+B$.

After flopping the 21 curves of the quartic-cover contraction, the resulting model $C_q$ has

\[
D=L-A\simeq dP_7=\operatorname{Bl}_{p_1,p_2}\mathbf P^2,
\qquad J=2L-A=D+L,
\qquad \operatorname{Nef}(C_q)=\langle H,B,J\rangle_{\geq0}.
\tag{1}
\]

On $D$, use the standard classes $l,e_1,e_2$. The restrictions are

\[
H|_D=2l-e_1-e_2,\qquad B|_D=l,\qquad J|_D=0.
\tag{2}
\]

The facet $\langle H,J\rangle$ contracts the single curve

\[
c=l-e_1-e_2,
\qquad (H,B,J)\cdot c=(0,1,0),
\qquad A\cdot c=2.
\tag{3}
\]

It is a $(-1,-1)$ curve, and its target has one ordinary double point. The accepted nodal relation criterion makes this contraction nonsmoothable. Its projective flop nevertheless exists. Denote the flopped threefold by $R$ and transport the divisor classes using the codimension-one identification.

## The second surface

The divisor

\[
P=H-B
\tag{4}
\]

on $C$ is the exceptional-plane section of the host. As proved in [stable-bundle-section-phase.md](stable-bundle-section-phase.md), it is the blowup of $\mathbf P^2_A$ at five points. Its map to $\mathbf P^2_B$ is finite for general coefficients: a positive-dimensional zero scheme of a section of the stable bundle would contain a line, and the corresponding locus of sections has projective dimension at most three inside $\mathbf P H^0(E)=\mathbf P^6$, so a general projective two-plane of sections avoids it. Thus $B|_P=-K_P$ is ample and $P$ is a degree-four del Pezzo surface.

The 21 quartic-flop curves do not meet $P$. In the quartic description their images are the rank-one points of a general $2\times3$ matrix on $T\in|L|_N$; none lies on the curve $T\cap E_p$, since that would impose a codimension-two rank condition on a fixed curve. Therefore the same smooth surface $P\simeq dP_4$ occurs on $C_q$.

The two surfaces on $C_q$ meet precisely along the curve being flopped. Indeed, (2) gives

\[
P|_D=(H-B)|_D=l-e_1-e_2=c.
\tag{5}
\]

On $P\simeq\operatorname{Bl}_{5}\mathbf P^2_A$, write $a,f_1,\ldots,f_5$ for the plane and exceptional classes. Then

\[
A|_P=a,\qquad B|_P=3a-\sum_i f_i,
\qquad D|_P=B-A=2a-\sum_i f_i.
\tag{6}
\]

Thus $c$ is also the unique $(-1)$ conic through the five points on $P$. The intersection in (5) is reduced, and the two smooth surfaces meet transversely along it.

## Two disjoint divisors after the flop

The local geometry gives more than the blowdown of $c$ on $D$. The normal directions of $c$ inside $D$ and $P$ are the two summands of

\[
N_{c/C_q}=\mathcal O(-1)\oplus\mathcal O(-1).
\]

In the blowup of $C_q$ along $c$, the exceptional divisor is $\mathbf P^1\times\mathbf P^1$. The strict transforms of $D$ and $P$ meet it in two disjoint constant sections. The opposite contraction sends these sections to distinct points on the flopped curve $c^+$. Consequently their transforms satisfy

\[
\boxed{D'\simeq\mathbf P^1\times\mathbf P^1,
\qquad P'\simeq dP_5,
\qquad D'\cap P'=\varnothing.}
\tag{7}
\]

The curve $c^+$ meets each surface transversely once. Adjunction identifies their normal bundles in $R$ with their canonical bundles.

The classes $H,J$ remain nef because they descend to the common one-node contraction. Define

\[
K=D'+2H=3H+B-A=J+H-B.
\tag{8}
\]

On $D'$, the restrictions are

\[
H|_{D'}=B|_{D'}=\mathcal O(1,1),\qquad
A|_{D'}=\mathcal O(4,4),\qquad
J|_{D'}=K|_{D'}=0.
\tag{9}
\]

Thus $K$ is zero on $D'$. On any irreducible curve outside $D'$, it has nonnegative degree because $D'$ is effective and $H$ is nef. Hence $K$ is nef. It is big as well, since it is the sum of the big divisor $2H$ and an effective divisor.

The second surface supplies the missing nef inequality. Since $H|_{P'}=0$ and $D'$ is disjoint from $P'$, the identities $P'=H-B$ and $D'=H+B-A$ give

\[
B|_{P'}=A|_{P'}=-K_{P'},\qquad
J|_{P'}=-K_{P'},\qquad K|_{P'}=0.
\tag{10}
\]

In particular $J|_{P'}$ is ample.

## Exact cone and wall

The following actual curve classes are dual to the three nef generators:

| Curve on $R$ | $H$ | $J$ | $K$ |
| --- | --- | --- | --- |
| A ruling of $D'\simeq\mathbf P^1\times\mathbf P^1$ | 1 | 0 | 0 |
| A $(-1)$ curve of $P'\simeq dP_5$ | 0 | 1 | 0 |
| The reverse-flop curve $c^+$ | 0 | 0 | 1 |

These classes prove the reverse inclusion to nefness. Therefore

\[
\boxed{\operatorname{Nef}(R)=\langle H,J,K\rangle_{\mathbf R_{\geq0}}.}
\tag{11}
\]

The generators form an integral basis whenever $H,B,A$ do: the transformation in (8) has determinant $-1$. For reference their cubes are

\[
H^3=4,\qquad J^3=35,\qquad K^3=40.
\tag{12}
\]

For $J$, compute on $C_q$ using $J=D+L$, $D\simeq dP_7$, and $L^3=28$ on the threefold; the subsequent flop leaves this cube unchanged because $J\cdot c=0$. For $K$, use $D'^3=8$, $D'^2H=-4$, $D'H^2=2$, and $H^3=4$ in $(D'+2H)^3$.

The three facets have different geometric types:

| Facet | Exceptional locus | Type |
| --- | --- | --- |
| $\langle H,J\rangle$ | $c^+$ | One-node small contraction, returning to $C_q$ by its flop |
| $\langle H,K\rangle$ | $P'$ | Divisorial contraction |
| $\langle J,K\rangle$ | $D'$ | Divisorial contraction |

For the last row, a curve outside $D'$ with $J=K=0$ would satisfy $D'\cdot\gamma=H\cdot\gamma=0$, hence $H=J=0$. The only curves of the common one-node morphism have this property, and $K\cdot c^+=1$. Thus that facet contracts precisely $D'$. For the middle row use the identity

\[
K=P'+J.
\tag{13}
\]

The same effectivity argument shows that a curve outside $P'$ with $H=K=0$ would have $J=0$, again contradicting the degree of $c^+$.

No lower-dimensional nef face gives another small contraction. The edge $H$ already contracts $P'$, the edge $J$ already contracts $D'$, and the edge $K$ contracts both. All three edges are big by (12); their contractions have divisorial exceptional loci.

More generally, every nonzero nef class on this specific model is big. Indeed, write such a class as $uH+vJ+wK$ with $u,v,w\geq0$ and at least one coefficient positive. Mixed intersections of nef classes are nonnegative, so (12) gives

\[
(uH+vJ+wK)^3\geq4u^3+35v^3+40w^3>0.
\tag{13a}
\]

Consequently $R$ has no surjective morphism to a positive-dimensional base of dimension less than three: the pullback of an ample class on such a base would be a nonzero nef class with cube zero. In particular this model has no genus-one, K3, or abelian fibration. Birational models with fibrations still exist, and no absence-of-fibration assertion is made for the whole smooth deformation class.

The 21 reverse-quartic curves are still present, but they do not create another small wall. They avoid $c$ and retain $(H,B,J)=(0,0,1)$, so on $R$ their degrees are

\[
(H,J,K)=(0,1,1).
\tag{14}
\]

They lie in the interior of the Mori face generated by a curve in $P'$ and $c^+$. Any contraction containing them therefore also contracts $P'$. This explains geometrically why the quartic wall is no longer a small facet in this phase.

## Phase and deformation scope

The only projective small flop from a sufficiently general $R$ returns to $C_q$. Its unique small target has one independent exceptional class and is not smoothable. Thus this branch adds no small-smoothing deformation class and is a leaf in the graph of abstract models attached to $C_q$.

The facet types also prevent identifying $R$ with $C_q$ or the earlier host-section phase as an abstract variety: their nef cones have respectively three small facets and two small facets, whereas (11) has one. This does not establish or deny smooth deformation equivalence of those rank-three models.

Full local completeness is inherited from the accepted $(3,46)$ coefficient family by the determinant flop, the 21-curve quartic flop, and this single-curve flop, using the full-germ flop input recorded in [birational-deformation-transport.md](birational-deformation-transport.md). The accepted small-successor transport therefore extends the absence of a direct small-smoothing successor to the entire smooth projective deformation class of $R$.

Allowing a preliminary flop returns to $C_q$, with its other two exits still available. The two-curve phase from $C_q$ and the rest of the original rank-three graph are separate calculations. No claim of terminality under arbitrary flop interleavings, and no full closure of the $(3,46)$ source, is made here.
