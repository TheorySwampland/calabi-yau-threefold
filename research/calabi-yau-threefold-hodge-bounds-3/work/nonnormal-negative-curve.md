# Negative curve on an integral nonnormal member

Date: 2026-11-01. Continuation after the ninth batch. The normalization conductor extends the effective canonical correction used for normal members. Consequently any actual integral member that is generically smooth on its negative curves has only degree-one, contact-one negative source curves at $V>45$. There are at most two. The result does not require global normality, but it retains one possible conductor encounter and does not identify the first curve subtraction with the original complete first map. In particular an unmarked extra-sheet rational line remains possible. New deductions await separate mathematical review.

## Actual member and trace

Retain the smooth elliptic curve blowup

$$
\pi:W=\operatorname{Bl}_C X\longrightarrow X,
\qquad P=\pi^*H,\qquad E=\operatorname{Exc}(\pi),
\qquad M=P-E,\qquad Q=P-2E,
$$

with $HC=1$, $\deg N_{C/X}=0$, $K_W=E$, $H$ ample, $M$ nef, and $V=H^3>45$. Suppose

$$
S\in|Q|\text{ is integral and generically smooth along every }Q\text{-negative curve}.
\tag{1}
$$

In the retained split non-two-torsion, actual-quadratic-image-dimension-at-least-two setting, a general member has these properties by [base-curve adjunction](elliptic-base-curve-adjunction.md). The theorem below uses (1) directly; it does not require the four-unit contact bound or exclude the order-four diagonal case independently.

Factor its normalization and minimal resolution as

$$
T\xrightarrow{\mu}S^\nu\xrightarrow{\nu}S,
\qquad f=\nu\mu.
$$

Here the resolution is minimal as a resolution of the normal surface $S^\nu$. Put

$$
L=f^*(M|_S)=f^*\omega_S,\qquad B=f^*(E|_S),\qquad s=V-5>40.
$$

Adjunction and the actual blowup intersections give

$$
L\text{ nef},\qquad L^2=s,\qquad B^2=-1,\qquad LB=3.
\tag{2}
$$

Pullback under the proper birational map $f$ preserves these Cartier intersections even when $S$ is nonnormal.

## Effective conductor and exceptional correction

**Theorem.** With compatible canonical divisors there is an effective integral divisor $Z$ on $T$ such that

$$
\boxed{K_T=L-Z.}
\tag{3}
$$

Its nonexceptional part is the strict transform of the normalization conductor divisor. Its remaining part is supported on the exceptional curves of $\mu$. No seminormality, reduced-conductor, or $\mathbf Q$-Gorenstein assumption on $S^\nu$ is needed.

**Proof.** The integral Cartier surface $S$ is Gorenstein. The normal surface $S^\nu$ is Cohen–Macaulay. Finite duality gives

$$
\nu_*\omega_{S^\nu}
\simeq\mathcal Hom_S(\nu_*\mathcal O_{S^\nu},\omega_S).
\tag{4}
$$

