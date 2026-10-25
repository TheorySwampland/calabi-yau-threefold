# All-Chern canonical-section normality

Date: 2026-10-25. Status: a new source theorem removing the Chern restriction from general-section normality, pending separate mathematical review. Vanishing on a resolution of the actual moving system gives irregularity zero, while adjunction identifies the complete canonical section space. The established conductor theorem then gives Du Val sections in every Chern row. No boundedness conclusion for all rows is inferred from normality alone.

## Result

Let $X$ be a smooth strict projective Calabi–Yau threefold whose smooth flop class has no nontrivial fibration. Let $H$ be the integral nef-big minimum positive-volume movable selector, with

$$
V=H^3\ge730,\qquad r=h^0(X,H),\qquad
J=\frac{c_2(X)H-2V}{4}=3r-V.
\tag{1}
$$

There is no additional Chern hypothesis.

**Theorem.** A general actual divisor $S\in|H|$ is normal Du Val, its minimal resolution $\widetilde S$ has

$$
\boxed{q(\widetilde S)=0,\qquad p_g(\widetilde S)=r-1,
\qquad K_{\widetilde S}^2=V,}
\tag{2}
$$

and its complete canonical rational map is birational. Moreover,

$$
\boxed{|2H|\text{ is base point free}.}
\tag{3}
$$

The corresponding general Cartier divisor on the full-ring ample model is also normal Du Val.

The new step concerns the resolution of the actual degree-one moving system. The former [negative-gap Albanese criterion](negative-gap-normal-section-threshold.md) remains an alternate restricted argument, but its numerical threshold is unnecessary for the theorem above.

## The actual moving resolution

