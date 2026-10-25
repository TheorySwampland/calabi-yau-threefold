# Linear pencil transfer for a minimum selector

Date: 2026-10-25. Status: new minimum-specific ambient pencil inequality and linear moving-curve transfer, pending separate mathematical review. The actual movable-volume minimum makes the ambient pencil kernel semistable. Combining its discriminant inequality with the surface Lazarsfeld–Mukai kernel removes the square-root loss from the previous transfer. The normal-section hypothesis remains explicit.

## Result

Let $X$ be a smooth strict projective Calabi–Yau threefold with no fibred smooth flop model, and let $H$ be an integral nef-big representative of the minimum positive integral movable volume. Put

$$
V=H^3.
\tag{1}
$$

Let $S\in|H|$ be integral and normal. On a smooth resolution $\rho:T\to S$, put $P=\rho^*(H|_S)$, so $P^2=V$.

Every nonconstant rational pencil on $T$, resolved if necessary, has carried fibre degree $f$ satisfying

$$
\boxed{4f\ge V.}
\tag{2}
$$

This uses the actual minimum property of $H$. It is stronger than the general normal-section inequality $V\le(f+1)^2$ and is not asserted for an arbitrary nef-big polarization.

Suppose in addition that $M$ is a free nef-big divisor on $T$, a general $C\in|M|$ is smooth and integral, and

$$
d=M^2=V-\beta>0,\qquad
p=PM\le V,\qquad \beta\ge0.
\tag{3}
$$

If $C$ has a base-point-free pencil of degree $k$, then

$$
\boxed{
16k\ge4d-\frac{(2p-V)^2}{V},
\qquad
3V\le16k+4\beta.
}
\tag{4}
$$

For the actual free canonical moving divisor on a resolution of a general Du Val section, write $a=K_{S_0}Z$, where $Z$ is the fixed part on the minimal resolution $S_0$. Then $p=V-a$, and the first inequality is

$$
\boxed{
16k\ge3V-4\beta+4a-\frac{4a^2}{V}.
}
\tag{5}
$$

In particular, if $\beta\le\theta V$ for a fixed $0\le\theta<3/4$, then

$$
\boxed{V\le\frac{16k}{3-4\theta}.}
\tag{6}
$$

If $\beta=o(V)$ along a sequence, its canonical moving curves must have gonality at least $(3/16-o(1))V$. This is a linear lower bound in the original volume, conditional on the actual normal section and moving-system hypotheses. The theorem supplies neither hypothesis outside its established source range.

Retaining the nonnegative square of the moving pencil gives a useful estimate for every proportional defect below one:

$$
\boxed{
\frac{k}{V}\ge
\begin{cases}
\dfrac{3-4\eta}{16},&0\le\eta\le1/4,\\[4pt]
\dfrac{1-\sqrt\eta}{4},&1/4\le\eta<1,
\end{cases}
\qquad \eta=\frac\beta V.
}
\tag{6a}
$$

In particular,

$$
\boxed{
V-\sqrt{V\beta}\le\frac{16k}{3},
\qquad
\beta\le\theta V< V
\Longrightarrow
V\le\frac{16k}{3(1-\sqrt\theta)}.
}
\tag{6b}
$$

The piecewise form (6a) is stronger than the simpler consequence (6b).

## The mixed degree of every movable divisor

