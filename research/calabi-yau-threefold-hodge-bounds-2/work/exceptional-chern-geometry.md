# Chern charge of an arbitrarily weighted rational leaf

Date: 2026-10-28. Assigned baseline: `f74f431`. Status: a new source-Chern comparison and its direct Hodge consequence for an actual rational-leaf extension of the nodal configuration, proved below; pending separate mathematical review. This completes the assigned focused lemma. No nonleaf, nonnodal, triple-point or general infinitely-near claim is made.

## Result

Retain the actual packed model $a:T\to X$, its old exceptional planes $E_a$, and the integral nef-big pair $L_0,A_0=L_0-K_T$ from [weighted-overlap-production.md](weighted-overlap-production.md). The smooth strict Calabi–Yau source has trace $H$, and $K_T^\Omega=2\sum_aE_a$.

Start with a finite nodal configuration of smooth core curves on $T$, each meeting at least one old plane and none contained in a plane. Add any finite number of smooth rational curves with the following geometry:

* Each added curve avoids all old planes.
* Each added curve meets exactly one core curve at exactly one transverse point.
* The added curves are mutually disjoint, and no attachment is a triple point.

These added curves are called leaves. All remaining core intersections are ordinary transverse pairwise nodes, as in the frozen weighted-overlap theorem. Blow up the strict transforms of the entire configuration in any order, with arbitrary positive integral weights $b_i$, and retain both final conditions

$$
L\text{ and }A=L-K_Y\text{ are nef and big}
\tag{1}
$$

on the resulting smooth projective model $Y$. Put

$$
\nu=L^3,\qquad\delta=L^3-A^3,
\qquad c=c_2(X)H.
$$

**Theorem.** No ordering or monotonicity condition is imposed on the leaf weights. In particular, leaves may be strict weight maxima. The actual source pairing satisfies

$$
\boxed{c\le c_2(Y)L+\frac\delta3
\le\frac{37}{3}\nu+36.}
\tag{2}
$$

The new estimate pays a negative leaf contribution with the intersection of the **final** nef pair on that leaf's exceptional surface. A long-chain or graph-count proxy is not substituted for this actual contribution.

Under the unchanged small terminal Gorenstein ample-trace hypotheses of [the general carrier theorem](hodge-carrier-production.md), this gives the direct full source bound

$$
\boxed{
h^{1,1}(X)+h^{2,1}(X)
\le4\,834\,228\,304\,\nu+93\,888-2r_L,
}
\tag{3}
$$

where $r_L$ is the canonical-support rank retained by that theorem. No bound for $\nu$ is asserted.

## The exact Chern change and its allocation

For an original component $C_i\subset T$, use

$$
t_i=b_i+1\ge2,\qquad
q_i=A_0C_i\ge0,\qquad
s_i=\sum_aE_aC_i,\qquad
n_i=2g(C_i)-2-2s_i.
\tag{4}
$$

At every node, final nefness forces the earlier adjoint weight $u$ to be at least the later weight $v$: the actual remaining rational curve has both $L$- and $A$-degree $u-v$. Retain the final strict exceptional surface $F_i$ and set

$$
U_i=A^2F_i\ge0.
$$

The frozen exact surface formula is

$$
U_i=2t_iq_i-t_i^2n_i-e_i,
\tag{5}
$$

where a node with weights $u\ge v$ contributes $v^2$ to the earlier vertex's $e_i$ and $2uv-v^2$ to the later vertex's $e_j$.

The Chern formula at one smooth-curve blowup is

