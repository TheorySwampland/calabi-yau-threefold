# Bounded extra-sheet curve and its first-derivative residue

Date: 2026-11-01. Ninth-batch continuation from `65a0dc2`. Atomicity applied to an actual extra normalization-sheet curve and its union with the elliptic centre gives geometric genus at most three, or two for a nonlinear plane image, with intrinsic singularities away from the centre charged to the same bound. An explicit degree-six polar bounds the total first-derivative residue away from the centre by thirty-eight. For a smooth strict transform with two generic normal directions, at most two units of residue remain; a triple-point residue is excluded at large volume by an actual point blowup and Hodge index. These deductions are pending separate mathematical review. They do not infer bounded higher formal width or supply global normality of the member.

## Actual scope

Retain the ample, reduced-base, smooth genus-saturated minimum-selector setting of [the conductor-curve note](first-image-conductor-curve.md), including the split non-two-torsion elliptic witness $C=C_p$ and the actual quadratic-normal image $I$ of dimension at least two. Exclude the order-four diagonal pencil from every use of the four-unit contact budget. Assume $r=h^0(H)\ge8$ and $V=H^3>45$.

On $W=\operatorname{Bl}_C X$ write

$$
P=\pi^*H,\qquad E=\operatorname{Exc}(\pi),\qquad
M=P-E,\qquad Q=P-2E.
$$

Let $D\ne C$ be an integral curve in the base of

$$
U_2=H^0(HI_C^2)=H^0(H\mathfrak m_p^2)
$$

whose first image is nonconstant and lies on the selected raw plane. It is an actual extra normalization-sheet curve. Suppose it is $Q$-negative. Put

$$
d=HD,\qquad m=E D',\qquad k=d-m,
$$

where $D'\subset W$ is the strict transform. The first threshold and the negative-curve contact budget give

$$
1\le m\le4,\qquad m\le d\le2m-1,\qquad0\le k\le3,
$$

$$
\sum_Dm_D\le4,\qquad \sum_Dd_D\le7.
\tag{1}
$$

The [base-curve adjunction theorem](elliptic-base-curve-adjunction.md) already proves that a general $Q$-member is smooth at the generic point of every negative base curve. Thus the derivative examined below is not identically zero. General members are integral by atomicity and Bertini. They are normal and Du Val near $E$ when a negative curve is present, by the same note and the ruled-boundary argument. Normality away from that neighborhood is not assumed.

## Atomicity controls genus and intrinsic singularity

Let $f:\widetilde D\to D$ be the normalization and let $g=g(\widetilde D)$. Set

$$
\delta=p_a(D)-g,
\qquad
\rho=\operatorname{rank}\{H^0(X,H)\to H^0(D,H|_D)\}.
$$

Because the first image is a curve in a plane, $\rho=2$ for a line image and $\rho=3$ otherwise. Let $\delta_C$ be the sum of the local normalization defects at points of $D\cap C$, let $\delta_{\mathrm{away}}=\delta-\delta_C$, and let

$$
\ell=\ell(C\cap D).
$$

**Theorem.** The actual curve satisfies

$$
\boxed{p_a(D)\le d+1-\rho\le6,}
\tag{2}
$$

and, with $\epsilon=\ell+\delta_C-m\ge0$,

$$
\boxed{
g+\delta_{\mathrm{away}}+\epsilon
\le d+2-\rho-m=k+2-\rho.
}
\tag{3}
$$

In particular

$$
\begin{array}{c|c}
\text{raw image}&\text{intrinsic bound away from }C\\\hline
\text{line}&g+\delta_{\mathrm{away}}\le k\le3\\
\text{nonlinear plane curve}&g+\delta_{\mathrm{away}}\le k-1\le2.
\end{array}
\tag{4}
$$

Neither smoothness nor an lci hypothesis on $D$ is required.

