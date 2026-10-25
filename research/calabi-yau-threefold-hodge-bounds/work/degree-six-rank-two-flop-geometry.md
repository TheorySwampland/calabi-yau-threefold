# Degree-six rank-two conic geometry

Date: 2026-10-25. Status: new geometric reduction and smoothing construction, pending separate mathematical review. For a smooth rational conic exceptional divisor of degree six and relative Picard rank two, one rational ratio determines the entire projective relative flop graph. The balanced ratio forces a primitive two-node transition and an actual smoothing of the original conic target, with unchanged Hodge sum. An unbalanced ratio gives independent external curves that cannot be contracted together by any projective small morphism. This note does not assert that an unbalanced conic target is nonsmoothable by every other mechanism.

## Setup and balance

Let

$$
g:X\longrightarrow Z
\tag{1}
$$

be a projective crepant birational morphism from a smooth strict projective Calabi–Yau threefold. Assume that its entire exceptional locus is one smooth rational divisor $E$, that its image is $C\simeq\mathbf P^1$, and that $g$ is the blowup of the reduced curve $C$ in a target with canonical hypersurface singularities. Suppose

$$
E^3=6,\qquad \rho(X/Z)=2,
\tag{2}
$$

and that $E\to C$ is a conic bundle with two simple reducible fibres

$$
A_1+B_1=F=A_2+B_2,
\tag{3}
$$

where $F$ also denotes the numerical class of a general fibre. All curve classes below are ambient numerical classes. In particular their relations hold in $N_1(X)$, not merely in the numerical space of the surface.

After exchanging the two fibres and exchanging components within either fibre, there are a class $v\ne0$ and a uniquely determined rational number $t\in[0,1]$ such that

$$
\boxed{
A_1=\frac F2+v,\quad B_1=\frac F2-v,
\qquad
A_2=\frac F2+tv,\quad B_2=\frac F2-tv.
}
\tag{4}
$$

Call $t=1$ the balanced case. Equivalently, after one choice of component in each fibre,

$$
A_1=A_2,\qquad B_1=B_2
\tag{5}
$$

as ambient numerical classes. This is stronger than the assumption that all four classes have rank two.

The conclusions are as follows.

| Ratio | Projective flop chambers over $Z$ | End divisor | Small wall from the original model |
| --- | ---: | --- | --- |
| $t=1$ | $3$ | Smooth degree-eight scroll | Two disjoint nodes on each of two rays |
| $0<t<1$ | $5$ | Smooth degree-eight scroll | One node on each of two rays |
| $t=0$ | $3$ | Smooth degree-seven conic surface | One node on each of two rays |

In the balanced case, the two-node contraction gives an actual projective smoothing $Z\rightsquigarrow T$ satisfying

$$
\boxed{
\Delta(h^{1,1},h^{2,1})=(-1,+1),\qquad \Delta S=0.
}
\tag{6}
$$

Thus a relative-rank-two conic contraction need not lose two units of Picard rank under smoothing. This construction loses exactly one.

## Derivation of the relative cone

Each component in (3) is a $(-1)$-curve on $E$. Adjunction and $N_{E/X}=K_E$ give

$$
E A_i=E B_i=-1,\qquad EF=-2,
\qquad N_{A_i/X}\simeq N_{B_i/X}\simeq\mathcal O(-1)^{\oplus2}.
\tag{7}
$$

