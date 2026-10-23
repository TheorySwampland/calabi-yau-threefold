# Rational null-prime deformation persistence

Date: 2026-10-23. Status: new deduction from line-bundle extension, adjunction and finitely many nef tests, pending separate mathematical review. A null prime with vanishing higher structure-sheaf cohomology persists uniquely through every sufficiently small smooth deformation carrying the minimum selector. A normal rational primitive type-III contraction persists as a primitive contraction with the same exceptional cube. Thus a generic smooth deformation does not turn the degree-seven/eight residual into the low-degree smoothing case.

## Result

Let $X$ be a smooth strict projective Calabi–Yau threefold and let $H$ be nef and big, with full-ring morphism

$$
f:X\longrightarrow Y,\qquad H=f^*A.
\tag{1}
$$

Let $E$ be an integral $f$-exceptional prime satisfying

$$
H^1(E,\mathcal O_E)=H^2(E,\mathcal O_E)=0.
\tag{2}
$$

In any sufficiently small smooth projective deformation $p:\mathcal X\to T$ of $X$, the line bundles $H$ and $\mathcal O_X(E)$ extend locally on $T$. Suppose the continued $H_t$ remains nef and big. Then $E$ has a unique effective continuation $E_t$, every sufficiently close $E_t$ is integral, and

$$
\boxed{
H_t^2E_t=0,\qquad E_t^3=E^3,\qquad
c_2(X_t)E_t=c_2(X)E.
}
\tag{3}
$$

Consequently $E_t$ is an exceptional prime for the full-ring morphism of $H_t$. If that morphism has fibres of dimension at most one, $E_t$ maps to a curve. If $E$ is normal, its nearby continuations are normal.

There is a stronger statement for an exposed divisor. Suppose

$$
g:X\longrightarrow Z
\tag{4}
$$

is primitive type III with normal rational exceptional divisor $E$. Then every sufficiently small smooth projective deformation of $X$ carries a primitive type-III contraction $g_t:X_t\to Z_t$ whose only exceptional divisor is $E_t$. Its image curve is rational, and

$$
\boxed{E_t^3=E^3.}
\tag{5}
$$

In particular a normal rational primitive divisor of degree seven or eight cannot enter the $E^3\le6$ smoothing range by such a deformation. This assertion concerns the same continued primitive contraction; it does not assert that every possible contraction of the deformed threefold is its continuation.

## Unique continuation of the divisor

Every divisor in smooth $X$ is Cartier, so $E$ is a projective Gorenstein surface even if it is not normal. Adjunction gives

$$
\mathcal O_E(E)\simeq\omega_E.
\tag{6}
$$

Serre duality and (2) imply $H^0(E,\omega_E)=H^1(E,\omega_E)=0$. The divisor sequence and the strict Calabi–Yau vanishings therefore give

$$
0\longrightarrow\mathcal O_X
\longrightarrow\mathcal O_X(E)
\longrightarrow\omega_E\longrightarrow0,
\qquad
h^0(X,\mathcal O_X(E))=1,\quad
H^1(X,\mathcal O_X(E))=0.
\tag{7}
$$

The line bundle $\mathcal O_X(E)$ extends because $H^2(X,\mathcal O_X)=0$; the extension is locally unique because $H^1(X,\mathcal O_X)=0$. Cohomology and base change applied to (7), together with upper semicontinuity, makes its direct image a line bundle on a sufficiently small base. Locally trivialize that line bundle. Its generating section cuts out a relative effective Cartier divisor $\mathcal E\subset\mathcal X$ with central fibre $E$. The section is nonzero on every fibre, and flatness follows from the relative Cartier criterion. The one-dimensional section space proves uniqueness, up to the irrelevant scalar multiplying the defining section.

Geometric integrality is open in this proper flat family, so $E_t$ remains integral after shrinking. The same openness applies to geometric normality when $E$ is normal. Triple intersection and the Chern pairing are constant in a smooth family, proving (3).

Write $f_t:X_t\to Y_t$ for the full-ring morphism of $H_t$ and $H_t=f_t^*A_t$. If $f_t(E_t)$ were a surface, the projection formula would give

$$
H_t^2E_t=A_t^2(f_t)_*E_t>0,
\tag{8}
$$

contradicting (3). Thus $E_t$ remains exceptional. The fibre-dimension hypothesis excludes contraction to a point.

This proof also explains why rationality of a resolution is not enough for an arbitrary nonnormal prime. The actual cohomology vanishings in (2) are used in (7); they cannot be replaced without further conductor information.

## Persistence of the primitive contraction

