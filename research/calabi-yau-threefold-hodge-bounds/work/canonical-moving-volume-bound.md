# Canonical moving-volume bound

Date: 2026-10-25. Status: new complete high-Chern and near-high-Chern minimum-selector volume bounds, pending separate mathematical review. Resolving the canonical moving system produces an almost-theta curve with uniformly bounded effective discrepancy. Its gonality is bounded by the companion curve theorem. A Lazarsfeld–Mukai kernel and a three-class Hodge-index estimate transfer the pencil back to the original polarization, including when its base locus contains curves.

## Result

Let $X$ be a smooth strict projective Calabi–Yau threefold whose smooth flop class has no nontrivial fibration. Let $H$ be the integral nef-big endpoint of a minimum positive-volume movable class. Suppose

$$
V=H^3\ge730,\qquad c_2(X)H\ge2V.
\tag{1}
$$

Then

$$
\boxed{V\le91809.}
\tag{2}
$$

The complete system $|H|$ may be nonfree, with finite or positive-dimensional base. The proof uses its accepted general Du Val section and canonical moving-degree budget. It does not require freeness of $|H|$, a finite-base section-ring presentation, or a nonzero negative cone tangent. The accepted [bounded-degree birational Hodge transfer](birational-calabi-yau-low-degree-hodge-injection.md) consequently supplies a uniform Hodge bound in this entire high-Chern minimum-selector range.

The final extension proves the uniform adjacent-range bound

$$
\boxed{c_2(X)H\ge2H^3-8\quad\Longrightarrow\quad H^3\le254016.}
\tag{2a}
$$

## The actual canonical moving curve

Put

$$
r=h^0(X,H),\qquad J=\frac{c_2(X)H-2V}{4}=3r-V,
\qquad b=r-4.
\tag{3}
$$

