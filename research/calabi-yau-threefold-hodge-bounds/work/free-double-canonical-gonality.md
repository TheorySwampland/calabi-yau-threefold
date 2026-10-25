# Canonical gonality on a free double

Date: 2026-10-25. Status: new actual-series production argument, pending separate mathematical review. On the small-model free-double interface, every smooth integral canonical curve has gonality at least twice the original minimum volume. The proof combines the actual Lazarsfeld–Mukai kernel, exact Picard restriction, and Zariski rounding; no freeness of the original selector or simple connectedness is assumed.

## Result

Let $X$ be a smooth strict projective Calabi–Yau threefold with no fibred smooth flop model. Let $H$ be an integral nef-big divisor attaining the minimum positive integral movable volume, with $V=H^3$. Assume its full-ring morphism $h:X\to Y$ is small and $|2H|$ is free and birational. For a very general smooth member $T\in|2H|$, put $A=H|_T$. The [exact free-multiple restriction theorem](canonical-section-riemann-roch-competitor.md#exact-lifting-on-a-free-multiple) gives

$$
A\text{ ample},\qquad A^2=2V,\qquad K_T=2A,
\qquad \operatorname{Pic}(X)\xrightarrow{\sim}\operatorname{Pic}(T).
\tag{1}
$$

Then every smooth integral curve $C\in|K_T|$ satisfies

$$
\boxed{\operatorname{gon}(C)\ge2V.}
\tag{2}
$$

The complete canonical system of $T$ is free: the ambient free sections of $2H$ generate its restriction $K_T$. Its general member is smooth and integral. Such a curve has genus $8V+1$.

In the actual source, $V\ge730$ and $7c_2(X)H<2V-24$ imply the assumptions above by the same free-double interface. In particular this includes $c_2(X)H\le V/8$. The theorem itself requires no numerical Chern condition once its geometric assumptions hold.

## The actual unstable series

Suppose a smooth integral $C\in|2A|$ has a base-point-free pencil of degree $k<2V$. Write $M=2A$, so $M^2=8V>4k$. The [actual Lazarsfeld–Mukai instability construction](minimum-selector-linear-pencil-transfer.md#the-surface-kernel-needs-only-its-positive-cone) supplies an integral divisor $Q$ such that

$$
\begin{gathered}
h^0(T,Q)\ge2,\qquad |Q|\text{ has no fixed component},\\
M-2Q\text{ lies in the positive cone containing }A,\\
k=MQ-Q^2+\ell,\qquad \ell\ge0.
\end{gathered}
\tag{3}
$$

Here $\ell$ is the length of the zero-dimensional quotient defect in the destabilizing sequence. The two sections of $Q$ are actual sections obtained by composing the destabilizing line with the two generators of the kernel. Their absence of a common divisor makes $Q$ nef on the smooth surface.

Set $e=AQ$ and $q=Q^2$. Equation (3) gives

$$
0<e<2V,\qquad q\ge0,\qquad q\ge2e-k.
\tag{4}
$$

The strict upper bound follows from $A(M-2Q)>0$; positivity follows from amplitude and the nonconstant series. Thus the destabilizer is an actual nef series, without any assumption about connected members or a square-zero class.

## Rounding produces a class of smaller degree

Put $R=2A-Q$. Then

$$
AR=4V-e>0,
\qquad
R^2=8V-4e+q\ge8V-2e-k>2V.
\tag{5}
$$

The positive square and positive intersection with $A$ place $R$ in the positive cone, so $R$ is big. Write its Zariski decomposition as $R=P+N$, with $P$ nef and big and $N\ge0$. Orthogonality and negative definiteness give

$$
P^2=R^2-N^2\ge R^2>2V,
\qquad AP\ge\sqrt{A^2P^2}>2V.
\tag{6}
$$

Take the effective integral correction $Z=\lfloor N\rfloor$. Since $Q+N=2A-P$ and $Z\le N$,

$$
\boxed{0<A(Q+Z)\le A(Q+N)=4V-AP<2V.}
\tag{7}
$$

By (1), the integral line bundle $Q+Z$ has an exact ambient lift $B\in\operatorname{Pic}(X)$. Therefore

$$
B|_T\simeq Q+Z,
\qquad 0<H^2B=\frac{A(Q+Z)}2<V.
\tag{8}
$$

This uses the full integral Picard isomorphism on the actual smooth double section. There is no base-resolution term to discard, and no separate ambient effectivity of $Q$ or $Z$ is needed.

## Every corrected section lifts

Set $D=2H-B$, so $D|_T=R-Z$. The [surface rounding vanishing theorem](zariski-rounding-section-lifting.md#surface-vanishing), applied with its integral nef-big divisor equal to $2A=K_T$, gives

$$
H^1\bigl(T,K_T+R-Z+jK_T\bigr)=0
\qquad(j\ge0).
\tag{9}
$$

This theorem permits arbitrary singularities of the fractional negative part. It uses Nadel vanishing and the finite support of the multiplier-ideal quotient; no klt condition on that fractional boundary is required.

The restriction term in the divisor sequence

$$
0\longrightarrow\mathcal O_X(D+2jH)
\longrightarrow\mathcal O_X(D+2(j+1)H)
\longrightarrow\mathcal O_T\bigl((D+2(j+1)H)|_T\bigr)
\longrightarrow0
\tag{10}
$$

is exactly the line bundle in (9). Hence $H^2(X,D)$ injects successively into $H^2(X,D+2mH)$. The far group vanishes for $m\gg0$: $H=h^*A_Y$ with $A_Y$ ample Cartier, the small morphism has fibers of dimension at most one, and therefore $R^2h_*\mathcal O_X(D)=0$. Serre vanishing on $Y$ kills the other terms of total degree two in the Leray spectral sequence.

Thus $H^2(X,D)=0$. Calabi–Yau Serre duality gives $H^1(X,B-2H)=0$, and restriction is surjective:

$$
H^0(X,B)\twoheadrightarrow H^0(T,Q+Z).
\tag{11}
$$

Since $Z\ge0$, multiplication by its fixed section injects $H^0(T,Q)$ into the right-hand side. Consequently $h^0(X,B)\ge2$. Removing the fixed divisor of $B$ produces a nonzero integral movable divisor $B_{\mathrm{mov}}$ with

$$
H^2B_{\mathrm{mov}}\le H^2B<V,
\tag{12}
$$

contrary to the [actual minimum mixed-degree inequality](minimum-selector-linear-pencil-transfer.md#the-mixed-degree-of-every-movable-divisor). This proves (2).

## Scope

The argument constructs the forbidden ambient movable class from any actual pencil of degree $k<2V$ on a canonical curve of the free double. It therefore excludes the entire unstable range $C^2>4k$ in this setting. It does not assert that a pencil in that range exists, produce an unrestricted competing nef class, or bound $V$ absolutely. Curves on the original degree-one section still require their own descent analysis.
