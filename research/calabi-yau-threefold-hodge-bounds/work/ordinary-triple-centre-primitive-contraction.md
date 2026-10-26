# A primitive contraction with an ordinary triple centre

Date: 2026-10-27. Status: a new explicit algebraic local construction, pending separate mathematical review. The smooth crepant contraction is projective over an affine target, has one exceptional prime and relative Picard number one, and its centre is irreducible. Its local conductor charge is $(\Delta,M,\delta)=(3,3,2)$. No compact projective Calabi–Yau realization is asserted.

## Result and numerical significance

Work on the affine open set $x+1\ne0$. Put $d=x+1$ and define

$$
Y=\{t^2=x^3d^2-3xdyz+dy^3+z^3\},
\tag{1}
$$

with the curve $B$ parametrized by

$$
x=s^3-1,\qquad y=s(s^3-1),\qquad
z=s^2(s^3-1),\qquad t=0,
\qquad s\in\mathbf C^*.
\tag{2}
$$

Its ideal is

$$
I_B=(t,u,v,w),\qquad
u=xz-y^2,\quad v=xdy-z^2,\quad
w=x^2d-yz.
\tag{3}
$$

Then

$$
f:X=\operatorname{Bl}_B Y\longrightarrow Y
\tag{4}
$$

is a smooth crepant projective morphism with one exceptional prime $E$, $-E$ relatively ample, and

$$
\rho(X/Y)=1.
\tag{5}
$$

The reduced central fibre over the origin has three rational components meeting at one point. The irreducible centre has an ordinary nonplanar triple point there and is smooth elsewhere. The target is cD$_4$ at that point and has transverse $A_1$ along the rest of $B$.

The normalization of $E$ is a smooth conic bundle over $\widetilde B=\mathbf C^*$. Above the three points $s^3=1$ it has three split conic fibres, and the conductor is the sum of those three full fibres. Thus

$$
\boxed{\Delta=3,\qquad M=3,\qquad\delta(B,0)=2.}
\tag{6}
$$

For the two targets in [the full-fibre conductor theorem](vertical-type-iii-full-fibre-conductor.md),

$$
\Delta+4M-6\delta=3>0,
\qquad
\Delta+4M-8\delta=-1.
\tag{7}
$$

In particular, the stronger estimate $\Delta+4M\ge8\delta$ cannot be proved point by point from these local smoothness, crepancy, and primitivity hypotheses. The Chern-floor target is satisfied, and $(\Delta+4M)/\delta=15/2$ still has a positive margin above six. Equation (7) does not disprove a global inequality on a compact Calabi–Yau threefold: other fibres could contribute additional positive charge.

## The irreducible triple-point centre

The curve is irreducible because (2) is the image of the irreducible curve $\mathbf C^*$. Away from $x=0$, its inverse parameter is $s=y/x$, so it is birational to $\mathbf C^*$. The parameter is integral, since $s^3=x+1$, and it is invertible on the chosen affine open. Thus (2) is the normalization.

The ideal in (3), without $t$, is the ideal of $2\times2$ minors of a Hilbert–Burch matrix with entries $x,y,z,xd$. It is a height-two Cohen–Macaulay ideal. On $x\ne0$ its quotient is the irreducible parametrized curve, and on $x=0$ its support is just the origin. It therefore has no additional component or embedded point and defines $B$.

The three points above the origin are the roots $s_i^3=1$. Their tangent vectors in $(x,y,z)$ are proportional to

$$
(1,s_i,s_i^2),\qquad i=1,2,3.
$$

These are linearly independent. Hence the centre has three smooth branches with independent tangents, analytically the ordinary triple point formed by the three coordinate axes. Its normalization quotient has dimension two, and the centre conductor has colength three in the normalization:

$$
\delta(B,0)=2,\qquad c_B=3.
\tag{8}
$$

There is no other singular point of $B$. The parametrization is injective away from the three identified points, and its derivative does not vanish on $\mathbf C^*$.

