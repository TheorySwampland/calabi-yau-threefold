# Nonsquare adjacent rank bound

## Status

New exploration result, 2026-10-14; complete argument below, pending human or separately commissioned review. This note strengthens the fixed-format estimate in [Nonsquare host Chern gap](nonsquare-host-chern-gap.md). It proves an absolute residual-rank bound for ordinary expected determinantal Calabi–Yau threefolds whose two residual ranks differ by one or two. It does not assert a rank bound for arbitrary rank difference or settle unrestricted Calabi–Yau boundedness.

## Theorem

Let $E\to F$ be a map of arbitrary algebraic vector bundles on $\mathbf P^N$. Suppose its entire rank-$k$ degeneracy scheme $X$ is a smooth connected projective Calabi–Yau threefold of expected codimension. Put

$$
a=\operatorname{rk}E-k,\qquad b=\operatorname{rk}F-k,\qquad ab=N-3.
$$

After transposition, assume $b>a$. Then

$$
\boxed{b-a\in\{1,2\}\quad\Longrightarrow\quad a\le8.}
\tag{1}
$$

In particular, the possible ambient dimensions are at most $75$ for $b=a+1$ and at most $83$ for $b=a+2$. The theorem does not require the hyperplane class to be primitive, does not require Picard rank one, and does not require either ambient bundle to split or be positive. The usual vanishings $h^1(\mathcal O_X)=h^2(\mathcal O_X)=0$ are not needed for the rank exclusion itself; the argument uses $c_1(T_X)=0$.

## Normalized factor

Write

$$
t=b-a,\qquad c=ab,\qquad n=c+4=N+1,\qquad \mu=a+b,
$$

and let $H=\mathcal O_X(1)$ and $d=\int_XH^3>0$. Smoothness of the entire expected locus forces the map to have rank exactly $k$ along $X$. With $U=\ker(E|_X\to F|_X)^*$ and $V=\operatorname{coker}(E|_X\to F|_X)$, the normal-bundle and difference identities are

$$
N_{X/\mathbf P^N}=U\otimes V,\qquad [V]-[U^*]=[F-E]|_X.
\tag{2}
$$

Introduce the formal determinant-normalized bundles

$$
U_0=U\otimes(\det U)^{-1/a},\qquad
V_0=V\otimes(\det V)^{-1/b}.
$$

These are rational twists, used for Chern-character and nefness calculations; roots of line bundles on $X$ are not assumed to exist. Adjunction and (2) give

$$
N_{X/\mathbf P^N}(-1)=U_0\otimes V_0\otimes\mathcal O_X\left(\frac4cH\right).
\tag{3}
$$

The left side is globally generated: it is a quotient of $T_{\mathbf P^N}(-1)|_X$, which is a quotient of a trivial bundle by the Euler sequence. In particular it is nef. Therefore both

$$
R_U=U_0\left(\frac4cH\right),\qquad
R_V=V_0\left(\frac4cH\right)
\tag{4}
$$

are nef as rationally twisted bundles. Indeed, on every smooth projective curve mapping to $X$, the two determinant-normalized factors have degree zero and thus minimum Harder–Narasimhan slope at most zero. Minimum slopes of tensor products add in characteristic zero. Equation (3) forces each of the two minimum slopes to be at least $-4\deg(H)/c$, which proves (4). Nef Schur-class inequalities apply to these rational twists after clearing denominators.

Define normalized numerical characters

$$
\xi=\frac{\int_X\operatorname{ch}_2(U_0)H}{d},\qquad
\upsilon=\frac{\int_X\operatorname{ch}_2(V_0)H}{d},\qquad
\zeta=\frac{\int_X\operatorname{ch}_3(U_0)}d,\qquad
\theta=\frac{\int_X\operatorname{ch}_3(V_0)}d.
$$

Since $c_1(R_U)=4H/b$ and $c_1(R_V)=4H/a$, the degree-two nef Schur inequalities give

$$
-\frac8{b^2}\left(1+\frac1a\right)
\le\xi\le
\frac8{b^2}\left(1-\frac1a\right),
\tag{5}
$$

$$
-\frac8{a^2}\left(1+\frac1b\right)
\le\upsilon\le
\frac8{a^2}\left(1-\frac1b\right).
\tag{6}
$$

For clarity, these follow from $0\le\int c_2(R)H\le\int c_1(R)^2H$ and $\operatorname{ch}_2(R)=c_1(R)^2/2-c_2(R)$, followed by the inverse twist in (4).

The degree-three nef Schur inequalities also give

$$
\left|\int_X\operatorname{ch}_3(R)\right|
\le\frac16\int_Xc_1(R)^3.
$$

