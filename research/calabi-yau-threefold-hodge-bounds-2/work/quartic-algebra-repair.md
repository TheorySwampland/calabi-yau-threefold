# Frobenius repair of the quartic canonical algebra

Date: 2026-10-28. Batch: continuation after `bd9e8da`. Status: automatic geometric splitting from the actual finite duality pairing, removal of the minimal-degree polarization assumption on a Hirzebruch target, original-field descent of a quadratic intermediate, and an exact fixed-part defect formula. A fixed part contracted by the canonical map is harmless. No vanishing theorem for its horizontal part, or replacement of every rational target by a Hirzebruch model preserving this algebra, is proved. The deductions below await separate mathematical review.

## The repaired source sector

Let $k=\mathbf C(t)$ and let $S/k$ be the actual smooth geometric generic surface of the original strict Calabi–Yau field $F=\mathbf C(X)$. Resolve its complete canonical map as

$$
h:S\longrightarrow T,
\qquad R=k(T)\subset F,
\qquad [F:R]=4,
\qquad K_S=h^*L+Z,
\quad Z\ge0.
\tag{1}
$$

Assume $q(S_{\bar k})=0$, $p=p_g(S_{\bar k})\ge30$, and $T$ is smooth and geometrically either $\mathbf P^2$ or a Hirzebruch surface. The actual image class $L$ is generated, nef and big, and defines a birational map to the complete canonical image. Set

$$
P=h_*Z.
\tag{2}
$$

**Theorem.** If $P=0$, the projective-plane target is impossible and there is an actual intermediate field

$$
\boxed{R\subset F_1\subset F,
\qquad [F_1:R]=[F:F_1]=2}
\tag{3}
$$

over the original $k$. No splitting, Galois, minimal-degree polarization, or vanishing of the entire resolved fixed divisor $Z$ is assumed. The quotient field $F_1$ has an RC complex threefold model except possibly when a balanced geometric $\mathbb F_0$ polarization has Galois-exchanged rulings. In that case (3) still supplies an actual involution fixing $R$, with no RC assertion about that particular quotient.

For the retained jet setting of [ruled-target-production.md](ruled-target-production.md), every such involution fixes all ratios in the actual adjoint space. The inherited packing theorem therefore gives the already bounded range $H^3<256^4$ in every case of the theorem, including the balanced twist.

The condition $P=0$ concerns only fixed curves whose images are curves on $T$. It allows arbitrary fixed curves contracted by $h$.

## The actual defect of finite duality

Take the Stein factorization

$$
S\xrightarrow{\pi}Y\xrightarrow{q}T.
$$

The normal surface $Y$ is Cohen–Macaulay. Since $T$ is smooth, $q$ is finite flat of degree four, and

$$
\mathcal A=q_*\mathcal O_Y,
\qquad N=\omega_T\otimes L^{-1}
$$

are respectively a rank-four algebra bundle and a line bundle. The section in (1) induces an $\mathcal A$-linear injection

$$
\Theta:\mathcal A\longrightarrow\mathcal A^\vee\otimes N,
\qquad
b(a_1,a_2)=\lambda(a_1a_2),
\quad \lambda=\Theta(1).
\tag{4}
$$

Here one pushes the canonical section through $\pi_*\omega_S\subset\omega_Y$ and applies finite duality. The pairing is symmetric and generically perfect. This is a dualizing pairing, not the ordinary trace pairing, which may degenerate simply because a cover is ramified.

At a target DVR, the cokernel length of (4) is the sum of the orders of the fixed canonical section at the extension DVRs, weighted by their residue degrees. Equivalently, its determinant is the norm of that section relative to a local dualizing generator. Thus

$$
\boxed{
\operatorname{div}(\det\Theta)=q_*\pi_*Z=P,
\qquad
\mathcal O_T(P)\simeq(\det\mathcal A)^{-2}\otimes N^{\otimes4}.
}
\tag{5}
$$

This identifies precisely the failure of perfect duality caused by the actual fixed part. Dividing a common target factor $B$ from $\lambda$ subtracts $4B$ from this determinant divisor, when that division is regular; the identity does not assert that all of $P$ is a common factor.

If $P=0$, (4) is an isomorphism everywhere. A determinant of a bundle map on the smooth surface cannot have an isolated zero without a divisorial zero. The corresponding $\mathcal A$-module isomorphism gives

$$
\omega_Y\simeq q^*L.
\tag{6}
$$

All components of $Z$ are then $\pi$-exceptional. The equality $K_S=\pi^*K_Y+Z$ proves that $Y$ is Gorenstein canonical. Its irregularity and canonical section space agree with those of $S$. In particular, the exact finite canonical algebra is recovered on $Y$ even if the chosen resolution $S$ had nonzero exceptional fixed curves. This is the reduction used in the theorem.

There is no degree-one section enlargement hidden in normalization. In (1), multiplication by the fixed section injects $H^0(T,L)$ into $H^0(S,K_S)$, while the $p$ ambient canonical sections already lie in $H^0(T,L)$. Hence

