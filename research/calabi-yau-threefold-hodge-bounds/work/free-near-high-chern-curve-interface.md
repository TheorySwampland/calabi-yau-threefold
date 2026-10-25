# Free near-high-Chern curve interface

Date: 2026-10-25. Status: a new extension of the free-row curve interface to the two rows immediately below $c_2H=2H^3$, pending separate mathematical review. It supplies an embedded theta curve with bounded quadratic multiplication defect. The companion curve theorem then bounds the volume of every free row in this range.

## Result

Let $X$ be a smooth strict projective Calabi–Yau threefold with no fibred smooth flop model, and let $H$ be its integral nef-big minimum-volume movable selector. Suppose

$$
V=H^3\ge730,\qquad |H|\text{ is free},\qquad
J=\frac{c_2(X)H-2V}{4}\ge-2.
\tag{1}
$$

Set

$$
r=h^0(X,H),\quad b=r-4,\quad n=r-3=b+1,
\quad a=6-J.
\tag{2}
$$

The established high-Chern upper bound excludes $J>6$, so $0\le a\le8$. For the conclusion below it is enough to assume $b\ge500$; the omitted values already have $V\le1511$.

**Theorem.** A general double section $C=S\cap S'$, with $S,S'\in|H|$, is embedded by its complete series $A=H|_C$, and

$$
K_C=2A,\qquad \deg A=V=3b+6+a,
\qquad g(C)=3b+7+a,\qquad h^0(A)=b+2.
\tag{3}
$$

Moreover,

$$
\boxed{\dim\operatorname{coker}
\bigl(\operatorname{Sym}^2H^0(A)\longrightarrow H^0(2A)\bigr)
\le a.}
\tag{4}
$$

