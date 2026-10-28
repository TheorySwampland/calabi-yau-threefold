# Bounded rational degree and the remaining adjoint budget

Date: 2026-10-28. Batch: continuation after `7d1d1c3`. Status: precise general boundedness reductions and a map-dependent obstruction, with complete derivations below; pending separate mathematical review. No theorem bounding arbitrary strict Calabi–Yau threefolds from their degree of irrationality alone is established.

In the specified sector of [rc-canonical-surface.md](rc-canonical-surface.md), the original source field now has an actual rational subfield of index at most $29700$. This note treats a general bound $D$, with $D=29700$ available there. It does not assume that the rational map is regular on a Calabi–Yau model, that its finite normalization is canonical, or that its Galois closure has Kodaira dimension zero.

Let $X$ be a smooth strict projective Calabi–Yau threefold and let

$$
f:X\dashrightarrow\mathbf P^3,
\qquad d=\deg f\le D.
$$

Resolve the actual map as

$$
W\xrightarrow{b}X,
\qquad g:W\longrightarrow\mathbf P^3,
\qquad M=g^*\mathcal O_{\mathbf P^3}(1).
\tag{1}
$$

Then $M$ is integral, generated, nef and big, and $M^3=d$. The source form gives an effective $b$-exceptional representative of $K_W$. Its presence is not removed by $K_X=0$.

## A single adjoint volume would suffice

**Proposition.** There are fixed positive integers $r,s$, depending only on dimension three, such that

$$
|rK_W+sM|
\tag{2}
$$

is birational for every diagram (1). Consequently, if one can select such diagrams with

$$
\boxed{\operatorname{vol}_W(rK_W+sM)\le C(D),}
\tag{3}
$$

then the original sources are birationally bounded, and their Hodge sums are uniformly bounded by the unit's inherited smooth Calabi–Yau boundedness transfer.