For example, put $u=\int c_1c_2$ and $v=\int c_3$. The inequalities $v\ge0$, $u-v\ge0$, and $\int c_1^3-2u+v\ge0$ imply the displayed bound through $6\operatorname{ch}_3=c_1^3-3c_1c_2+3c_3$. Expanding the inverse twists and applying the degree-two bound yields

$$
|\zeta|\le\frac{32}{3b^3}\left(1+\frac3a+\frac4{a^2}\right),\qquad
|\theta|\le\frac{32}{3a^3}\left(1+\frac3b+\frac4{b^2}\right).
\tag{7}
$$

Consequently, whenever $b\ge a$ and $a\ge8$,

$$
S:=|\zeta|+|\theta|
\le\frac{64}{3a^3}\left(1+\frac3a+\frac4{a^2}\right)
\le\frac{32}{a^3}.
\tag{8}
$$

## Ambient character lattice

Let $h=c_1(\mathcal O_{\mathbf P^N}(1))$, and write the ambient virtual difference as $\mathcal W=F-E$, of rank $t$, with $c_1(\mathcal W)=Dh$. Formally tensor $\mathcal W$ by $\mathcal O(-D/t)$, so its first character becomes zero. Denote the next two coefficients by

$$
\operatorname{ch}_2\bigl(\mathcal W(-D/t)\bigr)=Bh^2,\qquad
\operatorname{ch}_3\bigl(\mathcal W(-D/t)\bigr)=Ch^3.
\tag{9}
$$

This is an actual integral twist when $t=1$. In that case both $B$ and $C$ are integers. To see this, expand the normalized integral $K$-class as $\sum_jm_j[\mathcal O(r_j)]$, with $m_j,r_j\in\mathbf Z$. Its first character is zero, so $\sum_jm_jr_j=0$. The congruences $r^2\equiv r\pmod2$ and $r^3\equiv r\pmod6$ imply

$$
B=\frac12\sum_jm_jr_j^2\in\mathbf Z,
\qquad
C=\frac16\sum_jm_jr_j^3\in\mathbf Z.
\tag{10}
$$

When $t=2$, write $c_2(\mathcal W)=Gh^2$ with $G\in\mathbf Z$. The twist formula gives

$$
B=\frac{D^2}{4}-G
\in\mathbf Z\ \cup\ \left(\frac14+\mathbf Z\right).
\tag{11}
$$

These restrictions come from bundles on projective space. They make no primitivity assumption about $H$ on $X$.

Under the same common twist of $E,F$, the two factors in (2) have first Chern classes $pH$ and $-pH$, where $p=n/t$. Thus they can be written formally as $U_0(pH/a)$ and $V_0(-pH/b)$. Expanding their difference in (2) gives the exact identities

$$
B=-\frac{n^2}{2tc}+\upsilon-\xi,
\tag{12}
$$

$$
C=\frac{t\mu p^3}{6c^2}
+p\left(\frac\xi a-\frac\upsilon b\right)+\zeta+\theta.
\tag{13}
$$

## Rank difference one

Suppose $b=a+1$ and assume for contradiction that $a\ge9$. Put $c=a(a+1)$. Equation (12) becomes

$$
-B=\frac c2+4+\frac8c+\xi-\upsilon.
\tag{14}
$$

The sum of the two absolute bounds from (5) and (6) is exactly $16/a^2$. Therefore

$$
\left|-B-\left(\frac c2+4+\frac8c\right)\right|\le\frac{16}{a^2}.
$$

Both $-B$ and $c/2+4$ are integers. Already for $a\ge5$, the interval just displayed is contained strictly between $c/2+3$ and $c/2+5$. Hence

$$
B=-\frac c2-4,\qquad \upsilon-\xi=\frac8c.
\tag{15}
$$

The sharper endpoints in (5) and (6), specialized to $b=a+1$, now imply

$$
-\frac8c\le\xi\le0,\qquad 0\le\upsilon\le\frac8c.
\tag{16}
$$

Substituting $\upsilon=\xi+8/c$ in (13) gives

$$
C=K+\varepsilon,
\qquad
K=\frac{a(a+1)(2a+1)}6+2(2a+1)\in\mathbf Z,
\tag{17}
$$

$$
\varepsilon=\frac8a-\frac{32(a-1)}{3c^2}
+\frac{c+4}{c}\xi+\zeta+\theta.
\tag{18}
$$

By (8), (16), and $c\ge a^2$,

$$
\varepsilon\ge
\frac1a\left(8-\frac8a-\frac{128}{3a^2}-\frac{32}{a^3}\right)
\ge\frac{4768}{729a}>0
\qquad(a\ge9).
\tag{19}
$$