The [free high-Chern curve theorem](free-endpoint-projective-normality.md#every-free-high-chern-row) already proves this interface for $0\le J\le6$. We explain the only new source estimate needed for $J=-2,-1$, rather than inferring the enlarged scope from the old statement.

## The small quadratic hull remains impossible

Freeness and Bertini make $S$ and $C$ smooth and connected. Adjunction and nef-big vanishing give (3). Minimum volume makes the complete map of $H$ birational; this implication does not require a lower Chern inequality, as recorded in [minimum-volume Castelnuovo descent](minimum-volume-castelnuovo-descent.md#result). Let $\Delta\subset\mathbf P^n$ be the image of $C$, and let $\Gamma\subset\mathbf P^{n-1}$ be its general hyperplane section. The image curve and the preceding surface image are linearly normal by complete restriction and $q(S)=0$.

Suppose $h_\Gamma(2)\le2n+2$. The four proved symmetric-position cases give an integral curve component of the quadratic base locus, of degree at most $n+2$, through $\Gamma$. Their point-count hypotheses hold because $\deg\Gamma=3n+3+a$ and $n\ge501$. Complete restriction lifts this component to a surface component of the curve's quadratic hull, and then to a threefold component $W$ of the canonical surface's quadratic hull. Thus $W$ contains the canonical image $\Sigma$ of $S$, and

$$
\deg W\le n+2,\qquad W\subset\mathbf P^{p-1},
\qquad p=p_g(S)=r-1=b+3.
\tag{5}
$$

The [component-lifting and sectional-genus-three argument](primary-canonical-image-scroll-exclusion.md#sectional-genus-three-addendum) uses these degree, linear-normality and dimension hypotheses to make $W$ a scroll by planes. None of that argument involves the Chern pairing.

The step that previously used the high-Chern range was the comparison with canonical quartic sections. Here

$$
K_S^2=V=3p+u,\qquad u=3-J\le5.
\tag{6}
$$

The same [quartic comparison](primary-canonical-image-scroll-exclusion.md#quartic-bound-without-normality) gives

$$
h_W(4)\ge20p-45,
\qquad h_\Sigma(4)\le h^0(S,4K_S)=19p+6u+1.
\tag{7}
$$

It is strict whenever $p>6u+46$. This remains true because $p\ge503$ and $u\le5$. Consequently a quartic contains $\Sigma$ and does not contain $W$. Its restriction to a general ruling plane bounds the degree of each moving curve component there by four.

The [fibre-genus and descent argument](primary-canonical-image-scroll-exclusion.md#fibre-genus-and-descent) now applies without a change: it gives a rational pencil on the smooth canonical surface with $K_S$-degree at most four. Equivalently one can use the [normalization-pencil criterion](reflexive-normalization-pencil-criterion.md#result), with normal divisor $S\in|H|$ and zero normalization defect. It would give $V\le25$, contradicting (1). Therefore

$$
\boxed{h_\Gamma(2)\ge2n+3.}
\tag{8}
$$

## The actual multiplication and normalization defect

Uniform-position subadditivity and (8) give

$$
h_\Gamma(1)=n,\qquad h_\Gamma(3)\ge3n+2,
\qquad h_\Gamma(m)=V\quad(m\ge4).
\tag{9}
$$

The saturation at degree four follows from $V=3n+3+a\le4n+5$. These are exactly the point-function inequalities used in the [free-row Hilbert calculation](free-endpoint-projective-normality.md#every-free-high-chern-row). That coefficientwise calculation only needs (9), Riemann–Roch and the vanishing of the intermediate cohomology of $mH$; it has no remaining restriction $a\le6$. For

$$
R=\bigoplus_{m\ge0}H^0(X,mH),\qquad B=\mathbf C[R_1],
$$

it therefore gives

$$
\boxed{\dim(R_m/B_m)\le a(m-1)^2\qquad(m\ge2).}
\tag{10}
$$

At curve level, the coordinate quadratic sections have dimension at least

$$
h_\Delta(2)\ge h_\Delta(1)+h_\Gamma(2)
\ge(n+1)+(2n+3)=3n+4.
\tag{11}
$$

Since $h^0(C,2A)=g(C)=3n+4+a$, (11) proves (4), before any claim that the image is smooth.

It remains to justify the embedding used in the companion curve theorem. Write $Y=\operatorname{Proj}B$, and let $\nu:Z=\operatorname{Proj}R\to Y$ be the finite normalization map. Finiteness follows from freeness and ampleness of the polarization on the full-ring model. As in the [divisorial-normalization exclusion](free-endpoint-projective-normality.md#divisorial-normalization-is-excluded), every prime surface $D\subset Y$ satisfies

$$
\deg D\ge n.
\tag{12}
$$

Indeed, two independent ambient linear forms vanishing on $D$ would give two sections of $H-E$ for its strict-transform prime $E\subset X$, contradicting minimum movable volume. Thus $D$ spans a projective space of dimension at least $r-2$, and the elementary degree bound in its span gives (12).

The quadratic coefficient in the Hilbert polynomial of $R/B$ is one half the total degree of the surface cycle of $\nu_*\mathcal O_Z/\mathcal O_Y$. Equation (10) bounds that cycle degree by $2a\le16$. Equation (12) bounds every nonempty contribution below by $n\ge501$. Hence the normalization quotient has no surface component.

The remaining nonnormal locus, the singular locus of $Z$, and the image of positive-dimensional crepant fibres all have dimension at most one. A general pair of hyperplanes avoids these sets. Its section is therefore the smooth curve $C$, and $A$ embeds $C$. This proves the theorem.

## Consequence and scope

The [bounded-defect quadratic quotient theorem](free-bounded-defect-quadratic-quotient-bound.md) applies to the interface (3)–(4). Together with the already bounded rows $J=5,6$, it gives

$$
\boxed{|H|\text{ free},\quad c_2(X)H\ge2H^3-8
\quad\Longrightarrow\quad H^3\le64516.}
\tag{13}
$$

This statement keeps the original minimum selector $H$. The separate freeness of $|2H|$ supplies neither the freeness assumption in (1) nor the theta-curve interface above. The nonfree rows require a different curve construction.
