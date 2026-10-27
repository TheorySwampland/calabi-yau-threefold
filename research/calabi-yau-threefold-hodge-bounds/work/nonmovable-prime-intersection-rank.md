# Intersection rank of a nonmovable prime

Date: 2026-10-25. Scope corrected: 2026-10-27. Status: deduction from the directed prime program, smooth flop formula and [complete Type III numerical bridge](complete-type-iii-numerical-bridge.md), pending separate mathematical review. The rank and cube bounds now cover every nonmovable prime. The cube lower bound is corrected to $-5$ at Chern degree $-2$; the original lower bound remains valid at every other Chern degree.

## Result

Let $X$ be a smooth strict projective Calabi–Yau threefold and $E\subset X$ a prime divisor whose numerical class is outside $\overline{\operatorname{Mov}}^1(X)$. On $N^1(X)_{\mathbf R}$ define

$$
B_E(D_1,D_2)=E D_1D_2,
\qquad r_E=\operatorname{rank} B_E,
\qquad c_E=c_2(X)E.
\tag{1}
$$

Then

$$
\boxed{r_E\le\frac{c_E}{2}+4,
\qquad\text{equivalently}\qquad
c_2(X)E\ge2r_E-8.}
\tag{2}
$$

No primitivity or normality of the original prime, deformation persistence, or polarization hypothesis is required. The complete vertical and horizontal Chern bounds supply every primitive endpoint. A nonmovable determinant prime can therefore satisfy the theorem before it is exposed.

The same program gives the companion cube bound

$$
\boxed{E^3\le9,\qquad E^3\ge
\begin{cases}
-5,&c_E=-2,\\
9-\left(\dfrac{c_E}{2}+3\right)^3,&c_E\ne-2.
\end{cases}}
$$

The proof gives a more informative path estimate. If a strictly $E$-negative flop program first exposes a primitive contraction to a point, then

$$
r_E-1\le k\le\frac{c_E-c_{E_*}}2,
\qquad c_{E_*}\ge-6.
\tag{3}
$$

If its first divisorial endpoint contracts $E_*$ to a curve, then

$$
r_E-2\le k\le\frac{c_E-c_{E_*}}2,
\qquad c_{E_*}\ge-4.
\tag{4}
$$

Here $k$ is the number of strictly negative primitive flop steps. The right sides retain the multiplicity weights of every step; they do not identify a flop with one ordinary curve. The endpoint floors in (3)–(4) are supplied without a normality restriction by the complete numerical bridge.

## Directed program

Run the terminating $(K_X+\epsilon E)$ program for sufficiently small positive rational $\epsilon$. Before a divisorial contraction, every negative step is an $E$-negative flop between smooth Calabi–Yau threefolds. Any negative divisorial contraction must contract $E$ itself: a negative curve lies in the effective support of $E$, so a family sweeping a different exceptional prime is impossible.

The program cannot terminate with $E$ nef. A nef numerical class is closed movable, and small markings preserve the closed movable cone. Such an endpoint would contradict the hypothesis on $[E]$. The program therefore reaches a primitive divisorial contraction

$$
X=X_0\dashrightarrow X_1\dashrightarrow\cdots
\dashrightarrow X_k=X_*
\xrightarrow{f}Y,
\tag{5}
$$

