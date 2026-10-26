# Boundary blowup ample chamber

Date: 2026-10-27. Status: completed reconstruction criterion for actual ample divisors, pending separate mathematical review. In a strict ordered-weight chamber, ampleness after arbitrary smooth boundary-curve blowups is equivalent to ampleness of the restriction to the abelian boundary. The proof works for del Pezzo and conic terminal models whenever the terminal polarization has a nef remainder after subtracting a positive anticanonical multiple. It does not construct an unbounded projective Calabi–Yau family.

## Result

Let $Y$ be a smooth projective threefold with a smooth abelian divisor $A$. Let $P_0$ be an ample rational divisor and let $t>0$ be rational such that

$$
Q_0:=P_0-tA\quad\text{is nef}.
\tag{1}
$$

Starting from $Y=Y_0$, successively blow up smooth connected curves $B_j$ in the strict boundary:

$$
Y_r\xrightarrow{\pi_r}Y_{r-1}\longrightarrow\cdots
\xrightarrow{\pi_1}Y_0.
\tag{2}
$$

Every strict boundary $A_j$ is isomorphic to $A$, since each centre is a Cartier divisor in that boundary. Identify all centres with their actual curves in $A$. The centres may intersect, may meet tangentially, and may repeat under this identification.

Choose rational numbers

$$
t>a_1>a_2>\cdots>a_r>0,
\tag{3}
$$

and define recursively

$$
P_j=\pi_j^*P_{j-1}-a_jE_j,
\qquad
H_j=P_j|_{A_j},
\qquad
N_j=\mathcal O_{A_j}(A_j).
\tag{4}
$$

Thus, writing earlier exceptional divisors with their total transforms,

$$
P_r=\pi^*P_0-\sum_{j=1}^r a_jE_j^*,
\qquad
H_r=H_0-\sum_{j=1}^r a_jB_j,
\qquad
N_r=N_0-\sum_{j=1}^r B_j.
\tag{5}
$$

Then

$$
\boxed{P_r\text{ is ample on }Y_r
\quad\Longleftrightarrow\quad
H_r\text{ is ample on }A.}
\tag{6}
$$

The ordering and strict inequalities in (3) are part of the theorem. Boundary ampleness alone is not asserted to characterize every possible exceptional-weight vector, including vectors on a nef-threshold wall.

## One blowup

The following criterion is the geometric input. Let $\pi:V\to Y$ be the blowup of a smooth curve $B\subset A$, with exceptional divisor $E$ and strict boundary $A'$. Let $a>0$ and suppose both

$$
Q=P_0-aA\text{ is ample on }Y,
\qquad
H=P_0|_A-aB\text{ is ample on }A.
\tag{7}
$$

Then $P=\pi^*P_0-aE$ is ample on $V$. Indeed,

$$
P=\pi^*Q+aA'.
\tag{8}
$$

A curve contained in $A'$ has positive $P$-degree by (7). A curve not contained in $A'$ has nonnegative intersection with $A'$. If it is not contracted by $\pi$, its intersection with $\pi^*Q$ is positive. If it is contracted, it is an exceptional ruling fiber $\ell$, and $P\cdot\ell=a>0$. Therefore $P$ is nef and has positive degree on every irreducible curve.

Put $L=\pi^*Q$. For a surface $T\ne A',E$, the cycle $A'\cdot T$ is effective and $L^2T>0$, so

$$
P^2T-L^2T=a(P+L)A'T\ge0.
\tag{9}
$$

For $T=A'$, the square is $H^2>0$. For $T=E$, one has $L^2E=0$, while $A'\cap E$ is the section identified with $B$. Consequently

$$
P^2E=a\bigl(H\cdot B+Q|_A\cdot B\bigr)>0.
\tag{10}
$$

Finally $L^3=Q^3>0$, and

$$
P^3-L^3=a(P^2+PL+L^2)A'>0.
\tag{11}
$$

Here the restrictions of both $P$ and $L$ to $A'$ are ample. The Nakai–Moishezon criterion now proves that $P$ is ample. This checks the exceptional surface and threefold volume as well as all curves; strict curve positivity alone would not suffice.

## Induction

Every effective curve on an abelian surface is nef. Thus $H_r$ ample implies that every intermediate

$$
H_j=H_r+\sum_{k>j}a_kB_k
\tag{12}
$$

is ample. More generally, for any $0\le s<t$, equations (1) and (5) give

$$
H_j-sN_j
=\left(1-\frac{s}{t}\right)H_j
+\frac{s}{t}Q_0|_A
+\sum_{k\le j}s\left(1-\frac{a_k}{t}\right)B_k.
\tag{13}
$$

The right side is ample: its first coefficient is positive, and the remaining summands are nef. This identity is the reason the assertion survives arbitrary intersections or repeated centres.

Prove (6) by induction on $r$. The necessity is immediate. For sufficiency, put $a=a_r$ and consider the divisor $P_{r-1}-aA_{r-1}$. It is obtained through the first $r-1$ blowups from the initial ample divisor

$$
P_0-aA=\left(1-\frac at\right)P_0+\frac atQ_0,
\tag{14}
$$

using weights $a_1-a>\cdots>a_{r-1}-a>0$. Its new upper scale is $t-a$, and its nef remainder is still $Q_0$. Its boundary restriction is ample by (13). The induction hypothesis therefore makes $P_{r-1}-aA_{r-1}$ ample. The one-blowup criterion (7), applied to the last centre with boundary restriction $H_r$, then makes $P_r$ ample.

## Use for endpoint construction

For a product del Pezzo cap $Y=S\times E$ with $A=D\times E$ and $D\in|-K_S|$ a smooth elliptic curve, one may take

$$
P_0=tA+\operatorname{pr}_E^*L,
\qquad t>0,\quad \deg L>0.
\tag{15}
$$

The same argument applies to a smooth conic or del Pezzo Mori cap whenever its actual ample polarization has a nef remainder $P_0-tA$. The [polarized minimal model program](rational-abelian-cap-polarized-mmp.md) produces precisely such a terminal nef remainder. Formula (6) supplies a converse construction statement for strict ordered weights: a numerical candidate with a realized sequence of smooth centre curves and an ample boundary class has an actual ample divisor on the resulting threefold.

For two directly glued del Pezzo outputs, the [polarized defect bound](abelian-cap-polarized-defect-bound.md) now excludes unbounded total centre genus in this chamber and more generally under the non-strict scaling weights. Thus the criterion is not itself an unbounded construction. Its remaining constructive use concerns conic output and other configurations not covered by that defect theorem. Exact line-bundle normal matching and actual edge polarization matching are still required before applying the [projective smoothing criterion](abelian-path-projective-smoothing-criterion.md).
