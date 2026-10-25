# Parameterized canonical moving-volume bound

Date: 2026-10-25. Status: a new quantitative minimum-selector theorem, pending separate mathematical review. The almost-theta argument is parameterized by the coupled canonical discrepancy budget, rather than separate fixed ranges for its two terms. The all-Chern normal-section theorem supplies the actual source interface, and the minimum-specific linear pencil transfer converts the curve bound into an explicit quadratic bound in the Chern deficit.

## Result

Let $X$ be a smooth strict projective Calabi–Yau threefold with no fibred smooth flop model. Let $H$ be the actual integral nef-big minimum positive-volume movable selector, and put

$$
V=H^3,\qquad J=\frac{c_2(X)H-2V}{4}=3h^0(X,H)-V,
\qquad d=\max\{0,-J\},\qquad s=d+12.
\tag{1}
$$

For each integer $s\ge12$, define

$$
a_s=\left\lceil\frac{5s}{2}\right\rceil-9,
\qquad L_s=\left\lceil\frac{10a_s}{3}\right\rceil,
\qquad h_s=\left\lfloor\frac{L_s}{2}\right\rfloor+s-1,
\tag{2}
$$

$$
B_s=h_s(h_s+1)+L_s+7s-11,
\qquad F(d)=3B_{d+12}+d+12.
\tag{3}
$$

Then

$$
\boxed{V\le F(d)\le81(d+12)^2.}
\tag{4}
$$

The first values are

| Chern deficit | $a_s$ | $L_s$ | $h_s$ | $B_s$ | Volume bound |
| --- | --- | --- | --- | --- | --- |
| $J\ge0$, $d=0$ | $21$ | $70$ | $46$ | $2305$ | $V\le6927$ |
| $J=-1$ | $24$ | $80$ | $52$ | $2916$ | $V\le8761$ |
| $J=-2$ | $26$ | $87$ | $56$ | $3366$ | $V\le10112$ |

In particular, the previous near-high-Chern source range improves to

$$
\boxed{c_2(X)H\ge2V-8\quad\Longrightarrow\quad V\le10112.}
\tag{5}
$$

For any unbounded-volume sequence of these selectors, (4) gives the quantitative necessary condition

$$
d\ge\frac{\sqrt V}{9}-12\longrightarrow\infty.
\tag{6}
$$

Once $V>11664$, this deficit is positive, so equivalently

$$
\boxed{c_2(X)H\le2V-\frac49\sqrt V+48.}
\tag{7}
$$

This is a growing absolute gap from $2V$. It does not give a fixed positive gap in the ratio $c_2(X)H/V$, and it does not settle unrestricted Hodge boundedness.

## A coupled curve budget

We first prove an abstract curve statement. Let $C$ be a smooth connected complex projective curve and let $A$ be a complete globally generated line bundle giving a birational morphism. Assume

$$
h^0(A)=b+2,\qquad \deg A=3b+c,\qquad
K_C=2A+D_0,\qquad D_0\ge0,\qquad\deg D_0=2t,
\tag{8}
$$

where $b,c,t$ are integers and

$$
s\ge12,\qquad c\ge2,\qquad t\ge0,\qquad c+t\le s,
\qquad b>B_s.
\tag{9}
$$

Then

$$
\boxed{\operatorname{gon}(C)\le10a_s-1.}
\tag{10}
$$

The coupled inequality $c+t\le s$ is the actual source advantage: the moving-volume loss lowers $c$ by exactly the same amount that can increase $t$. We retain this dependence throughout the proof.

For brevity write $a=a_s$, $L=L_s$, and $h=h_s$. The elementary numerical consequences of (2)–(3) used below are

$$
a\ge21,\qquad 10a>3s,\qquad L>2s,
\qquad h\ge3s,\qquad B_s>9s^2.
\tag{11}
$$

For example, $a\ge5s/2-9$ gives $L\ge(25s-90)/3$; hence $h\ge(31s-99)/6\ge3s$ for $s\ge12$. The other assertions follow immediately.

## Residual birationality with variable discrepancy

Let $E$ be a gonality pencil of degree $k$, and put

$$
n=h^0(A-E),\quad \epsilon=2n+k-2b-4,
\quad Z=\operatorname{Fix}|A-E|,\quad z=\deg Z,
$$

$$
N=A-E-Z,\qquad R=n-1=b+1-\frac k2+\frac\epsilon2,
\qquad D=\deg N=3b+c-k-z.
\tag{12}
$$

