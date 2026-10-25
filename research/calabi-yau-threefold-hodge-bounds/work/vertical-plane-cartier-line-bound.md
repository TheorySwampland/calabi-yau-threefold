# A Cartier image line bounds the vertical plane correction

Date: 2026-10-25. Status: new actual-source coefficient theorem, pending separate mathematical review. Cartier behavior along the entire compact image line gives an exact vertical pullback coefficient, even for a generically nonreduced lci source base curve. This permits positive-degree vertical curves in the positive-spectrum and kernel-pencil bounds. Cartier behavior only at the general hyperplane-slice point is insufficient for this argument.

## Local coefficient theorem

Use the source hypotheses of [the positive-spectrum theorem](plane-positive-spectrum-volume-bound.md). Thus the ample model $Z$ of the free birational high-Chern minimum selector is Gorenstein cDV, every positive-degree coordinate-base curve is generically lci, and the actual genuine rank-six coordinate image is a normal threefold

$$
T=(2,A)\subset Q^4\subset\mathbf P^5,
\qquad 2\le A\le24.
$$

Let $\Gamma\subset Z$ be a positive-degree base curve whose graph divisor has a fixed line $\ell\subset T$ as coordinate image. Write $q_F=v_F(I_Z)$ for a graph divisor $F$ over the generic point of $\Gamma$.

Suppose an effective Weil divisor $P$ supported on target planes is Cartier on an open neighborhood of the entire line $\ell$. Put

$$
c=\deg\bigl(\mathcal O_T(P)|_\ell\bigr).
$$

Then every such graph divisor satisfies

$$
\boxed{\operatorname{coeff}_F(g^*P)=-c\,q_F.}
\tag{1}
$$

Here $g^*P$ is ordinary Cartier pullback near $g^{-1}(\ell)$. For the general target surface slice, the same coefficient is the coefficient of the full numerical pullback of $P$ on the corresponding positive-degree vertical curve. In particular $c<0$ whenever $\ell$ is contained in the support of $P$.

The plane components need not be individually Cartier if their sum $P$ is Cartier. The statement uses no klt hypothesis on $T$.

## Transverse exceptional matrix