$$
c_2(T')\bigl(\pi^*D-bF\bigr)
=c_2(T)D+DC+bK_TC.
\tag{6}
$$

In particular $c_2(T')F=-K_TC$. At a node, the later centre's current $D$-degree drops by the earlier moving weight, while its canonical degree increases by one. Summing (6) over the actual ordered blowups therefore gives the retained exact identity

$$
\boxed{c_2(Y)L
=c+\sum_i(q_i+2t_is_i)-\sum_{\rm node}(u-v).}
\tag{7}
$$

The initial point blowups contribute zero to this pairing. Formula (7), including these signs, is the source-Chern calculation in the [weighted nodal Hodge companion](hodge-carrier-production.md#the-actual-unequal-weight-nodal-overlap).

Assign every node difference $u-v$ to its later, lower-weight vertex; a tie contributes zero. Define

$$
B_i=q_i+2t_is_i-
\sum_{\text{earlier }u\ge t_i}(u-t_i).
$$

Then $c_2(Y)L-c=\sum_iB_i$. Substituting (5), with the actual node charges, gives

$$
\boxed{
B_i=\frac{U_i}{2t_i}
+t_i\left(g(C_i)+s_i-1+\frac{d_i^-}{2}\right)
+\sum_{\text{later }v\le t_i}\frac{v^2}{2t_i},
}
\tag{8}
$$

where $d_i^-$ counts the earlier neighbors, with multiple nodes counted separately. Every core vertex has $s_i\ge1$, so (8) makes its entire allocation nonnegative, regardless of the number or weights of its leaves.

A leaf whose weight is larger than its parent's occurs first at that node. An equal-weight leaf has zero node difference in either order. In both cases its definition gives $B_i=q_i\ge0$. Thus strict rational-leaf maxima cause no negative Chern allocation.

## A lower-weight leaf pays its own deficit

It remains to consider a rational leaf with later adjoint weight $t\le u$, where $u$ is the parent's weight. Since $g=s=0$, one has $n=-2$. Its allocation is

$$
B=q-(u-t).
$$

If this is negative, set

$$
D=u-t-q>0,\qquad b=t-1.
\tag{9}
$$

The leaf has exactly one node. The two final exceptional-surface formulas, with the earlier-centre modification retained, give

$$
\boxed{
L^2F=b^2-2bD,\qquad
A^2F=t^2-2tD,
}
$$

$$
\boxed{
P_F:=(L^2+LA+A^2)F
=3t^2-3t+1-3(2t-1)D.
}
\tag{10}
$$

Nefness of $L$ on the actual surface gives $D\le b/2=(t-1)/2$. Consequently

$$
\boxed{
P_F-3D
=3t^2-3t+1-6tD\ge1.
}
\tag{11}
$$

Thus $B=-D\ge-P_F/3$. The bound is valid for every positive integral leaf weight and does not assume that the leaf's exceptional surface is $L$-big.

All centres meet earlier exceptional divisors only at isolated transverse points, rather than being contained in them. Therefore the transported canonical divisor is exactly

$$
K_Y^\Omega=2\sum_aE_a'+\sum_iF_i,
$$

with coefficient one on every curve-exceptional surface. For $P=L^2+LA+A^2$, final nefness makes its degree on every effective surface nonnegative. Hence

$$
\delta=K_YP\ge\sum_{\rm leaf}P_F.
\tag{12}
$$

Combine (7)–(12): the core allocations and the higher-weight leaf allocations are nonnegative, while every negative leaf allocation is paid by its own surface. This proves $c\le c_2(Y)L+\delta/3$.

The general admissible-pair estimate is $c_2(Y)L\le12\nu+36$. It follows from nef-big vanishing for $L$, the section bound $h^0(L)\le\nu+3$, Riemann–Roch and $A^2L\ge0$, as recorded in [hodge-carrier-production.md](hodge-carrier-production.md). Since $A^3>0$ gives $\delta<\nu$, equation (2) follows.

## The direct Hodge consequence retains the rational kernel

Every core exceptional surface remains $L$-big. Indeed the frozen exact identity is

$$
L^2F_i=\frac{b_i}{t_i}A^2F_i
+b_i\bigl(2g(C_i)-2+2s_i\bigr)
+\sum_{\rm node}\varepsilon_i,
$$

with positive node terms. This includes the leaf nodes and $s_i\ge1$; isolated core components have the earlier direct positive bound. Thus adding leaves does not create a new point-contracted nonrational core divisor.

Each leaf exceptional surface is rational, and the strict old point planes are birational to rational surfaces. They may be contracted by the generated carrier. In the general carrier theorem's source scope, its exact intersection-cohomology statement therefore remains

$$
IH^3(Z,\mathbf Q)\simeq H^3(X,\mathbf Q)
\oplus\bigoplus_{\rm core}H^1(C_i,\mathbf Q)(-1).
\tag{13}
$$

The rational leaves add no $H^1$ summands, and a point-contracted rational surface supplies no irregularity kernel. This is an intersection-cohomology assertion; ordinary $H^3(Z)$ is not substituted for it.

The retained source Picard bound is

$$
h^{1,1}(X)+r_L
\le2\,417\,113\,856\,\nu+46\,080.
$$

Combine it with the same-source inequality $h^{2,1}(X)\le h^{1,1}(X)+48c$ and (2). Since $48\cdot37/3=592$, this gives exactly (3). The source trace and carrier hypotheses remain those of the cited theorem; the Chern computation does not manufacture them.

## Frozen scope

This lemma allows any number of mutually disjoint rational leaves, arbitrary positive weights, and strict leaf weight maxima. Its proof uses the leaf's unique node and the actual final nef restrictions, including the case where the leaf surface has zero moving square.

It does not treat a rational attachment meeting two or more components, an intersecting leaf configuration, a nonnodal or triple intersection, or an infinitely near nonreduced centre. No new gap constant, global trace change, bound for $\nu$, or unrestricted Hodge bound is claimed. These untouched gates remain for a later exploration.