Suppose towards a contradiction that $k\ge10a$. The Clifford-degree theorem and the corrected pencil trick used in the [almost-theta curve proof](almost-theta-moving-curve-gonality-bound.md#the-pencil-and-its-residual) give

$$
k-3\le\operatorname{Cliff}(C)\le b+c-3,
\qquad k\le b+c,\qquad \epsilon\ge-t,
\tag{13}
$$

$$
n\ge\frac{b-c-t+4}{2}>2,
\qquad k+z+\epsilon\le b+c+1,
\qquad D-2R\ge k-3.
\tag{14}
$$

Here the degree argument applies because $b>c$, so $A$ cannot compute the Clifford index. The pencil-trick correction is exactly $\epsilon\ge t-u$ with $0\le u\le2t$. No boundedness assumption on $t$ enters these identities.

The residual is birational in this variable range as well. Indeed,

$$
D-5(R-1)\le-\frac b2+\frac52(c+t)<0,
\qquad D-6R\le-b+3(c+t)-6<0.
\tag{15}
$$

Thus its map has degree at most four. For image degree three or four the ordinary Castelnuovo quotient is one. For degree two it is one or two. The same genus and pullback-gonality calculation as in the [residual birationality proof](almost-theta-moving-curve-gonality-bound.md#residual-birationality) gives respectively

$$
\begin{array}{c|c}
\text{Composite case}&\text{Necessary inequality}\\ \hline
\delta=3&3k+2z+3\epsilon\le2c+12,\quad k\le s+4\\
\delta=4&k\le-b+c+8-z-2\epsilon\le-b+2s+6<0\\
\delta=2,\ \text{quotient two}&k\le2c+2-2z-3\epsilon\le3s.
\end{array}
\tag{16}
$$

These contradict $k\ge10a$. In the degree-two quotient-one case, the normalized image has genus at most $(b+c-2-z-\epsilon)/2$. Castelnuovo–Severi makes the gonality pencil descend to this double cover, since otherwise

$$
g(C)\le2b+2c+t-3<3b+c+t+1.
$$

The degree of the quotient of the resulting line subbundle of $\pi_*A$ is at most

$$
-\frac b2+\frac c2-4-\frac z2-\epsilon-t<0.
$$

All sections of $A$ would factor through the cover, contradicting its birationality. This is the same actual bundle argument as in the cited proof, with $\epsilon\ge-t$ and $b>c$ supplying its two inequalities. Therefore $N$ is birational.

## A parameterized Petri gap

Write $q=h^0(2E)$ and $u_0=h^0(A-2E)$. The actual pencil quotient of $H^0(A)$ has dimension

$$
q_A=k-b-2-\epsilon+u_0.
$$

The coordinate quadratic image of $A$ has dimension at least $3b+3$, by the linear-general-position hyperplane bound. After multiplying by the section of $D_0$, its canonical cokernel has dimension at most $c+t-2\le s-2$. The induced map between the two pencil quotients consequently gives

$$
q\le s+1+\binom{q_A+1}{2}.
\tag{17}
$$

The birational residual gives $h^0(2N)\ge3R$. Riemann–Roch and the increase by at most $2z+2t$ after adding $2Z+D_0$ give

$$
q\ge\frac k2+\frac{3\epsilon}{2}+3-c-t
\ge\frac k2+6-\frac{5s}{2}.
\tag{18}
$$

The last inequality retains $c\ge2$: it implies $t\le s-2$. These are genuine section-space inequalities, as established in the [defective Petri construction](almost-theta-moving-curve-gonality-bound.md#the-actual-defective-petri-quotient).

Suppose $k\ge b-L+1$. If $u_0\le1$, then $q_A\le c+t-1\le s-1\le h$. If $u_0\ge2$, Clifford applied to $A-2E$ gives

$$
q_A\le\frac{b-k+c+1}{2}-\epsilon
\le\frac{L+c}{2}+t
\le\frac L2+s-1,
$$

so again $q_A\le h$. Equations (17)–(18) would give

$$
b-L+13-5s\le2q\le2s+2+h(h+1),
$$

or $b\le h(h+1)+L+7s-11=B_s$, contrary to (9). Therefore

$$
\boxed{k\le b-L.}
\tag{19}
$$

This is the only quadratic cost in the parameter: the Petri quotient of dimension at most $h$ contributes at most $\binom{h+1}{2}$ canonical sections.

## The shifted doubled pencil and quadratic hull

Let $p\in\{0,1\}$ denote the parity of $k$. Since $g(C)=3b+c+t+1$, (19) gives

$$
g(C)-\bigl(3k+10a+5p-6\bigr)
\ge3L+c+t+7-10a-5p\ge4.
\tag{20}
$$

The [parameterized double-pencil theorem](parameterized-double-pencil-section-bound.md#curve-theorem) applies because $a\ge21$ and $k\ge10a$. Thus

$$
q\le\left\lfloor\frac k2\right\rfloor-a.
\tag{21}
$$

The residual image $C_N\subset\mathbf P^R$ is linearly normal because $N$ is complete and birational. Its general hyperplane point section $\Gamma$ therefore satisfies $h_\Gamma(2)=h_{C_N}(2)-(R+1)$. Riemann–Roch gives $h^0(2N)\le q+3b+c+t-2k$, so

$$
\begin{aligned}
h_\Gamma(2)-(2R+2)
&\le q-\frac k2+c+t-6-\frac{3\epsilon}{2}\\
&\le-a+c+\frac{5t}{2}-6\\
&\le-a+\frac{5s}{2}-9\le0.
\end{aligned}
\tag{22}
$$

The required numerical range is retained:

$$
D-2R\ge k-3\ge207,\qquad
D-4R\le-L+c-4+2t\le-L+2s-6<0,
\tag{23}
$$

$$
R\ge\frac{b-s+2}{2}>119.
$$

A general hyperplane section is in symmetric position. Thus the proved cases through $h_\Gamma(2)=2R+2$, followed by the [fixed-component quadratic-hull lift](endpoint-theta-quadratic-hull-closure.md#the-fixed-quadratic-hull-supplies-a-global-surface), place $C_N$ on a surface of degree at most $R+2$. The [sectional-genus-three ruling bound](endpoint-theta-double-pencil-section-bound.md#one-higher-surface-degree) gives $k\le24$, contrary to $k\ge10a\ge210$. This proves the abstract theorem (10).

No higher unproved symmetric-position case has been used. The parameter affects the doubled-pencil projection and the preliminary Petri dimension bound, while the final residual quadratic allowance stays $2R+2$.

## The actual all-Chern source

Return to the selector of (1), first with $V\ge730$. The [all-Chern canonical-section theorem](all-chern-canonical-section-normality.md) makes a general $S\in|H|$ normal Du Val, with minimal resolution $S_0$ satisfying

$$
K_{S_0}^2=V,\qquad q(S_0)=0,\qquad
p_g(S_0)=r-1,\qquad r=h^0(X,H),
\tag{24}
$$

and birational complete canonical system. This is the genuine source input; normality is not inferred from a numerical gap alone.

Resolve its canonical moving system, and let $M$ be its free moving divisor. The elementary canonical moving-image inequality and the exact base budget give

$$
\beta=V-M^2\le10-J,\qquad
(K_{S_0}+N)Z+\sum_i m_i^2=\beta,
\tag{25}
$$

where $|K_{S_0}|=|N|+Z$ and $m_i$ are the successive point-base multiplicities. On the resolution $T$, write $G=K_T-M$. The [canonical moving-curve calculation](canonical-moving-volume-bound.md#the-actual-canonical-moving-curve) gives

$$
MG=NZ+\sum_i m_i(m_i+1)\le2\beta.
\tag{26}
$$

For a general smooth $C\in|M|$, put $A=M|_C$, $D_0=G|_C$, and $b=r-4$. Its complete series is free and birational, and

$$
h^0(A)=b+2,\qquad
\deg A=3b+c,\qquad c=12-J-\beta\ge2,
\qquad \deg D_0=2t,\quad0\le t\le\beta.
\tag{27}
$$

Consequently the coupled budget is

$$
c+t\le12-J\le s,\qquad\beta\le s-2.
\tag{28}
$$

If $J\le0$, then $V=3b+s$. If $J\ge0$, the accepted high-Chern upper bound gives $J\le6$, so

$$
3b+6\le V\le3b+s.
\tag{29}
$$

Suppose $b>B_s$. The abstract curve theorem gives $k\le10a_s-1$. The [minimum-selector linear pencil transfer](minimum-selector-linear-pencil-transfer.md#result) applies to this actual normal section and moving curve, and gives

$$
3V\le16k+4\beta
\le16(10a_s-1)+4(s-2)<404s.
\tag{30}
$$

On the other hand, (11) and (29) give $V>27s^2$. These are incompatible for $s\ge12$. Hence $b\le B_s$, and $V\le3B_s+s=F(d)$. The already bounded case $V<730$ is also below the first value $F(0)=6927$, proving the first inequality in (4).

## The coarse quadratic form and remaining gap

For $s\ge12$, the definitions give

$$
a_s\le\frac{5s}{2}-\frac{17}{2},\qquad
L_s\le\frac{25s-83}{3},\qquad
h_s\le\frac{31s}{6}-14.
$$

Using the weaker bound $L_s\le25s/3$ in (3), one obtains

$$
3B_s+s
\le\frac{961}{12}s^2-\frac{743}{2}s+513
\le81s^2.
\tag{31}
$$

This proves the simpler second inequality in (4). The first three exact values follow directly from (2)–(3), and yield (5). Equations (6)–(7) follow by rearranging (4).

The bound is now unconditional within the actual nonfibred minimum-selector branch because the separate all-Chern normal-section theorem supplies (24). Without that theorem, precisely the same proof would be conditional on a normal Du Val section with the stated canonical invariants and birationality; it would not establish a fixed-deficit bound for arbitrary source sections.

The remaining limitation is quantitative. The Petri step has a quadratic cost in the bounded canonical discrepancy, so (4) permits $d$ of order $\sqrt V$. Neither the linear transfer nor the all-Chern normality theorem removes that cost. A fixed-ratio conclusion would need a further argument controlling those Petri quotients or a different curve mechanism.

The subsequent [function-field linear Petri theorem](gonal-function-field-linear-petri-bound.md) supplies that further structural argument when the actual doubled pencil is birational. Its [source synthesis](linear-deficit-canonical-volume-bound.md) verifies this entry condition before applying the Petri bound and proves $3V\le164d+1624$ throughout $V\ge730$. Thus every large-volume source now satisfies $41c_2(X)H\le79V+1624$, and the former range $J\ge-3$ has $V\le729$. The quadratic theorem above remains an earlier independent parameterized bound; the successor is the stronger current Chern-gap conclusion.