The generic point of $\Gamma$ is smooth on $Z$: a base curve in $\operatorname{Sing}Z$ would pull back to a fixed source divisor, contradicting selector atomicity, as established in [the null-curve charge theorem](null-curve-nonplane-charge-bound.md#curve-center). Localize at that generic point. The result is a regular local surface $R$ over its residue field, with parameter ideal

$$
I=(u,v).
$$

Resolve this ideal, and write the complete exceptional divisor of the principalized ideal as

$$
D_R=\sum_jq_jE_j,\qquad I\mathcal O=\mathcal O(-D_R).
\tag{2}
$$

This includes the additional exceptional curves needed for a smooth resolution. Their intersection matrix is negative definite. The assertions can also be checked after algebraic extension of the residue field; intersection degrees then include the residue degrees.

Modulo the maximal ideal times $I$, the six generators span a two-dimensional vector space. Hence their images on every Rees component of the transverse exceptional fibre lie on the same projective line. If one graph divisor over $\Gamma$ has the fixed global line $\ell$ as image, this is the line for every component; further resolution curves map to points on it. Trivializing the source polarization over $\operatorname{Spec}R$ gives

$$
g^*\mathcal O_T(1)=\mathcal O(-D_R)
\quad\text{on the resolved transverse surface.}
\tag{3}
$$

The Cartier pullback $g^*P$ is defined on a neighborhood of the whole exceptional fibre because $P$ is Cartier near all of $\ell$. It has no nonexceptional component there. A nonexceptional component would be the localization of a source prime divisor whose coordinate image is contained in one of the planes supporting $P$. The independent linear equations of that plane would violate the minimum-selector bound $h^0(H-E)\le1$.

Thus $g^*P=\sum_j a_jE_j$ near the exceptional fibre. For every $E_j$, restriction of its line bundle and (3) give

$$
(g^*P)E_j
=c\,\deg(g|_{E_j})
=c\,(-D_R E_j).
\tag{4}
$$

The degree is zero for a component contracted to a point of $\ell$. Therefore $(g^*P+cD_R)E_j=0$ for all exceptional curves. Negative definiteness forces

$$
g^*P=-cD_R.
\tag{5}
$$

This proves (1), including for a nonreduced parameter ideal. The argument does not need a bound on its resolution length or an everywhere-lci assertion at the closed points of the global curve $\Gamma$.

## A single plane and a pair of planes

There are two useful geometric applications of (1).

First suppose a plane $\Pi\supset\ell$ is Cartier near the entire line. The nested normal-bundle sequence for $\Pi\subset T\subset Q^4$, restricted to $\ell$, has determinant

$$
N_{\Pi/T}|_\ell\simeq\mathcal O_\ell(1-A).
\tag{6}
$$

Indeed $\det N_{\Pi/Q^4}=\mathcal O_\Pi(1)$, while $N_{T/Q^4}|_\Pi=\mathcal O_\Pi(A)$. The first identity follows directly from adjunction, since $K_{Q^4}|_\Pi=\mathcal O_\Pi(-4)$ and $K_\Pi=\mathcal O_\Pi(-3)$. Cartier behavior ensures the nested regular-immersion normal sequence along the line. Consequently

$$
\boxed{\operatorname{coeff}_F(g^*\Pi)=(A-1)q_F.}
\tag{7}
$$

Second, a line of $Q^4$ lies in exactly two maximal planes $\Pi_+$ and $\Pi_-$. Suppose both belong to $T$ and

$$
P=\Pi_++\Pi_-
$$

is Cartier near the entire line. Their reduced union is the intersection of $Q^4$ with its spanning $\mathbf P^3$. It is a regular complete intersection of two hyperplanes in $Q^4$, even though the union itself is singular along $\ell$. The nested normal sequence gives

$$
\mathcal O_T(P)|_\ell\simeq\mathcal O_\ell(2-A).
\tag{8}
$$

Hence

$$
\boxed{\operatorname{coeff}_F(g^*P)=(A-2)q_F.}
\tag{9}
$$

On a normal target slice, numerical pullback is additive and effective. Thus each of the two individual plane corrections is nonnegative and at most the right side of (9), even when the individual planes are not Cartier.

For $A=2$, (9) is incompatible with a vertical divisor whose image lies in $P$, so this pair case cannot occur. If $T$ is smooth at the generic point of $\ell$, the individual plane coefficients there are positive integers. In the reduced generic-base case $q_F=1$, their sum is at least two; consequently the pair case is also impossible for $A=3$. No such integer argument is applied when the individual planes are non-Cartier at the generic point of $\ell$.

The Cartier assumptions concern the whole compact line. A finite non-Cartier point on that line cannot be discarded by choosing the eventual target hyperplane generally, because the transverse exceptional fibre used in (4) maps onto the entire line.

## Mixed-degree bound with vertical curves

Choose a collection of target planes and let $M$ be the Mumford matrix of their general line sections. Let $t_i=\mathcal H g^*_{\rm num}C_i$ as in [the positive-spectrum theorem](plane-positive-spectrum-volume-bound.md#bounded-mixed-degree). Suppose every positive-degree vertical line affecting the selected planes satisfies one of the following conditions:

* Exactly one selected plane contains that line, and it is Cartier near the entire line.
* Both maximal planes through that line belong to $T$, and their sum is Cartier near the entire line.

A convenient sufficient condition is that the reduced union $P_\ell$ of all target planes containing the line be Cartier near the entire line. There are one or two such planes whenever the line affects the selected collection. The single-plane or pair formula then controls any selected subcollection, including when only one of the two contained planes is selected.

Formula (7) bounds the selected coefficient at a vertical component by $(A-1)q_F$ in the single-plane case; formula (9) bounds the sum of the selected coefficients by $(A-2)q_F$ in the pair case, whether one or both of the two planes are selected. Horizontal coefficients remain bounded by $e q_F$, where $e$ is the coordinate map degree.

Horizontal and vertical components use disjoint parts of the same mixed-degree budget $\mathcal H(D|_V)=s$. Therefore, with

$$
K=\max\{e,A-1\},
$$

one has

$$
\boxed{\sum_i t_i\le Ks.}
\tag{10}
$$

If every relevant vertical line satisfies the pair condition, the sharper choice is $K=\max\{e,A-2\}$.

The existing Hodge-index argument now gives, without excluding these vertical curves,

$$
\boxed{\lambda_{\max}(M)>0
\quad\Longrightarrow\quad
H^3\le\frac{K^2s^2}{e\lambda_{\max}(M)}.}
\tag{11}
$$

The bounded matrix-family statement used there makes this a uniform volume bound. Null curves remain unrestricted.

If a positive integral kernel vector $a$ supplies the Cartier square-zero target pencil of [the kernel-pencil theorem](plane-kernel-rational-pencil-bound.md), its source fibre degree is at most $a_{\max}Ks$. Thus that theorem likewise extends to

$$
\boxed{H^3\le(4a_{\max}K+2)s.}
\tag{12}
$$

For the degree-six target, both alternatives preserve the original bound $H^3\le588$ in the smooth-near-plane kernel setting. Indeed $a_{\max}\le6$. If $e\ge2$, then $K=e$, and the same budget $6e+4s\le48$ gives the original bound. If $e=1$, then $K=2$ and the integral bound $s\le10$ gives $H^3\le50s\le500$. Formula (12) still requires the established target-pencil hypothesis; it does not produce a pencil for an arbitrary numerical kernel.

## Scope

This coefficient theorem controls actual positive-degree vertical corrections using a target line bundle along the complete image line and the negative transverse exceptional matrix. It does not infer coefficients from plane rigidity, from bounded first-jet length, or from the covering degree alone.

The remaining vertical case has a non-Cartier point somewhere on the image line for every available supporting plane combination, or has no such combination with controlled line-bundle degree. Arbitrary target singularities away from the image lines, non-$\mathbf Q$-factorial planes away from those neighborhoods, nonreduced generic lci base curves, and all source point-supported defects are retained in the proved statement.
