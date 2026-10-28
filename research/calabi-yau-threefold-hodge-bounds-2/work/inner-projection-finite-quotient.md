# A finite quotient from an inner point projection

Date: 2026-10-28. Starting state: `876fc24`. Status: new projection, contraction, and degree-divisibility deductions, with proofs below and pending separate mathematical review. The inherited minimum-selector atomicity and bounded-volume results retain their recorded evidence status. No nonbirational centre is produced for every source.

## Result

Let $X$ be a smooth strict projective Calabi–Yau threefold, and let $H$ be very ample. Write $r=h^0(X,H)$ and assume

$$
r\ge6,\qquad h^0(X,H-D)\le1
\quad\text{for every prime divisor }D\subset X.
\tag{1}
$$

The second hypothesis is the inherited section atomicity of an actual minimum movable-volume selector in the stated nonfibred class. It is retained explicitly: very ampleness alone does not imply it.

Embed $X\subset\mathbf P^{r-1}$ by the complete system. Choose a point $p\in X$ such that no line contained in $X$ passes through $p$. Project from $p$, let $T$ be the image, and let $Y$ be its normalization. The blowup $\pi:W=\operatorname{Bl}_pX\to X$ resolves the projection. Suppose its degree $e=[\mathbf C(X):\mathbf C(T)]$ is greater than one.

**Theorem A.** The normalized projection $g:W\to Y$ is finite flat, $Y$ is smooth and projective, and

$$
\boxed{e\in\{2,4\}.}
\tag{2}
$$

There is a projective birational contraction $h:Y\to Y_0$ and a finite degree-$e$ morphism $f:X\to Y_0$ making the square commute:

$$
\begin{array}{ccc}
W&\xrightarrow{g}&Y\\
\pi\downarrow&&\downarrow h\\
X&\xrightarrow{f}&Y_0.
\end{array}
\tag{3}
$$

The normal threefold $Y_0$ is a $1/4$-lc $\mathbf Q$-Fano threefold, and

$$
\boxed{f^*(-K_{Y_0})\sim_{\mathbf Q}(e-1)H.}
\tag{4}
$$

In particular the actual source volume $H^3$ is absolutely bounded, hence so are the source Hodge numbers. No bound on $\rho(X)$ is required.

This replaces a rational projection with a finite morphism from the original smooth source while retaining its degree. Normalizing the projection image is part of the construction; normality of the possibly nonnormal embedded $T$ is not assumed.

**Theorem B.** Suppose instead that the complete very ample embedding of a smooth strict Calabi–Yau threefold is defined scheme-theoretically by quadrics. Every projection from one point of $X$ is birational. If the span $\Lambda$ of two distinct points meets $X$ in exactly those two reduced points, then projection from $\Lambda$ is either birational or has degree two. In the second case its deck involution is regular on $X$ and has a fixed divisor. Consequently $X$ admits a finite degree-two morphism to a uniruled quotient and belongs to a uniformly Hodge-bounded class.

Theorem B does not require (1). It requires actual quadratic equations for the embedded source; it is not a statement about an arbitrary source with a quadratic relation or a section ring generated in degrees one and two.

## Input and source boundary

