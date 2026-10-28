# The contracted source divisor budget

Date: 2026-10-28. Status: new quantitative deduction for an explicitly modified actual high-jet system, with proof below, pending separate mathematical review. Discarding one selected point makes its curve-image span large enough to control every contracted source prime. Their Jacobian-weighted total $H^2$-degree is sublinear in the minimum volume. In Picard rank one, this excludes every such prime at sufficiently large volume and makes the produced field intrinsically big in extraction dimension. No crepant contraction, smaller integral selector, or unrestricted Hodge bound is claimed.

## The actual system

Let $X$ be a smooth strict projective Calabi–Yau threefold outside the fibred smooth flop class. Let $H$ be an actual integral nef-big minimum movable-volume selector, and write $V=H^3$.

Assume

$$
V\ge73^{12},\qquad
m=\lfloor V^{1/4}\rfloor,\qquad
D_m=m(m+1)(m+2),
\qquad
N=\left\lfloor\frac{V-36}{D_m}\right\rfloor,
\qquad N'=N-1.
\tag{1}
$$

Choose the actual very-general $N$-point tuple of [normal-selector-feedback.md](normal-selector-feedback.md), in its stronger $m\ge27$ positivity range, and discard one point. Retain every section of

$$
U'=H^0\left(X,H\otimes\bigcap_{i=1}^{N'}\mathfrak m_{q_i}^{m}\right),
\qquad u=\dim U'.
\tag{2}
$$

This is a specified variant of the actual construction, not a claim about the unchanged reserve-36 kernel. Multipoint positivity is preserved on discarding a point. Thus on the blowup $a_0:X_Q\to X$ of the retained points,

