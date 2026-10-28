# Moving and replacing a point model

Date: 2026-10-28. Assigned baseline: b151f8f. Status: proved family reduction, an actual global divisorial replacement with both nef tests, and a resulting constraint at the attained minimum; pending separate mathematical review. The remaining configurations are not bounded here.

## Result

Fix a smooth strict projective Calabi–Yau threefold $X$ and an integral nef-big source class $H$. Let $T$ be the blowup of distinct points $p_1,\ldots,p_N$, with exceptional planes $E_i$, and assume

$$
L=\pi^*H-\sum_i(r_i-2)E_i,
\qquad A=L-K_T^\Omega=\pi^*H-\sum_i r_iE_i
\tag{1}
$$

are both nef-big, with integral $r_i\ge2$. Write

$$
V=H^3,\quad \omega=A^3=V-\sum_i r_i^3,
\quad\nu=L^3=V-\sum_i(r_i-2)^3.
\tag{2}
$$

The intended branch has primitive $H$, $\nu=\mu_{\rm adj}(X)$, and $\omega\le728$. The results below do not require the last two restrictions unless minimality is explicitly invoked.

First, the points can be replaced by a very general ordered tuple on the same fixed source while retaining (1), (2), and an attained minimum. The actual canonical section surplus does not decrease under this replacement.

There is also a new global replacement. Assume $N>0$, put $M=\max_i r_i$, and suppose

$$
V\ge8M^3,\qquad m=\left\lfloor\frac V{M^3}\right\rfloor-3\ge5.
\tag{3}
$$

On the blowup of $m$ new very general points, disjoint from the original tuple, the integral pair

