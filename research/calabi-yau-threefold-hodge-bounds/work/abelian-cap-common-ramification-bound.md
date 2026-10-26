# Abelian cap common ramification bound

Date: 2026-10-27. Status: completed bound for the common-ramification-ray branch of two directly glued conic-output caps, pending separate mathematical review. The actual common polarization bounds every boundary centre, both terminal normal squares, and both conic discriminant degrees. This branch includes nonzero anti-invariant normal classes and does not assume that the terminal normals are nef. No upper bound on the positive blowup weights is required. Internal links and conic outputs with distinct ramification rays are not included.

## Result

Let two smooth rational-type abelian caps glue directly along the abelian surface $A$, with compatible restrictions of an actual ample polarization and matching normal bundles. Assume their connected Albanese fibre classes are distinct, so that

$$
C_-^2=C_+^2=0,\qquad \nu:=C_-\cdot C_+\in\mathbf Z_{>0}.
\tag{1}
$$

Suppose smooth Mori reductions of the two caps end in conic Mori fibrations $W_i\to S_i$, where $S_i\to E_i$ is ruled. The [conic-output formula](rational-abelian-cap-mori-reduction.md#conic-output) supplies the finite double covers, their deck involutions, ramification divisors, and conic discriminants:

$$
h_i:A\longrightarrow S_i,\qquad j_i,
\qquad R_i=-h_i^*K_{S_i},\qquad \Delta_i\subset S_i.
\tag{2}
$$

Write $N_i=\mathcal O_A(A\subset W_i)$ and put

$$
Q_i=\frac14R_i.
\tag{3}
$$

Then $Q_i$ is a rational nef isotropic class, $Q_i\cdot C_i=1$, and $4Q_i$ is integral. Assume the two ramification rays coincide:

$$
Q_+\in\mathbf R_{>0}Q_-.
\tag{4}
$$

Let $B_{ij}$ be all smooth boundary-curve centres in the two reductions, counted with their multiplicity in the actual blowup sequences. Direct normal matching gives

$$
S:=N_-+N_+=\sum_{i,j}[B_{ij}].
\tag{5}
$$

Then all the $B_{ij}$ are elliptic, and

$$
\boxed{
\#\{(i,j)\}\le49,\qquad
0\le-N_i^2\le200,\qquad
0\le\Delta_i\cdot f_i\le39,}
\tag{6}
$$

where $f_i\simeq\mathbf P^1$ is a ruled fibre of $S_i\to E_i$.

The result bounds the defect and terminal discriminant degree in this branch. It does not assert a topological bound for every conic Mori cap from these numbers alone.

## Normal support

The conic normal identity is

$$
N_i+j_i^*N_i=4R_i-h_i^*\Delta_i.
\tag{7}
$$

The classes $Q_i$ are invariant under $j_i$ and $R_i\cdot Q_i=0$. Thus

$$
N_i\cdot Q_i=-\frac12(h_i^*\Delta_i)\cdot Q_i\le0.
\tag{8}
$$

Set $Q=Q_-$ and $x=Q\cdot C_+>0$. The normalizations imply

$$
Q_+=\frac Qx,
\qquad Q\cdot C_-=1.
\tag{9}
$$

Every effective curve on $A$ is nef, so $S$ is nef. Equations (4), (5), and (8) give

$$
0\le S\cdot Q=N_-\cdot Q+N_+\cdot Q\le0.
\tag{10}
$$

Consequently each summand in (10) is zero. A nef class orthogonal to a nonzero nef isotropic class on a surface is proportional to it. Hence

$$
S=mQ\quad(m\ge0),
\qquad [B_{ij}]\in\mathbf R_{>0}Q.
\tag{11}
$$

In particular $B_{ij}^2=0$, and adjunction on the abelian surface makes every smooth centre elliptic. This support statement precedes the polarization argument; it does not use a bound on the blowup weights.

## Polarization comparison

Let $H$ be the common ample restriction on $A$. Ample pushdown through the smooth reductions gives

$$
H_i^0=H+\sum_j a_{ij}[B_{ij}],\qquad a_{ij}>0.
\tag{12}
$$

The terminal conic formula has the form

$$
H_i^0=t_iN_i+V_i,
\qquad t_i>0,
\qquad j_i^*V_i=V_i.
\tag{13}
$$

For example, the polarized Mori program makes $V_i=h_i^*L_i$ nef. That extra nefness is not needed below. The linear part of $j_i$ has one positive and one negative eigendirection on the tangent space of $A$. Thus the invariant real divisor space is spanned by the two elliptic rays $Q_i,C_i$, so write

$$
V_i=v_iQ_i+u_iC_i.
\tag{14}
$$

Equation (10) gives $N_i\cdot Q_i=0$, and $H_i^0$ is ample. Thus $u_i=H_i^0\cdot Q_i>0$.

By (11), both weighted corrections in (12) are multiples of $Q$. Intersecting (12) with $Q$ therefore gives

$$
u_-=H\cdot Q=xu_+.
\tag{15}
$$

Subtract the two expressions (13), use $N_+=mQ-N_-$, and absorb all multiples of $Q$ into one scalar. With

$$
T=t_-+t_+>0,\qquad k=\frac{u_+}{T}>0,
\tag{16}
$$

there is a real number $a$ such that

$$
\begin{aligned}
N_-&=aQ+k(C_+-xC_-),\\
N_+&=(m-a)Q-k(C_+-xC_-).
\end{aligned}
\tag{17}
$$

The strict positivity of $k$ is the projectivity constraint that prevents an unbounded anti-invariant twist with fixed normal matching.

## Numerical bound

Put $d_i=N_i\cdot C_i$. The conic discriminant formula gives

$$
d_i=8-\Delta_i\cdot f_i\le8.
\tag{18}
$$

Intersecting (17) with $C_-$ and $C_+$ yields

$$
d_-=a+\nu k,
\qquad d_+=x(m-a+\nu k),
\qquad
m+2\nu k=d_-+\frac{d_+}{x}.
\tag{19}
$$

Since $m\ge0$ and $k>0$,

$$
0\le m<8\left(1+\frac1x\right),
\qquad
0<k\le\frac4\nu\left(1+\frac1x\right).
\tag{20}
$$

The integrality of $4Q_-$ and $4Q_+$ gives $x,1/x\in\frac14\mathbf Z_{>0}$. Therefore

$$
x\in\left\{\frac14,\frac12,1,2,4\right\}.
\tag{21}
$$

The integral class $H_*=C_-+C_+$ is ample. By (11), (20), and (21),

$$
\sum_{i,j}H_*\cdot B_{ij}
=H_*\cdot S=m(1+x)
<8\left(2+x+\frac1x\right)\le50.
\tag{22}
$$

Every centre has positive integral degree against $H_*$, proving the count in (6).

The class $C_+-xC_-$ is orthogonal to $Q$ and has square $-2\nu x$. Hence (17) and (20) give

$$
-N_-^2=-N_+^2=2\nu xk^2
\le\frac{32}{\nu}\left(2+x+\frac1x\right)\le200.
\tag{23}
$$

Finally (19) implies $d_-+d_+/x>0$. Together with $d_i\le8$, this gives

$$
d_->-\frac8x\ge-32,
\qquad d_+>-8x\ge-32.
\tag{24}
$$

The $d_i$ are integers, so $8-d_i\le39$. Equations (18) and (24) prove the discriminant-degree bound in (6).

## Scope

The equality of the ramification rays is an actual hypothesis. In the distinct-ray conic branch, the anti-invariant part of each terminal normal remains to be controlled. The proof here uses a direct common boundary polarization; internal-link transport is a separate input.

This result complements the [del Pezzo polarized defect bound](abelian-cap-polarized-defect-bound.md). It establishes that the common-ray conic case is bounded at the level of boundary defect, terminal normal square, and conic discriminant degree, even though fibre anticanonical degrees may be nonpositive.