The section-atomicity input is recorded in [the minimum-selector prime-degree argument](../../calabi-yau-threefold-hodge-bounds/work/minimum-selector-positive-prime-degree.md#restriction-to-an-arbitrary-prime). Its consequences are used only where identified below. The bounded-source-volume implication is the inherited [movable-volume theorem](../../calabi-yau-threefold-hodge-bounds/work/movable-volume-saturation.md).

The external inputs are faithful-flat descent of regularity, [Stacks Project, Lemma 10.164.4](https://stacks.math.columbia.edu/tag/07NG), the uniruledness criterion [Boucksom–Demailly–Păun–Peternell, Corollary 0.3](https://arxiv.org/pdf/math/0405285#page=2), and [Birkar, *Singularities of linear systems and boundedness of Fano varieties*, Theorem 1.1](https://arxiv.org/pdf/1609.05543#page=2). The final step of Theorem B uses the inherited [bounded-degree uniruled-morphism theorem](../../calabi-yau-threefold-hodge-bounds/work/bounded-degree-rationally-connected-map.md#uniruled-and-ramified-target).

The argument below concerns a smooth source embedded by $H$ itself. It does not replace a possibly singular ample model by a smooth embedding, and does not assert that a generated multiple of a minimum selector still satisfies (1).

## The graph and its normalization

Put $E=\pi^{-1}(p)\simeq\mathbf P^2$ and $L=\pi^*H$. The hyperplanes through $p$ have base ideal $I_p$, so their resolved system is generated and has class

$$
D=L-E.
\tag{5}
$$

The exceptional plane maps isomorphically to the plane of tangent directions at $p$. A positive-dimensional fibre away from $E$ must be the strict transform of a line through $p$ contained in $X$. The no-line hypothesis therefore makes the projection $W\to T$ finite. In particular its image is three-dimensional.

Normalization is finite in characteristic zero. Since $W$ is normal, its map to $T$ factors through $Y$, and the factor $g:W\to Y$ remains finite. The normalization $Y$ is projective. Write

$$
A=\nu^*\mathcal O_T(1),\qquad g^*A=D,
\tag{6}
$$

where $\nu:Y\to T$ is the normalization. The line bundle $A$ is ample and generated.

The blowup of the ambient projective space at $p$, viewed over the projection target, is the projective bundle of one-dimensional quotients of $\mathcal O\oplus\mathcal O(1)$. Base change to $Y$ therefore gives a closed embedding

$$
W\hookrightarrow P:=\mathbf P_Y(\mathcal O_Y\oplus A),
\qquad \xi|_W=L,
\tag{7}
$$

where $\xi=\mathcal O_P(1)$. Indeed the original graph is closed in the ambient blowup, and its factorization through the separated finite normalization gives a closed graph in the base change. Let $s:P\to Y$ denote the bundle projection.

At any point of $Y$, choose a local trivialization of this $\mathbf P^1$-bundle and a constant infinity point avoiding the entire finite fibre of $W$. Properness permits shrinking the base so that the infinity section misses $W$ throughout this neighbourhood. On that affine chart the coordinate ring of $W$ is generated over the normal base ring $R$ by one element $w$.

The element $w$ is integral. The coefficients of its monic minimal polynomial over $\operatorname{Frac}(R)$ are integral over $R$, hence belong to $R$ by normality. Monic division then gives

$$
\mathcal O_W(U)\simeq R[w]/(w^e+a_1w^{e-1}+\cdots+a_e).
\tag{8}
$$

Thus $g$ is finite flat of degree $e$. Since $W$ is smooth, faithful-flat descent of regularity makes $Y$ smooth. This local argument uses an affine chart avoiding each whole fibre; it does not assume the projection is globally an affine monic cover.

## The unique divisor above the tangent plane

Let $B=g(E)$. The composite $E\to Y\to T$ is an isomorphism onto the tangent-direction plane $\Pi\subset T$. Consequently $E\to Y\times_T\Pi$ is a section of a finite separated map and is a closed immersion. Hence

$$
B\simeq E\simeq\mathbf P^2,
\tag{9}
$$

as reduced schemes. Because $Y$ is smooth, $B$ is Cartier.

Suppose another prime divisor $F\subset W$ maps onto $B$. Its pushforward $F_X$ is a prime on $X$, since $E$ is the only $\pi$-exceptional divisor. The $r-4$ independent linear forms vanishing on $\Pi\subset\mathbf P^{r-2}$ give independent sections of $H$ whose divisors all contain $F_X$. They therefore give

$$
h^0(X,H-F_X)\ge r-4\ge2,
$$

contrary to (1). Finiteness of $g$ excludes smaller images for components of $g^{-1}(B)$. Thus $E$ is the only prime over $B$. Its residue degree is one by (9), so the degree formula at the generic point of $B$ yields

$$
\boxed{g^*B=eE.}
\tag{10}
$$

In particular,

$$
A|_B\simeq\mathcal O_{\mathbf P^2}(1),
\qquad \mathcal O_B(B)\simeq\mathcal O_{\mathbf P^2}(-e).
\tag{11}
$$

This is the sole use of minimum-selector atomicity in Theorem A. Without it there may be a genuine source divisor over the tangent plane, and (10) fails.

## Adjunction and contraction of the plane

The section $S_0\subset P$ corresponding to the quotient $\mathcal O_Y\oplus A\to\mathcal O_Y$ has $\xi|_{S_0}=0$. Its intersection with $W$ is the reduced exceptional divisor $E$, because it is the ambient exceptional divisor of the point blowup. The relative degree of $W$ in $P$ is $e$. Restricting its Cartier class to $S_0\simeq Y$ therefore gives the exact class

$$
W\sim e\xi+s^*B.
\tag{12}
$$

The relative canonical bundle of $P$ is $-2\xi+s^*A$. Since $K_W=2E$, adjunction gives

$$
2E=(e-2)L+g^*(K_Y+A+B).
\tag{13}
$$

Put

$$
Q=A+\frac1eB.
\tag{14}
$$

Equations (5), (6), and (10) give $g^*Q=L$. Substituting in (13), and using injectivity of finite pullback modulo rational linear equivalence, yields

$$
\boxed{K_Y\sim_{\mathbf Q}-(e-1)Q+\frac{3-e}{e}B.}
\tag{15}
$$

The divisor $Q$ is nef and big. It is also semiample: choose a Cartier multiple; its pullback is a multiple of the semiample $L$, and norms of sections chosen nonzero at an entire finite fibre prove semiampleness downstairs. Moreover

$$
Q^3=H^3/e>0,\qquad Q|_B\equiv0.
\tag{16}
$$

Every prime divisor $C\ne B$ has $Q^2C>0$. Indeed $g^*C$ has a component other than $E$, and pushing that component down to $X$ gives a prime of positive $H^2$-degree. Similarly, a curve has zero $Q$-degree exactly when it is contained in $B$: any curve over it has zero $L$-degree precisely when it lies in $E$.

The contraction defined by sufficiently divisible complete multiples of $Q$ therefore gives a normal projective $Y_0$ and a birational morphism

$$
h:Y\to Y_0
$$

whose exceptional locus is exactly $B$, contracted to one point. Write $Q=h^*Q_0$ with $Q_0$ ample rational Cartier. Pulling this defining system to $W$ gives a generated system in a multiple of $L$, so it descends through $\pi$ to a morphism $f:X\to Y_0$. It satisfies $f^*Q_0\sim_{\mathbf Q}H$. Since $H$ is ample, $f$ has no positive-dimensional fibre and is finite. Its generic degree is the original $e$.

Pushing (15) to $Y_0$ gives

$$
K_{Y_0}\sim_{\mathbf Q}-(e-1)Q_0,
\qquad
K_Y=h^*K_{Y_0}+\frac{3-e}{e}B
\tag{17}
$$

for compatible canonical divisors. This proves (4) and the Fano property once the singularity bound below is included. It also identifies the discrepancy of the extracted plane exactly.

Before using any boundedness theorem, (15) already gives

$$
K_YQ^2=-(e-1)Q^3<0.
\tag{18}
$$

The canonical divisor of $Y$ is consequently not pseudoeffective, so $Y$ is uniruled by the cited criterion. In particular $H^3(Y,\mathcal O_Y)=0$.

## The canonical form forces the degree to divide four

The exact sequence of the divisor (12) on $P$, together with the standard projective-bundle pushforward, gives

$$
0\longrightarrow\mathcal O_Y
\longrightarrow g_*\mathcal O_W
\longrightarrow\bigoplus_{i=1}^{e-1}\mathcal O_Y(-iA-B)
\longrightarrow0.
\tag{19}
$$

Here relative duality gives

$$
R^1s_*\mathcal O_P(-e\xi-s^*B)
=\bigoplus_{i=1}^{e-1}\mathcal O_Y(-iA-B).
$$

The finite-flat trace splits the left inclusion in (19). Hence, as an $\mathcal O_Y$-module,

$$
g_*\mathcal O_W\simeq
\mathcal O_Y\oplus\bigoplus_{i=1}^{e-1}\mathcal O_Y(-iA-B).
\tag{20}
$$

Blowing up a point preserves $h^3(\mathcal O)$, so $h^3(W,\mathcal O_W)=1$. Serre duality on smooth $Y$, (18), and (20) imply

$$
1=\sum_{i=1}^{e-1}h^0(Y,K_Y+iA+B).
\tag{21}
$$

For $i<e-1$, equation (15) gives

$$
(K_Y+iA+B)Q^2=-(e-1-i)Q^3<0,
$$

so these summands vanish. Thus the integral line bundle

$$
M=K_Y+(e-1)A+B
\sim_{\mathbf Q}\frac{4-e}{e}B
\tag{22}
$$

has a nonzero section. Its effective divisor has $Q^2$-degree zero. By the prime-divisor positivity proved above, it must be $nB$ for an integer $n\ge0$. Comparing (22) with this divisor, for example after intersection with $A^2$, gives

$$
n=\frac{4-e}{e},\qquad e(n+1)=4.
\tag{23}
$$

Since $e>1$, this proves $e=2$ or $e=4$. It also gives the exact linear identities

$$
e=2:\quad K_Y\sim-A;
\qquad
e=4:\quad K_Y\sim-3A-B.
\tag{24}
$$

Thus the degree bound is intrinsic to the actual canonical form and finite projection algebra. It does not require an asymptotic estimate for $H^3$, a small Chern ratio, or a guessed Galois structure. In particular the quartic case need not be Galois.

## Uniform source volume

The finite morphism $f:X\to Y_0$ has smooth source and degree $e\le4$. Since $K_{Y_0}$ is rational Cartier, write

$$
K_X=f^*K_{Y_0}+R_f,
\qquad R_f\ge0.
$$

For every divisorial valuation $v$ of $Y_0$, choose an extension $w$ to $X$ with ramification index $a\le e$. The finite-cover discrepancy identity gives

$$
A_{Y_0}(v)=\frac1a\bigl(A_X(w)+\operatorname{ord}_wR_f\bigr)
\ge\frac1e\ge\frac14.
\tag{25}
$$

This is the same elementary finite-map estimate recorded in [the earlier ramified finite-map argument](../../calabi-yau-threefold-hodge-bounds/work/bounded-degree-ramified-finite-map.md#uniform-singularity-bound). No Picard-rank assumption is used: the Fano property has already been proved in (17).

Let $C_F$ be a uniform anticanonical-volume upper bound for $1/4$-lc Fano threefolds, supplied by the cited boundedness theorem. Equation (4) and finite projection give

$$
\boxed{H^3=\frac{e}{(e-1)^3}(-K_{Y_0})^3\le2C_F.}
\tag{26}
$$

This bounds the actual very ample selector volume, so the inherited polarized or movable-volume Hodge bound applies. An alternative Hodge conclusion follows directly from the finite degree-at-most-four morphism to uniruled $Y_0$. No explicit numerical value for $C_F$ is asserted.

## A centre consisting of two points on a quadratic source

We prove Theorem B separately, without (1). Let $X\subset\mathbf P^{r-1}$ be the complete embedding by $H$ and assume it is cut out scheme-theoretically by quadrics.

A generic fibre of projection from one point $p\in X$ lies on a line through $p$. The projection is generically finite: otherwise such lines would cover $X$, contradicting its nonzero canonical form. A line not contained in $X$ meets a scheme defined by quadrics in length at most two. One point is the centre, so its residual generic degree is at most one. Thus every such inner projection is birational, even if some special fibres are contained lines.

Now let $\Lambda=\langle p_1,p_2\rangle$ meet $X$ in exactly the two reduced points. The full subsystem

$$
U=H^0(X,H\otimes I_{\{p_1,p_2\}})
\tag{27}
$$

has codimension two and that exact clean base scheme. Its blowup system is generated. The projection is generically finite: a positive-dimensional fibre in its plane would have a component of degree at most two, or be the whole plane, so positive-dimensional generic fibres would cover $X$ by rational curves. A generic fibre therefore lies in a plane containing $\Lambda$ with zero-dimensional intersection with $X$; two general restricted quadrics cut a complete intersection of length four containing the fibre scheme and the two reduced base points. Thus a nonbirational projection has degree exactly two.

Let $\tau$ be the corresponding birational deck involution. Birational self-maps of a smooth Calabi–Yau minimal model are isomorphisms in codimension one. Write $D_a=\operatorname{div}(a)$ for $a\in U$. Since $\tau$ fixes all ratios of these sections, the differences $\tau^*D_a-D_a$ are independent of $a$. Taking the coefficientwise minimum over $a$, and using the absence of any fixed prime in $U$, gives $\tau^*D_a=D_a$. In particular $\tau^*H\simeq H$.

The action on the full section ring of this ample line bundle makes $\tau$ regular on $X$. Choose its linearization so that all sections in $U$ lie in the positive eigenspace. The negative eigenspace of $H^0(X,H)$ has dimension $k=1$ or $k=2$.

If $k=1$, the positive projective eigenspace is a hyperplane, whose nonempty divisor intersection with $X$ is fixed pointwise. If $k=2$, the negative projective eigenspace is exactly the centre line $\Lambda$, so $p_1,p_2$ are isolated fixed points. Linearization of a finite-order automorphism at either point gives tangent action $(-1,-1,-1)$, hence $\tau$ acts by $-1$ on the global volume form. The positive projective eigenspace has codimension two and meets the projective threefold $X$ in dimension at least one. At any fixed point of an involution with volume character $-1$, the fixed-locus dimension is either zero or two. That positive-dimensional intersection therefore lies in a fixed divisor.

Thus in either case the finite quotient $X\to X/\tau$ has nonzero divisorial ramification. The inherited bounded-degree uniruled-morphism theorem gives the uniform Hodge bound. No bound on the number or geometry of fixed components is required.

More generally, for $s$ independent clean reduced point centres on a quadratically defined source, whenever the projection is generically finite with a zero-dimensional generic linear section, the same complete-intersection argument gives

$$
e\le2^s-s,\qquad e\deg T=H^3-s.
\tag{28}
$$

Quadratic generation need not survive projection, so the one-point conclusion cannot be iterated without checking that additional hypothesis.

## Remaining production requirement

For Theorem A, no-line points exist outside a proper closed subset: lines are parameterized by a projective finite-type Hilbert scheme, and if their union covered $X$ then $X$ would be uniruled. The theorem does not produce a nonbirational projection at any of these points. A source may have every such projection birational.

The finite-graph hypothesis remains essential for the local monogenic algebra and the smooth normalized target. If a chosen centre lies on contained lines, the resolved map can have positive-dimensional fibres, and none of (8), (10), or (20) is automatically retained after Stein factorization. For a general minimum selector, the separate problem of realizing $H$ as a very ample divisor on a smooth source also remains.

Theorem B instead shows that a quadratically defined source has no useful nonbirational one-point centre at all; a clean two-point centre can only produce a bounded quadratic quotient. Neither theorem gives a universal source construction or resolves the unrestricted Hodge-bound proposition.