whose sole exceptional prime is the transform $E_*$. These are the directed-program inputs used in the [universal prime Chern floor](complete-type-iii-numerical-bridge.md#the-universal-prime-floor). This argument also follows the prime-divisor discussion in [Wilson, *Boundedness questions for Calabi–Yau threefolds*, §2](https://arxiv.org/html/1706.01268v8#S2).

The numerical divisor spaces along (5) are identified by strict transform. At step $j$, orient the primitive integral contracted curve class $\eta_j$ so that

$$
a_j=-E_j\eta_j\in\mathbf Z_{>0}.
$$

Write the smooth flop coefficients as

$$
N_j=\sum_{d>0}n_{j,d}d,
\qquad K_j=\sum_{d>0}n_{j,d}d^3,
\qquad n_{j,d}\in\mathbf Z_{\ge0},
\tag{6}
$$

with at least one nonzero coefficient at each actual step. Thus $N_j,K_j\ge1$. The [smooth flop formula](small-wall-nef-trace-production.md#smooth-flop-formula), or [Wilson, §1, equation (1)](https://arxiv.org/html/1706.01268v8#S1), gives

$$
\begin{aligned}
c_2(X_{j+1})E_{j+1}
  &=c_2(X_j)E_j-2a_jN_j,\\
B_{E_{j+1}}
  &=B_{E_j}+a_jK_j\,\eta_j\otimes\eta_j.
\end{aligned}
\tag{7}
$$

The second identity is the polarization of the cubic transformation, with the divisor $E$ fixed in one slot. Its correction is positive semidefinite and has rank one. In particular, with

$$
S=\sum_{j=0}^{k-1}a_jN_j
  =\frac{c_E-c_{E_*}}2,
\qquad
\ell=\dim\operatorname{span}\{\eta_0,\ldots,\eta_{k-1}\},
\tag{8}
$$

one has

$$
\boxed{\ell\le k\le S,
\qquad r_E\le\operatorname{rank}B_{E_*}+\ell.}
\tag{9}
$$

Repeated curve directions can lower $\ell$; large width or nonprimitive virtual curve classes can raise $S$. The estimate keeps these distinctions. Inserted $E$-trivial flops change neither $B_E$ nor $c_E$ and do not enter (8).

## Intersection form at the endpoint

Set $W=f^*N^1(Y)_{\mathbf R}\subset N^1(X_*)_{\mathbf R}$. Since the contraction is primitive, $W$ has codimension one.

If $f(E_*)$ is a point, any pulled-back divisor restricts numerically trivially to $E_*$. Hence

$$
B_{E_*}(W,N^1(X_*)_{\mathbf R})=0,
\qquad\operatorname{rank}B_{E_*}\le1.
\tag{10}
$$

If $f(E_*)$ is a curve, two pulled-back divisors have zero product on $E_*$: their restrictions come from a curve. Equivalently, projection formula gives

$$
B_{E_*}(W,W)=0.
\tag{11}
$$

In a basis consisting of $W$ and one complementary vector, its matrix has the form

$$
\begin{pmatrix}0&v\\v^{\mathsf T}&b\end{pmatrix},
$$

so $\operatorname{rank}B_{E_*}\le2$. This is the required rank statement for a contraction to a curve; it does not incorrectly make every pulled-back class a radical vector.

The complete endpoint Chern bounds give

$$
\begin{array}{c|c|c}
\text{Endpoint}&\operatorname{rank}B_{E_*}\text{ at most}
&c_{E_*}\text{ at least}\\\hline
\text{Type II}&1&-6\\
\text{Vertical generic-}A_1\text{ type III}&2&-4\\
\text{Horizontal generic-}A_2\text{ type III}&2&-2.
\end{array}
\tag{12}
$$

For the vertical row, the conductor margin gives $c_{E_*}\ge4(g-1)+\delta\ge-4$, including a singular centre and vertically nonnormal exceptional surface. For the horizontal row, the gluing theorem proves the smooth-centre double-cover formula $c_{E_*}=6g'-4g-2$, and Hurwitz gives the floor $-2$. The [complete numerical bridge](complete-type-iii-numerical-bridge.md#result) explains why these exhaust the generic types.

Combining (9) with the first two rows gives, respectively,

$$
r_E\le1+\frac{c_E+6}{2}
\quad\text{or}\quad
r_E\le2+\frac{c_E+4}{2}.
\tag{13}
$$

Both are exactly (2). A horizontal generic-$A_2$ endpoint gives the slightly stronger path-dependent estimate $r_E\le c_E/2+3$.

## Cube bound

The endpoint formulas in [the complete numerical bridge](complete-type-iii-numerical-bridge.md#result) give

$$
\boxed{E_*^3\le9,\qquad E_*^3\ge
\begin{cases}
-2c_{E_*}-3,&\text{type II or horizontal type III},\\
-\dfrac{13}{2}c_{E_*}-18,&\text{vertical type III}.
\end{cases}}
\tag{14}
$$

For type II, $E_*^3=d\le9$ and $c_{E_*}=12-2d$, so $d+2c_{E_*}=24-3d\ge-3$. Horizontal type III has the stronger inequality $E_*^3+2c_{E_*}\ge0$. For vertical type III, its bound $-E_*^3\le\frac{13}{2}c_{E_*}+18(1-g)$ implies (14) because $g\ge0$. The upper cube bounds in these three cases are $9$, $7$ and $8$. The vertical inequality retains all conductor corrections.

Expand the coefficients $n_{j,d}$ as repetitions and let the resulting positive integers be $u_i=d a_j$. Equations (7)–(8) and the cubic flop formula give

$$
\sum_i u_i=S,\qquad
E_*^3-E^3=\sum_i u_i^3\le S^3.
\tag{15}
$$

Put $m=c_E/2+3$. The prime floor and parity make $m$ a nonnegative integer, and $0\le S\le m$. For a type-II or horizontal endpoint and $m\ge2$, (14)–(15) yield

$$
\begin{aligned}
E^3
&\ge-2(c_E-2S)-3-S^3\\
&=9-4m+4S-S^3\\
&\ge9-m^3,
\end{aligned}
\tag{16}
$$

because

$$
m^3-S^3-4(m-S)
=(m-S)(m^2+mS+S^2-4)\ge0.
$$

For a vertical endpoint, its Chern floor gives $0\le S\le m-1$. Equations (14)–(15) instead give

$$
E^3\ge21-13m+13S-S^3.
$$

For $m\ge4$, the difference between this expression and $9-m^3$ is

$$
12+(m-S)(m^2+mS+S^2-13)\ge0.
$$

For $m=3$, checking the allowed integers $S=0,1,2$ gives the same lower bound. Finally the [complete negative-prime list](negative-chern-prime-short-path.md#result) gives cube $9$ when $m=0$, cube $8$ when $m=1$, and cubes in $\{-5,1,7\}$ when $m=2$. The new possible vertical triple $(-5,-2,-1)$ is why the old lower bound $1$ at $c_E=-2$ is not restored. Since every negative flop increases the cube of $E$, (14) also gives the upper bound. Therefore

$$
\boxed{E^3\le9,\qquad E^3\ge
\begin{cases}
-5,&c_E=-2,\\
9-\left(\dfrac{c_E}{2}+3\right)^3,&c_E\ne-2.
\end{cases}}
\tag{17}
$$

The lower estimate uses the entire weighted Chern cost, not just the number of flops. It requires neither an ordinary-flop or rational-base assumption nor an endpoint normality hypothesis.

## Equality and effective support

If equality holds in (2), every inequality contributing to (13) must be an equality. A point endpoint then has $E_*^3=9$, $k=r_E-1$, and $a_jN_j=1$ at every step. A curve endpoint has $c_{E_*}=-4$; the [equality case of the complete endpoint bound](complete-type-iii-numerical-bridge.md#negative-endpoint-and-the-remaining-numerical-possibility) forces it to be normal with $E_*^3=8$. Then $k=r_E-2$, and again $a_jN_j=1$ at every step. Therefore $a_j=1$, $n_{j,1}=1$, and all other $n_{j,d}$ vanish. The cubic formula consequently gives, in either case,

$$
\boxed{E^3=10-r_E,
\qquad c_E=2r_E-8,
\qquad\chi(\mathcal O_E)=1.}
\tag{18}
$$

This records the numerical rigidity of equality. No normality assertion about the original prime is inferred.

There is also a useful support version. Suppose

$$
D=\sum_{i=1}^s b_iE_i,
\qquad b_i\in\mathbf Z_{>0},
\qquad [E_i]\notin\overline{\operatorname{Mov}}^1(X).
$$

Rank subadditivity and (2) give

$$
\boxed{\operatorname{rank}B_D
\le\sum_i\left(\frac{c_2(X)E_i}{2}+4\right)
\le\frac{c_2(X)D}{2}+4\sum_i b_i.}
\tag{19}
$$

For the second inequality, use $c_2(X)E_i/2+4\ge r_{E_i}\ge1$, or directly the prime floor $c_2(X)E_i\ge-6$. Thus an effective divisor with controlled Chern degree and controlled total prime multiplicity would control the rank of its intersection matrix. The construction of such a divisor remains separate.

## The numerical Wall family

Retain the rank-$\rho$ lattice and cubic from [the numerical minimum obstruction](minimum-volume-wall-obstruction.md#lattice-and-cubic), writing $\rho$ instead of $r$ to distinguish the lattice rank from (1). Thus

$$
\begin{aligned}
\mu(x,y,z)&=6\rho\,\sigma(x)\sigma(y)\sigma(z)
-\sigma(x)Q(y,z)-\sigma(y)Q(x,z)-\sigma(z)Q(x,y),\\
\sigma(H)&=1,\qquad Q(H,-)=0,\qquad c_2=12\sigma.
\end{aligned}
\tag{20}
$$

Suppose these data have an actual smooth projective Calabi–Yau realization in which $H$ is nef and big and its ample-model morphism contracts no prime. This includes an ample $H$. For any effective prime $E$, put $s=\sigma(E)$. Then

$$
H^2E=6\rho s>0,
$$

so $s$ is a positive integer. On $\ker\sigma$ the form $B_E$ is $-sQ$, which is negative definite, while $B_E(H,H)=6\rho s>0$. Consequently $B_E$ has signature $(1,\rho-1)$ and full rank $\rho$.

For every nonmovable prime, (2) gives

$$
\boxed{\sigma(E)\ge
\left\lceil\frac{\rho-4}{6}\right\rceil,
\qquad
H^2E\ge6\rho\max\!\left\{1,
\left\lceil\frac{\rho-4}{6}\right\rceil\right\}.}
\tag{21}
$$

Moreover, if $\rho\ge3$, no primitive divisorial contraction can already occur on this model: its exceptional prime would have full intersection rank $\rho$, contradicting (10)–(11). If such a prime becomes exceptional after directed flops, the number of steps must satisfy (3) or (4). The intersection form changes along those flops, so this does not exclude divisorial contractions on other smooth models.

The cube bound supplies a uniform constraint on the direction of each nonmovable prime. Since $E^3=6\rho s^3-3sQ(E,E)$ and $c_E=12s$, (17) gives

$$
\begin{aligned}
Q(E,E)
&\le 2\rho s^2+\frac{(6s+3)^3-9}{3s}\\
&=(2\rho+72)s^2+108s+54+\frac6s\\
&\le(2\rho+240)s^2.
\end{aligned}
\tag{22}
$$

Here $c_E=12s>0$, so the corrected $c_E=-2$ alternative in (17) does not arise. Thus (22) holds for every nonmovable prime on the displayed model, without first making the complex structure general. It supplies the numerical prime bound used in [the geometric minimum-exclusion argument](wall-minimum-geometric-exclusion.md); the separate very-general and classification claims there retain their own hypotheses.

The conclusion is an actual geometric restriction on a possible realization. The rank-one correction identity (7), path estimate (9), and primitive endpoint rank bounds (10)–(11) use no endpoint normality classification. In particular, the absence of a primitive divisorial contraction on the displayed full-rank Wall model for $\rho\ge3$ still follows from those rank statements alone. The numerical prime bounds do not declare the Wall data unrealizable or bound all Calabi–Yau Picard numbers. A bound on $c_2(X)H$ also does not bound the Chern degree of the prime needed in (2).
