# Degree-seven syzygy count for a finite base

Date: 2026-10-25. Status: a new exact weighted Koszul count, pending separate mathematical review. The next first-syzygy strand is determined by the quartic equation count and the primitive quadratic and cubic generator counts. The formula does not assume that a tangent or obstruction on an Artin reduction lifts to the section ring.

## Result

Use the birational finite-base setting and the mixed Artin reduction of [the degree-eight count](finite-base-degree-eight-syzygy-count.md). Write

$$
a=\dim Q_1\ge3,\qquad
g=\delta_2-1,\qquad
\beta=\operatorname{length}B>0,
\qquad e_4=\dim\operatorname{Tor}_1^P(R,\mathbf C)_4.
\tag{1}
$$

Here $R$ is the full section ring and $P$ its minimal weighted polynomial presentation. The established residual-position hypotheses give both

$$
(\operatorname{ann}_Q Q_1)_1=0,
\qquad
\{D\in\operatorname{End}(Q_1):xD(x')=x'D(x)\}=\mathbf C\operatorname{id}.
\tag{2}
$$

The conclusion is

$$
\boxed{
\dim\operatorname{Tor}_2^P(R,\mathbf C)_7
=\beta\left(e_4+\binom g2\right).
}
\tag{3}
$$

Together with the preceding counts, the three highest possible first-syzygy strands are therefore

$$
\begin{array}{c|c}
\text{weight}&\text{dimension}\\
7&\beta\left(e_4+\binom g2\right)\\
8&g\beta^2\\
9&\beta(\beta^2-1)/3.
\end{array}
\tag{4}
$$

Unlike the two higher strands, the degree-seven strand retains the quartic equation count. There is no absolute bound for $e_4$ in this argument.

## The intermediate cycle space

Let $V,Y,C$ denote the minimal generator spaces of $Q$ of weights one, two and three, of dimensions $a,g,\beta$. Fix lifts of these generators to $Q$. The algebra is Gorenstein with one-dimensional socle $Q_5$. Put

$$
U=(\operatorname{ann}_Q V)_2\simeq C^*,\qquad
W=(\operatorname{ann}_Q V)_3\simeq Y^*.
\tag{5}
$$

As in the degree-eight calculation, $UQ_2=0$. All dual identifications use a fixed nonzero socle trace.

Define $\mathcal E$ to be the space of pairs of linear assignments

$$
b:V\longrightarrow Q_2,\qquad
d:Y\longrightarrow Q_3
\tag{6}
$$

satisfying

$$
xb(x')=x'b(x),\qquad xd(y)=yb(x)
\quad(x,x'\in V,\ y\in Y).
\tag{7}
$$

There is a linear defect map

$$
\Delta:\mathcal E\longrightarrow\bigwedge^2Y^*,\qquad
\Delta(b,d)(y,y')=\operatorname{Tr}\bigl(yd(y')-y'd(y)\bigr).
\tag{8}
$$

It is surjective. Indeed, set $b=0$ and take $d$ with values in $W\simeq Y^*$. This satisfies (7). The alternating part of the resulting arbitrary bilinear form on $Y$ realizes every element of $\bigwedge^2Y^*$ over $\mathbf C$.

Dualize the weight-four first Koszul homology against $Q_5$. Its cycle consists of values on the three generator spaces in $Q_2,Q_3,Q_4$, respectively. The first two values are exactly a pair $(b,d)$ in (6). For each $z\in C$, the remaining value $e(z)\in Q_4$ is uniquely determined by

$$
xe(z)=zb(x)\quad(x\in V),
\tag{9}
$$

because $V\otimes Q_4\to Q_5$ is perfect. The only other nonautomatic pair equation is $yd(y')=y'd(y)$, namely $\Delta(b,d)=0$. Equations involving $Y\times C$ or $C\times C$ land above degree five and vanish.

The dual boundaries are multiplication by $\ell\in Q_1$:

$$
b(x)=x\ell,\qquad d(y)=y\ell,\qquad e(z)=z\ell.
\tag{10}
$$

Their dimension is $a$, since the first condition in (2) makes their $b$ components injective. It follows that

$$
\dim\ker\Delta=e_4+a,
\qquad
\boxed{\dim\mathcal E=e_4+a+\binom g2.}
\tag{11}
$$

The Betti number $e_4$ is unchanged by the mixed parameter reduction: its three linear parameters and its quadratic parameter can be chosen among the minimal polynomial variables, and form a regular sequence on $R$. Base-changing a minimal resolution along their elimination remains exact and minimal. This is the same parameter-preserving argument as in the degree-eight count.

## The dual degree-seven cycle

A dual two-cochain of total weight seven has skew pair values as follows:

$$
\begin{array}{c|c}
\text{generator pair}&\text{value space}\\
(x,x')\in\bigwedge^2 V&Q_0\\
(x,y)\in V\times Y&Q_1\\
(x,z)\in V\times C&Q_2\\
(y,y')\in\bigwedge^2Y&Q_2\\
(y,z)\in Y\times C&Q_3\\
(z,z')\in\bigwedge^2C&Q_4.
\end{array}
\tag{12}
$$

Denote them by $A_{uv}$, with the cycle equation

$$
uA_{vw}-vA_{uw}+wA_{uv}=0
\tag{13}
$$

for each generator triple. The $(x,x',x'')$ equations force $A_{xx'}=0$: in a basis of $V$, use a third independent vector and compare its coefficient. The $(x,x',y)$ equations and the scalar assertion in (2) then give $A_{xy}=\lambda_yx$. These components are precisely the boundaries from constant values on $Y$. Subtract them.

For each $z\in C$, set

$$
b_z(x)=A_{xz},\qquad d_z(y)=A_{yz}.
\tag{14}
$$

The $(x,x',z)$ and $(x,y,z)$ equations are exactly (7), so $(b_z,d_z)\in\mathcal E$. The $(x,y,y')$ equations give $A_{yy'}\in U$. The $(x,z,z')$ equations determine a unique $A_{zz'}\in Q_4$ from

$$
xA_{zz'}=zb_{z'}(x)-z'b_z(x)
\tag{15}
$$

using perfectness of $V\otimes Q_4\to Q_5$.

For any arbitrary collection $(b_z,d_z)\in\mathcal E$, the $(y,y',z)$ equations uniquely determine $A_{yy'}\in U\simeq C^*$ by

$$
zA_{yy'}=-yd_z(y')+y'd_z(y).
\tag{16}
$$

The pairing $C\otimes U\to Q_5$ is perfect, so there is no compatibility condition between different $z$ beyond this definition. The $(y,y',y'')$ equations hold because $UQ_2=0$. The remaining triple types land above the socle and impose no equation. Thus, after removing the constant-on-$Y$ boundaries, the whole dual cycle space is $C^*\otimes\mathcal E$.

The remaining dual boundaries come from arbitrary linear values $\ell_z\in Q_1$ on $C$. They have $b_z(x)=x\ell_z$ and are independent by (2). Their dimension is $a\beta$. Consequently

$$
\dim\operatorname{Tor}_2(Q,\mathbf C)_7
=\beta\dim\mathcal E-a\beta
=\beta\left(e_4+\binom g2\right).
\tag{17}
$$

The regular-parameter argument transfers this count to the minimal presentation of $R$, proving (3).

## Consequence for the remaining obstruction data

Under the stronger finite-base numerical hypotheses of [degree-eight obstruction vanishing](finite-base-degree-eight-obstruction-vanishing.md#the-lower-obstruction-residue), an actual degree-minus-seven obstruction is detected by its constant values on syzygies of weight seven. The degree-eight and degree-nine tails are zero once those constants vanish, and there are no relation-module coboundaries in this weight. The new [degree-seven annihilator theorem](finite-base-degree-seven-obstruction-vanishing.md) identifies representatives for both summands in (3) and shows that their constants are all incompatible with the lower syzygies. Thus

$$
\boxed{T_R^2(-7)=0.}
\tag{18}
$$

The count (3) is used there to prove that the chosen syzygies detect the whole constant strand. It does not identify the cotangent obstruction space with the dual Betti space. The quartic equation count $e_4$ is still not bounded here. In weight minus six, the same degree-seven syzygies can have linear values, and their compatibility modulo sextic relation coboundaries remains relevant. Neither this count nor (18) supplies the nonzero primary zero needed for the cubic-weight extension or an absolute Hodge bound.