$$
h^0(T,L)=p.
\tag{7}
$$

This does not by itself make an arbitrary normalized image smooth or make $P$ vanish.

## Splitting comes from multiplication

Work first over $\bar k$ with the exact finite cover (6), on any smooth rational projective target $T$. Finite duality gives an isomorphism of $\mathcal A$-modules

$$
\Theta:\mathcal A\xrightarrow{\sim}\mathcal Hom(\mathcal A,N).
\tag{8}
$$

The corresponding perfect symmetric pairing is still $b(a_1,a_2)=\lambda(a_1a_2)$. Since $H^0(T,N)=0$, one has $\lambda(1)=0$.

Let $\tau:\mathcal A\to\mathcal O_T$ be the ordinary algebra trace, with $\tau(1)=4$. Under (8), the map

$$
N\longrightarrow\mathcal Hom(\mathcal A,N),
\qquad n\longmapsto[a\mapsto\tau(a)n/4]
$$

defines $j:N\to\mathcal A$ satisfying $\lambda(j(n))=n$. The span of the unit and $j(N)$ is a nondegenerate rank-two subbundle $\mathcal H\simeq\mathcal O_T\oplus N$. In local frames its pairing matrix is

$$
\begin{pmatrix}0&1\\1&\alpha\end{pmatrix}.
$$

Its orthogonal complement $\mathcal E$ gives an intrinsic decomposition and a perfect symmetric form

$$
\mathcal A\simeq\mathcal O_T\oplus\mathcal E\oplus N,
\qquad
Q:\mathcal E\xrightarrow{\sim}\mathcal E^\vee\otimes N.
\tag{9}
$$