The negative second term and the nonpositive $\xi$ term in (18) also give

$$
\varepsilon\le\frac8a+\frac{32}{a^3}
\le\frac{680}{729}<1.
\tag{20}
$$

Thus $C$ lies strictly between consecutive integers, contradicting (10). This proves $a\le8$ when $b=a+1$.

## Rank difference two

Suppose $b=a+2$ and assume $a\ge9$. Put $c=a(a+2)$. Equation (12) reads

$$
B=-\frac c4-2-\frac4c+\upsilon-\xi.
\tag{21}
$$

Let $B_0=-c/4-2$. If $a$ is even, $B_0\in\mathbf Z$; if $a$ is odd, $B_0\in1/4+\mathbf Z$. From (5) and (6),

$$
\left|B-B_0\right|
\le\frac4c+\frac{8(1+1/a)}{b^2}+\frac{8(1+1/b)}{a^2}
<\frac{20}{a^2}
\le\frac{20}{81}<\frac14.
\tag{22}
$$

The strict middle inequality uses

$$
\frac{8(1+1/a)}{b^2}+\frac{8(1+1/b)}{a^2}
=\frac{16(a^2+3a+3)}{a^2(a+2)^2}<\frac{16}{a^2}.
$$

Distinct points of $\mathbf Z\cup(1/4+\mathbf Z)$ are separated by at least $1/4$. Equation (11) therefore forces

$$
B=B_0,\qquad \upsilon-\xi=\frac4c.
\tag{23}
$$

In this rank difference, $2C$ is the degree $\delta_3$ of the maximal-minor host, and in particular is an integer. Here is the geometric input ensuring that assertion in the present whole-locus setting. The host $Y=D_{\operatorname{rk}E-1}(E\to F)$ is locally along $X$ the maximal-minor locus of a generic $b\times a$ matrix of normal coordinates, so it has an irreducible codimension-three germ. Every global component has codimension at most three and must meet $X$ by projective dimension intersection. Thus no component has excess dimension, and the expected-height determinantal ideal is Cohen–Macaulay. The Thom–Porteous formula gives

$$
[Y]=c_3(F-E)=2C\,h^3.
\tag{24}
$$

The equality is invariant under the common formal twist. Alternatively, the normalized virtual rank-two class has $c_1=0$, so $c_3=2\operatorname{ch}_3$; the degree-three Chern class of a virtual rank-two class is unchanged by a common twist.

Using (23) in twice equation (13) gives

$$
\delta_3=\binom{a+2}{3}+2(a+1)+\varepsilon,
\tag{25}
$$

$$
\varepsilon=\frac4a+\frac{16(2-a)}{3c^2}
+2\left(1+\frac4c\right)\xi+2(\zeta+\theta).
\tag{26}
$$

For $b=a+2$, equation (5) gives $|\xi|\le8/a^2$. Together with (8) and $c\ge a^2$, this implies

$$
\varepsilon\ge
\frac1a\left(4-\frac{16}{a}-\frac{208}{3a^2}-\frac{64}{a^3}\right)
\ge\frac{932}{729a}>0
\qquad(a\ge9),
\tag{27}
$$

while

$$
\varepsilon\le\frac4a+\frac{16}{a^2}+\frac{64}{a^3}+\frac{64}{a^4}
\le\frac{4852}{6561}<1.
\tag{28}
$$

This contradicts the integrality in (24), since the other terms in (25) are integers. The rank-difference-two case of (1) follows.

## Consequence and scope

The large-rank escape left by the preceding note is therefore excluded for these two rank differences. Combining (1) with its fixed-format host-degree estimates gives finitely many possible ambient dimensions and a uniform degree bound for their maximal-minor hosts. Explicit coarse bounds from those estimates are

$$
b=a+1:\quad N\le75,\quad\deg Y\le40,
$$

$$
b=a+2:\quad N\le83,\quad\deg Y\le141.
$$

For the second bound, substituting $a=1,\ldots,8$ in equations (9), (13), and (14) of the preceding note gives integer upper bounds $108,32,28,37,52,74,103,141$, respectively. These bounds are not optimized.

The contradiction uses ambient integral $K$-theory in addition to positivity. The formal nef numerical data that alone allowed a growing rank parameter need not satisfy this ambient lattice. No unbounded-family claim is made, and this theorem does not apply to arbitrary smooth Calabi–Yau embeddings without an ordinary expected determinantal presentation. Applying the bounded-host/Fitting recovery already established in [Nonsquare host Chern gap](nonsquare-host-chern-gap.md) now gives bounded embedded families, and hence finitely many Hodge pairs, for the entire classes with residual rank difference one or two.