$$
\boxed{
A'=\pi'^*H-M\sum_{j=1}^mF_j,
\qquad
L'=A'+K_{T'}^\Omega=\pi'^*H-(M-2)\sum_{j=1}^mF_j
}
\tag{4}
$$

is genuinely nef-big. Its objective is smaller precisely when

$$
\boxed{m(M-2)^3>\sum_i(r_i-2)^3.}
\tag{5}
$$

This construction discards all old exceptional point valuations and introduces a new point tuple. It preserves the primitive source trace and does not rely on reversing a degeneration.

In particular, for $M\ge3$, an attained minimum satisfying (3) must obey the global distribution constraint

$$
\boxed{
\mathcal D:=\sum_i r_i^3\left[
\left(1-\frac2M\right)^3-
\left(1-\frac2{r_i}\right)^3
\right]
<4(M-2)^3.
}
\tag{6}
$$

The exact inequality is (14) below. Equal-weight configurations close to the volume limit, and the range $V<8M^3$, remain outside the resulting descent criterion.

## A family of actual minimizing point models

Let $U\subset X^N$ be the open set of pairwise distinct ordered tuples. Blow up the disjoint universal sections of $X\times U\to U$, obtaining a smooth projective family

$$
f:\mathcal T\longrightarrow U.
$$

The fixed source line bundle and the labelled exceptional divisors define relative line bundles $\mathcal A,\mathcal L$ whose restrictions are (1). The relative canonical divisor is twice the sum of the universal exceptional divisors. Their cubes are constant and equal to (2).

For either relative line bundle, use the relative Hilbert schemes of one-dimensional subschemes. There are countably many projective components over $U$. The degree of the line bundle on the one-dimensional cycle is constant on each connected component, since it is a difference of Euler characteristics in the universal flat family. A component with negative degree has closed image in $U$. That image avoids the original nef fibre, and hence is proper. Conversely every negative integral curve appears in such a component. Thus non-nefness is a countable union of proper closed subsets avoiding the original tuple.

Outside that union, both classes are nef. Their fixed positive cubes make them big. This proves

$$
\boxed{\text{a very general tuple retains the same admissible pair of cubes }(\nu,\omega).}
\tag{7}
$$

If the original objective is $\mu_{\rm adj}(X)$, every resulting pair still attains it. This is the weighted semicontinuity mechanism; compare [Roé–Ross, Lemma 2.3](https://arxiv.org/pdf/0804.1662#page=4).

On every admissible fibre, vanishing gives $h^0(L)=\chi(L)$, and this Euler characteristic is constant in the family. Upper semicontinuity puts $h^0(A)$ at its minimum on a nonempty open subset of $U$. We may impose that condition together with (7). Consequently

$$
\boxed{
h^0(L_{\rm vg})-h^0(A_{\rm vg})
\ge h^0(L)-h^0(A).
}
\tag{8}
$$

Countably many further very-general conditions, including all permutations of the fixed weights, can be imposed simultaneously. This supplies the required family reduction before applying generic-point estimates. It does not assert that nefness persists at a collision of centres or on every closed fibre of an arbitrary connecting family.

## The global positivity theorem supplies a new configuration

Dropping every centre except one of weight $M$ preserves nefness of its adjoint point divisor. Applying (7) with one point therefore gives

$$
\epsilon(H;1)_{\rm vg}\ge M.
\tag{9}
$$

The needed external input is [Küchle, *Multiple point Seshadri constants and the dimension of adjoint linear series*, Theorem 1.1, printed p. 65](https://www.numdam.org/item/10.5802/aif.1506.pdf#page=4). In dimension three it states

$$
\epsilon(H;m)_{\rm vg}\ge
\min\left\{
\epsilon(H;1)_{\rm vg},\ \frac{V^{1/3}}2,
\ \frac{V^{1/3}(m-1)^{2/3}}m
\right\}
\qquad(m\ge2).
\tag{10}
$$

The theorem applies to the nef-big source line bundle itself. Its first term is at least $M$ by (9), and its second is at least $M$ by (3). For the third, $m\ge5$ gives

$$
\frac{m^3}{(m-1)^2}
=m+2+\frac3{m-1}+\frac1{(m-1)^2}
<m+3\le\frac V{M^3}.
$$

Thus all three terms in (10) are at least $M$. The new $A'$ in (4) is nef, and

$$
\boxed{3M^3\le(A')^3=V-mM^3<4M^3.}
\tag{11}
$$

It is big. To verify the other nef condition, use $L'=A'+2\sum F_j$: every curve outside the new exceptional planes has nonnegative intersection, and $L'|_{F_j}=\mathcal O_{\mathbf P^2}(M-2)$ is nef. It is big as well, either by this effective addition or by its positive cube.

The new tuple can be chosen disjoint from the old one because this is an additional open condition. The map $T\dashrightarrow T'$ factors through the common smooth source $X$ and discards every original $E_i$. This is an actual divisorial model replacement of the kind required by [the primitive midpoint obstruction](primitive-adjoint-production.md#a-repair-must-discard-an-original-canonical-plane). It is not a refinement dominating the old point blowup.

Finally,

$$
(L')^3=V-m(M-2)^3,
$$

which proves the exact descent test (5).

## The necessary distribution bound at a minimum

Set

$$
\alpha=V/M^3,\qquad \phi_M=(1-2/M)^3.
$$

Since every $r_i\le M$, the quantity $\mathcal D$ in (6) is nonnegative. It has the exact form

$$
\mathcal D=\phi_M(V-\omega)-\sum_i(r_i-2)^3.
\tag{12}
$$

At an attained minimum, the actual construction forces

$$
m(M-2)^3\le\sum_i(r_i-2)^3.
\tag{13}
$$

Combining (12)–(13) gives

$$
\boxed{
0\le\mathcal D
\le(\alpha-m)(M-2)^3-\omega\phi_M.
}
\tag{14}
$$

Here $3\le\alpha-m<4$. If $M\ge3$, (14) proves (6). Equivalently, $\mathcal D\ge4(M-2)^3$ is a sufficient condition for the actual replacement to lower the objective. If $M=2$, all weights are two, $\phi_M=\mathcal D=0$, and this construction has no strict decrease.

If equality holds in (13), the new model has the same objective and adjoint cube (11). A minimizer chosen to maximize $\omega$ therefore also excludes this equality whenever $V-mM^3>\omega$. This is the established secondary normalization, not another assertion of strict objective decrease.

## What convex reweighting can actually produce

Family reduction supplies a simpler collection of genuine nef configurations, but their objectives go in the other direction. Pad the old weight vector $r$ with zero entries to any finite length. On one common very general tuple, every permutation of this padded vector is nef. A convex mixture $v$ of those vectors is nef as a real divisor, and any coordinatewise smaller nonnegative vector $u$ remains nef: outside the exceptional planes the difference is effective exceptional, while on each plane its weight is nonnegative.

If $u$ is integral, retain only entries $u_j\ge3$ and drop the others. This gives an admissible pair with adjoint weights $u_j$ at the retained points. Its adjoint cube is at least $\omega$, since convexity gives $\sum_j u_j^3\le\sum_i r_i^3$.

However, the function

$$
g(x)=(x-2)_+^3
$$

is convex and nondecreasing on $x\ge0$. Jensen's inequality and coordinatewise monotonicity imply

$$
\sum_jg(u_j)\le\sum_i g(r_i).
\tag{15}
$$

Thus every candidate produced by this established positivity argument has

$$
V-\sum_jg(u_j)\ge\nu.
$$

The global theorem (10) is useful precisely because it proves nefness for a new configuration without restricting its weights to these convex mixtures.

## Local splitting also fails to lower the objective

For one old weight $r$, suppose a blowup of $\mathbf P^3$ at a chosen local configuration carries a nef divisor

$$
rh-\sum_js_je_j,
\qquad s_j\in\mathbf Z_{\ge0}.
\tag{16}
$$

The weighted normal-cone construction of [Roé–Ross, Theorem 1.6 and §3](https://arxiv.org/pdf/0804.1662) replaces the old point by points of weights $s_j$ while preserving nefness at very general configurations. The same construction applies independently at unequal old weights: its central components carry the old global nef divisor and the divisors (16). Special-to-general nefness gives the new global class. The local cubic inequality is

$$
\sum_js_j^3\le r^3,
\qquad s_j\le r.
\tag{17}
$$

Dropping weights at most two gives an admissible final point model; its adjoint cube is at least the original one. But (17) implies

$$
\sum_j(s_j-2)_+^3
\le\left(1-\frac2r\right)^3\sum_js_j^3
\le(r-2)^3.
\tag{18}
$$

Thus every such local split has final objective at least $\nu$. For $r>2$, it is strictly larger unless the retained positive-weight data reproduce the original point unchanged. This conclusion covers arbitrary nef local configurations (16), rather than a list of selected weights.

Reversing the arrows would require nefness on the coalesced source component of the normal-cone degeneration. That is exactly the missing global Seshadri condition, and it is not supplied by nefness of the split general fibre. No coalescence operation is inferred from this theorem.

## Remaining configuration

The preliminary move to very general points is now justified, including its preservation of the attained objective and its nondecreasing canonical section surplus. The global replacement (4) proves an actual lower objective whenever (5) holds and imposes (14) on a minimum. It changes the old divisorial valuations and verifies both new nef-big conditions.

The bounds do not exclude equal-weight configurations close to the volume limit, the regime $V<8M^3$, or every distribution satisfying (14). Convex reweighting and local splitting cannot close those cases by their proved positivity mechanisms. A new coalescence theorem, a stronger global point-positivity input, or a different divisorial construction remains necessary. No absolute bound for $\mu_{\rm adj}$ or the unrestricted Hodge numbers is asserted.
