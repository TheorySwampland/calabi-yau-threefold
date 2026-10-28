# A local singularity bound for an actual normal closure

Date: 2026-10-28. Status: new general deduction with complete proof below, pending separate mathematical review. A degree bound controls the singularities of the normal closure's branch divisor wherever the original map is a finite morphism between smooth varieties. For a rational map, the result locates any failure at the complement of such a region.

## Result

Let

$$
f:U\longrightarrow V
$$

be a finite surjective morphism of degree $e\ge2$ between smooth complex varieties of the same dimension. Let $R_f$ be its ramification divisor, let $D$ be its reduced branch divisor on $V$, and let $L/\mathbf C(V)$ be the normal closure of $\mathbf C(U)/\mathbf C(V)$. Write $B$ for the reduced divisorial branch support on $U$ of the normalization in $L$.

**Theorem.** The following bounds hold:

$$
\boxed{
\operatorname{lct}(U,R_f)\ge\frac1{e-1},
\qquad
\operatorname{lct}(V,D)\ge\frac1e,
\qquad
\operatorname{lct}(U,B)\ge\frac1{e^2}.
}
\tag{1}
$$

More precisely, both pairs

$$
\left(U,\frac1{e^2}f^*D\right),
\qquad
\left(U,\frac1{e^2}B\right)
\tag{2}
$$

are $1/e^2$-lc. The first divisor in (2) is the full pullback, with its multiplicities. If $e\le M$, replacing both occurrences of $e$ in (2) by $M$ gives a uniform $1/M^2$-lc statement. The result requires no hypothesis about the singularities of the finite normal closure.

The dimension does not enter the bound. A trivial canonical bundle is also unnecessary for this local theorem. The relevant additional structure, compared with an arbitrary Galois cover of $U$, is that the extension is obtained by normally closing a finite map whose original source and target are both smooth.

When a divisor in (1) is zero, its threshold is interpreted as $+\infty$. A degree-one finite map between smooth varieties is an isomorphism and has no branch divisor.

## The Jacobian bound

Fix $x\in U$, put $y=f(x)$, and choose local coordinates $z_1,\ldots,z_n$ at $x$ and $t_1,\ldots,t_n$ at $y$. The completed local fiber algebra is

$$
A_x=\mathbf C[[z_1,\ldots,z_n]]/(f^*t_1,\ldots,f^*t_n).
\tag{3}
$$