**Proof.** The inherited [section-atomic Serre theorem](../../calabi-yau-threefold-hodge-bounds/work/section-atomic-serre-cohomology.md), in its recorded pending-review scope, gives $H^1(Z,H)=0$ for an actual scheme of dimension at most one when its complete restriction rank $\rho_Z$ satisfies $2\rho_Z<r-1$. Both $D$ and $C\cup D$ have restriction rank at most three, since $U_2$ vanishes on them. Thus

$$
H^1(D,H)=H^1(C\cup D,H)=0.
$$

Riemann–Roch on the integral curve gives $h^0(D,H)=d+1-p_a(D)\ge\rho$, proving (2). Since $HC=1$ and $p_a(C)=1$, the exact union sequence gives

$$
h^0(C\cup D,H)=\chi(C\cup D,H)=d+2-p_a(D)-\ell.
$$

Its actual restriction rank is at least $\rho$. Hence

$$
p_a(D)+\ell\le d+2-\rho.
\tag{5}
$$

The image of $I_C$ on $\widetilde D$ is an invertible ideal with colength $m$. Comparing $\mathcal O_D/I_C\mathcal O_D$ with $f_*\mathcal O_{\widetilde D}/I_Cf_*\mathcal O_{\widetilde D}$ shows that their cokernel has length at most $\delta_C$. Therefore $m\le\ell+\delta_C$. Substitute $p_a(D)=g+\delta_C+\delta_{\mathrm{away}}$ into (5) to obtain (3). $\square$

The raw map on $\widetilde D$ has a base divisor of degree $t\ge0$. If its finite map to the normalization of its plane image has degree $e$, and that plane image has degree $b$, then

$$
d=eb+t.
\tag{6}
$$

Riemann–Hurwitz and (4) consequently bound the total ramification by eighteen for a line image, and by eight for a nonlinear image: use $e\le7$, $g\le3$ in the first case, and $e\le3$, $g\le2$ in the second. These bounds retain the base divisor in (6).

