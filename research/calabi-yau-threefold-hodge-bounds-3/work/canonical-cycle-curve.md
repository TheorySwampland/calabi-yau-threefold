# Canonical-cycle exclusion for the actual repair curve

Date: 2026-11-01. Ninth-batch continuation from `65a0dc2`. Yau's fundamental-cycle inequality for isolated surface hypersurfaces, combined with the actual divisor projection budget, excludes every negative repair curve meeting a non-Du-Val point. Consequently the required image-smoothness and ideal-principalization statements reduce to the existing Du Val calculation. This applies to arbitrary normal hypersurface members in the retained numerical scope; it does not assume elliptic singularities or global generation of anti-nef exceptional cycles. New deductions await separate mathematical review.

## The actual surface data

Let $S$ be an integral normal Cartier surface in a smooth projective threefold. Let $f:T\to S$ be its minimal resolution, and put

$$
H=f^*K_S,\qquad K_T=H-Z_K.
\tag{1}
$$

Assume $H$ is nef-big. At a Du Val point the local canonical cycle is zero. At every other singular point the local cycle $Z_{K,p}$ is integral, effective and has the full exceptional fibre as support. These assertions use the **minimal** resolution, not an arbitrary good resolution with additional point blowups.

In the actual elliptic repair of [elliptic-du-val-repair.md](elliptic-du-val-repair.md), retain the pulled-back Cartier class

$$
B=f^*(K_W|_S),\qquad
H^2=s=V-5>40,\qquad B^2=-1,\qquad HB=3.
\tag{2}
$$

In particular,

$$
BE=0
\quad\text{for every }f\text{-exceptional curve }E.
\tag{3}
$$

This vanishing is essential. The degree of $B$ on the candidate curve alone does not give the result below.

The canonical-cycle numerical reduction, recorded in [elliptic-normal-surface-repair.md](elliptic-normal-surface-repair.md), makes the strict transform $D\subset T$ of a negative curve smooth and rational, with $HD=0$, $BD=1$, and exactly one of

$$
\begin{array}{c|c}
D^2&Z_KD\\ \hline
-2&0\\
-1&1.
\end{array}
\tag{4}
$$

The question is whether the image of $D$ is a smooth ambient blowup centre and whether its ideal is already invertible on $T$. The second row of (4), taken without (2)–(3), does not ensure ideal invertibility. The full actual data instead rules that row out.

## The primary hypersurface inequality

For a singular point $p\in S$, write $Z_p$ for the fundamental cycle on its minimal resolution and put

$$
d_p=-Z_p^2>0.
$$