The [nef-big normality theorem](nef-big-conductor-normality.md#the-arbitrary-rank-minimum-selector-interface) makes a general $S\in|H|$ normal Du Val. Its minimal resolution $S_0$ has

$$
K_{S_0}^2=V,\qquad q(S_0)=0,\qquad p_g(S_0)=r-1,
\qquad K_{S_0}=\tau^*(H|_S),
\tag{4}
$$

and its complete canonical map is birational. The accepted [primary canonical-image bound](primary-canonical-image-scroll-exclusion.md#the-strict-endpoint-and-updated-defect) gives, for the free moving square $d$,

$$
\beta:=V-d\ge0,\qquad J\le6,
\qquad
\begin{cases}
\beta=0,&|H|\text{ free},\\
1\le\beta\le5-J,&|H|\text{ nonfree}.
\end{cases}
\tag{5}
$$

In particular $0\le\beta\le5$.

Here is the precise discrepancy bound on the moving curve. Write

$$
|K_{S_0}|=|N|+Z
$$

with $Z$ the fixed part, and resolve the point base locus of $|N|$ by successive blowups $\pi:T\to S_0$, of positive multiplicities $m_i$. In the orthogonal total-transform exceptional basis $E_i^*$,

$$
P=\pi^*K_{S_0},\qquad
M=\pi^*N-\sum_i m_iE_i^*,\qquad
K_T=\pi^*K_{S_0}+\sum_iE_i^*.
\tag{6}
$$

The divisor $M$ is free, nef, big, and birational, with $M^2=d=V-\beta$ and $h^0(M)=r-1$. The [exact canonical base budget](primary-canonical-image-scroll-exclusion.md#the-remaining-canonical-fixed-curve) reads

$$
\beta=(K_{S_0}+N)Z+\sum_i m_i^2.
\tag{7}
$$

Both $K_{S_0}$ and $N$ are nef. The effective canonical fixed part on $T$ is

$$
G=K_T-M=\pi^*Z+\sum_i(m_i+1)E_i^*.
$$

Consequently

$$
MG=NZ+\sum_i m_i(m_i+1)
\le\beta+\sum_i m_i
\le2\beta\le10.
\tag{8}
$$

This includes fixed curves and infinitely near base points. No count of null fixed components is needed.

Take a general smooth integral curve $C\in|M|$, and put $A=M|_C$ and $D_0=G|_C$. Since $q(T)=0$, restriction of the complete system gives

$$
h^0(C,A)=h^0(T,M)-1=r-2=b+2.
$$

It is globally generated and birational. Adjunction gives

$$
K_C=2A+D_0,\qquad D_0\ge0,\qquad
\deg A=d=3b+c,\qquad c=12-J-\beta.
\tag{9}
$$

The degree $MG$ is even, so write $\deg D_0=2t$. Equations (5) and (8) give

$$
6\le c\le12,\qquad0\le t\le5,
\qquad g(C)=3b+c+t+1.
\tag{10}
$$

For the free system, $\beta=t=0$ and $0\le J\le6$; for a nonfree system, $0\le J\le4$ and $J+\beta\le5$, so actually $7\le c\le11$.

If $b<10000$, (3) immediately gives $V=3b+12-J\le30009$. Otherwise the [almost-theta gonality theorem](almost-theta-moving-curve-gonality-bound.md#result) applies to (9)–(10) and gives a gonality pencil of degree

$$
k\le299.
\tag{11}
$$

## A pencil on a moving canonical curve

We prove the transfer with its exact dependence on the base defect. In the actual surface situation above,

$$
\boxed{V\le\bigl(k+\sqrt\beta+1\bigr)^2.}
\tag{12}
$$

This extends the [normal-section curve-pencil bound](normal-section-curve-pencil-bound.md) from curves in a multiple of $P$ to the free moving divisor $M$. Its hypotheses here are

$$
P^2=V,\qquad M^2=d=V-\beta,\qquad
PM=K_{S_0}N=V-K_{S_0}Z\le V,
\tag{13}
$$

with both $P,M$ nef and big. The final normalization-pencil criterion is applied to the original normal section $S\in|H|$.

Suppose, contrary to (12), that $\sqrt V>k+\sqrt\beta+1$. Then $d>(k+1)^2\ge4k$. For the two-dimensional generating space $W$ of the gonality pencil $E$ on $C$, form the locally free kernel

$$
0\longrightarrow\mathcal F\longrightarrow W\otimes\mathcal O_T
\longrightarrow i_*E\longrightarrow0,
\qquad c_1(\mathcal F)=-M,\quad c_2(\mathcal F)=k.
\tag{14}
$$

Bogomolov instability gives a saturated line subbundle $\mathcal O_T(-Q)\subset\mathcal F$ for which $M-2Q$ lies in the positive cone. This is the kernel construction in the cited normal-section note, using [Paoletti, *Free pencils on divisors*, Corollary 2.2](https://arxiv.org/pdf/alg-geom/9303005#page=5). Set $e=MQ$; then $e<d/2$.

The composition with $W\otimes\mathcal O_T$ gives two independent sections of $Q$ with no common divisor. Outside $C$ this follows from saturation. A common divisor supported on the integral $C$ would make $Q-C$ effective and give $e\ge d$, a contradiction. Dependence of the two sections, together with the absence of a common divisor, would give a constant nonzero vector in the kernel of the pencil on $C$, also impossible. Thus $Q$ is a nonzero moving nef divisor, with $e>0$ and $Q^2\ge0$.

The quotient Chern identity and Hodge index give

$$
k\ge MQ-Q^2\ge e-\frac{e^2}{d},\qquad0<e<\frac d2.
\tag{15}
$$

The last expression is increasing on this interval. If the integer $e$ were at least $k+1$, then $k\ge k+1-(k+1)^2/d>k$, a contradiction. Hence

$$
e\le k,\qquad0\le Q^2\le\frac{k^2}{d}<1,
\qquad Q^2=0.
\tag{16}
$$

The two moving representatives of $Q$ consequently have no intersection and form a free pencil on $T$.

## The three-class degree comparison

Let $p=PM$ and $f=PQ$, the degree of this pencil against the carried original polarization. The intersection form has signature $(1,\rho(T)-1)$. Since $P^2>0$, the Gram determinant of $P,M,Q$ is nonnegative. Using $Q^2=0$ gives

$$
df^2-2pef+Ve^2\le0.
\tag{17}
$$

Because $p\le V$ and $d=V-\beta$, its upper root yields

$$
\frac fe\le\frac{p+\sqrt{p^2-dV}}d
\le\frac{V+\sqrt{V\beta}}{V-\beta}
=\frac{\sqrt V}{\sqrt V-\sqrt\beta}.
\tag{18}
$$

If $\beta=0$, this simply gives $f\le k<\sqrt V-1$. If $\beta>0$, (16), (18), and $\sqrt V>k+\sqrt\beta+1$ give

$$
f\le k\frac{\sqrt V}{\sqrt V-\sqrt\beta}
=k+\frac{k\sqrt\beta}{\sqrt V-\sqrt\beta}
<k+\sqrt\beta<\sqrt V-1.
\tag{19}
$$

The pencil lies on a resolution of the actual normal section $S$. Its normalization-defect degree is therefore zero. The accepted [reflexive normalization-pencil criterion](reflexive-normalization-pencil-criterion.md#result) applied to (19) produces a nonzero integral nonbig movable divisor on $X$, hence a fibred smooth birational model by the accepted realization and semiampleness inputs. This contradicts the nonfibred hypothesis and proves (12).

Finally, (5), (11), and (12) give

$$
V\le(299+\sqrt5+1)^2<303^2=91809.
\tag{20}
$$

Together with the already bounded case $b<10000$, this proves (2).

## The two additional source rows

The volume mechanism also applies when

$$
J\in\{-2,-1\},\qquad c_2(X)H\ge2V-8.
\tag{21}
$$

The [near-high-Chern normal-section theorem](near-high-chern-quadratic-freeness.md#the-two-additional-chern-values) supplies the actual general Du Val section, $q(S_0)=0$, $p_g(S_0)=r-1$, and the birational complete canonical system, for arbitrary dimension of the degree-one base locus. The minimum-volume birationality and canonical-section lifting inputs used there precede the high-Chern restriction. Thus (4), (6), (7), and (9) remain valid.

No extension of the stronger primary-scroll budget (5) is needed. The elementary [canonical moving-image inequality](canonical-image-base-defect-bound.md#castelnuovo-for-the-moving-image) gives

$$
d=M^2\ge3p_g(S_0)-7=3r-10,
\qquad0\le\beta=V-d\le10-J\le12.
\tag{22}
$$

It is the free moving square, rather than the minimal canonical volume, that occurs in this inequality. The exact base calculation (8) consequently gives $\deg D_0\le2\beta\le24$. The actual complete globally generated birational curve series therefore has

$$
\deg A=3b+c,\quad c=12-J-\beta\in[2,14],
\qquad K_C=2A+D_0,\quad\deg D_0=2t,\quad0\le t\le12.
\tag{23}
$$

If $b<10000$, then $V=3b+12-J\le30011$. Otherwise the [larger-discrepancy curve theorem](almost-theta-moving-curve-gonality-bound.md#a-larger-bounded-discrepancy) gives $k\le499$. The transfer (12) depends only on the actual normal section, (13), and the number $\beta$, so it gives

$$
V\le(499+\sqrt{12}+1)^2<504^2=254016.
\tag{24}
$$

Together with the high-Chern bound (2), this proves (2a). In particular, the argument closes the nonfree source rows $J=-2,-1$ without claiming that their degree-one base is finite or free.

For an actual even-scroll cover, the established identity is $m=c_2(U)L=c_2(X)H-2V+12$, so $J=m/4-3$. Its range $m\in\{4,8,\ldots,36\}$ lies entirely in $J\ge-2$. Thus every source admitting such an actual cover satisfies (2a). This is a source-volume conclusion; it does not assign the minimum-selector property to the cover polarization.

## Scope

This closes the source range $c_2(X)H\ge2H^3-8$ under the accepted minimum-selector and birational Hodge-transfer inputs, and therefore bounds every source of the established even-scroll cover construction. The argument permits every canonical fixed configuration satisfying the established degree budget, including arbitrarily many degree-zero components. It does not by itself prove the unrestricted Calabi–Yau Hodge bound or supply a source interface farther below this Chern range. Such an extension requires its own normal-section, canonical-birationality, and moving-degree hypotheses before the same mechanism can be applied.

The subsequent [all-Chern normal-section theorem](all-chern-canonical-section-normality.md) supplies that source interface for every Chern pairing. The [parameterized moving-volume theorem](parameterized-canonical-moving-volume-bound.md) combines it with a variable-discrepancy curve bound and the minimum-specific linear pencil transfer, giving $V\le F(d)\le81(d+12)^2$ for $d=\max\{0,-J\}$. Its exact first values improve the bounds here to $6927$ for $J\ge0$ and $10112$ for $J\ge-2$. The present note retains the original construction and general square-root transfer; the successor contains the stronger current source conclusion.