It is an Artinian complete intersection. Its length $m_x$ is the local degree of the map at $x$. A finite morphism between smooth varieties of the same dimension is flat by [miracle flatness, Stacks Project, Lemma 10.128.1](https://stacks.math.columbia.edu/tag/00R3). Its fiber lengths sum to $e$, so

$$
1\le m_x\le e.
\tag{4}
$$

Let

$$
J_f=\det\left(\frac{\partial f^*t_i}{\partial z_j}\right).
$$

In characteristic zero, the class of $J_f$ is a nonzero generator of the socle of $A_x$. This is the classical Jacobian-socle theorem; the exact statement and proof used here are [Eisenbud–Ulrich, *Duality and Socle Generators for Residual Intersections*, arXiv:1309.2050v6, Theorem 8.5](https://arxiv.org/html/1309.2050v6).

The maximal ideal of a local Artinian algebra of length $m_x$ has zero $m_x$th power. Thus $J_f$ cannot belong to $(z_1,\ldots,z_n)^{m_x}$: otherwise its class in $A_x$ would vanish. It follows that

$$
\boxed{\operatorname{mult}_x(R_f)=\operatorname{ord}_x(J_f)\le m_x-1\le e-1.}
\tag{5}
$$

This is an ordinary multiplicity bound on the entire ramification divisor, including its multiplicities, at every point of $U$.

On a smooth variety, a nonzero hypersurface germ $g$ satisfies

$$
\operatorname{lct}_x(g)\ge\frac1{\operatorname{ord}_x(g)}.
\tag{6}
$$

The precise reference is [Mustaţă, *IMPANGA lecture notes on log canonical thresholds*, Property 1.18, p. 11](https://www.impan.pl/~pragacz/mustata1.pdf). One obtains the bound by restricting to successive general smooth hyperplanes, preserving the ordinary order, until reaching the one-dimensional threshold $1/\operatorname{ord}_x(g)$; the restriction inequality is Property 1.17 of the same source.

Applying (6) to (5) proves the first assertion of (1). Equivalently, for every divisorial valuation $w$ over $U$,

$$
w(R_f)\le(e-1)A_U(w).
\tag{7}
$$

No finite-determinacy assertion about the entire map germ is used. The finite-dimensional fiber algebra controls the one Jacobian order needed for this argument.

## Discrepancy under a finite smooth map

Let $v$ be the primitive restriction of $w$ to $\mathbf C(V)$, and let $r$ be its ramification index, so $w|_{\mathbf C(V)}=rv$. The canonical ramification identity gives

$$
rA_V(v)=A_U(w)+w(R_f).
\tag{8}
$$

For example, this follows by representing $v$ on a smooth birational model of $V$, normalizing in $\mathbf C(U)$, and applying the characteristic-zero different formula at the generic point of the corresponding prime. Combining (7) and (8) gives the dimension-independent comparison

$$
\boxed{A_U(w)\le rA_V(v)\le eA_U(w).}
\tag{9}
$$

Consequently every effective divisor $C$ on $V$ satisfies the useful general bound

$$
\operatorname{lct}(U,f^*C)\ge\frac1e\operatorname{lct}(V,C).
\tag{10}
$$

Indeed, $w(f^*C)=rv(C)$, so the lower bound $A_U(w)\ge rA_V(v)/e$ applies to every valuation in the threshold. This statement concerns the full inverse image of $C$, not its reduced support.

## The norm boundary on the target

Set

$$
\Gamma=\frac1e f_*R_f.
\tag{11}
$$

This divisor is effective. Since a nonzero coefficient of $f_*R_f$ is a positive integer and its support is exactly $D$,

$$
\Gamma\ge\frac1eD.
\tag{12}
$$

The norm calculation also gives a discrepancy identity. For a target divisorial valuation $v$, let $w_i$ be its extensions to $\mathbf C(U)$, with ramification and residue degrees $r_i,s_i$. Then

$$
\sum_i r_i s_i=e,
\qquad
\boxed{A_{V,\Gamma}(v)=\frac1e\sum_i s_iA_U(w_i)\ge\frac1e.}
\tag{13}
$$

Here is a local proof which does not assume $K_U\simeq\mathcal O_U$ globally. Near a chosen target point, take a sufficiently small analytic neighborhood whose inverse image is contained in a disjoint union of coordinate neighborhoods of the finitely many source points. Choose a nowhere-zero volume form on each of these source neighborhoods and one on the target. The relative Jacobian $J$ then has divisor $R_f$ on this semilocal inverse image, and

$$
\operatorname{div}\operatorname{Nm}(J)=f_*R_f.
\tag{14}
$$

Changing any chosen frame multiplies $J$ and its norm by units, so this defines the same divisor (11). For a valuation $v$ centered in the neighborhood, (8) says

$$
w_i(J)=r_iA_V(v)-A_U(w_i).
$$

The valuation-of-norm identity therefore gives

$$
\begin{aligned}
e\,v(\Gamma)
&=\sum_i s_iw_i(J)\\
&=eA_V(v)-\sum_i s_iA_U(w_i),
\end{aligned}
$$

which is (13). The lower bound uses smoothness of every source center: $A_U(w_i)$ is a positive integer. This is the local version of the [norm-boundary calculation](orbifold-map-reduction.md); no effectiveness assumption about a norm boundary of an unresolved rational map is being imported.

It follows that $(V,\Gamma)$ is $1/e$-lc, and (12) gives the stronger explicit margin

$$
\boxed{A_V(v)\ge\frac1e v(D)+\frac1e.}
\tag{15}
$$

In particular, $(V,D/e)$ is $1/e$-lc and $\operatorname{lct}(V,D)\ge1/e$.

## The branch divisor on the intermediate source

Let $q:Z\to U$ be the normalization in $L$. The morphism $f$ is finite étale over $V\setminus D$. The normal closure of a finite étale cover is finite étale: it can be obtained from a connected component of a finite fiber product and remains in the category of finite étale covers; see [Stacks Project, §58.5](https://stacks.math.columbia.edu/tag/0BL6). Hence $q$ is unramified over $U\setminus f^{-1}D$ and

$$
B\le(f^*D)_{\rm red}\le f^*D.
\tag{16}
$$

For a valuation $w$ over $U$, combine (9) and (15):

$$
\begin{aligned}
eA_U(w)
&\ge rA_V(v)\\
&\ge\frac r e v(D)+\frac r e
=\frac1e w(f^*D)+\frac r e.
\end{aligned}
\tag{17}
$$

It follows that

$$
\boxed{
A_{U,e^{-2}f^*D}(w)
\ge\frac r{e^2}\ge\frac1{e^2}.
}
\tag{18}
$$

Decreasing the effective boundary from $e^{-2}f^*D$ to $e^{-2}B$ improves every discrepancy, which proves (2) and the remaining assertion of (1). In particular,

$$
w(B)\le e^2A_U(w)-1
$$

for every divisorial valuation centered in $U$. Blowing up a smooth center of codimension $c$ gives the corresponding ordinary-order bound $\operatorname{ord}_{\!C}(B)\le ce^2-1$; at a closed point of an $n$-fold this is $\operatorname{mult}_xB\le ne^2-1$.

The actual branch coefficient of $q$ is $1-1/r'$ at inertia order $r'$, generally much larger than $1/e^2$. The theorem consequently does not assert that the full branch orbifold pair of $q$, or the normalization $Z$, is log canonical.

## Localization for a rational map

Return to a strict smooth projective Calabi–Yau threefold $X$, set $F=\mathbf C(X)$, and let $K\subset F$ have degree $e\ge2$. Let $L/K$ be its normal closure and let $B_L$ be the reduced branch divisor of $L/F$ on $X$.

Suppose that a smooth model $S$ of $K$ has open subsets $U\subset X$ and $V\subset S$ on which the rational map realizes a finite surjective morphism

$$
f:U\longrightarrow V
$$

with the full field extension $F/K$. Normality and uniqueness of finite normalization identify the local cover in the theorem with the restriction of the given extension. Therefore

$$
\boxed{\left(U,\frac1{e^2}B_L|_U\right)\text{ is }1/e^2\text{-lc}.}
\tag{19}
$$

In particular, a divisorial valuation $w$ with

$$
\frac{A_X(w)}{w(B_L)}<\frac1{e^2}
\tag{20}
$$

must have center contained in $X\setminus U$. This applies to every open subset realizing a finite smooth morphism of the given field inclusion. It does not suffice that the rational map be generically finite at the generic point of one sheet; the complete finite cover over $V$ is used in the norm calculation.

The proof also identifies why a direct extension across the complement is missing. At an indeterminacy point there is no local morphism to which (3) applies. At a point in a positive-dimensional fiber, the local fiber algebra has infinite length. After replacing $X$ by a resolution of the map, the volume form acquires an exceptional zero divisor, and the original smooth-source norm and local-degree estimate do not automatically descend to the branch divisor on $X$.

Thus a bounded degree already prevents arbitrarily bad branch thresholds on every region where the entire intermediate cover is finite and smooth. A uniform global threshold for $B_L$ still requires control of valuations centered in the complementary locus. This is a precise remaining obstruction, not a claim that such bad thresholds actually occur for degree-optimized maps.

## Consequence for canonical volume

If the original map is finite between smooth projective varieties globally and $K_X\simeq\mathcal O_X$, set $d=[L:F]$ and let $Y$ be a smooth projective model of $L$. Combining (1) with the [branch-support volume inequality](orbifold-tensor-descent.md#branch-theorem) gives, in dimension three,

$$
\boxed{
\frac{d}{8e^6}\operatorname{vol}_X(B_L)
\le\operatorname{vol}(K_Y)
\le d\operatorname{vol}_X(B_L).
}
\tag{21}
$$

This comparison removes the previously uncontrolled log canonical threshold from that inequality on the finite smooth class. It bounds neither side absolutely. Rational connectedness of a target model and optimization of $e$ are not used in the local proof; neither condition by itself repairs the missing local fiber algebra at the complement of $U$.

The original uniform Hodge-number problem remains unresolved. The new restriction is that any attempt to produce uncontrolled branch singularities at bounded degree must leave the region of a finite smooth intermediate cover.