The accepted [minimum-selector birationality and section-preserving replacement](minimum-volume-castelnuovo-descent.md#result) give that $|H|$ has no fixed prime divisor and defines a birational rational map. Choose a projective resolution of its complete base ideal

$$
\pi:W\longrightarrow X,\qquad
\pi^*H=M+F,
\tag{4}
$$

with $W$ smooth and $|M|$ free. The divisor $F$ is effective and $\pi$-exceptional, since the original system has no fixed prime divisor. Dividing by the common section of $F$ identifies

$$
H^0(W,M)=H^0(X,H).
\tag{5}
$$

The free morphism of $M$ is the resolved original birational map. Hence $M$ is nef and big. A general $T\in|M|$ is smooth and integral and maps birationally to the corresponding general $S\in|H|$. It is a resolution of the normalization of $S$. In particular its irregularity and geometric genus are those of any smooth normalization resolution, independently of the particular base resolution.

## Vanishing removes irregularity

Kawamata–Viehweg vanishing and Serre duality give

$$
H^i(W,\mathcal O_W(-M))=0\qquad(i=1,2).
\tag{6}
$$

One direct primary reference is [Esnault–Viehweg, *Lectures on Vanishing Theorems*, Corollary 5.12(c), printed p. 49](https://page.mi.fu-berlin.de/esnault/books/esvibuch.pdf#page=53): take its boundary divisor zero and its nef line bundle to be $\mathcal O_W(M)$, with $M^3>0$.

The sequence

$$
0\longrightarrow\mathcal O_W(-M)\longrightarrow\mathcal O_W
\longrightarrow\mathcal O_T\longrightarrow0
$$

therefore identifies

$$
H^1(T,\mathcal O_T)\cong H^1(W,\mathcal O_W)
\cong H^1(X,\mathcal O_X)=0.
\tag{7}
$$

The first identification uses the actual nef-big moving divisor $M$. It does not replace $M$ by $\pi^*H$ or require that $H$ itself be free.

More generally, the same argument shows that a smooth general member of a free big system on a smooth projective threefold has the same irregularity as that threefold. Here birationality of the original system supplies precisely the required bigness.

## Adjunction gives the complete canonical section space

Choose the nowhere-zero canonical form on $X$. Its pullback has divisor

$$
K_W=E,\qquad E\ge0,
\tag{8}
$$

where $E$ is $\pi$-exceptional. We claim that multiplication by this form, after division by the common fixed part, identifies

$$
\boxed{H^0(W,K_W+M)\cong H^0(X,H).}
\tag{9}
$$

For the forward construction from the right, every section $s$ of $H$ has pullback divisor at least $F$. Since

$$
K_W+M=\pi^*H+E-F,
$$

the associated divisor $\pi^*(s=0)+E-F$ is effective. Equivalently, the section of $M$ supplied by (5), multiplied by the canonical section of $E$, is a section of $K_W+M$.

Conversely, restrict a section of $K_W+M$ to the open set where $\pi$ is an isomorphism. Dividing by the chosen canonical form gives a section of $H$ there. The omitted image has codimension at least two because both $E$ and $F$ are exceptional. Normality of the smooth $X$ extends that section uniquely across the omitted set. This proves (9); it also shows that every adjoint section is obtained by multiplying a section of $M$ by the same section of $E$.

Birational invariance and strictness give

$$
h^0(W,K_W)=1,\qquad
H^1(W,K_W)\cong H^2(W,\mathcal O_W)^*=0.
\tag{10}
$$

Apply adjunction to the smooth divisor $T$:

$$
0\longrightarrow\mathcal O_W(K_W)
\longrightarrow\mathcal O_W(K_W+M)
\longrightarrow\omega_T\longrightarrow0.
\tag{11}
$$

Equations (9)–(11) give

$$
\boxed{p_g(T)=r-1.}
\tag{12}
$$

The image of $H^0(K_W)$ in (11) corresponds to the one section defining $T$. On the dense open set away from $E$ and $F$, the canonical sections on $T$ are the restrictions of the complete sections of $H$, modulo that defining section. Multiplication by the common factor from $E$ does not change their rational map. Thus the complete canonical map of $T$ is the restriction of the original birational map, and is birational onto its surface image.

This proves the canonical-section equality directly on the smooth ambient resolution. It does not rely on first showing that the boundary or conductor is vertical.

## The conductor theorem now applies in every row

The remaining source input is the actual general-member construction in [minimum-volume Castelnuovo descent](minimum-volume-castelnuovo-descent.md#the-singular-ample-model-and-its-general-section). It supplies the full-ring contraction $f:X\to Y$, with $H=f^*A$, and makes a general Cartier member $D_Y\in|A|$ integral and log canonical as a pair with $Y$. Crepancy gives the same log-canonicity for the actual pullback $S=f^*D_Y$ in the smooth threefold $X$. Hence $S$ is an integral Gorenstein slc Cartier surface, with

$$
K_S=H|_S\text{ nef and big},\qquad
h^1(S,\mathcal O_S)=0,\qquad
h^0(S,\omega_S)=r-1.
\tag{13}
$$

These statements use the general-member theorem, the divisor sequence on $X$ and nef-big vanishing; they do not impose a sign on $J$.

Equations (7), (12) and (13) verify all hypotheses of the [nef-big conductor normality theorem](nef-big-conductor-normality.md#result) for the actual divisor $S$ and its smooth normalization resolution $T$. It follows that $S$ is normal Du Val.

Its minimal resolution is crepant, so its canonical bundle is the pullback of $H|_S$. In particular it is nef, its square is $V$, and its complete canonical map is birational by the preceding argument. Irregularity and geometric genus are birational invariants of smooth surfaces, so (2) follows.

The [ample-model transfer](nef-big-conductor-normality.md#the-arbitrary-rank-minimum-selector-interface) uses rationality of $Y$ to give

$$
(f|_S)_*\mathcal O_S=\mathcal O_{D_Y},
\qquad K_S=(f|_S)^*K_{D_Y}.
\tag{14}
$$

Stein factorization therefore makes $D_Y$ normal, and the crepant identity makes its singularities Du Val as well.

## The double is free

The [Reider argument for a Du Val section](near-high-chern-quadratic-freeness.md#reider-gives-the-free-double) now applies without a Chern restriction. On the minimal resolution $\widetilde S$, its nef canonical class has square $V\ge5$. A base point of $|2K_{\widetilde S}|$ would require an effective divisor $G$ with

$$
(K_{\widetilde S}G,G^2)=(0,-1)\quad\text{or}\quad(1,0).
\tag{15}
$$

Both pairs violate adjunction parity. Thus the doubled canonical system is free, and its sections descend to $2K_S$.

Nef-big vanishing makes the restriction

$$
H^0(X,2H)\longrightarrow H^0(S,2K_S)
$$

surjective. It follows that $|2H|$ is free along $S$; away from $S$, the square of the section defining $S$ is nonzero. This proves (3).

## What remains numerical

Every Chern row now has the actual regular Du Val canonical surface needed by the canonical moving-curve construction. The lower-Chern problem no longer requires a normal-section hypothesis or an Albanese exception.

The canonical moving defect still depends on the negative Chern gap. For example, the elementary moving-image estimate gives $\beta\le10-J$, and this can grow when $J\to-\infty$. Parameterized curve and pencil bounds must keep that dependence explicit. Neither freeness of $|H|$, a minimum property for $2H$, an absolute volume bound, nor the unrestricted Hodge bound follows merely from this theorem.