Writing $F$ for the right side of (1), its derivatives satisfy $F_y=-3du$ and $F_z=-3v$. Because $d$ is invertible, their vanishing, together with $F=t=0$, gives precisely $B$. Away from the origin the normal quadratic form is nondegenerate, giving transverse $A_1$. At the origin, the cubic term is

$$
x^3+y^3+z^3-3xyz,
$$

the product of three independent linear forms. A general plane section of the $(x,y,z)$-space gives three distinct lines, so a general surface section of (1) is $D_4$.

## A smooth ordinary blowup

The defining identities are

$$
\begin{aligned}
xd\,u+yv-zw&=0,& xv+zu-yw&=0,\\
w^2-uv&=xF,& wv+du^2&=yF,\\
v^2+duw&=zF.
\end{aligned}
\tag{9}
$$

In the $u$-chart, put $a=t/u$, $b=v/u$, $c=w/u$. Its complete presentation is

$$
X_u=\{x+1-ya^2+c^3-xa^2c=0\}
\subset\mathbf A^4_{x,y,a,c},
\tag{10}
$$

with

$$
b=c^2-xa^2,\qquad z=yc-xb,\qquad t=a(xz-y^2).
$$

If $a\ne0$, the derivative of (10) with respect to $y$ is nonzero. If $a=0$, its derivative with respect to $x$ is one. Thus $X_u$ is smooth.

In the $t$-chart set $e=u/t$, $j=v/t$, $\zeta=w/t$. Its presentation is

$$
X_t=\{\zeta^2-ej=x\},
\tag{11}
$$

so this chart is an open subset of affine three-space. The target functions are

$$
\begin{aligned}
y&=j\zeta+de^2,\\
z&=j^2+de\zeta,\\
t&=d\zeta^3-3dej\zeta-j^3-d^2e^3,
\qquad d=1+\zeta^2-ej.
\end{aligned}
\tag{12}
$$

Substitution gives $(u,v,w)=(et,jt,\zeta t)$ and $F=t^2$. Conversely (9) recovers these equations from the blowup ratios, so these are the actual blowup charts.

The two charts cover the exceptional locus. Indeed, if both homogeneous coordinates $t$ and $u$ vanish in an exceptional fibre, (9) forces $w=v=0$ as well, which is impossible in projective space. Outside the exceptional locus the target is smooth, so $X$ is smooth everywhere.

The unique exceptional prime dominates the irreducible centre and is the ordinary transverse $A_1$ exceptional divisor generically. There is no exceptional surface over the origin, whose fibre is computed below. Thus its discrepancy is zero, and $f$ is crepant. Since the centre ideal is invertible on the ordinary blowup and has generic exceptional order one,

$$
I_B\mathcal O_X=\mathcal O_X(-E),
\qquad -E\text{ is }f\text{-ample}.
\tag{13}
$$

## The central fibre

In (11), the central equations are

$$
\zeta^2=ej,\qquad j\zeta+e^2=0,
\qquad j^2+e\zeta=0.
$$

Their reduced solution consists of the three affine lines

$$
(e,j,\zeta)=r(1,\mu^2,\mu),\qquad \mu^3=-1.
\tag{14}
$$

In the $u$-chart they are the lines $x=y=0$, $c=\mu$, with affine coordinate $a$. Since $e=a^{-1}$ on the overlap, each completes to a rational curve $C_\mu\simeq\mathbf P^1$. The three curves meet only at $(e,j,\zeta)=(0,0,0)$, with independent tangent directions.

The centre is algebraically irreducible despite having three analytic branches. The exceptional divisor is likewise algebraically irreducible, though it has three local smooth branches at the common point of these curves.

## The normalized conic and its conductor

The normalization $q:S\to\mathbf C^*$ of $E$ is the projective conic