Within the original smooth minimal-degree setting, the bundle decomposition in (9) is [Gallego–Purnaprajna, Proposition 1.3](https://arxiv.org/pdf/math/0302045#page=5). The trace-dual construction above proves it directly from the actual algebra and does not require a minimal-degree embedding. The new restriction is its perfect **symmetric** rank-two pairing.

Taking determinants gives $(\det\mathcal E)^2\simeq N^2$. The Picard group of a smooth rational surface is torsion-free, so $\det\mathcal E\simeq N$. Compare $Q$ with the alternating determinant pairing $\omega$ and put $J=\omega^{-1}Q$. Then

$$
\operatorname{tr}J=0,
\qquad
J^2=\delta\operatorname{id},
\qquad
\delta=-\det J\in\bar k^*.
$$

The two eigenprojectors $(1\pm J/\sqrt\delta)/2$ are global rank-one projectors. Therefore

$$
\boxed{
\mathcal A_{\bar k}
\simeq\mathcal O_T\oplus\mathcal O_T(-U)
\oplus\mathcal O_T(-V)\oplus\mathcal O_T(-U-V),
\qquad U+V=L-K_T.
}
\tag{10}
$$

This is automatic geometric splitting. It does not claim that either eigenline or the square root used to describe it is already defined over $k$. The quadratic algebra will be descended separately below. In particular, arbitrary nonsplit Ulrich extensions cannot occur as the middle bundle of this exact canonical algebra.

## An arbitrary Hirzebruch polarization

Let $T_{\bar k}=\mathbb F_e$ and write

$$
L=aC_0+mf,\qquad a\ge1,\qquad m\ge ae.
$$

If $e=0$, bigness also gives $m\ge1$. Write $U=uC_0+bf$ and $V=vC_0+cf$. By (10),

$$
u+v=a+2,\qquad b+c=m+e+2.
\tag{11}
$$

Completeness and geometric regularity give

$$
H^0(L-U)=H^0(L-V)=0,
\qquad H^1(-U)=H^1(-V)=0.
\tag{12}
$$

Both $u,v$ are positive. Indeed, if $u\le0$, the first vanishing forces $b\ge m+1\ge2$. But the ruling pushforward of $\mathcal O(-U)$ contains $\mathcal O_{\mathbf P^1}(-b)$, so the second vanishing forces $b\le1$.

If both $u,v\le a$, completeness forces $b,c\ge m+1$, hence $m\le e$. This contradicts $m\ge ae$ when $a\ge2,e>0$, and contradicts $m\ge1$ when $e=0$. When $a=1$, two positive coefficients summing to three cannot both be at most one. Thus, after relabeling,

$$
u=1,\qquad v=a+1.
$$

Now completeness gives $b\ge m+1$. Serre duality and the ruling calculation for $H^1(-V)$ give $c\ge ae+1$. Comparing their sum with (11) yields

$$
\boxed{(a-1)e=0.}
\tag{13}
$$

If $e>0$, this forces $a=1$, and

$$
U=C_0+(m+1)f,\qquad V=2C_0+(e+1)f.
\tag{14}
$$

The nef nonample possibility $m=e$ cannot occur at high $p$. Put $D=q^*C_0=\sum r_iE_i$. Then $\sum r_if_i=4$ and $K_YE_i=0$. On a crepant resolution of the canonical surface $Y$, Hodge index and adjunction make each strict transform $E_i'$ a smooth $(-2)$-curve. Numerical pullback through Du Val singularities therefore gives $E_i^2\ge-2$, while intersections of distinct primes are nonnegative. Consequently

$$
-4e=D^2
\ge-2\sum r_i^2
\ge-2\left(\sum r_i\right)^2
\ge-32.
$$

Thus $e\le8$ and $p=e+2\le10$, contrary to $p\ge30$. We are in the ample case $m\ge e+1$. The [normality calculation already established for (14)](subfield-replacement-production.md#normality-bounds-the-scroll-invariant) gives $e\le2$: for $e\ge3$ it makes $v/t_0$ integral but not regular in the free algebra basis at $C_0$. Hence $m>2e+1$, and multiplication preserves

$$
\mathcal B_V=\mathcal O_T\oplus\mathcal O_T(-V).
\tag{15}
$$

If $e=0$, (11)–(12) instead give

$$
\boxed{U=(1,m+1),\qquad V=(a+1,1)}
\tag{16}
$$

in the two ruling classes. For $m\ge2$,

$$
H^0(2V-U)=H^0(2a+1,1-m)=0,
\qquad H^0(V-U)=H^0(a,-m)=0,
$$

so (15) is again a subalgebra. If $m=1$, then $a\ge14$ and the two rulings can be interchanged. When $a,m\ge2$, both $\mathcal B_U$ and $\mathcal B_V$ are quadratic subalgebras.

Every produced quadratic subalgebra is normal: it is saturated in the normal algebra $\mathcal A$, and $\mathcal A\cap\operatorname{Frac}(\mathcal B)=\mathcal B$. Its quotient surface has canonical class $q_1^*(-f)$ in (14), or $q_1^*((a-1)C_0-f)$ in (16). The latter has negative intersection with the nef class $q_1^*C_0$. Together with irregularity zero, inherited from $S$, this makes a smooth geometric quotient rational.

For comparison, a projective-plane target gives $L=\mathcal O_{\mathbf P^2}(m)$ and $U+V=\mathcal O(m+3)$. Completeness forces both line degrees to be at least $m+1$, so $2m+2\le m+3$. Thus $m=1$ and $p=3$, excluding this target at $p\ge30$.

## Actual-field descent, including the balanced twist

For $e>0$, the negative section and ruling descend. On geometric $\mathbb F_0$, unequal polarization degrees distinguish its two rulings. Tsen's theorem then splits their genus-zero bases over $k=\mathbf C(t)$ and gives the actual split Hirzebruch model and line classes.

In these cases the line used in (15) is distinguished inside $\mathcal A/\mathcal O_T$: its Hom space to that quotient is one-dimensional, since the Hom spaces to the other two line summands vanish. It therefore descends without choosing either Frobenius eigenvalue over $k$. Its inverse image with the unit is an actual quadratic subalgebra. The normal quotient spreads to an RC complex threefold by [Graber–Harris–Starr, Corollary 1.3](https://arxiv.org/pdf/math/0109220#page=3), as in the preceding construction.

The remaining case is $e=0,a=m\ge2$, with Galois possibly exchanging the two rulings. Both quadratic subalgebras from (16) exist geometrically and are distinct, so $F\bar k/R\bar k$ is biquadratic. Their line classes uniquely identify their unordered pair in the trace-zero algebra. Semilinear Galois action preserves that pair, and therefore fixes the third quadratic intermediate field. Since $F/k$ is regular, descent of this invariant rank-two subalgebra of $F\bar k$ gives (3) inside the original $F$.

The third quotient can have positive canonical class on its generic surface. Only the actual involution fixing $R$, not an RC assertion, is used for the packing conclusion in this balanced twisted case.

## Remaining actual defect

The repaired result removes the assumed geometric splitting, the minimal-degree polarization, and the requirement that every fixed curve disappear on the chosen resolution. It also distinguishes normalization from section enlargement via (7).

For the actual retained image, the separate [normal-image theorem](ruled-height-repair.md#the-generic-complete-image-is-normal-with-rational-singularities) now proves normality, projective normality, Cohen–Macaulayness and rational singularities. That result removes the raw-image normalization problem; it does not make the target smooth or make the fixed-part determinant in (5) vanish.

For a general retained canonical map, the pairing (4) need not be perfect: its actual determinant divisor $P=h_*Z$ can be positive. The trace-dual section then acquires poles, and the nondegenerate rank-two bundle used in (9) is not automatically a global algebra summand. Formula (5) keeps this obstruction on the actual smooth target, including its horizontal and vertical components; it is not a proof of their boundedness or removal.

Nor does a surface MMP preserve (1) with an effective fixed part and the same complete section lattice after every target contraction. The current normal rational image can have a smooth model that is a genuine blowup rather than a Hirzebruch surface with the required class. These two remaining geometric requirements—control of $P$ and production of a compatible target—are not supplied by rationality or by the bounded relative degree of canonical-ring generators alone. No new field-index example or universal quartic replacement is asserted.
