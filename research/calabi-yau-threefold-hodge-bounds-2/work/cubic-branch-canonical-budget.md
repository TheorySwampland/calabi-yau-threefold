# The canonical surface cost of a cubic branch component

Date: 2026-10-28. Status: new fixed-part/intersection bridge with complete proof below, pending separate mathematical review. The full jet base ideal, the full adjoint base ideal, and the surface discrepancy divisor are retained. In the positive-geometric-genus non-Galois cubic case, any source branch component forces $\dim U\le33$. The specified one-fewer-point construction has more sections, so its cubic branch is empty; the companion finite-packing theorem then excludes that cubic case at the stated large-volume threshold.

## Result and input

Let $X$ be a smooth strict projective Calabi–Yau threefold with the actual minimum selector $H$. Let $U\subseteq H^0(X,H)$ be the full jet space under consideration, write $u=\dim U$, and put

$$
A=H^0\!\left(X,H\otimes\mathcal J(\mathfrak b_U)\right),
\qquad
R=\mathbf C(a/a_0:a\in A)\subseteq F=\mathbf C(X).
\tag{1}
$$

Assume the following established inputs for this actual system:

* $U$ contracts no genuine source prime, and section atomicity gives $h^0(X,H-D)\le1$ for every nonzero effective prime $D$.
* The complete canonical image of the smooth generic $U$-surface has positive geometric genus, and $F/R$ is non-Galois of degree three.
* If $v$ is its minimal canonical self-intersection and $P$ is its generated canonical moving divisor after resolution, then

$$
\boxed{0\le v-P^2\le30.}
\tag{2}
$$