$$
S=\{C^2-sCW+s^2W^2=(s^3-1)A^2\}
\subset\mathbf P^2_{[A:C:W]}\times\mathbf C^*_s.
\tag{15}
$$

On $W\ne0$ write $a=A/W$, $c=C/W$. The map to (10) is

$$
x=s^3-1,\qquad y=sx,\qquad z=s^2x,
\qquad t=0.
$$

On $A\ne0$ write $e=W/A$, $q_0=C/A$. Then

$$
q_0^2-seq_0+s^2e^2=s^3-1,
\qquad
x=s^3-1,\quad \zeta=q_0,\quad
j=sq_0-s^2e.
\tag{16}
$$

The map is finite because adjoining $s$ is integral, and birational because $s=y/x$ off the marked fibre. The surface (15) is smooth: its only degenerate fibres on $\mathbf C^*$ occur at $s^3=1$, and at their nodes the derivative of (16) with respect to $s$ is $-3s^2\ne0$. Thus it is the normalization.

Let $F_i$ be the fibre over $s_i^3=1$. It is a pair of transverse $(-1)$-curves. For a root $\mu^3=-1$, its component maps to $C_\mu$ precisely when

$$
\mu^2-s_i\mu+s_i^2=0.
\tag{17}
$$

For each $i$, this selects two of the three $\mu$, and as $i$ varies the selected pairs are all three pairs. Each component maps isomorphically to its image curve.

Near the common point, the three branches of $E$ have tangent planes

$$
j=s_i\zeta-s_i^2e.
$$

Their defining linear forms are independent. Hence the three branches form a simple normal crossing there; along a general point of $C_\mu$ there are exactly two transverse branches. On each normalized branch, its two conductor curves are precisely the two components of $F_i$, both with coefficient one. Since $E$ is Gorenstein and $S$ is smooth, finite duality gives the full conductor

$$
D=F_1+F_2+F_3.
\tag{18}
$$

Each split conic has charge one, so (18) proves (6).

## Relative Picard number one

This is a global statement over the specified affine target, not the Picard number of its completed local germ. Let $\gamma$ denote the image class of a general fibre of the connected conic bundle (15). For every Cartier divisor on $X$, its pullback to $S$ has constant degree on the fibres of the flat projective map $q$. Consequently the three special fibre classes give equalities in $N_1(X/Y)$:

$$
\gamma=[C_1]+[C_2]
=[C_1]+[C_3]
=[C_2]+[C_3].
\tag{19}
$$

Here the indices label the three roots in (14). Subtracting the equalities gives

$$
[C_1]=[C_2]=[C_3],\qquad\gamma=2[C_1].
\tag{20}
$$

Every contracted curve is one of these three central components or a smooth ruling fibre elsewhere. There are no other degenerate fibres in (15), and normalization is an isomorphism away from (18). Thus $N_1(X/Y)$ is generated by $[C_1]$, and the relatively ample divisor $-E$ pairs positively with that class. This proves (5).

It also gives $EC_i=-1$, since $E\gamma=-2$. A local contraction of only one central component cannot extend as a projective contraction over this affine $Y$: the three component classes are equal, and the general ruling class is twice that same class.

## Consequence and limitation

This example has a reduced vertical conductor and an irreducible singular centre. Its reducible central fibre allows a phenomenon not covered by a classification restricted to a single reduced exceptional curve. It supplies a concrete reason to seek a uniform margin above the Chern-floor threshold six rather than insist on the stronger local threshold eight.

The construction does not provide a compact strict Calabi–Yau threefold. In particular, no global values of $E^3$, $c_2(X)E$, or Hodge numbers are claimed for the affine-base model. If the exact germ is embedded in a compact setting, its local terms in the full-fibre formula are a cube decrement of fifteen, a centre delta contribution of two, and a Chern increment of six.

The polynomial blowup and normalization identities were checked exactly with SymPy through `uv run`; equations (9)–(12) and (15)–(17) supply the algebraic verification.