Indeed, [Birkar, *Geometry of polarised varieties*, Corollary 1.2](https://www.numdam.org/item/10.1007/s10240-022-00136-w.pdf#page=4) gives (2), taking the smooth graph as a $1$-lc variety and the additional pseudo-effective integral divisor to be zero. Resolve this complete system and let $L$ be its generated moving divisor. Its image is birational to $X$, with degree

$$
L^3\le\operatorname{vol}_W(rK_W+sM).
$$

Nondegeneracy bounds the ambient dimension by the image degree plus two. Bounded-degree integral projective images in bounded dimension give birational boundedness. This is an actual birational system on the graph; the theorem supplies that system but does not supply (3).

A sufficient, stronger numerical condition is a uniform integer $a$ such that

$$
\boxed{aM-K_W\text{ is pseudo-effective}.}
\tag{4}
$$

[Birkar, Theorem 1.1](https://www.numdam.org/item/10.1007/s10240-022-00136-w.pdf#page=3), applied to the nef-big Cartier divisor $aM$ on the smooth graph, makes $|maM|$ birational for a dimension-only $m$. Since this system is also generated, its image has degree exactly

$$
(ma)^3d\le(ma)^3D.
\tag{5}
$$

Alternatively, (4) bounds (3) by $(ra+s)^3D$, using monotonicity of volume under adding a pseudo-effective class. Neither condition requires $aM-K_W$ to be nef. This is weaker positivity than the nef adjoint conditions used in several earlier constructions, but the required uniform bound for $a$ is still missing.

## A finite Calabi–Yau endpoint would suffice

Normalize $\mathbf P^3$ in $\mathbf C(X)$:

$$
q:Y\longrightarrow\mathbf P^3.
\tag{6}
$$

This always gives a finite normal projective model. If, in addition, $Y$ is klt and $K_Y\equiv0$, then

$$
A=q^*\mathcal O_{\mathbf P^3}(1)
\quad\text{is ample Cartier},
\qquad A^3=d\le D.
$$

[Birkar, Corollary 1.6](https://www.numdam.org/item/10.1007/s10240-022-00136-w.pdf#page=6) bounds these $Y$. Hence the original smooth Calabi–Yau sources are birationally bounded, with the corresponding inherited Hodge bound.

One concrete sufficient model condition is that **every prime divisor of $Y$ be represented by a prime divisor of the original smooth $X$**. The rational form $\Omega_X$ then has order zero at every prime of $Y$, so it represents a Cartier canonical divisor $K_Y=0$. On a common smooth resolution its divisor is effective, since it is the pullback of the regular source form. Those coefficients are the discrepancies over $Y$, proving that $Y$ is canonical. Thus this nonextracting condition supplies all the required hypotheses of the preceding paragraph.

The model condition is not automatic from the existence of (6). A divisor extracted over $X$ can be a prime divisor on the finite normalization. Its positive source-form order becomes a positive canonical coefficient there. Even canonicality of a nonminimal normalization is not silently substituted for $K_Y\equiv0$.

## A fixed-degree map can have arbitrarily large adjoint threshold

The following construction explains why (4) cannot be inferred for an arbitrary chosen rational map merely from its field degree. It changes neither the Calabi–Yau source nor the rational subfield as a subfield of $\mathbf C(X)$.

Start with any one dominant rational map

$$
f_0:X\dashrightarrow\mathbf P^3
$$

of degree $e$. For its finite normalization, let $\Delta_0$ be the weighted divisorial branch divisor. At a target prime $B$, its coefficient is

$$
\sum_i(e_i-1)f_i
=e-\sum_i f_i,
\qquad \sum_i e_if_i=e,
\tag{7}
$$

where $e_i,f_i$ are the ramification and residue degrees of the extension valuations. Set $\beta_0=\deg\Delta_0$.

For any smooth graph of $f_0$, the determinant of the differential gives

$$
K_W\sim g^*K_{\mathbf P^3}+R_g,
\qquad g_*R_g=\Delta_0.
$$

Divisors contracted by $g$ push forward to zero. Projection formula consequently gives the exact equality

$$
\boxed{K_W\cdot M^2=\beta_0-4e.}
\tag{8}
$$

Since $K_W$ has an effective representative and $M$ is nef, $\beta_0\ge4e$. If $f_0$ is already finite on $X$, equality holds, but this special case is not required.

Choose a point $p$ in the étale locus of the finite normalization, outside $\Delta_0$. Choose coordinates with $p=[0:0:0:1]$ and consider, for $n\ge2$, the triangular Cremona transformation

$$
\psi_n[x_0:x_1:x_2:x_3]
=[x_0^n:x_1x_0^{n-1}:x_2x_0^{n-1}:
x_3x_0^{n-1}+x_1^n].
\tag{9}
$$

On $x_0\ne0$ it is the polynomial automorphism $(x,y,z)\mapsto(x,y,z+x^n)$; its inverse changes the plus sign to a minus sign. Put $f_n=\psi_n\circ f_0$.

The degree of $f_n$ is still $e$. In fact the image subfield in $\mathbf C(X)$ is unchanged, because postcomposition by a birational automorphism of $\mathbf P^3$ only changes its rational coordinates.

Every prime component of $\Delta_0$ avoids $p$. If its homogeneous equation is $F$ of degree $b$, then $F(0,0,0,1)\ne0$. Substitution of the inverse homogeneous coordinates in (9) has degree $nb$ and is not divisible by $x_0$: its restriction to $x_0=0$ is a nonzero multiple of $x_1^{nb}$. It therefore defines the strict transform of that branch component, of degree $nb$.

The only possible additional branch prime is $x_0=0$. Its valuation has centre $p$ under $\psi_n^{-1}$. Since the original finite cover is étale near $p$, every extension of this valuation is unramified. Thus no additional branch coefficient occurs, and the actual weighted branch divisor for $f_n$ has degree

$$
\boxed{\beta_n=n\beta_0.}
\tag{10}
$$

Let $W_n$ be any smooth graph resolving $f_n$, and let $M_n=g_n^*\mathcal O(1)$. Equations (8)–(10) give

$$
M_n^3=e,\qquad
K_{W_n}\cdot M_n^2=n\beta_0-4e.
\tag{11}
$$

If $aM_n-K_{W_n}$ is pseudo-effective, intersect it with the square of the nef divisor $M_n$ to obtain

$$
\boxed{
a\ge n\frac{\beta_0}{e}-4\ge4(n-1).
}
\tag{12}
$$

This lower bound holds on every smooth graph of the fixed reparametrized map. Further resolution does not remove it. Thus bounded covering degree alone cannot bound the adjoint threshold of all chosen maps, even with a fixed smooth source and a fixed rational subfield.

This is not an unbounded-Hodge family, and it does not refute an existential boundedness theorem selecting a better target model or a better map. It shows that such a selection is an additional mathematical step. The original $f_0$ remains available; the worsening in (12) is caused by the target coordinates and their extraction geometry.

## Application to the degree bound $29700$

The new rational field in [rc-canonical-surface.md](rc-canonical-surface.md#result) supplies the bounded integer $M^3\le29700$ in (1). It does not yet supply a bound for the volume in (3), for the threshold in (4), or the nonextracting condition in (6). None of the primary boundedness results used above removes those hypotheses.

The task is therefore reduced to a concrete additional selection: obtain one graph of one such bounded-degree map with bounded fixed-adjoint volume, or produce its finite canonical $K$-trivial endpoint. The existing bounded target is useful input, but it does not control the canonical divisor on the source graph. The general degree-only birational or Hodge boundedness implication, and hence this bridge to the unrestricted Hodge proposition, remain unproved here.
