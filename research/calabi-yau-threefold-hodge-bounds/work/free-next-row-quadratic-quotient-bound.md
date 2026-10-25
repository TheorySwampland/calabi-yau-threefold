# Free next-row quadratic quotient bound

Date: 2026-10-25. Status: a new adjacent-row consequence of the actual theta multiplication argument, pending separate mathematical review. The free high-Chern row $J=5$ has minimum-selector volume at most $57600$. The proof permits its one-dimensional quadratic-generation defect and does not transfer a rank-six theta theorem to this row. A direct Lazarsfeld–Mukai pencil argument supplies the volume bound.

## Result and source interface

Let $X$ be a smooth strict projective Calabi–Yau threefold whose smooth flop class has no nontrivial fibration. Let $H$ be its nef-big integral minimum-volume movable selector, and put

$$
V=H^3\ge730,\qquad c=c_2(X)H,\qquad
r_0=h^0(X,H),\qquad J=\frac{c-2V}{4}=3r_0-V.
\tag{1}
$$

Then

$$
\boxed{J=5\quad\Longrightarrow\quad V\le57600.}
\tag{2}
$$

In particular this row is uniformly Hodge bounded by the accepted bounded-degree birational branch.

The [primary scroll bound](primary-canonical-image-scroll-exclusion.md#the-strict-endpoint-and-updated-defect) gives $J\le6$, with $J=5,6$ free and every nonfree row satisfying $J\le4$. The [Petri endpoint theorem](endpoint-theta-petri-quadratic-closure.md) already closes $J=6$. Thus the new result removes $J=5$ from the remaining high-Chern problem; unresolved rows there have $J\le4$.

The general result $|2H|$ free for $J\ge-2$ in [near-high-Chern quadratic freeness](near-high-chern-quadratic-freeness.md) does not make $|H|$ free or make $2H$ a minimum selector. Nothing here substitutes the doubled divisor into the original selection hypothesis.

## A direct pencil bound

We first record the source inequality used below. Suppose $|H|$ is free, $S\in|H|$ and $C\in|H|_S$ are general smooth members, and $E$ is a basepoint-free pencil of degree $k$ on $C$. Write $A=H|_C$. If $h^0(A-E)>0$, then

$$
\boxed{V\le(k+1)^2.}
\tag{3}
$$

Here $K_S=H|_S$, $K_C=2A$, and $q(S)=0$. Form the Lazarsfeld–Mukai bundle $\mathcal V$ on $S$ by dualizing the kernel of $\mathcal O_S^2\to i_*E$. It has

$$
\det\mathcal V=H|_S,\qquad c_2(\mathcal V)=k,\qquad
H^0(S,\mathcal V^*)=0,
$$

$$
0\longrightarrow\mathcal O_S^2\longrightarrow\mathcal V
\longrightarrow i_*(A-E)\longrightarrow0.
\tag{4}
$$

All residual sections lift because $q(S)=0$. The bundle is therefore generated away from the finite fixed divisor of $|A-E|$ on $C$, and is generated outside $C$ by the two canonical sections.

If $V>(k+1)^2$, use the same nef-big surface instability argument as in [the rank-eight charge theorem](endpoint-theta-rank-eight-charge.md#transfer-to-the-smooth-nef-big-model), now directly on $\mathcal V$. Its destabilizing quotient is $\mathcal I_Z(N)$, with $N$ nef and moving. The quotient cannot have trivial determinant because $H^0(\mathcal V^*)=0$. Put $e=H|_S\cdot N$. The positive-cone inequality and Hodge index give

$$
0<e<V/2,\qquad
k\ge e-N^2\ge e-\frac{e^2}{V}.
\tag{5}
$$

Monotonicity of $e-e^2/V$ on this interval and $V>(k+1)^2$ imply $e\le k$. Hence $0\le N^2\le k^2/V<1$, so $N^2=0$. Two general moving sections have no common zeros and give a free pencil on $S$ of $H$-degree at most $k<\sqrt V-1$. The accepted [nef-big pencil lemma](nef-big-pencil-map-bound.md#result) then produces a nonbig movable class and a fibred smooth flop model, a contradiction. This proves (3).

This argument requires neither a quadric relation nor an extension of the original gonality map to $X$.

## The adjacent theta curve

Assume $J=5$ and write $b=r_0-4$. The accepted [free-row normalization theorem](free-endpoint-projective-normality.md#divisorial-normalization-is-excluded) makes the general double-section curve embedded by $A$. Its invariants and quadratic multiplication defect are

$$
d=\deg A=V=3b+7,\qquad g(C)=3b+8,\qquad
h^0(A)=b+2,\qquad K_C=2A,\qquad b\ge241,
$$

$$
\delta_2=\dim\operatorname{coker}
\bigl(\operatorname{Sym}^2H^0(A)\to H^0(K_C)\bigr)\le1.
\tag{6}
$$

Thus $A$ is very ample, although quadratic normal generation is not assumed.

Choose any gonality pencil $E$ of degree $k$. Put

$$
n=h^0(A-E),\qquad
\epsilon=2n+k-2b-4,\qquad
F=\operatorname{Fix}|A-E|,\quad f=\deg F,\quad M=A-E-F.
\tag{7}
$$

The pencil trick gives $\epsilon\ge0$ and $\epsilon\equiv k\pmod2$. The same Clifford degree theorem used in [the endpoint pencil construction](endpoint-theta-pencil-rank-eight-family.md#the-theta-series-does-not-compute-the-clifford-index) shows that $A$ does not compute the Clifford index $c_C$: its degree $3b+7$ is larger than $2(b+7)$. Consequently

$$
c_C\le b+4,\qquad k\le c_C+3\le b+7,
\qquad n\ge\frac{b-3}{2}>0.
\tag{8}
$$

Equation (3) applies. Since $V\ge730$, it gives $k\ge27$.

## Residual birationality with the shifted degree

We give the changed numerical steps rather than importing the endpoint's unshifted formulas. Initially, the Clifford index of $M$ gives

$$
k+f+\epsilon\le b+8,\qquad
D=\deg M=3b+7-k-f\ge2b-1+\epsilon.
\tag{9}
$$

Its ambient dimension is $R=n-1=b+1-k/2+\epsilon/2$. The inequality $D<5R$ restricts a composite residual map to degree $\delta=2,3,4$. Apply Castelnuovo to the normalized image, and use $k\le\delta\operatorname{gon}(B)$.

For $\delta=4$, the resulting inequality is $k\le15-b-f-2\epsilon<0$. For $\delta=3$, it is $3k+2f+3\epsilon\le26$, contradicting $k\ge27$. For $\delta=2$, the quotient-two Castelnuovo case gives $k\le16-2f-3\epsilon$, also impossible. In the quotient-one case, the normalized image has genus

$$
\gamma\le\frac{b+5-f-\epsilon}{2}.
\tag{10}
$$

Every gonality map then factors through this double cover: otherwise Castelnuovo–Severi gives $g(C)\le2\gamma+k-1\le2b+11<3b+8$. Write $A=\pi^*L_0+F$ and saturate $L_0\subset\pi_*A$ to a line subbundle. Its quotient has degree at most

$$
2\gamma-2-\deg L_0
\le-\frac b2-\frac12-\frac f2-\epsilon<0.
\tag{11}
$$

All sections of $A$ would therefore come from a line on the base and fail to separate a general length-two fibre. This contradicts very ampleness. Thus $M$ is birational.

As in the accepted residual proof, $M$ cannot compute $c_C$: its degree is at least $2b-1$, whereas the applicable Clifford-degree bound is at most $3(b+6)/2$. This improves (9) to $k+f+\epsilon\le b+7$. The ordinary Castelnuovo table now has quotient at most four; its last two rows give respectively $f+\epsilon\le3$ and $5f+6\epsilon\le23$, while its quotient-two row gives $k+4f+3\epsilon\le8$. Hence

$$
\boxed{k+f+\epsilon\le b+7,\qquad f+\epsilon\le4.}
\tag{12}
$$

Only these weaker bounds are needed below.

## The quotient tolerates one missing quadric

Write $a=h^0(A-2E)$ and $q=h^0(2E)$. The two pencil quotients of the [short endpoint proof](endpoint-theta-petri-quadratic-closure.md) have dimensions

$$
\dim Q_A=k-b-2-\epsilon+a=:h,\qquad
\dim Q_K=q-3.
$$

Multiplication still sends products involving $H^0(E)H^0(A-E)$ to zero in $Q_K$. Its failure of surjectivity has dimension at most $\delta_2$. Thus

$$
q\le3+\binom{h+1}{2}+\delta_2
\le4+\binom{h+1}{2}.
\tag{13}
$$

On the other hand, uniform position for the birational residual image gives $h^0(2M)\ge3R$. Since $K_C-2M=2E+2F$, Riemann–Roch and the bound of $2f$ on the section increase after adding $2F$ give

$$
\boxed{q\ge\frac k2+\frac{3\epsilon}{2}-4.}
\tag{14}
$$

The finite fixed divisor has canceled; no assumption on $h^0(E+F)$ is required.

Suppose $b-2\le k\le b+7$ and write $j=k-b$. If $a\le1$, then $h\le j-1-\epsilon\le6$. If $a\ge2$, the Clifford lower bound $c_C\ge k-3$ gives $2a\le12-3j$, again implying $h\le6$. Thus (13) gives $q\le25$, whereas (14) gives $q\ge(b-10)/2>25$. Therefore

$$
k\le b-3.
\tag{15}
$$

## Shift the doubled pencil before applying Castelnuovo

Suppose also that $k\ge240$. Set $R'=\lfloor k/2\rfloor-1\ge119$. If $q\ge\lfloor k/2\rfloor$, the image of $|2E|$ can be projected generally to $\mathbf P^{R'}$. Before projection its generic degree is at most four. Since the gonality map factors through it, Castelnuovo's bound on its normalized image excludes every composite degree: for degree two the image genus is at most $R'+a+1$, for degree three at most $(R'+a)/3$, and for degree four at most one, where $a=4$ for even $k$ and $a=6$ for odd $k$. Pulling back a pencil gives degree smaller than $k$ in every case.

Thus the projected image is birational, of degree $2k=4R'+a$. The third higher-Castelnuovo bound is

$$
\pi_3(2k,R')=
\begin{cases}
3k+1,&k\text{ even},\\
3k+5,&k\text{ odd}.
\end{cases}
\tag{16}
$$

But (15) gives $g(C)=3b+8\ge3k+17$. The degree lies between $2R'+5$ and $4R'+6$, so [Petrakiev, Theorem 2.16(b)](https://arxiv.org/pdf/math/0604517#page=7) places this image on a surface of degree at most $R'+1$. The accepted [low-sectional-genus ruling theorem](endpoint-theta-low-sectional-genus-ruling.md#surface-theorem) gives gonality at most sixteen, a contradiction. Hence

$$
q\le\left\lfloor\frac k2\right\rfloor-1.
\tag{17}
$$

For the original residual series, adding $2F$ to $2E$ increases the section count by at most $2f$, so

$$
h^0(2M)\le d-2k+q.
$$

Its complete birational image is linearly normal. Its general hyperplane point section $\Gamma$ consequently satisfies

$$
h_\Gamma(2)
\le h^0(2M)-(R+1)
\le2R+2.
\tag{18}
$$

Here (17) and $\epsilon\ge0$ imply the last inequality for both parities. Moreover (12) and (15) give $D\le4R$ and $D\ge2R+7$. The proved symmetric-position cases and the full component-lifting argument in [quadratic-hull closure](endpoint-theta-quadratic-hull-closure.md#the-fixed-quadratic-hull-supplies-a-global-surface) therefore place the residual image on an integral surface of degree at most $R+2$. The [sectional-genus-three ruling bound](endpoint-theta-double-pencil-section-bound.md#one-higher-surface-degree) gives $k\le24$, again a contradiction.

We have proved $k\le239$. Equation (3) now gives $V\le240^2=57600$, proving (2). The first image has bounded degree and bounded ambient dimension, so the accepted [birational Calabi–Yau bounded-degree Hodge transfer](birational-calabi-yau-low-degree-hodge-injection.md) supplies uniform Hodge boundedness.

## Consequence for the closed endpoint

The direct pencil bound also strengthens the interpretation of $J=6$. The already established curve calculations in the [final-band proof](endpoint-theta-final-gonality-band.md), together with exclusion of its three final bands, give $k\le16$ for every endpoint gonality pencil. Equation (3) would then give $V\le289$, contradicting $V\ge730$. Thus this large-volume endpoint is numerically absent in the nonfibred minimum-selector branch, not merely Hodge bounded.

For $J\le4$, even assuming freeness, the analogous quadratic quotient acquires defect at most $6-J$, while the shifted degree and genus change the doubled-pencil threshold. No closure of those rows follows from this note. Nonfree lower rows also remain outside its smooth free-section argument.

The subsequent [bounded-defect curve theorem](free-bounded-defect-quadratic-quotient-bound.md), together with the [near-high-Chern source interface](free-near-high-chern-curve-interface.md), closes every free row with $J\ge-2$: its volume is at most $64516$. The key extra step uses the second higher-Castelnuovo theorem, whose degree range has no upper cutoff, on a shifted doubled-pencil series. The separate [normal-section kernel theorem](normal-section-curve-pencil-bound.md) removes the residual-section hypothesis from the direct pencil bound and applies to nonfree $H$ through a normal divisor; it does not itself supply bounded gonality.