There is also a concrete finite-type consequence. The published [Gallego–Purnaprajna very-ampleness theorem, Corollary 1](https://scispace.com/pdf/very-ampleness-and-higher-syzygies-for-calabi-yau-threefolds-4fj7cj0o0l.pdf) makes $8H$ very ample when $V>1$. Each $D$ is therefore embedded with degree $8d\le56$ and arithmetic genus at most six. Its linear span has dimension at most $56$, so these polarized integral curves occur in a finite union of Hilbert schemes in one fixed projective space. This is boundedness of the intrinsic polarized curve family; it does not bound the source threefold, its normal embedding, or its higher infinitesimal neighborhoods. The published bound is used here, rather than the stronger numerical bound in the earlier arXiv version.

## An actual degree-six polar

Use the retained exact even-conductor scope: the complete quadratic map is an immersion away from the selected elliptic conductor curves. A noncontracted first-image curve is not one of those selected contracted curves, so the quadratic map is immersive at its generic point.

Write $R_j=H^0(X,jH)$. For actual sections

$$
s\in U_2\subset R_1,\quad h\in R_1,\quad a,b\in R_2,
$$

define in any local frame the weighted Wronskian

$$
\begin{aligned}
\mathcal W(s,h,a,b)={}&s\,dh\wedge da\wedge db-h\,ds\wedge da\wedge db\\
&+2a\,ds\wedge dh\wedge db-2b\,ds\wedge dh\wedge da.
\end{aligned}
\tag{7}
$$

The frame-change terms cancel by the weighted Euler identity. Thus (7) is an actual global section of $K_X\otimes6H\simeq6H$.

**Theorem.** For a general actual $s$, its nonzero first derivative on the normalization of each negative extra-sheet curve has a common coefficient zero divisor $Z_D(ds)$ satisfying

$$
\boxed{\deg Z_D(ds)\le6d.}
\tag{8}
$$

The fixed contact divisor with $C$ is contained in $Z_D(ds)$. The total residue away from $C$, across all these curves, satisfies

$$
\boxed{
\sum_D\deg Z_D(ds)|_{\widetilde D\setminus f^{-1}(C)}
\le6\sum_Dd_D-\sum_Dm_D\le38.
}
\tag{9}
$$

The total including the contact divisor is at most forty-two.

**Proof.** Along $D\subset(s=0)$, (7) is a contraction of $ds$ with a regular two-form. Choose $h$ nonzero at the generic point of $D$. On that chart,

$$
\mathcal W|_D=-h^5\,ds\wedge d(a/h^2)\wedge d(b/h^2).
$$

The complete quadratic coordinate differentials span the cotangent space at a general point. Since $ds$ is generically nonzero, $a,b$ can be chosen so that the displayed contraction is not identically zero. These nonvanishing conditions are open and can be met simultaneously for the finitely many negative curves. Pullback of this nonzero section to $\widetilde D$ has zero divisor of degree $6d$, containing the common coefficient zero divisor of $ds$. This proves (8).

Since $s\in I_C^2$, its derivative along its zero divisor belongs to $I_C\Omega_X(H)$. Pullback to $\widetilde D$ therefore contains the entire contact divisor of degree $m_D$. Remove these prescribed zeros to obtain the first inequality in (9). If there are $n$ curves in the sum, (1) gives

$$
6\sum d_D-\sum m_D
\le11\sum m_D-6n\le44-6n\le38.
$$

The empty collection is immediate. $\square$

Away from the original complete base and the quadratic immersion-failure locus, the ideal generated by all polars (7), with $s$ fixed, equals the coefficient ideal of $ds$ after pullback to the normalization. This follows because the quadratic coordinate differentials span the cotangent space there. Thus the polar detects the actual first-derivative scheme, including its multiplicity, rather than only locating a set of possible points.

No higher formal-width bound follows: the isolated surface equation $tx+y^N=0$ has a simple derivative zero along $(x=y=0)$ for every $N\ge2$. The polar counts the first derivative, not the Du Val index or an arbitrary higher normal coefficient.

## Two generic normal directions give at most two residue units

Suppose the actual strict transform $D'\subset W$ is smooth; this holds in particular when $D$ is smooth, without a transversality assumption on its intersection with $C$. Its genus is denoted by $g$. The actual first-normal image of $|Q|$ lies in

$$
F=N_{D'/W}^*\otimes Q|_{D'}.
$$

Assume this image generically spans both normal directions. Adjunction on the smooth threefold gives

$$
\deg N_{D'/W}=2g-2-m,
\qquad
\deg F=2d-3m-2g+2\le m-2g\le4.
\tag{10}
$$

Let $B_D$ be the largest effective divisor dividing every actual first-normal section. A nonzero determinant of two sections is divisible by $2B_D$, so

$$
\boxed{2\deg B_D\le\deg F\le4.}
\tag{11}
$$

After dividing by $B_D$, the actual evaluation has rank at least one everywhere and rank two off finitely many points. A general section avoids zero on the rank-two open set by the incidence dimension count, and avoids zero at each remaining rank-one point by choosing outside finitely many hyperplanes. Thus the first-derivative zero divisor of a general member is exactly $B_D$.

Consequently:

* If $m=1$, a general member is smooth along all of $D'$.
* If $m=2$ or $3$, there is at most one residue, and it is simple.
* If $m=4$, there are at most two simple residues, or one double residue.

At a simple residue, local coordinates with $D'=(u=v=0)$ and parameter $t$ give a nonzero $tu$ term after a linear change in the normal directions. The quadratic form has rank at least two. If the surface is normal near that point, equivalently has an isolated singularity there, the analytic splitting lemma gives a Du Val $A_n$ singularity. In particular this applies if no generically singular zero-contact base curve passes through the residue. A simple first derivative alone does not supply that normality condition.

## The double residue has one rigid numerical type

If $B_D=2q$, every inequality in (10)–(11) is an equality. Therefore

$$
\boxed{
m=4,\qquad d=7,\qquad D'\simeq\mathbf P^1,
\qquad QD'=-1,\qquad MD'=3.
}
\tag{12}
$$

The degree-zero bundle $F(-2q)$ has two global sections with nonzero determinant. They give a trivialization, so

$$
\boxed{
F\simeq\mathcal O_{\mathbf P^1}(2q)^{\oplus2},
\qquad N_{D'/W}\simeq\mathcal O_{\mathbf P^1}(-3)^{\oplus2}.
}
\tag{13}
$$

The entire actual first-normal image is the two-dimensional space $H^0(F(-2q))$. The curve uses all four contact units, so every other off-$E$ base curve has zero contact with $C$. A general member is smooth along $D'\setminus\{q\}$, and its derivative has exact order two at $q$. Hence its surface multiplicity at $q$ is at most three.

## An actual point blowup excludes the triple residue

**Theorem.** In the case (12)–(13), a general member cannot have multiplicity three at $q$ when $V\ge16$. No normality assumption away from $D'$ is required.

**Proof.** The known Du Val neighborhood of $E$ puts a possible triple point $q$ outside $E$. Suppose the multiplicity is three. In local coordinates $(t,u,v)$ with $D'=(u=v=0)$, the cubic leading form has a nonzero $t^2(\alpha u+\beta v)$ term, since the first derivative has exact order two. Its projective tangent cubic is consequently smooth at $[1:0:0]$, the tangent direction of $D'$.

Blow up that actual point, with exceptional plane $F_q$:

$$
\rho:W_1\to W,\qquad S_1=\rho^*S-3F_q,
\qquad L_1=K_{W_1}+S_1=\rho^*M-F_q.
$$

The strict transform $S_1$ is integral and smooth along the whole strict transform $D_1\simeq\mathbf P^1$: it was smooth along $D'\setminus\{q\}$, and smoothness of the tangent cubic at the indicated direction proves smoothness at its new point. The tangent cubic may be singular elsewhere.

The point blowup gives

$$
L_1^2S_1=V-8,\qquad L_1D_1=2,
\qquad D_1^2|_{S_1}=-4.
\tag{14}
$$

The last equality is adjunction along the smooth rational curve. Set $B=\rho^*E|_{S_1}$. Since $q\notin E$,

$$
B^2=-1,\qquad L_1B=3,\qquad BD_1=4.
\tag{15}
$$

Normalize and resolve $S_1$, choosing the resolution to be an isomorphism along its already-smooth curve $D_1$. Pullback preserves all Cartier intersections in (14)–(15). Put $A=V-8>0$. Hodge index applied to the projections of $B$ and $D_1$ into $L_1^\perp$ gives

$$
\left(4-\frac6A\right)^2
\le\left(1+\frac9A\right)\left(4+\frac4A\right).
$$

This is $12A\le88$, or $V\le46/3$, contradicting $V\ge16$. $\square$

Thus the sole double-residue case has surface multiplicity two in the retained high-volume range. This is a real restriction on the actual member, not a conclusion that its isolated double point is automatically canonical. The concurrent [normal-surface repair theorem](elliptic-normal-surface-repair.md) now applies to any actual integral normal member; in that situation it already excludes a negative curve with the numerical type (12). The point-blowup argument here is independent of global normality and remains useful precisely before that gate is known.

## Remaining gate

The intrinsic normalization has genus at most three, with at most three units of intrinsic singularity away from $C$; the nonlinear-image bounds are two. The actual degree-six polar controls at most thirty-eight first-derivative residue units away from $C$, across every negative extra-sheet curve, including generic-rank-one derivative systems. A smooth strict transform with generic rank two has the much smaller classification (11)–(13), and its potential triple point is excluded by the point-blowup theorem.

Generic rank two has not been proved for every extra-sheet curve. Singular strict transforms still require their intrinsic singularity analysis. Most importantly, a base curve with zero contact with $C$ can be generically singular for the whole system and can pass through one of the finite residues. The polar and the degree budget do not exclude that curve or supply global normality. The current normal-member repair theorem therefore retains a genuine global normality gate; no bounded formal-neighborhood or unrestricted Hodge conclusion is asserted here.
