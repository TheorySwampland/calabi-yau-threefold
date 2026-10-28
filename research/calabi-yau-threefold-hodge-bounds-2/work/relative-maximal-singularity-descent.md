# Numerical relative descent and the remaining maximal-centre gap

Date: 2026-10-28. Starting state: `3000d31`. Status: new numerical production corollary and integration, pending separate mathematical review. No Sarkisov or Noether–Fano untwisting theorem for the noncanonical source-normalization centre has been proved in this continuation.

The complete new surface argument is [relative-surface-image-descent.md](relative-surface-image-descent.md). This note records its consequence for an optimized field and separates it from the remaining centre problem.

## Actual production from the generic surface

Let $X$ be a smooth strict projective Calabi–Yau threefold with a rational fibration onto a curve. On the geometric minimal model of its smooth projective generic surface, write

$$
v=K^2,\qquad p=p_g,\qquad q=h^1(\mathcal O),\qquad\chi=1-q+p.
$$

The following are the new image-forcing statements, rather than assumptions that an appropriate image already exists.

* If $v<3p-7$, Beauville's classical Theorem 5.5 forces the complete canonical map to be quadratic onto a ruled surface. The endpoint $(p,v)=(3,2)$ has the same conclusion. Thus the entire Noether line $v=2p-4$, $p\ge3$, is included.
* If the complete canonical map is generically finite of degree $d$, and $\chi\ge31$, then $d\le9$. If also $d\ge5$, its image must be ruled.

The first statement produces an actual involution of $\mathbf C(X)$: the complete canonical map is defined over the generic base field, so its quadratic field extension has a unique deck involution over that field. Its invariant field is uniruled. The inherited finite birational quotient theorem therefore gives a uniform Hodge bound, independently of $p$, $v$, and the pencil's base locus.

For the second statement, the image-field construction of [canonical-orbit-moduli-descent.md](canonical-orbit-moduli-descent.md) gives

$$
R=K_1C^H\subset F=\mathbf C(X),\qquad [F:R]=d\le9,
\tag{1}
$$

in the projectively faithful canonical-orbit setting. Here $C=\mathbf C(T)$ is the orbit Stein-base field and $K_1$ is the relative canonical image field inside the old lower field $K$. Equation (1) changes the field inclusion. An original degree $e\ge10$ decreases to a degree from five through nine.

The proof of the numerical bounds uses $v\le9\chi$ and the classical projective-degree inequalities

$$
d\deg\Sigma\le v,\qquad
\deg\Sigma\ge p-2,\qquad
\deg\Sigma\ge2p-4\ \text{if }\Sigma\text{ is not ruled}.
$$

Consequently, for $\chi\ge31$,

$$
d\le\frac{9\chi}{\chi-3}<10,
\qquad
d\le\frac{9\chi}{2\chi-6}<5
\ \text{if the image is not ruled}.
$$

The new contribution is the source-field application of these classical inequalities. The underlying quadratic-image criterion and exact base-change degree calculation were established in the preceding batch; the numerical conditions now supply their image hypotheses.

## A bounded optimized sector

**Corollary.** Suppose $K\subset F$ is a rationally connected subfield of minimum degree

$$
e=[F:K]\ge10.
$$

Assume its canonical-orbit representation is projectively faithful, its connected orbit base has dimension one, and the complete canonical map of the generic surface has two-dimensional image and degree $d\ge5$. Then the Hodge sum of $X$ is uniformly bounded, independently of $e$.

If $\pi_1(X)$ is infinite, the inherited infinite-fundamental-group bound already applies. Otherwise an uniruled generically finite image of $X$ is rationally connected by the inherited Kollár–Larsen reduction. If $\chi\ge31$, (1) would therefore be a rationally connected subfield of degree at most nine, contrary to the minimum defining $e$. Hence

$$
\boxed{\chi\le30,\qquad v\le9\chi\le270.}
\tag{2}
$$

The source orbit base is a rational curve: pullback of a holomorphic one-form from a positive-genus base would contradict $H^1(X,\mathcal O_X)=0$. Thus this is an actual rational pencil to which the inherited [generic-surface volume theorem](generic-fibre-support-production.md) applies. Its uniform bound at $v\le270$ supplies birational boundedness and hence the asserted Hodge bound. In its explicit model construction, the image degree is at most $750\cdot270=202500$ and the ambient dimension at most $105\cdot270+30=28380$.

This uses minimum degree only at the stated contradiction step. A degree-$e$ map that has not been minimized still yields the smaller field (1), but does not justify (2). Projective faithfulness is automatic for a primitive non-Galois map; it is not silently assumed for every optimized map.

## Remaining maximal-centre problem

The residual cubic condition from the [canonical-normalization theorem](cubic-residual-bound.md) is a valuation of the reduced source branch divisor satisfying

$$
v_E(B)\ge2A_X(E).
$$

No argument in this continuation converts that inequality into $v<3p-7$, into a ruled relative canonical image of smaller degree, or into an automorphism of $F$. Extracting its centre or running an MMP on a target model preserves the old field inclusion and the normal-closure field; such a model change by itself cannot decrease either field degree or canonical normal-closure volume.

Thus the numerical surface theorem supplies actual descent in the stated source sectors, while the general non-klt-centre untwisting remains unproved. In the minimum-degree-at-least-ten sector of the corollary, an unbounded residual sequence must instead have a canonical pencil, a birational canonical map, canonical degree at most four, or failure of the projective-faithfulness hypothesis. No theorem produces the new numerical hypotheses for every source.