The accepted [minimum-volume mixed-intersection inequality](minimum-volume-birationality.md#a-mixed-intersection-bound-from-the-actual-minimum) states that every nonzero integral movable divisor $B$ satisfies

$$
H^2B\ge V^{2/3}\operatorname{vol}(B)^{1/3}\ge V.
\tag{7}
$$

The last step uses both source conditions. Accepted movable realization and semiampleness make every such class big in the nonfibred branch, and minimality gives $\operatorname{vol}(B)\ge V$.

For the volume comparison itself, $g(D)=\operatorname{vol}(D)^{1/3}$ is concave and homogeneous on the big cone. Its supporting tangent at the nef-big class $H$ gives $g(B)\le dg_H(B)$. [Boucksom–Favre–Jonsson, introduction and Theorem A](https://arxiv.org/pdf/math/0608260#page=2), give

$$
dg_H(B)=\frac{H^2B}{V^{2/3}}.
\tag{8}
$$

At a nef class the positive intersection product is the ordinary one. Thus (7) applies to a movable $B$ that is not nef on the selected model. No assertion about its ordinary cube on that model is used.

## The ambient pencil kernel

Represent the rational pencil on $S$ by $r\in\mathbf C(S)$ and set

$$
\mathcal Q=\mathcal O_S+\mathcal O_Sr,
\qquad
0\longrightarrow\mathcal E\longrightarrow\mathcal O_X^2
\longrightarrow i_*\mathcal Q\longrightarrow0.
\tag{9}
$$

The [reflexive normalization-pencil construction](reflexive-normalization-pencil-criterion.md#the-reflexive-elementary-transform) gives a reflexive rank-two kernel, with

$$
c_1(\mathcal E)=-H,\qquad
0\le c_2(\mathcal E)H\le f.
\tag{10}
$$

Normality removes the conductor term. Indeterminacy at isolated points of $S$ and additional blowups resolving the pencil do not alter its carried fibre degree or the codimension-two Chern calculation.

In fact $\mathcal E$ must be slope-semistable for $H^2$. Otherwise a saturated destabilizing line subbundle is $\mathcal O_X(-B)$, with

$$
H^2B<V/2.
\tag{11}
$$

The two induced sections of $B$ have no common prime divisor. Away from $S$ this is saturation in $\mathcal O_X^2$. A common divisor supported on the integral $S$ would make $B-H$ effective and imply $H^2B\ge V$, contradicting (11). The sections are independent: otherwise the absence of a common divisor would make $B$ trivial and put a constant nonzero vector in the kernel of the independent rational functions $1,r$.

Thus $B$ is nonzero, integral, and movable, contradicting (7). This proves semistability. [Langer's nef Bogomolov inequality, Theorem 3.13](https://ems.press/content/serial-article-files/26645#page=11), now gives

$$
0\le\bigl(4c_2(\mathcal E)-c_1(\mathcal E)^2\bigr)H
\le4f-V.
\tag{12}
$$

This proves (2). Equivalently, assuming $4f<V$ would already force a smaller-volume nonzero movable class; the later square-root argument in the general normalization-pencil theorem is unnecessary for a minimum selector.

For an integral nonnormal section, exactly the same reasoning retains the normalization defect

$$
\delta_H=H[\nu_*\mathcal O_{S^\nu}/\mathcal O_S]_1
$$

and gives only

$$
\boxed{4(f+\delta_H)\ge V.}
\tag{13}
$$

The normality hypothesis in (2) and (4) therefore cannot be dropped by omitting this term.

## The surface kernel needs only its positive cone

If $d\le4k$, then the first inequality in (4) is immediate, and

$$
3V\le4V\le16k+4\beta.
\tag{14}
$$

Assume $d>4k$. For a two-dimensional generating space $W$ of the pencil $E$ on $C$, form the locally free Lazarsfeld–Mukai kernel

$$
0\longrightarrow\mathcal F\longrightarrow W\otimes\mathcal O_T
\longrightarrow i_*E\longrightarrow0,
\qquad c_1(\mathcal F)=-M,\quad c_2(\mathcal F)=k.
\tag{15}
$$

Bogomolov instability, in the form recorded in [Paoletti, Corollary 2.2](https://arxiv.org/pdf/alg-geom/9303005#page=5), gives a saturated line subbundle $\mathcal O_T(-Q)\subset\mathcal F$ for which

$$
D=M-2Q
\tag{16}
$$

lies in the positive cone containing the nef-big divisors. The quotient has the form $\mathcal I_Z(Q-M)$ for a finite scheme $Z$. Hence, writing $e=MQ$ and $q=Q^2$,

$$
k=e-q+\operatorname{length}Z,
\qquad
D^2=d-4e+4q\ge d-4k>0.
\tag{17}
$$

The inclusion into $W\otimes\mathcal O_T$ gives two independent sections of $Q$ with no common divisor, by the same saturation argument as in [the existing moving-curve transfer](canonical-moving-volume-bound.md#a-pencil-on-a-moving-canonical-curve). More explicitly, $MD>0$ gives $MQ<d/2$. A common divisor supported on the integral $C$ would make $Q-C$ effective and imply $MQ\ge d$. Dependence of the two sections would give a constant nonzero vector in the kernel on $C$.

Consequently $Q$ defines a nonconstant rational pencil. Resolve its finite base scheme by $\sigma:T'\to T$. If $Q'$ is its fibre divisor, then

$$
(\sigma^*P)Q'=PQ=:f,
\tag{18}
$$

because every additional exceptional curve has zero degree against $\sigma^*P$. This is a pencil on a resolution of the original normal section. Equation (2) therefore gives $f\ge V/4$.

There is no need to prove $Q^2=0$ or to extend the given pencil on $C$ without indeterminacy. Resolving the new rational pencil is sufficient for the ambient inequality.

## The exact Hodge comparison

Since $D$ is in the positive cone and $P$ is nef and big,

$$
0<PD=p-2f\le p-V/2\le V/2.
\tag{19}
$$

In particular the unstable case forces $p>V/2$. Surface Hodge index and (17) give

$$
d-4k\le D^2
\le\frac{(PD)^2}{V}
\le\frac{(p-V/2)^2}{V}
\le\frac V4.
\tag{20}
$$

The middle inequality is the exact first statement in (4); the last gives $3V\le16k+4\beta$. Together with (14), this proves the theorem. If $p\le V/2$, instability itself is impossible, so the stronger alternative $d\le4k$ holds.

For the actual canonical system, $p=K_{S_0}N=V-K_{S_0}Z=V-a$. Substituting this value in (20) gives (5). Since $0<p\le V$, one has $0\le a<V$, so the extra term $4a-4a^2/V$ is nonnegative. Keeping the fixed canonical degree improves the estimate; discarding it leaves the universal linear form (4).

## A proportional defect

Here retain the fact that $Q$ has no fixed component on the smooth surface, so $Q$ is nef and $Q^2\ge0$. Set

$$
s=\sqrt{p^2-Vd},\qquad F=V/4.
\tag{20a}
$$

The square root is real by Hodge index. Decompose classes into their $P$-component and their component in the negative definite space $P^\perp$, with norm given by minus the intersection form. Then

$$
\|M_\perp\|=\frac{s}{\sqrt V},\qquad
\|Q_\perp\|\le\frac f{\sqrt V},\qquad
\|D_\perp\|\ge\frac{(s-2f)_+}{\sqrt V}.
\tag{20b}
$$

The last inequality is the triangle inequality applied to $M=D+2Q$; $x_+=\max\{x,0\}$. Hence

$$
D^2\le\frac{(p-2f)^2-(s-2f)_+^2}{V}.
\tag{20c}
$$

The numerator decreases for $0<f<p/2$: its derivative is $-4(p-s)<0$ when $2f<s$, and $-4(p-2f)<0$ otherwise. The ambient inequality gives $f\ge F$. Consequently, in the unstable case,

$$
4Vk\ge Vd-(p-2F)_+^2+(s-2F)_+^2.
\tag{20d}
$$

The same formula holds when $d\le4k$, because the subtracted square is at least the added square. If $p\le2F$, instability is impossible, and both squares vanish.

For fixed $V,d$, the function

$$
(p-2F)_+^2-\bigl(\sqrt{p^2-Vd}-2F\bigr)_+^2
$$

is increasing in $p$. Below the second square's activation point this is immediate. Above it, its derivative is $4F(p/\sqrt{p^2-Vd}-1)>0$. The hypothesis $p\le V$ therefore makes the weakest right side of (20d) occur at $p=V$, where $s=\sqrt{V\beta}$. Substitution gives exactly (6a).

For $0\le\eta\le1/4$, one has $3-4\eta\ge3(1-\sqrt\eta)$. For $1/4\le\eta<1$, the second line of (6a) is at least $3(1-\sqrt\eta)/16$. This proves (6b). These estimates use only the stated intersection and kernel inequalities; no claim is made that equality is realized by an actual Calabi–Yau source.

## Integral rounding

Because $f$ is integral, the direct argument (20) can use $F=\lceil V/4\rceil$ in place of $V/4$. Put $\varepsilon=4F-V\in\{0,1,2,3\}$ and $a=V-p\ge0$. In the unstable case this gives

$$
16k\ge3V-4\beta+4a+2\varepsilon
-\frac{(2a+\varepsilon)^2}{V}.
\tag{20e}
$$

Assume $V>9$. Since $d$ is a positive integer, $p^2\ge Vd$ implies $p>3\ge\varepsilon$. Thus the $a$-contribution beyond $-\varepsilon^2/V$ is $4a(p-\varepsilon)/V\ge0$. Since $0\le\varepsilon^2/V<1$ and all remaining terms are integral,

$$
3V-4\beta+2\varepsilon\le16k.
\tag{20f}
$$

When $d\le4k$, this also holds because $2\varepsilon\le6<V$. Examining $V$ modulo four, (20f) is equivalent to

$$
\boxed{V\le4\left\lfloor\frac{4k+\beta}{3}\right\rfloor
\qquad(V>9).}
\tag{20g}
$$

This can improve the direct integer rounding of (4) by one or two.

## Consequence in the established source range

The accepted [canonical moving-curve construction](canonical-moving-volume-bound.md#the-actual-canonical-moving-curve) supplies all hypotheses above for the high-Chern and near-high-Chern minimum selector. Retain its notation $b=r-4$ and $J=3r-V$.

If $J\ge0$ and $b\ge10000$, its companion curve theorem gives $k\le299$ and $\beta\le5$. Formula (20g) would imply

$$
V\le4\left\lfloor\frac{4\cdot299+5}{3}\right\rfloor
=1600,
\tag{21}
$$

contrary to the same source identity $V=3b+12-J$ and $J\le6$. Hence $b<10000$, and

$$
\boxed{c_2(X)H\ge2V\quad\Longrightarrow\quad V\le30009.}
\tag{22}
$$

For $J=-2,-1$, the [larger-discrepancy curve theorem](almost-theta-moving-curve-gonality-bound.md#a-larger-bounded-discrepancy) gives $k\le499$ and the elementary source budget gives $\beta\le12$ when $b\ge10000$. Then

$$
V\le4\left\lfloor\frac{4\cdot499+12}{3}\right\rfloor
=2676,
\tag{23}
$$

again impossible. Therefore $b\le9999$ and

$$
\boxed{c_2(X)H\ge2V-8\quad\Longrightarrow\quad V\le30011.}
\tag{24}
$$

The previously bounded branch $V<730$ is included. These conclusions preserve the original source selector; they make no minimum-volume assertion about an auxiliary cover or a multiple of $H$.

The improvement concerns the transfer step. The parameter range required by a separate curve-gonality theorem still has to be proved. In particular, a linear transfer does not itself extend normality or canonical moving-curve control to lower Chern ranges, and it does not complete the unrestricted Hodge-bound problem.

The separate [all-Chern canonical-section theorem](all-chern-canonical-section-normality.md) now supplies the normal-section and canonical moving-system hypotheses for every actual minimum-selector Chern pairing. The [parameterized moving-volume theorem](parameterized-canonical-moving-volume-bound.md) proves the needed variable curve range and applies the linear transfer above to obtain $V\le F(d)\le81(d+12)^2$, where $d=\max\{0,-J\}$. Its exact first values sharpen (22) and (24) to $6927$ and $10112$, respectively. The normality hypothesis remains part of the general pencil theorem; the separate source theorem establishes it in this application.