For a normal rational primitive type-III divisor, the conic-bundle classification gives rational double points on $E$, so (2) holds. The image $C$ is a smooth rational curve, and $-E$ is relatively ample for $g$. These are the structural properties used in [Gross, *Primitive Calabi–Yau Threefolds*, Theorem 1.1 and the blowdown construction in the proof of Theorem 1.7](https://arxiv.org/pdf/alg-geom/9512002#page=5). The argument below supplies an explicit finite collection of nef tests preserving primitivity.

Choose an ample Cartier divisor $B$ on $Z$ and put $D=g^*B$. Extend $D$ to the smooth family. A sufficiently divisible $qD$ is generated, and $H^1(X,qD)=0$ by nef-big vanishing. Base change preserves generation of this one multiple on a common neighbourhood. Hence the continued $D_t$ is nef, big and semiample and defines a birational contraction $g_t$ by its full ring.

As $-E$ is $g$-ample, choose an integer $b$ for which $bD-E$ is ample on $X$. Its continuation is ample near the central fibre. If $R\subset X_t$ is a curve contracted by $g_t$, then

$$
(bD_t-E_t)R=-E_tR>0.
\tag{9}
$$

A curve outside the effective divisor $E_t$ has $E_tR\ge0$. Thus every contracted curve lies inside $E_t$; there is no additional small exceptional locus. Moreover

$$
D_t^2E_t=0,\qquad D_tE_t^2=DE^2=-2B\cdot C<0.
\tag{10}
$$

The first equality forces contraction of $E_t$ to dimension at most one, while the second excludes contraction to a point. Thus $g_t$ is divisorial to a curve, with sole exceptional divisor $E_t$.

It remains to check relative Picard number one. Choose Cartier classes $B_1,\ldots,B_{\rho(X)-1}$ spanning $N^1(Z)_{\mathbf R}$ and write $D_i=g^*B_i$. Such a collection has the stated size because $g$ is primitive. For each $i$, take $b_i$ sufficiently large that both $b_iB+B_i$ and $b_iB-B_i$ are ample on $Z$. Their pullbacks

$$
b_iD+D_i,\qquad b_iD-D_i
\tag{11}
$$

are nef, big and semiample. Extend this finite collection of line bundles. For each choose one generated multiple; vanishing and base change preserve all these finitely many generation statements on one common neighbourhood. Their continuations are therefore nef.

For a $D_t$-null curve $R$, nefness in (11) gives $D_{i,t}R\ge0$ and $-D_{i,t}R\ge0$. Hence

$$
D_{i,t}R=0\quad\text{for every }i.
\tag{12}
$$

The $\rho(X)-1$ continued classes remain independent in a marked smooth family. The Picard number of a smooth strict Calabi–Yau threefold is $b_2$, which is constant in that family. Thus the space of numerical curve classes contracted by $g_t$ has dimension at most one. It is nonzero by (10), so $\rho(X_t/Z_t)=1$. This proves primitivity without an assertion that the entire nef cone is constant.

The normality of $E_t$ follows from the preceding section. Also $H^1(E_t,\mathcal O_{E_t})=H^2(E_t,\mathcal O_{E_t})=0$ by semicontinuity. Apply the normal primitive type-III conic-bundle classification to $g_t$. Its base curve has genus $h^1(E_t,\mathcal O_{E_t})=0$, hence is rational. Finally (5) is the flat intersection equality already proved.

## The classified nonnormal degree-seven surface

The rational nonnormal primitive case also satisfies (2), although rationality of the normalization by itself would not establish it. Its normalization is $S\simeq\mathbf F_3$; the conductor curve upstairs and the double curve downstairs are both $\mathbf P^1$, and the conductor map $\pi:\mathbf P^1\to\mathbf P^1$ is a double cover with two branch points. The conductor exact sequence is

$$
0\longrightarrow\mathcal O_E
\longrightarrow\nu_*\mathcal O_S
\longrightarrow Q\longrightarrow0,
\qquad
Q\simeq\pi_*\mathcal O_{\mathbf P^1}/\mathcal O_{\mathbf P^1}
\simeq\mathcal O_{\mathbf P^1}(-1).
\tag{13}
$$

The last identification follows from the trace splitting and Euler characteristic of the degree-two cover. Both cohomology groups of $\mathcal O_{\mathbf P^1}(-1)$ vanish, and the rational ruled surface $S$ has no higher structure-sheaf cohomology. Sequence (13) therefore proves (2). The geometric input and its two-branch classification are recorded in [rational-nonnormal-type-iii-obstruction.md](rational-nonnormal-type-iii-obstruction.md#geometric-input), with the primary Wilson and Gross references there.

Thus this nonnormal prime persists uniquely and retains cube seven through a smooth deformation. It may become normal; normality is not asserted in this case. Any continued primitive contraction still has degree seven.

## The exceptional-prime count

Suppose every fibre of (1) has dimension at most one and all its $e$ exceptional primes satisfy (2), as in the stated cohomological subcase of the minimum-selector setting. Apply the construction simultaneously to this finite collection. Their classes are independent: cutting the exceptional locus by a general sufficiently divisible polarization reduces the intersection matrix to negative-definite ADE matrices. Therefore their continued classes remain distinct, and there are at least $e$ null primes on every sufficiently close fibre.

The specialization argument in [finite-minimum-type-iii-smoothing.md](finite-minimum-type-iii-smoothing.md#insert-a-generic-deformation-without-restarting-the-budget) gives the reverse inequality on a sufficiently general fibre. Consequently

$$
\boxed{e_t=e\quad\text{on a sufficiently general nearby fibre}.}
\tag{14}
$$

Special fibres can still have additional null primes. Without (2) for every prime, the conclusion is only that each prime satisfying (2) persists; no equality for the whole count is inferred from rational component covers alone.

In the actual minimum-selector program, the continued polarization remains nef and big with the same section dimensions and actual minimum. The present result supplies a complementary lower bound on the null-prime count when its cohomological hypothesis holds. It shows why taking another generic smooth deformation cannot erase an exposed normal rational degree-seven/eight divisor or change its cube.

Combined with the separate [primitive cube flop-invariance theorem](primitive-type-iii-cube-flop-invariance.md), smooth deformation and re-exposure by flops give no degree descent in the normal primitive scope of those two statements. No absolute bound on the remaining intersection cohomology, minimum volume or isolated small exceptional locus follows. The original Hodge-bound problem remains open in this reduction.

The [small-transition theorem](small-transition-null-prime-decrease.md) supplies an operation outside this persistence statement: contracting a small ray and smoothing its singular target can remove a null prime through a Cartier specialization constraint. An eligible primitive step preserves the actual minimum and does not lower the Hodge sum. It is a genuine transition, not a small smooth deformation of the original source, and therefore does not contradict the unique continuation proved above.