$$
Q_m=a_0^*H-m\sum_{i=1}^{N'}E_i
\quad\text{is nef}.
\tag{3}
$$

The jet count, nef-big vanishing, and $c_2(X)H\ge0$ give

$$
u\ge\frac{V-N'D_m}{6}\ge\frac{D_m}{6}+6.
\tag{4}
$$

As in the existing full-kernel construction, a curve image is excluded by minimum volume and a surface image gives the inherited Hodge bound $42$. In the three-dimensional-image branch, take a general finite linear projection of the actual image to obtain

$$
\phi:X\dashrightarrow\mathbf P^3.
\tag{5}
$$

The full subsystem has no fixed source prime by section atomicity. The projection is finite on its projective image, so it has the same contracted source primes and the same moving divisor on a resolution. All old and additional base loci remain allowed.

## Result

For every genuine source prime $D\subset X$ contracted by (5), let $a_D$ be its multiplicity in the source Jacobian divisor. Define

$$
R_{\rm ctr}=\sum_{D\text{ contracted}}a_DD.
\tag{6}
$$

The sum is finite. Then

$$
\boxed{
H^2R_{\rm ctr}
\le4(V-N'm^3)+2N'm^2
<23V^{3/4}<V.
}
\tag{7}
$$

Every such $D$ avoids all the retained selected points and is covered by integral curves of $H$-degree less than $24V/D_m$. Neither normality nor rational singularities of $D$ are assumed.

Its exact Jacobian multiplicity is

$$
\boxed{a_D=r_D A_{\mathbf P^3}(v_D)-1\ge1,}
\tag{8}
$$

where $v_D$ is the primitive restriction of $\operatorname{ord}_D$ to the target field and $r_D$ is the positive generator of its restricted value group. Its target centre is a curve, so $A_{\mathbf P^3}(v_D)\ge2$.

If $\rho(X)=1$, there is no contracted source prime in this range. Consequently, outside the Hodge-$42$ alternative, the actual field supplied by (2)–(5) has

$$
\boxed{\kappa_{\rm exc}(X/\mathbf C(\mathbf P^3))=3.}
\tag{9}
$$

Equivalently, the Picard-one sector in which this specified map does contract a source prime has bounded minimum volume, hence the inherited uniform Hodge bound. The numerical cutoff is deliberately coarse.

## The source Jacobian and its point multiplicity

Let $s_0,\ldots,s_3\in U'$ be the actual coordinate sections of (5). Their homogeneous differential determinant defines a nonzero global section of $4H\otimes K_X\simeq4H$:

$$
\sum_{i=0}^3(-1)^i s_i\,ds_0\wedge\cdots\widehat{ds_i}\cdots\wedge ds_3.
$$

The frame-change terms cancel. Let $J$ be its effective divisor. Thus

$$
J\sim4H.
\tag{10}
$$

On a full graph resolution $W\xrightarrow a X$, $W\xrightarrow h\mathbf P^3$, this is the pushforward of the effective Jacobian divisor of $h$. In particular every genuine source prime contracted to a curve occurs positively in $J$. Formula (8) follows from the canonical-form valuation formula at its restricted target valuation. A point image is excluded below.

At a selected point every coordinate section has order at least $m$. The naive lowest differential-determinant order is $4m-3$. Its degree-$4m-3$ term vanishes: the degree-$m$ homogeneous initial forms satisfy Euler's identity, so the column of forms is a linear combination of the three derivative columns. This remains true if some degree-$m$ initial forms vanish. Hence

$$
\boxed{\operatorname{mult}_{q_i}J\ge4m-2.}
\tag{11}
$$

As $H$ is nef and $J-a_DD$ is effective,

$$
a_D H^2D\le H^2J=4V.
\tag{12}
$$

In Picard rank one, the minimum $H$ is the positive primitive numerical Cartier class. Writing $D\equiv k_DH$ gives the preliminary finite budget

$$
\sum_D a_Dk_D\le4,
\qquad k_D\in\mathbf Z_{>0}.
\tag{13}
$$

The stronger argument below excludes these remaining possibilities for the system (2) when $V$ satisfies (1).

## The high-span curve gives low-degree source curves

For a source prime $D$, section atomicity gives

$$
\dim\ker\bigl(U'\to H^0(D,H|_D)\bigr)
\le h^0(X,H-D)\le1.
\tag{14}
$$

Thus its full-system image spans at least $\mathbf P^{u-2}$. A contracted source prime cannot have a point image; its image is an integral curve $C_D$ with

$$
\deg C_D\ge u-2.
\tag{15}
$$

Resolve the proper transform and normalization of $D$ on a full graph of the map. This gives a smooth surface $S$ mapping birationally to $D$ and a Stein morphism $g:S\to C'$ onto a smooth curve. If $A$ is the pullback of $H$ to $S$, and $L$ the pullback to $C'$ of the image hyperplane bundle, then

$$
A=g^*L+B_S,
\qquad B_S\ge0,
\qquad A\text{ nef},
\qquad \ell:=\deg L\ge u-2.
\tag{16}
$$

Effectivity of $B_S$ follows from the full graph identity $a^*H=M+B$, where $B$ is source exceptional: the genuine source transform of $D$ is not a component of $B$. Restriction and resolution retain effectivity. No smoothness assertion about $D$ itself enters.

For a general fibre $F$ of $g$, its birational image $F_X$ is an integral curve on $D$, and

$$
H^2D=A^2
=\ell(A\cdot F)+A\cdot B_S
\ge\ell\,H\cdot F_X.
$$

Using (4) and (12),

$$
\boxed{
H\cdot F_X\le\frac{H^2D}{u-2}
\le\frac{4V}{u-2}
<\frac{24V}{D_m}.
}
\tag{17}
$$

These curves cover a dense open subset of $D$. Their degree may be zero when $H$ is nef but not ample; the subsequent argument includes that possibility.

## Why every contracted prime avoids the selected points

Put $b=\lfloor24V/D_m\rfloor$. The inherited minimum-selector covering-curve theorem and common-open construction, used already in the jet positivity argument, give a fixed proper closed set $Z_b\subset X$ containing every integral curve of $H$-degree at most $b$ whenever $V>27b^3$.

The threshold in (1) ensures this strict inequality. Indeed $m\ge73^3$, $V<(m+1)^4$, and

$$
\frac{D_m}{(m+1)^{8/3}}
=(m+1)^{1/3}-(m+1)^{-5/3}>72.
$$

Therefore

$$
\frac{24V}{D_m}<\frac{V^{1/3}}3,
\qquad V>27b^3.
\tag{18}
$$

Choose the very-general point tuple outside this fixed $Z_b$, simultaneously with the positivity conditions. The set depends on $H,V,m$, not on the subsequently obtained contracted divisor or its image curve.

By (17), the covering curves of every contracted $D$ lie in $Z_b$. Closedness then gives $D\subset Z_b$. Hence all contracted source primes avoid every selected point, even if the particular ruling is undefined at some points of $D$. This avoids making a generic-fibre assertion at an individual possibly singular source point.

## Subtracting the whole contracted part

The divisor

$$
J-R_{\rm ctr}\ge0
$$

still has multiplicity at least $4m-2$ at every selected point, by (11) and the avoidance just proved. Its strict transform on $X_Q$ is effective. Intersect it with the nef square $Q_m^2$ from (3). The ordinary point-blowup identities give

$$
\begin{aligned}
0
&\le Q_m^2\,\widetilde{(J-R_{\rm ctr})}\\
&=4V-H^2R_{\rm ctr}
-m^2\sum_i\operatorname{mult}_{q_i}(J-R_{\rm ctr})\\
&\le4V-H^2R_{\rm ctr}-N'm^2(4m-2).
\end{aligned}
$$

This proves the first inequality in (7).

For the constant, write $x=V^{1/4}$ and use $N'\ge(V-36)/D_m-2$. For $m\ge20$,

$$
\frac{V-N'm^3}{x^3}
\le\frac{3m+2}{m+2}+2+\frac{36}{D_m}<5,
\qquad
\frac{N'm^2}{x^3}<\frac xm<1+\frac1m.
$$

Thus the right side of (7) is less than $23V^{3/4}$, which is less than $V$ in the stated range. The same floor calculation shows that the actual moving cube of this one-fewer-point map is below $5V^{3/4}$; residual bases can only decrease it.

## The Picard-one consequence and the remaining operation

If $\rho(X)=1$, then $H$ is ample and every nonzero effective prime satisfies $H^2D=k_DV\ge V$. This contradicts (7) for any nonzero $R_{\rm ctr}$. Hence the map contracts no source prime.

Its moving cube is below $V$, so its finite normalization over $\mathbf P^3$ retains an extracted prime, by the established section-ring transfer argument in [normal-selector-feedback.md](normal-selector-feedback.md#the-target-repair-requirement). Its extraction image on $\mathbf P^3$ is nonzero and therefore big. Absence of a contracted source prime makes that target source-saturated; the intrinsic support theorem then proves (9) on every smooth birational target of the same field.

At arbitrary Picard rank, (7) instead gives an actual prime with $H^2D<V$ whenever a contraction occurs. It does not bound the number of $H^2$-null components, prove that $D$ is normal or uniruled, or bound the genus and singularity contributions of a possible subsequent contraction. An operation using this small degree must retain those issues. The prospective divisor-MMP step belongs to the companion volume route and is not claimed here as completed.

The new result is a source-Jacobian budget combined with the actual full-system span. It bounds the Picard-one contracted-prime sector and forces intrinsic big support for the specified high-volume variant. It supplies no smaller source selector or direct unrestricted Hodge bound, and it does not assert the same no-contraction conclusion for the unchanged point count $N$.