The last bound is [the positive-genus cubic surface budget](canonical-image-finite-production.md#the-remaining-positive-genus-cubic-surface), obtained from Beauville's canonical-image degree inequality and BMY. The residue identification uses the full adjoint space (1), as proved in [the adjoint-section lemma](jet-adjoint-section-field.md#the-adjoint-section-lemma); its primary adjunction input is [Ein–Lazarsfeld, Proposition 3.1](https://www.math.stonybrook.edu/robert.lazarsfeld/Reprints/Ein.Laz.STIV.pdf).

Let $L/R$ be the $S_3$ normal closure, and let $B_L$ be the reduced branch divisor on $X$ of its degree-two extension $L/F$.

**Theorem.** If $B_L\ne0$, then

$$
\boxed{u-3\le v-P^2\le30.}
\tag{3}
$$

In particular, $u\ge34$ forces $B_L=0$.

## A unit-coefficient fixed-part lemma

Let $Y$ be a smooth surface of general type on which the complete canonical system has generated moving part $P$ and fixed part $F_{\rm can}$:

$$
K_Y=P+F_{\rm can}.
$$

Let $\tau:Y\to S$ be its smooth minimal model. Put

$$
K=\tau^*K_S,
\qquad E_\tau=K_Y-\tau^*K_S\ge0.
$$

The divisor $K$ is nef and $K^2=v$. Every canonical section on $Y$ is the pullback of a canonical section on $S$ multiplied by the canonical exceptional section. Hence $F_{\rm can}\ge E_\tau$ coefficientwise. Set

$$
F'=F_{\rm can}-E_\tau\ge0,
\qquad K=P+F'.
\tag{4}
$$

Let $C_0$ be a reduced effective divisor all of whose components have coefficient exactly one in $F_{\rm can}$. Then

$$
\boxed{P\cdot C_0\le v-P^2.}
\tag{5}
$$

Indeed, if a component $C$ of $C_0$ is $\tau$-exceptional, the positive integer coefficient of $E_\tau$ at $C$ must equal one and the coefficient of $F'$ there must be zero. Thus $F'\cdot C\ge0$, while $K\cdot C=0$. It follows that $P\cdot C=-F'\cdot C\le0$, hence $P\cdot C=0$ because $P$ is nef. Every nonexceptional component of $C_0$ occurs in $F'$ with coefficient one. Therefore

$$
P\cdot C_0\le P\cdot F'
\le(K+P)\cdot F'=K^2-P^2.
$$

This proves (5). The coefficient-one condition is essential to this exact estimate. The argument does not replace the entire canonical fixed divisor by its pushforward or discard the surface discrepancy divisor.

## The two base ideals at a cubic branch valuation

Suppose $D\subset B_L$ is a prime component. The positive-genus residue construction supplies a canonical $K$-trivial model of $R$ carrying the descended source volume form. The cubic valuation pairing proved in [the projective cubic-model note](cubic-nonextracting-model.md#the-cubic-branch-component-is-paired-with-a-curve-blowup) then gives a prime valuation $E$ over $X$ with

$$
A_X(E)=2,\qquad r(E/R)=2,
\tag{6}
$$

and identifies its residue field with that of $D$ over their common restricted valuation of $R$. Both residue degrees are one. The valuation $E$ is the ordinary blowup valuation of a curve on $X$.

Choose a common log resolution $p:W\to X$ of the full base ideals of $U$ and $A$, also representing $E$, and write

$$
p^*H=M_U+B_U=M_A+B_A,
\tag{7}
$$

where both moving divisors are generated. Since $U\subseteq A$, one has $B_U\ge B_A$. Put

$$
\mu=\operatorname{coeff}_E B_U,
\qquad \nu=\operatorname{coeff}_E B_A.
$$

The multiplier-ideal valuation inequality at the discrepancy-two valuation (6), together with $U\subseteq A$, gives

$$
\mu-1\le\nu\le\mu.
\tag{8}
$$

Choose a section of $U$ attaining order $\mu$ and one of $A$ attaining order $\nu$. Their ratio belongs to $R$. By $r(E/R)=2$, its valuation is even, so $\mu-\nu\in2\mathbf Z$. Equation (8) therefore forces

$$
\boxed{\mu=\nu.}
\tag{9}
$$

This uses orders in the actual global base ideals. No ideal is replaced by the ideal of only the prescribed points or by the ideal of a specially chosen pencil.

## Exact canonical fixed coefficient on the generic surface

Let $Y$ be a general smooth member of the transformed $U$-system, so $Y\in|M_U|$. Work over the geometric generic pencil field when taking its minimal surface model. Adjunction and the full residue identification give

$$
\boxed{
P=M_A|_Y,
\qquad
F_{\rm can}=(K_W+B_A-B_U)|_Y,
\qquad K_Y=P+F_{\rm can}.
}
\tag{10}
$$

The threefold divisor $K_W+B_A-B_U$ is effective. In fact, for every prime on the log resolution, membership of every adjoint section in $\mathcal J(\mathfrak b_U)$ gives the required order $\operatorname{ord}(a)\ge\operatorname{ord}(\mathfrak b_U)-\operatorname{coeff}(K_W)$. Taking the minimum over the global space $A$ proves this coefficientwise effectivity.

Moreover, (10) is the complete canonical moving/fixed decomposition. Locally, the residue attached to $a\in A$ is its transformed $M_A$-section restricted to $Y$, multiplied by the displayed fixed section. The residue map from $A/\langle Y\rangle$ is surjective onto all canonical sections, and $A$ generates $M_A$. Thus no additional fixed part is omitted. In particular, the conductor and every further base correction remain in (10).

The coefficient of $E$ in $K_W$ is $A_X(E)-1=1$. Equation (9) therefore makes its coefficient in $K_W+B_A-B_U$ exactly one. The divisor $E$ maps to a surface under the $U$-map, as proved in the next paragraph. After making the exceptional boundary simple normal crossing, Bertini gives a reduced intersection $C_E=E|_Y$. A general $Y$ contains no curve in the intersection of $E$ with another boundary component. Consequently every component of $C_E$ has coefficient exactly one in $F_{\rm can}$. The surface lemma proves

$$
\boxed{P\cdot C_E\le v-P^2\le30.}
\tag{11}
$$

## The same component has large moving intersection

Section atomicity gives

$$
\dim\operatorname{im}\bigl(U\to H^0(D,H|_D)\bigr)\ge u-1.
\tag{12}
$$

The $U$-image of $D$ is a surface because the actual map contracts no genuine source prime. Its projective span has dimension at least $u-2$, so the nondegenerate surface degree bound gives degree at least $u-3$.

The images of $D$ and $E$ under the full $U$-system are the same surface. To check this, choose a section of $U$ attaining the minimal order at both valuations. Ratios of all other sections with this one belong to $R$. Their residues agree under the degree-one residue-field identifications in (6). Hence the two rational maps have the same image and image function field. In particular, $E$ has a two-dimensional image and the projection formula gives

$$
\boxed{M_U^2\cdot E\ge u-3.}
\tag{13}
$$

Finally,

$$
M_A-M_U=B_U-B_A\ge0,
$$

and (9) says that this effective divisor has no $E$ component. Its restriction to the smooth $E$ is therefore effective. Since $M_U|_E$ is nef,

$$
\begin{aligned}
P\cdot C_E
&=M_A\cdot M_U\cdot E\\
&=M_U^2\cdot E+(B_U-B_A)\cdot M_U\cdot E\\
&\ge M_U^2\cdot E\ge u-3.
\end{aligned}
\tag{14}
$$

Combining (11) and (14) proves (3). All intersections are taken on the same resolution, so no nefness or effectivity is transferred across an unrecorded birational modification.

## The one-fewer-point consequence

Use the specified full system of [the contracted-source-prime theorem](contracted-source-prime.md#the-actual-system):

$$
V\ge73^{12},\qquad m=\lfloor V^{1/4}\rfloor,
\qquad
N'=\left\lfloor\frac{V-36}{m(m+1)(m+2)}\right\rfloor-1.
$$

Its dimension satisfies

$$
u\ge\frac{m(m+1)(m+2)}6+6>33.
\tag{15}
$$

Outside the inherited bounded alternatives, [the full-system source-alignment theorem](contracted-support-alignment.md#the-whole-contracted-support-vanishes-in-the-large-volume-remainder) proves that this actual $U$ contracts no source prime. The residue identification applies to the same full system, and the positive-geometric-genus cubic budget (2) uses its complete generic canonical map. The theorem therefore gives

$$
\boxed{B_L=0}
\tag{16}
$$

in its non-Galois cubic case.

Purity over the original smooth $X$ makes the normalization in $L$ étale. The companion [nonextracting-field production theorem](nonextracting-field-production.md) turns this étale-closure conclusion into a finite model preserving the original polarization and proves the one-fewer-point packing bound $V<247^4$ for degree three. This contradicts $V\ge73^{12}$.

The Galois quadratic and cyclic cubic cases already have the bounds in [canonical-image finite production](canonical-image-finite-production.md#result). Thus, at this large-volume threshold and outside the inherited bounded alternatives, the positive-geometric-genus canonical-image case has only degree one remaining. This conclusion concerns that specified actual system and that image-genus case; it does not resolve the unrestricted Hodge problem or the geometric-genus-zero canonical-image branch.