For the precise finite-duality construction, see [Stacks Project, Lemma 48.11.4](https://stacks.math.columbia.edu/tag/0AX2); its affine relative canonical module is the Hom module in [Section 49.2](https://stacks.math.columbia.edu/tag/0BUK). If $A\subset\overline A$ is a local normalization inclusion in its fraction field, every $A$-linear homomorphism $\overline A\to A$ is multiplication by a fraction. Its value on $1$ lies in $A$, and the condition that it map $\overline A$ into $A$ identifies this module with the conductor $(A:\overline A)$.

Thus (4), using the invertibility of $\omega_S$, identifies the canonical sheaf upstairs with the conductor ideal times $\nu^*\omega_S$. On the normal surface this conductor module is rank-one reflexive, so it is $\mathcal O_{S^\nu}(-\Gamma)$ for an effective integral Weil divisor $\Gamma$. In codimension one,

$$
K_{S^\nu}=\nu^*K_S-\Gamma.
\tag{5}
$$

Let $\overline\Gamma$ be its strict transform on $T$. The divisor $Z=L-K_T$ therefore has the form

$$
Z=\overline\Gamma+\sum_i z_iF_i,
\tag{6}
$$

where the $F_i$ are the exceptional prime curves of $\mu$. The coefficients are integral because both $L$ and $K_T$ are Cartier on the smooth surface. This construction does not pull back the possibly non-Cartier Weil divisor $\Gamma$.

For each exceptional curve, minimality and adjunction give

$$
K_TF_i=2p_a(F_i)-2-F_i^2\ge0.
$$

Indeed the only negative possibility is a smooth rational $(-1)$-curve, absent on a minimal resolution. Since $LF_i=0$, equation (6) gives

$$
\sum_jz_j(F_jF_i)=-K_TF_i-\overline\Gamma F_i\le0.
\tag{7}
$$

The exceptional intersection matrix is negative definite with nonnegative off-diagonal entries, and its inverse is entrywise nonpositive. Multiplying (7) by that inverse gives $z_i\ge0$. Together with $\overline\Gamma\ge0$, this proves (3). $\square$

The conductor part can map to a curve on $S$. It is therefore incorrect to impose $LZ=BZ=0$ on the entire correction. Those orthogonalities hold for exceptional cycles, which are contracted to points; they need not hold for the nonexceptional conductor.

## Degree one without global normality

Let $D'\subset W$ be an integral $Q$-negative curve, and let $\overline D\subset T$ be its strict transform. Assumption (1) ensures that $\overline D$ is not a component of $Z$. Set

$$
k=L\overline D=MD'\ge0,\qquad
m=B\overline D=ED',\qquad z=Z\overline D\ge0.
$$

Since $QD'=k-m<0$, integrality gives $m\ge k+1$. The source degree is $d=HD=k+m$.

**Theorem.** Every such curve satisfies

$$
\boxed{k=0,\qquad m=d=1,\qquad\overline D\simeq\mathbf P^1.}
\tag{8}
$$

Its only two possible resolution types are

$$
\boxed{
(\overline D^2,Z\overline D)=(-2,0)
\quad\text{or}\quad(-1,1).
}
\tag{9}
$$

**Proof.** From (3) and adjunction,

$$
\overline D^2=2p_a(\overline D)-2-k+z\ge-k-2.
$$

Hodge index for the positive-square nef class $L$, applied to the projections of $B$ and $\overline D$ into $L^\perp$, now gives exactly

$$
s(m^2-k-2)\le k^2+6km+9k+18.
\tag{10}
$$

If $m\ge2$, use $0\le k\le m-1$ to obtain

$$
s\le\frac{7m^2+m+10}{m^2-m-1}\le40,
$$

contradicting (2). Hence $m=1$ and $k=0$, giving $d=1$. The effective curve $\overline D$ is now $L$-null, so Hodge index gives $\overline D^2<0$. The exact adjunction equality becomes

$$
-\overline D^2+z=2-2p_a(\overline D).
$$

Its left side is positive. Thus $p_a(\overline D)=0$, and the two nonnegative-integer possibilities are precisely (9). An integral arithmetic-genus-zero curve on the smooth surface is a smooth rational curve. $\square$

The second case in (9) must be retained. The correction is no longer purely exceptional; parity from the Du Val situation does not eliminate a rational $(-1)$-curve meeting the conductor once.

## At most two actual negative curves

**Corollary.** There are at most two $Q$-negative curves. If two occur, their strict transforms on $T$ are disjoint rational $(-2)$-curves, and neither meets $Z$. If the $(-1,1)$ type occurs, it is the only negative curve.

**Proof.** All the strict transforms are $L$-null. For any finite collection their intersection matrix is negative definite, with diagonal entries $-1$ or $-2$ and nonnegative off-diagonal entries. Let $G$ be its negative and let $\mathbf1$ record their intersections with $B$. Projection of $B-(3/s)L$ to their span gives

$$
\mathbf1^{\mathsf T}G^{-1}\mathbf1\le1+\frac9s<\frac32.
\tag{11}
$$

The inverse is entrywise nonnegative. Its diagonal entry is at least the reciprocal of the corresponding diagonal entry of $G$, hence at least $1/2$. Thus there are at most two curves. A $(-1)$-curve together with any other would contribute at least $1+1/2$, contrary to (11). Two $(-2)$-curves that intersect must have intersection one by negative definiteness; the inverse of their negative Gram matrix has total sum two, also impossible. $\square$

This count concerns the current actual member and divisor. It is not a proof that an arbitrary sequence of extractions preserves the same integral nonnormal surface or terminates.

## The unmarked rational line remains distinct from a contracted fibre

The degree in (8) is the degree after subtracting contact with $C$:

$$
MD'=HD-m_D=0.
$$

It is not the moving degree of the original complete first map. On the ordinary first graph that moving degree subtracts the original finite base conditions, not the intersection with $C$. Therefore (8) does not by itself exclude every extra normalization-sheet curve.

In the retained reduced-base first-map setting the source curve has one of two forms:

* If its first image is constant, it is an unselected smooth rational degree-one fibre component. Its normalization is rational by (8), so it is not a selected elliptic witness. The inherited genus-saturated fibre/source result supplies the smooth source curve and its single original base point.
* If its first image is nonconstant, it avoids every original complete base point and is a smooth rational curve mapped isomorphically to a line in the raw exceptional plane. It meets $C$ transversely once, at a point different from $p$.

For the second assertion, pull the complete restricted linear series to the normalization. It has total degree one. An original base point would consume at least one degree and leave a constant moving map, so none can occur. The complete restriction is consequently basepoint-free of rank two and gives a finite degree-one morphism $D\to\mathbf P^1$. Since the target is normal, that finite birational morphism is an isomorphism. Finally $m_D=1$ gives a single transverse contact with the smooth curve $C$. The curve is unmarked because it contains no point of $B_0$.

Thus all higher-degree extra-sheet negative curves have been excluded without global normality. A possible unmarked rational line is the precise extra-sheet remainder. Applying the intrinsic bound in [bounded-conductor-branch.md](bounded-conductor-branch.md) with $k=0$ independently gives geometric genus zero and no intrinsic singularity away from $C$; the degree-one finite-map argument above strengthens this to smoothness everywhere.

## What a normal neighborhood supplies

If $S$ is normal on a neighborhood of a negative curve, any correction met by its strict transform is an exceptional canonical cycle of an isolated normal hypersurface point. The local Yau inequality and the Cartier projection argument in [normal-surface repair](elliptic-normal-surface-repair.md#yaus-inequality-excludes-the-noncanonical-encounter) then exclude the $(-1,1)$ alternative. The proof uses only that local exceptional fibre together with the global Cartier classes $L,B$, so nonnormality elsewhere does not affect this exclusion.

The curve consequently avoids every non-Du-Val point in that neighborhood, and its smooth ambient centre and local crepant extraction are those of the normal-member repair theorem. This provides a local sufficient condition for operating on it. The global finite repair theorem still requires the hypotheses that keep subsequent centres away from the unresolved conductor.

Without such a normal neighborhood, $Z\overline D=1$ can be a genuine intersection with a nonexceptional conductor component. Yau's inequality for the exceptional fundamental cycle of a normal isolated surface singularity does not apply to that component. The effective correction and the Hodge bound alone therefore leave this case open.

## Remaining conductor gate

An integral member generically smooth along its negative curves now gives a two-curve inventory with source degree and elliptic contact both equal to one. The unrestricted higher-degree extra-sheet sector is removed, and a possible conductor encounter is unique with total correction intersection one. The original complete first map can still send that curve to an unmarked rational line; the $M$-null conclusion must not be replaced by first-map contraction.

Eliminating or repairing the unique $(-1,1)$ encounter with the nonexceptional conductor remains necessary for an unconditional extension of the normal-member repair. No source-volume or uniform Hodge bound is claimed.
