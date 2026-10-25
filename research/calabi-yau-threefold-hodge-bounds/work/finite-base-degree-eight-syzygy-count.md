# Degree-eight syzygy count for a finite base

Date: 2026-10-24. Status: a new exact weighted Koszul count and obstruction-dimension consequence, pending separate mathematical review. It bounds the weight-eight obstruction by the numbers of primitive quadratic and cubic generators. In the high-Chern subrange this gives an absolute bound of 225 for that obstruction space and for the weight-four tangent space.

## Result

Use the birational finite-base and residual-position setting of [finite-base multiplicity vanishing](finite-base-multiplicity-sextic-vanishing.md). Put

$$
r=h^0(Y,A),\quad a=r-3,\quad
\beta=\operatorname{length}B>0,\quad
\delta_2=\dim(R_2/R_1^2).
$$

Assume that the exact cubic quotient is $H^0(B,3A)$, that the residual section is in linear general position with length $d\ge2a-1$, and that $a\ge3$. For a minimal weighted polynomial presentation $R=P/I$,

$$
\boxed{\dim\operatorname{Tor}_2^P(R,\mathbf C)_8
=\beta^2(\delta_2-1).}
\tag{1}
$$

Under the stronger numerical hypotheses of [quartic detection](finite-base-quartic-tangent-detection.md), including $1\le\beta\le5$, smooth-or-cDV base points, $V\ge366$ and $0\le c\le2V+24$, the [weight-eight constant detector](cubic-cone-tangent-parameter-residue.md#a-constant-detector-for-the-weight-eight-obstruction) gives

$$
\boxed{\dim T_R^1(-4)\le\dim T_R^2(-8)
\le\beta^2(\delta_2-1).}
\tag{2}
$$

If also $c\ge2V$, then $\delta_2\le10$ and both dimensions in (2) are at most $225$. If $\beta=\delta_2=1$, equation (2) proves $T_R^2(-8)=T_R^1(-4)=0$, rather than only obstruction of nonzero tangent directions.

## Parameter reduction and dual pairing

Choose three general linear parameters and a quadratic parameter $\eta$ invertible on their finite intersection $Z$. Every element of $R_1^2$ vanishes on the nonempty $B$, whereas $\eta$ does not. Its class in $R_2/R_1^2$ is therefore nonzero. The minimal polynomial presentation can be chosen with these parameters as three weight-one variables and one weight-two variable. Their images form a regular sequence on $R$.

Base-changing a minimal free $P$-resolution along the quotient by these variables remains exact, by regularity, and remains minimal. Thus the weighted Betti numbers agree with those of $Q=R/(s_1,s_2,s_3,\eta)$ over its remaining minimal polynomial ring. Its generator spaces satisfy

$$
\dim U_1=a,\qquad \dim U_2=g:=\delta_2-1,\qquad
\dim U_3=\beta.
\tag{3}
$$

The algebra $Q$ is Gorenstein with socle $Q_5$. Write $U=(\operatorname{ann}_Q Q_1)_2$ and $W=(\operatorname{ann}_Q Q_1)_3$. Perfect socle pairing gives

$$
U\simeq U_3^*,\quad \dim U=\beta,\qquad
W\simeq U_2^*,\quad \dim W=g,\qquad UQ_2=0.
\tag{4}
$$

For the last assertion, $xuy=0$ for every $x\in Q_1$, $u\in U$ and $y\in Q_2$. Perfectness of $Q_1\otimes Q_4\to Q_5$ forces $uy=0$.

The residual hypotheses imply $(\operatorname{ann}_Q Q_1)_1=0$. They also imply that every linear endomorphism $B$ of $Q_1$ satisfying

$$
xB(x')-x'B(x)=0\text{ in }Q_2\quad(x,x'\in Q_1)
\tag{5}
$$

is scalar. To recall the argument from [the quintic equation count](quintic-relation-count-from-residual-position.md), before quotienting by $\eta$ the commutator is $c(x,x')\eta$ for an alternating form $c$. If $c\ne0$, the residual evaluation wedges all have the same two-dimensional support, forcing all evaluation vectors into a two-dimensional subspace. They span $Q_1^*$ of dimension $a\ge3$, a contradiction. Thus $c=0$ and every residual evaluation vector is an eigenvector of $B^*$. A basis of $a$ such vectors and one further general-position vector with all coordinates nonzero force all eigenvalues to agree.

## Dual degree-eight Koszul cycle

Dualize the degree-eight Koszul complex with the perfect pairing to $Q_5$. A dual two-cochain has components

$$
\begin{array}{c|c}
\text{generator pair}&\text{value space}\\
(x,y)\in U_1\times U_2&Q_0\\
(x,z)\in U_1\times U_3&Q_1\\
(y,y')\in\Lambda^2U_2&Q_1\\
(y,z)\in U_2\times U_3&Q_2\\
(z,z')\in\Lambda^2U_3&Q_3.
\end{array}
\tag{6}
$$

The value on two weight-one generators is zero by degree. Denote these skew components by $A_{uv}$. The dual cycle equation for each triple is

$$
uA_{vw}-vA_{uw}+wA_{uv}=0
\tag{7}
$$

in the corresponding graded part of $Q$.

The $(x,x',y)$ equation forces $A_{xy}=0$. The $(x,x',z)$ equation and (5) give $A_{xz}=\lambda_zx$. The $(x,y,y')$ equation then makes $A_{yy'}$ a linear annihilator of $Q_1$, hence zero. The next two types give

$$
A_{yz}=\lambda_zy+u_{yz},\quad u_{yz}\in U,\qquad
A_{zz'}=\lambda_{z'}z-\lambda_zz'+w_{zz'},\quad w_{zz'}\in W.
\tag{8}
$$

The scalar parameters $\lambda_z$ are exactly the dual boundaries from the degree-eight first Koszul term: its only dual components are constants on the weight-three generators. These boundaries are independent because $Q_1\ne0$. Subtract them and assume $\lambda_z=0$.

The $(y,y',z)$ equation is automatic since $UQ_2=0$. The only remaining condition is the socle equation

$$
yw_{zz'}-zu_{yz'}+z'u_{yz}=0.
\tag{9}
$$

For every arbitrary assignment $u_{yz}\in U$, it determines a unique skew $w_{zz'}\in W$, because $U_2\otimes W\to Q_5$ is perfect. Triples of cubic generators have total weight nine and impose no equation in this degree-eight calculation. Every other generator type has already been considered.

The dual homology is therefore freely parametrized by $g\beta$ elements of the $\beta$-dimensional space $U$. Its dimension is $g\beta^2$. Duality and the parameter-preserving resolution prove (1).

## Dimension consequence

The injective constant detector for $T_R^2(-8)$ and (1) give the upper bound in (2). The lower inequality follows from the established quartic primary-zero theorem and the projective dimension estimate for homogeneous quadratic equations. No dimension equality for either cotangent group is claimed.

Retain only the three linear parameters. Their image spaces satisfy $\dim F_2=V-a$ and $\delta_2=\dim(F_2/F_1^2)$. Linear general position with $d\ge2a-1$ gives $\dim F_1^2\ge2a-1$. Hence

$$
\boxed{\delta_2\le V-3a+1=V-3r+10.}
\tag{10}
$$

If $c\ge2V$, Riemann–Roch gives $r=(2V+c)/12\ge V/3$, so $\delta_2\le10$. Thus

$$
\boxed{\dim T_R^2(-8)\le\beta^2(\delta_2-1)\le25\cdot9=225.}
\tag{11}
$$

The same bound holds for $T_R^1(-4)$. Without that lower Chern inequality, (1) and (2) still hold, but (10) does not bound $\delta_2$ absolutely.

This bounds one surviving tangent and obstruction pair, and proves their vanishing in the single-cubic, single-quadratic-generator case. It does not bound the lower-weight tangent spaces, solve the weight-three primary quadratic, or establish an absolute Hodge bound.

## Cotangent continuation

The exact Betti count (1) remains valid, but its constant values are now killed by the explicit syzygies in [degree-eight obstruction vanishing](finite-base-degree-eight-obstruction-vanishing.md). Under the stated stronger finite-base hypotheses, $T_R^2(-8)=T_R^1(-4)=0$ for every permitted $\beta,\delta_2$, without the additional lower Chern inequality. Thus the bound 225 is superseded by vanishing for these cotangent groups; the nonzero first-syzygy count is not removed. The [next exact count](finite-base-degree-seven-syzygy-count.md) and its [annihilator theorem](finite-base-degree-seven-obstruction-vanishing.md) similarly give a generally nonzero degree-seven Betti strand with zero degree-minus-seven obstruction group.
