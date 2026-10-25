# Actual tangent growth from cubic to quadratic weight

Date: 2026-10-25. Status: new full-ring dimension bound, pending separate mathematical review. Multiplication by linear sections turns actual cubic-weight tangents with independent constant values into a large quadratic-weight subspace. Only constant translations of the quadratic algebra generators can identify their cubic equation values. The argument does not assert that a cubic-weight tangent exists.

## Result

Let $R=P/I$ be the full section ring in the established birational finite-base setting, with a minimal presentation whose variables have weights one, two, and three. Write

$$
r=\dim R_1,\qquad
\delta_2=\text{number of primitive quadratic generators},
\qquad E_j=(I/P_+I)_j.
\tag{1}
$$

The constant maps are

$$
c_3:T_R^1(-3)\longrightarrow E_3^*,\qquad
c_2:T_R^1(-2)\longrightarrow E_2^*,
\qquad V_2=\ker c_2.
\tag{2}
$$

Then

$$
\boxed{
\dim V_2\ge r\,\operatorname{rank}c_3-\delta_2.
}
\tag{3}
$$

This lower bound uses the actual graded $R$-module $T_R^1$. No tangent on an Artin quotient is lifted. In the section-atomic high-Chern minimum branch covered by [cubic kernel vanishing](parameter-base-minimum-cubic-kernel-vanishing.md#nonparameter-base-in-the-actual-minimum-branch), $c_3$ is injective, so

$$
\boxed{
\dim V_2\ge r\,\dim T_R^1(-3)-\delta_2.
}
\tag{4}
$$

Under the assumptions of [quadratic-weight integration](quadratic-weight-tangent-and-integration-test.md), the sufficient condition becomes

$$
\boxed{
r\,\operatorname{rank}c_3>
\delta_2+\dim\ker\sigma_4+e_4
\quad\Longrightarrow\quad
\text{a nonzero weight-minus-two tangent integrates}.
}
\tag{5}
$$

Thus an actual cubic-weight tangent can supply many quadratic-weight directions even when its own primary obstruction is nonzero. The inequality in (5), including the necessary lower bound on $\operatorname{rank}c_3$, has not been established uniformly.

## Multiplication in the actual tangent module

Choose a vector subspace $W\subset T_R^1(-3)$ complementary to $\ker c_3$. Its dimension is $\operatorname{rank}c_3$, and $c_3|_W$ is injective. Multiplication in cotangent cohomology gives a canonical map

$$
\mu:R_1\otimes W\longrightarrow T_R^1(-2).
\tag{6}
$$

Every degree-minus-three conormal representative vanishes on quadratic equations for degree reasons. Consequently (6) lands in $V_2$.

To calculate its cubic values, choose representatives $\varphi_w:I/I^2\to R$ of weight minus three, linearly in $w\in W$. A degree-minus-three ambient derivative translates cubic variables by constants. It has zero value on a cubic equation, because minimality forbids a term linear in a cubic variable in that equation. Thus the cubic constant tuple of $\varphi_w$ is exactly $c_3(w)$, independent of the representative.

The cubic values of $\sum_i x_i\varphi_{w_i}$ are the image of $\sum_i x_i\otimes w_i$ under

$$
R_1\otimes W
\xrightarrow{\,1\otimes c_3\,}
R_1\otimes E_3^*
\simeq\operatorname{Hom}(E_3,R_1).
\tag{7}
$$

This map is injective. In particular, linear combinations in (6) cannot disappear already at the level of their actual cubic values.

## The gauge cost

A degree-minus-two ambient derivative has precisely the form

$$
D=\sum_{j=1}^{\delta_2}a_j\frac{\partial}{\partial y_j}
+\sum_{k=1}^{\beta}\ell_k\frac{\partial}{\partial z_k},
\qquad a_j\in\mathbf C,\quad\ell_k\in R_1.
\tag{8}
$$

It fixes every linear variable. A minimal cubic equation contains only cubic linear-variable monomials and products of a linear variable with a quadratic variable. Hence its value under (8) depends only on the $\delta_2$ scalars $a_j$. The space $U_3\subset\operatorname{Hom}(E_3,R_1)$ of cubic gauge values therefore satisfies

$$
\dim U_3\le\delta_2.
\tag{9}
$$

If a tensor belongs to $\ker\mu$, its conormal representative is an ambient derivative. Its image under the injective map (7) must lie in $U_3$. Therefore

$$
\dim\ker\mu\le\delta_2,\qquad
\dim\operatorname{im}\mu\ge r\dim W-\delta_2.
\tag{10}
$$

Since $\operatorname{im}\mu\subset V_2$, this proves (3). Changing the chosen cubic-weight representatives only adds the cubic-variable linear shifts in (8), so the multiplication map and the bound are intrinsic.

## Numerical scope and limitation

In the high-Chern finite-base branch, the mixed Artin reduction by parameters of weights $(1,1,1,2)$ has

$$
\dim Q_1=a=r-3,\qquad
\dim Q_2=V-r+2.
\tag{11}
$$

Residual linear general position gives $\dim Q_1^2\ge2a-1$. The quadratic parameter is independent of linear products because it is invertible on the nonempty base, where those products vanish. Thus the number of primitive quadratic generators after removing that parameter is $\delta_2-1$, and

$$
\delta_2-1\le V-r+2-(2a-1)=V-3r+9.
\tag{12}
$$

Writing $j=3r-V=(c_2(X)H-2V)/4\ge0$ gives $\delta_2\le10-j\le10$. Consequently (3) becomes

$$
\boxed{\dim V_2\ge r\,\operatorname{rank}c_3-10.}
\tag{13}
$$

The estimate separates two remaining tasks. A lower bound for the actual cubic constant rank would supply a quadratic-weight tangent source growing with $r$. A comparison with the primary residue and quartic equation count would then make the integration criterion effective. Neither a nonempty finite base nor its Artin Hilbert function alone has supplied that constant rank. This note therefore adds an actual multiplication source and a quantitative conditional test, without asserting a nonzero tangent or solving the Hodge-bound problem.
