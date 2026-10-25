# An annihilating linear section gives quadratic-weight integration

Date: 2026-10-25. Status: a new actual integration criterion, pending separate mathematical review. A linear section which annihilates the primary obstruction of an actual cubic-weight tangent turns that tangent into an integrable quadratic-weight direction. If the cubic primary obstruction vanishes after restriction to the pure algebra, every linear conductor section has this property. This replaces control of the whole weight-four obstruction kernel by a more specific condition on one actual cubic tangent. It does not produce that tangent.

## Result

Let $R=P/I$ be the full Calabi–Yau section ring in the established birational finite-base setting. Its minimal polynomial variables have weights one, two and three, and its equations have weights at most six. Write

$$
r=\dim R_1,\qquad \delta_2=\text{number of primitive quadratic generators},
\qquad S=\mathbf C[R_1,R_2]\subset R,\qquad \mathfrak c=(S:R).
\tag{1}
$$

Assume the established obstruction hypotheses

$$
\sigma_6:T_R^2(-6)\hookrightarrow G_6^*,\qquad
T_R^2(-m)=0\quad(m\ge7),
\tag{2}
$$

where $G_6$ is the degree-six minimal first-syzygy space. Retain the intrinsic graded algebraization and canonical Fano-extension hypotheses of [the extension theorem](nef-big-negative-weight-extension-integration.md#a-higher-weight-direction).

Let $\xi\in T_R^1(-3)$ be an actual tangent and let $\kappa(\xi)\in T_R^2(-6)$ be its primary obstruction. Put

$$
L_\xi=\{x\in R_1:x\kappa(\xi)=0\text{ in }T_R^2(-5)\}.
\tag{3}
$$

Then

$$
\boxed{
x\in L_\xi\quad\Longrightarrow\quad
x\xi\in T_R^1(-2)\text{ integrates}.}
\tag{4}
$$

The zero class is allowed in (4). If $c_3(\xi)\ne0$, where $c_3$ is the cubic equation-constant map, then

$$
\boxed{
\dim L_\xi>\delta_2
\quad\Longrightarrow\quad
\text{some nonzero }x\xi\text{ integrates and }8H^3\le V_4.
}
\tag{5}
$$

More precisely, the image of $L_\xi\to T_R^1(-2)$ has dimension at least $\dim L_\xi-\delta_2$, and each of its vectors integrates. The assertion concerns actual cotangent classes and actual relation-module corrections.

## Multiplication of the primary obstruction

The primary cup product is $R$-bilinear. This can be checked directly in the conormal presentation, without replacing it by a bracket on arbitrary cochains.

Choose defining equations $F_i$ and a syzygy $\sigma=\sum_i a_i[F_i]$. For conormal maps $\varphi,\psi:I/I^2\to R$, choose polynomial lifts $\widetilde\varphi(F_i)$ and $\widetilde\psi(F_i)$. The elements

$$
\langle\sigma,\widetilde\varphi\rangle
=\sum_i a_i\widetilde\varphi(F_i),\qquad
\langle\sigma,\widetilde\psi\rangle
=\sum_i a_i\widetilde\psi(F_i)
$$

belong to $I$. The cup representative is

$$
(\varphi\smile\psi)(\sigma)
=\psi\bigl(\langle\sigma,\widetilde\varphi\rangle\bigr)
+\varphi\bigl(\langle\sigma,\widetilde\psi\rangle\bigr).
\tag{6}
$$

This is the general presentation formula in [Altmann–Christophersen, Appendix 6, equation (6.1)](https://arxiv.org/pdf/math/0006139#page=16). If $f\in R$ has a polynomial lift $\widetilde f$, use $\widetilde f\widetilde\varphi$ for $f\varphi$. The maps on $I$ are $P$-linear, so both terms in (6) acquire the factor $f$. The same calculation applies in the other argument. Consequently

$$
(f\xi)\smile(g\zeta)=fg(\xi\smile\zeta),
\qquad \kappa(x\xi)=x^2\kappa(\xi).
\tag{7}
$$

The convention of dividing a self-cup by two does not affect any vanishing assertion below.

## A second correction with zero quartic constants

Represent $\xi$ by an actual weight-minus-three conormal map $\varphi$, with homogeneous polynomial equation values $u_i$. Choose first syzygy corrections and let $h$ be the resulting weight-minus-six primary representative on first syzygies modulo equation Koszul syzygies. Thus $[h]=\kappa(\xi)$, with a fixed choice of sign.

Suppose $x\in L_\xi$. The equality $x[h]=0$ means that there is an actual relation-module cochain $\psi$ of weight minus five with

$$
\partial\psi=xh.
$$

For the tangent $\theta=x\xi$, choose first equation values $xu_i$ and first syzygy corrections multiplied by $x$. Its primary representative is exactly $x^2h$. Therefore $v=x\psi$, with the appropriate sign convention, is a valid second equation correction. Since a weight-minus-five cochain has zero value on every equation of degree at most four,

$$
\boxed{
\partial(x\psi)=x^2h,\qquad v|_{E_4}=0.
}
\tag{8}
$$

Both factors in $x\psi$ are actual elements of the full presentation. No correction on an Artin quotient is lifted here, and no parameter-dependent division is used.

The tangent $\theta$ has zero quadratic constants: $\varphi$ is already zero on quadratic equations for degree reasons. The [presentation calculation of the tertiary obstruction](quadratic-weight-tangent-and-integration-test.md#the-complete-third-order-equation), applied to this particular second jet, gives

$$
\sigma_6(\kappa_3)=-v_4\circ B_\theta=0.
$$

Its derivation needs zero quadratic constants and the chosen second correction; uniqueness of that correction is unnecessary here. Injectivity in (2) makes the full third obstruction zero. Every later obstruction has weight $-2n$ with $n\ge4$ and vanishes by (2). The intrinsic graded extension theorem then integrates $\theta$, proving (4). When $\theta\ne0$, the resulting canonical Gorenstein Fano extension has normal bundle $2A$, giving the volume inequality in (5).

## The cost of choosing a nonzero multiple

Fix $\xi$ with $c_3(\xi)\ne0$. Cubic values of the conormal representative of $x\xi$ are $x\,c_3(\xi)$. The map

$$
R_1\longrightarrow\operatorname{Hom}(E_3,R_1),\qquad
x\longmapsto x\,c_3(\xi)
$$

is injective. A weight-minus-two ambient coordinate change consists of constant translations of the $\delta_2$ quadratic variables and linear shifts of cubic variables. Only the former affect cubic equations. The [actual multiplication argument](cubic-to-quadratic-tangent-growth.md#the-gauge-cost) therefore gives

$$
\dim\ker[R_1\xrightarrow{x\mapsto x\xi}T_R^1(-2)]\le\delta_2.
\tag{9}
$$

Restricting this map to $L_\xi$ proves (5) and the asserted image-dimension bound. This does not require injectivity of $c_3$ on the whole cubic tangent space.

## A conductor criterion

Assume also the [normalization hypotheses](bounded-normalization-lifting-obstruction.md): $S\subset R$ is finite birational, the conductor has no height-one support, and its cubic complement has dimension $\beta$. Cotangent transitivity gives

$$
T^2(R/S,R)_{-6}\longrightarrow T_R^2(-6)
\xrightarrow{\alpha_6}T^2(S/\mathbf C,R)_{-6}.
$$

The relative group is $\operatorname{Ext}_R^2(\Omega_{R/S},R)$ and is annihilated by $\mathfrak c$. Indeed $c\,dr=d(cr)-r\,dc=0$ for $c\in\mathfrak c$, and scalar actions through either argument of Ext agree. Hence

$$
\boxed{
\alpha_6\kappa(\xi)=0
\quad\Longrightarrow\quad
\mathfrak c_1\subseteq L_\xi.
}
\tag{10}
$$

The accepted compression theorem gives $\dim\mathfrak c_1\ge r-3\beta^2$. Combining (5) and (10) yields the explicit actual criterion

$$
\boxed{
\begin{gathered}
c_3(\xi)\ne0,\qquad \alpha_6\kappa(\xi)=0,\qquad
r>3\beta^2+\delta_2\\
\Longrightarrow\quad
\text{a nonzero weight-minus-two tangent integrates and }8H^3\le V_4.
\end{gathered}
}
\tag{11}
$$

For $\beta\le5$ and the high-Chern estimate $\delta_2\le10$, $r\ge86$ is sufficient for the section inequality. The established high-volume minimum setting already exceeds this threshold. Formula (11) does not assert that the pure primary $\alpha_6\kappa(\xi)$ vanishes. A cubic tangent can remain obstructed in $T_R^2(-6)$ while satisfying (10); multiplication by a conductor section removes that remaining relative obstruction and simultaneously supplies the zero-quartic second correction needed at the next order.

More generally, choose $W\subset T_R^1(-3)$ on which $c_3$ is injective, and let $\rho_{\mathrm{pure}}$ be the rank of the polarized pure primary map

$$
\operatorname{Sym}^2W\longrightarrow T^2(S/\mathbf C,R)_{-6}.
$$

If $\dim W>\rho_{\mathrm{pure}}$, its at most $\rho_{\mathrm{pure}}$ homogeneous quadratic equations have a nonzero common zero over $\mathbf C$. Under the section inequality in (11), that zero gives an integrated quadratic-weight direction. This criterion involves the pure primary on actual cubic classes, rather than the entire $K_4$ or the quartic equation count. Neither the required cubic class nor this rank inequality is established here.