[Yau, *The Multiplicity of Isolated Two-Dimensional Hypersurface Singularities: Zariski Problem*, American Journal of Mathematics 111 (1989), 753–767, Theorem 3.7, printed p.765](https://homepages.math.uic.edu/~yau/35%20publications/The%20Multiplicity.pdf#page=14) proves the coefficientwise inequality

$$
\boxed{Z_{K,p}\ge(d_p-2)Z_p.}
\tag{5}
$$

Yau denotes the exceptional canonical cycle by $K$, with negative coefficients; the convention here is $Z_{K,p}=-K$. His Proposition 2.1, printed p.755, gives its zero value at a rational double point and its strictly positive negative at every other point. The theorem concerns every isolated two-dimensional hypersurface singularity; no geometric-genus or ellipticity hypothesis occurs. Normality of a surface hypersurface makes its singularities isolated, so it applies to the present Cartier member.

The maximal-ideal cycle appears inside Yau's proof, but applying (5) requires neither its principalization nor an equality with the fundamental cycle.

## The missing exceptional contribution to the Hodge budget

**Proposition.** Let $D$ be a nonexceptional curve with

$$
D^2=-1,\qquad HD=0,\qquad BD=1,\qquad Z_KD=1,
\tag{6}
$$

and suppose (1)–(3) hold with $s>18$. Then no such $D$ exists.

**Proof.** Since $Z_K$ is effective and exceptional, (6) makes $D$ meet a non-Du-Val exceptional fibre. Choose its singular point $p$ and set

$$
Z=Z_p,\qquad d=-Z^2,\qquad r=DZ.
$$

The fundamental cycle has full exceptional support, so $r$ is a positive integer. The total canonical intersection is one, hence (5) gives

$$
1\ge Z_{K,p}D\ge(d-2)r.
\tag{7}
$$

For $d\ge4$, the right side is at least two. Thus $d\le3$.

Both $D$ and $Z$ belong to $H^\perp$, where the intersection form is negative definite. Their negative Gram matrix is

$$
G=\begin{pmatrix}1&-r\\-r&d\end{pmatrix}.
$$

Its determinant is positive, so $r^2<d$. Combined with $r\ge1$ and $d\le3$, this forces

$$
\boxed{r=1,\qquad d\in\{2,3\}.}
\tag{8}
$$

Now remove the $H$-component of the actual divisor:

$$
B_\perp=B-\frac3sH,\qquad
B_\perp^2=-1-\frac9s.
$$

Its pairings with $(D,Z)$ are $(1,0)$ by (3). Orthogonal projection to their negative-definite span therefore has squared negative norm

$$
(1,0)G^{-1}(1,0)^{\mathsf T}=\frac d{d-1}.
$$

The norm of a projection cannot exceed the full norm in $H^\perp$. Hence

$$
\boxed{\frac d{d-1}\le1+\frac9s.}
\tag{9}
$$

By (8), the left side is at least $3/2$, whereas $s>18$ makes the right side smaller than $3/2$. This contradiction proves the proposition. $\square$

The strict threshold $s>18$ belongs to this local exclusion. The inherited reduction to (4) still uses its stated $s>40$ hypothesis; no lower threshold for the complete repair is asserted here.

The calculation explains why projecting only onto $D$ misses the contradiction. That projection costs one. The fundamental exceptional cycle is orthogonal to the actual $B$ but intersects $D$, and raises the cost to at least $3/2$.

## Smooth image and invertible ideal in the repair scope

**Theorem.** Under (1)–(4), every negative repair curve avoids the non-Du-Val locus of $S$. Its image is a smooth rational curve, and the pullback of its actual ideal to the fixed minimal resolution $T$ is invertible.

**Proof.** The proposition excludes the second row of (4). In the first row, $Z_KD=0$, and full positivity of the canonical cycle on every non-Du-Val fibre prevents $D$ from meeting any such fibre.

Only Du Val fibres remain. If $Z_p$ is the fundamental cycle of one met by $D$, then $Z_p^2=-2$. The effective nonzero divisor $D+Z_p$ is $H$-null, so

$$
0>(D+Z_p)^2=-4+2DZ_p.
$$

The positive integer $DZ_p$ is consequently one. The existing Du Val maximal-ideal calculation in [elliptic-du-val-repair.md](elliptic-du-val-repair.md#a-canonical-null-curve-has-smooth-image-on-a-du-val-partial-resolution) then makes the image smooth, with one simple preimage over each surface singularity. Globally it is isomorphic to the smooth rational $D$.

Blow up that actual smooth curve in the ambient smooth threefold. Near a met Du Val point, the same crepant plt argument already used in the Du Val repair makes the strict surface again Du Val, and the original minimal resolution factors through it. Thus the pulled-back curve ideal is invertible there. Away from the singular points, the curve is Cartier on the smooth surface. Over the untouched non-Du-Val points its ideal is the unit ideal. These neighborhoods cover $T$, proving the claimed invertibility. $\square$

This is a result about the actual repair data. It is not an assertion that a curve satisfying only the second row of (4) has an invertible ideal on an arbitrary normal Gorenstein surface.

## Why the conclusion persists through the sequence

At each permitted blowup, the centre misses the non-Du-Val locus. The local Du Val proof therefore applies at every affected singular point, while every non-Du-Val germ remains unchanged. The global surface stays normal and Gorenstein, with the same non-Du-Val singularities.

The fixed minimal resolution still dominates the new surface. The complete adjoint identity preserves $H$, and the actual integral root correction preserves

$$
B_i^2=-1,\qquad HB_i=3.
$$

Each $B_i$ is again pulled back from a Cartier divisor on the current surface, so it is orthogonal to its current exceptional cycles. The proposition can therefore be reapplied at the next step. It is unnecessary to require that the entire initial $H$-null connected component of a negative curve be disjoint from $Z_K$: the numerical exclusion prevents a later negative centre from entering the non-Du-Val locus as well.

The updates remain effective integral $H$-null root cycles on one fixed resolution. The negative-definite lattice termination argument then applies as in the earlier Du Val note. The full global theorem and its unchanged ambient cube and adjoint charge are recorded in [elliptic-normal-surface-repair.md](elliptic-normal-surface-repair.md).

## A genuine ideal obstruction when the actual divisor budget is omitted

The extra data (2)–(3) cannot be discarded. Consider the degree-two simple elliptic germ

$$
S_2=(w^2=xv^3+x^4)\subset\mathbf A^3,
\qquad \Gamma=(x=w=0).
\tag{10}
$$

The image curve $\Gamma$ is smooth. A chart on its minimal resolution is

$$
v=t,\qquad x=ta,\qquad w=t^2b,\qquad b^2=a+a^4.
$$

At the attachment point $q=(t,a,b)=(0,0,0)$, $a$ is $b^2$ times a unit. The exceptional elliptic curve is $E=(t=0)$, with $E^2=-2$, and the strict transform of $\Gamma$ is $(b=0)$. Thus

$$
Z_K=E,\qquad E\widetilde\Gamma=1,
\qquad\mathfrak m_{S_2,0}\mathcal O_T=(t),
$$

but

$$
\boxed{I_\Gamma\mathcal O_T
=(ta,t^2b)=tb\,(b,t).}
\tag{11}
$$

The curve ideal is not invertible at $q$, although the maximal ideal is already principalized.

This curve also has the relevant $(-1)$ configuration. The germ $S_2$ is the $a$-chart of the ordinary point blowup of

$$
S_1=(c^2=b^3+a^6),
\qquad a=x,\ b=xv,\ c=xw.
$$

That surface point blowup is crepant because its ambient point discrepancy and surface multiplicity are both two. Its reduced exceptional curve is $\Gamma\simeq\mathbf P^1$. On the minimal resolution, adjunction with $Z_K\widetilde\Gamma=1$ gives $\widetilde\Gamma^2=-1$.

Blowing up the actual curve $\Gamma$ has a smooth chart and the chart

$$
w=xz,\qquad xz^2=v^3+x^3.
\tag{12}
$$

The latter is the cone over a smooth plane cubic, hence a degree-three simple elliptic germ. Principalizing (11) requires one extra point blowup at $q$. Its new exceptional curve has canonical discrepancy zero; if $E',D'$ are the strict transforms and $R$ is the new exceptional curve, the ideal cycle becomes

$$
E'+D'+3R.
$$

Thus a normal crepant curve extraction through a noncanonical point can change the minimal resolution. Smoothness of the image, principalization of the maximal ideal and normality after extraction do not prevent that phenomenon.

The example does not contradict the repair theorem: $d=2$ would make the required projection cost equal to two, incompatible with (2)–(3) when $s>40$. The actual Hodge budget eliminates this configuration before any such extraction is attempted.

## Resulting scope

The normal-hypersurface gate is now sufficient for the integral repair; Du Val singularities are no longer required everywhere on the member. The new mechanism leaves arbitrary non-Du-Val points untouched and uses the old Du Val construction only where a negative curve can actually occur.

An actual integral normal member is still required. Nonnormal members, existence of a suitable member, recovery of a complete divisor on a smooth CY source, and a uniform Hodge bound remain separate questions.
