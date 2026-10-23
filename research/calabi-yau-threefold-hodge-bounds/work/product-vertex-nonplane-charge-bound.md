# Product-vertex nonplane charge bound

Date: 2026-10-23. Status: new local deduction, pending separate mathematical review. For finite suspension-product vertex ideals, total mixed multiplicity $M$ bounds the nonplane Samuel charge by $(M+1)^2$. This improves the earlier $2M^2+2M$ estimate. The argument is local and has no Picard-rank, embedding, Calabi–Yau or target-normality hypothesis.

## Setting

Consider finitely many ideals on smooth threefold germs

$$
I_p=(x,J_pK_p)\subset\mathbf C[[x,y,z]],
\qquad J_p,K_p\subset B_p=\mathbf C[[y,z]],
\tag{1}
$$

where each factor is a parameter ideal or the unit ideal, and at least one factor is proper. These are the local ideals supplied by the [positive-Jacobian rank-six normal form](nonzero-jacobian-vertex-spinor-bound.md#local-factorization).

On a common point-blowup principalization of $J_p,K_p$, write their exceptional cycles as $Z_J,Z_K$. For each relevant exceptional curve $E_v$, put

$$
t_v=\operatorname{ord}_{E_v}(J_p),\qquad
s_v=\operatorname{ord}_{E_v}(K_p),\qquad
a_v=-Z_JE_v,\qquad b_v=-Z_KE_v.
\tag{2}
$$

The numbers $a_v,b_v$ are nonnegative integers. A divisor of the normalized threefold blowup corresponds to $a_v+b_v>0$. Its base coefficient and moving degree are

$$
q_v=t_v+s_v,\qquad L^2F_v=a_v+b_v.
\tag{3}
$$

The surface-cycle identities established in [the product-envelope note](normal-target-product-vertex-envelope-bound.md#existing-local-charge-formula) give

$$
M:=\sum_p e_{B_p}(J_p,K_p)
=\sum_v t_vb_v
=\sum_v s_va_v,
\tag{4}
$$

with the unit-factor convention. The reduced exceptional image surface is nonplane precisely when $a_vb_v>0$. Its finite covering degree $\gamma_v$ and image degree $\delta_v$ satisfy

$$
\gamma_v\delta_v=a_v+b_v.
\tag{5}
$$

These local cycle and image identities are prior inputs. The new estimate below is an integral inequality applied to them.

## Bound

Let $\mathcal N$ denote the indices with nonplane image and define

$$
\mu_{\mathrm{np}}
=\sum_{v\in\mathcal N}q_vL^2F_v
=\sum_{v\in\mathcal N}(t_v+s_v)(a_v+b_v).
\tag{6}
$$

If $\mathcal N=\varnothing$, this charge is zero. Otherwise put

$$
X_0=\sum_{v\in\mathcal N}t_vb_v,
\qquad Y_0=\sum_{v\in\mathcal N}s_va_v.
$$

Then

$$
\boxed{\mu_{\mathrm{np}}\le(X_0+1)(Y_0+1)\le(M+1)^2.}
\tag{7}
$$

Indeed, for a nonplane index all four integers $t_v,s_v,a_v,b_v$ are positive. Define

$$
x_v=t_vb_v,\qquad y_v=s_va_v,
\qquad A_v=t_va_v,\qquad B_v=s_vb_v.
$$

The diagonal and crossed products agree:

$$
A_vB_v=x_vy_v.
$$

Since $(A_v-1)(B_v-1)\ge0$,

$$
A_v+B_v\le x_vy_v+1.
\tag{8}
$$

Write $n=|\mathcal N|\ge1$. All $x_v,y_v$ are positive integers, so

$$
X_0Y_0-\sum_vx_vy_v
=\sum_{v\ne w}x_vy_w
\ge n(n-1)\ge n-1.
\tag{9}
$$

Summing (8) and adding the crossed terms gives

$$
\begin{aligned}
\mu_{\mathrm{np}}
&=\sum_v(A_v+B_v+x_v+y_v)\\
&\le\sum_vx_vy_v+n+X_0+Y_0\\
&\le X_0Y_0+1+X_0+Y_0\\
&=(X_0+1)(Y_0+1).
\end{aligned}
$$

Equation (4) gives $X_0,Y_0\le M$, proving (7).

## Component and coefficient consequence

The same notation gives

$$
\boxed{|\mathcal N|\le M,
\qquad \sum_{v\in\mathcal N}(a_v+b_v)\le2M,
\qquad q_v\le2M\text{ for every }v\in\mathcal N.}
\tag{10}
$$

The first assertion follows from $x_v,y_v\ge1$. For the second, $a_v\le s_va_v=y_v$ and $b_v\le t_vb_v=x_v$. For the third, $t_v\le t_vb_v=x_v$ and $s_v\le s_va_v=y_v$.

Consequently the sum of degrees of the distinct nonplane exceptional image surfaces is at most $2M$, by (5). If a normalized target prime has several exceptional branches and $\rho_v\ge1$ is a branch ramification index, its nonplane envelope coefficient satisfies

$$
\boxed{\max_v\frac{q_v}{\rho_v}\le2M.}
\tag{11}
$$

This controls the coefficient itself, rather than estimating it by the entire nonplane charge.

## Calabi–Yau numerical interface

Whenever a global argument supplies the accepted positive-Jacobian spinor bounds

$$
0<L^3\le48,\qquad M\le22,
$$

the local conclusions become

$$
\boxed{\mu_{\mathrm{np}}\le529,
\qquad |\mathcal N|\le22,
\qquad \sum\deg S_v\le44,
\qquad \max(q_v/\rho_v)\le44.}
\tag{12}
$$

Here the degree sum is over distinct reduced image surfaces. In particular the [finite-center numerical envelope](finite-center-numerical-envelope-bound.md) can use the charge input $B_0=529$ wherever its global geometric hypotheses have been established. The former bound $1012$ is unnecessary for this product-ideal class.

More precisely, retain the normalized surface notation $A,B,\delta$ of that envelope, where $A$ is the negative-definite plane-curve matrix, $B$ is the plane/nonplane cross-intersection matrix, and $\delta$ is the plane degree vector. With projection degree $e\le12$, its coefficient inequality and (11) give

$$
\boxed{d\le577+
12\,\delta^{\mathsf T}(-A)^{-1}(\delta+44B\mathbf1).}
\tag{13}
$$

The constant $577$ is $48+529$. With no plane images, the matrix term is absent and $d\le577$. Turning the matrix term into an absolute constant still uses the global envelope's plane-divisor exclusion and bounded marked-surface family. They are not conclusions of this local note.

The only global input in (12) is the bound on $L^3$ and $M$. No Picard-one assumption or very ample restriction is needed for the local charge calculation, so (7) and (10) apply unchanged when those global bounds are obtained for a free birational minimum movable selector at arbitrary Picard rank.