The normal bundle assertion follows from the normal sequence, whose two line-bundle terms both have degree $-1$ and whose extension splits. These are the local conic components in the [conic-blowup calculation](rational-conic-one-fibre-local-model.md#tangent-direct-image).

Every curve contracted by $g$ lies in a conic fibre. Consequently

$$
\overline{\operatorname{NE}}(X/Z)
=\operatorname{cone}(A_1,B_1,A_2,B_2).
\tag{8}
$$

The classes $A_i-F/2$ lie in the one-dimensional kernel of the nonzero functional $E\cdot-$ on the two-dimensional relative curve space. At least one is nonzero. Ordering their magnitudes and choosing their signs gives (4). Rationality follows from the integral curve classes. Formula (4) then gives

$$
\overline{\operatorname{NE}}(X/Z)=\operatorname{cone}(A_1,B_1),
\qquad F=A_1+B_1\in\operatorname{int}\overline{\operatorname{NE}}(X/Z).
\tag{9}
$$

Both extremal rays have actual projective contractions over $Z$. One may use the contraction theorem for $(X,\epsilon E)$: it is klt for small positive $\epsilon$, and $-E$ is relatively ample because $g$ is the blowup. A boundary ray in (9) contains no general fibre and contracts only the indicated isolated components. Its contraction is small, with ordinary nodes by (7).

For $t=1$, the $A_1$-ray contains $A_1,A_2$, and the other ray contains $B_1,B_2$. For $t<1$, each ray contains exactly one component, $A_1$ or $B_1$. This already proves the forced primitive two-node contraction in the balanced case.

## The component flop and the complete graph

Flop a component $A_i$ when its ray is small and extremal. Its effect on the surface is the blowdown of that $(-1)$-curve, so the new exceptional surface is smooth and its cube increases by one. The new external curve has class $-A_i$. The image of its former mate $B_i$ on the surface is a smooth fibre of class $F$. The other singular fibre is unchanged. A general fibre chosen away from the two special values is unchanged throughout and fixes the marking of $F$.

These facts also follow from the ordinary flop blowup diagram; the cubic correction is the case $EA_i=-1$ of [Wilson's formula](primitive-type-iii-cube-flop-invariance.md#why-a-favorable-local-flop-does-not-provide-the-smoothing).

Suppose first that $0<t<1$. Flopping $A_1$ gives a degree-seven surface and an external curve $C_1=-A_1$. The full new relative cone is

$$
\operatorname{cone}(-A_1,A_2).
\tag{10}
$$

Indeed its possible generators are $-A_1,F,A_2,B_2$, and (4) gives

$$
\begin{aligned}
F&=\frac{2t}{1-t}(-A_1)+\frac{2}{1-t}A_2,\\
B_2&=\frac{2t}{1-t}(-A_1)+\frac{1+t}{1-t}A_2.
\end{aligned}
\tag{11}
$$

Both coefficients in each expression are positive. Thus the only small walls are the inverse flop of $C_1$ and the flop of $A_2$. The general fibre remains interior, so this intermediate degree-seven divisor is not primitively contractible over $Z$.

Flopping $A_2$ gives a smooth degree-eight scroll $E''$ and two external curves

$$
C_1=-A_1,\qquad C_2=-A_2.
$$

Their classes satisfy

$$
\boxed{
C_1=\frac{1-t}{2t}F+\frac1t C_2,
\qquad
\overline{\operatorname{NE}}(X''/Z)=\operatorname{cone}(F,C_2).
}
\tag{12}
$$

The $F$-ray is divisorial and contracts the scroll; the only small wall is the inverse flop of $C_2$. Hence this is an endpoint of the relative flop graph. The symmetric chain starting with $B_1$, then $B_2$, gives the other endpoint. There are exactly five marked chambers, in a chain with successive exceptional-surface degrees

$$
8\;--\;7\;--\;6\;--\;7\;--\;8.
\tag{13}
$$

If $t=1$, a projective extremal flop must flop $A_1,A_2$ together, or $B_1,B_2$ together. Each produces a degree-eight scroll, with two equal external curve classes on one ray and $F$ on the other ray. Only the inverse two-curve flop is small. The graph has exactly three marked chambers, of degrees $8,6,8$.

If $t=0$, flopping $A_1$ gives relative cone $\operatorname{cone}(F,-A_1)$. The remaining components satisfy $A_2=B_2=F/2$, so they lie on the divisorial ruling ray. Neither can be flopped separately by a projective small contraction. The only small wall is the inverse flop of $-A_1$. The symmetric $B_1$ flop gives the other endpoint, yielding exactly three chambers of degrees $7,6,7$.

This list is complete because on each displayed model the exceptional locus over $Z$ consists precisely of the transformed surface and the newly external curves. Its contracted curves are the remaining fibre components, general fibres and those external curves, which are exactly the generators used above. A relative rank-two face is the whole cone and contains the covering class $F$, so it cannot define a small contraction. Thus there is no additional nonprimitive small flop bypassing a listed wall.

## Why independent external nodes do not give a small face

For $0<t<1$, the curves $C_1,C_2$ in (12) are numerically independent. More strongly, the relation in (12) obstructs any projective small morphism contracting them both, whether or not that morphism is specified in advance to lie over $Z$.

Indeed the pullback $L$ of an ample divisor from such a target would be nef and would satisfy $LC_1=LC_2=0$. Equation (12) forces $LF=0$. The morphism would then contract the whole ruling of $E''$, so it would be divisorial, contrary to smallness. It cannot even contract $C_1$ alone by a small morphism, because nonnegativity in (12) forces $LF=LC_2=0$.

Choosing other components to flop cannot make the two external classes proportional unless $t=1$: their original $E$-degrees are all $-1$, so proportional chosen components must be equal, and (4) makes equality across the two fibres equivalent to the balanced case. Some other choices are local analytic flops but are not projective in the relative geometry under consideration. In the $t=0$ case, a hypothetical second component flop would produce an effective external class $-F/2$ while the general effective fibre $F$ remains, directly contradicting the existence of an ample divisor.

Thus relative rank two alone does not force the two-node face. The balance condition (5) is the precise additional relation. Whether actual smoothability of an unbalanced original conic target is possible is a deformation question beyond this cone calculation.

## Balanced smoothing of the entire conic target

Assume $t=1$, and contract the $A_1,A_2$ ray on the original model:

$$
X\xrightarrow{p}W\xrightarrow{h}Z.
\tag{14}
$$

The contraction is primitive and small, and $W$ has exactly two ordinary double points. The relation $[A_1]-[A_2]=0$ holds in rational homology: on a strict Calabi–Yau threefold, $H^2$ consists of divisor classes, so numerical curve equality is rational homological equality. The [global node relation criterion](mixed-cdv-node-period-obstruction.md) therefore gives an actual projective smoothing $W\rightsquigarrow T$.

It remains to show that this is also a smoothing of the original conic target $Z$. This is not automatic from the existence of a smooth partial target.

Choose an ample Cartier divisor $B$ on $Z$, and use the auxiliary polarization

$$
D=g^*B=p^*h^*B.
\tag{15}
$$

Its full-ring morphism is exactly $g$, and its sole null prime is $E$. The two contracted curves have $EA_i=-1$. The [small-transition null-prime theorem](small-transition-null-prime-decrease.md), applied to $D$, therefore removes that sole null prime. A sufficiently general smooth fibre $T$ carries a nef-big $D_t$ whose full-ring morphism

$$
g_t:T\longrightarrow Z_t
\tag{16}
$$

is small. The relative full section ring gives a flat projective family with central fibre $Z$: positive graded pieces are locally free by the carried-polarization vanishing and base-change argument. This use of $D$ counts only the exceptional prime of $g$, even when a different carried polarization has other null primes.

The central target $Z$ is a local complete intersection. The lci property is open in this flat proper family, so after shrinking every nearby $Z_t$ is lci and its virtual Euler number is constant. The [conic-blowup virtual Chern calculation](nonprimitive-conic-smoothing-hodge-cost.md#the-euler-calculation-does-not-require-primitivity) gives

$$
e(X)-e_{\mathrm{vir}}(Z)=28-4E^3=4.
\tag{17}
$$

The two-node transition has $e(X)-e(T)=4$. Hence

$$
e(T)=e_{\mathrm{vir}}(Z)=e_{\mathrm{vir}}(Z_t).
\tag{18}
$$

If (16) were nontrivial, its target would have isolated terminal Gorenstein cDV singularities, since it is a small crepant image of the smooth $T$. The isolated-lci Milnor-class formula gives

$$
e_{\mathrm{vir}}(Z_t)=e_{\mathrm{top}}(Z_t)-\sum_z\mu_z,
\qquad
e(T)=e_{\mathrm{top}}(Z_t)+\sum_z n_z.
$$

The first identity is the dimension-three specialization of [Schürmann, *A generalized Verdier-type Riemann–Roch theorem*, equation (30), pp. 18–19](https://arxiv.org/pdf/math/0202175#page=19); it applies to a regular embedding of a projective lci variety into a smooth ambient variety and needs no global smoothing. The second follows by replacing each point with its exceptional rational-curve tree, of Euler characteristic $1+n_z$. Subtracting yields

$$
e(T)-e_{\mathrm{vir}}(Z_t)
=\sum_{z\in\operatorname{Sing}(Z_t)}(n_z+\mu_z)>0.
\tag{19}
$$

Here $n_z$ is the number of exceptional irreducible curves, and $\mu_z$ is the Milnor number. The exceptional-fibre topology is the one used in [cdv-small-transition-loss.md](cdv-small-transition-loss.md), while the cited Milnor-class identity supplies the virtual-Euler comparison without presuming a smoothing of $Z_t$. Equation (19) contradicts (18). Therefore (16) is an isomorphism and the constructed family of full-ring targets is an actual smoothing of $Z$.

The two-node small transition has Hodge change $(-1,+1)$, proving (6) for this smoothing. This argument proves existence of a neutral smoothing component, without claiming that every component is neutral.

## Consequence for the minimum selector

Suppose additionally that (1) lies over the full-ring model of the carried minimum-selector polarization $H$. The primitive two-node contraction (14) is then also over that model and intersects its null prime $E$ nontrivially. The existing small-transition theorem preserves the Hilbert polynomial of $H$, preserves its actual minimum above forty-eight under the stated nonfibred-source hypothesis, and decreases its null-prime count by at least one. It has zero Hodge-sum cost.

Thus balance gives both a concrete primitive removal and an actual smoothing of the whole degree-six conic target. The unbalanced cone calculation isolates exactly why replacing relative rank two by a two-node face would be invalid: the external curve classes are independent and the covering fibre lies in their span with the positive relation (12). The separate deformation analysis must determine whether those unbalanced ratios can occur on an actual smoothing component.

The companion [quadratic relation theorem](degree-six-conic-quadratic-relation.md) now excludes every smoothing in the unbalanced case. In the balanced case, [all-component neutrality](degree-six-conic-all-component-neutrality.md) uses the actual neutral smoothing constructed here and the exact tangent dimension to prove that the entire deformation base is smooth of dimension $h^{2,1}(X)+1$. Thus every actual smoothing is neutral, giving a necessary and sufficient component-class criterion in the present scope.
