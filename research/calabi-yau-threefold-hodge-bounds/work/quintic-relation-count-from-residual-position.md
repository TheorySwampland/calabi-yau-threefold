# Quintic relation count from residual position

Date: 2026-10-23. Status: new exact relation count and a consequent quartic obstruction statement, pending separate mathematical review. Residual linear general position forces the linear component of a dual Koszul cycle to be scalar. The remaining cycle is a pairing between the primitive quadratic and cubic generators. This counts the quintic equations without assuming a reduced or curvilinear base scheme.

## Result

Retain the Calabi–Yau, birational finite-base, residual linear general position, and exact cubic quotient hypotheses of [birational finite-base quadratic freeness](birational-finite-base-quadratic-freeness.md#the-exact-cubic-quotient). Write

$$
R=\bigoplus_{n\ge0}H^0(Y,nA),\qquad
r=\dim R_1,\qquad a=r-3,\qquad
\beta=\operatorname{length}B>0,
$$

$$
\delta_2=\dim\operatorname{coker}
\bigl(\operatorname{Sym}^2R_1\longrightarrow R_2\bigr).
$$

Assume

$$
a\ge3,\qquad
d=\operatorname{length}\Gamma\ge a+1,
\tag{1}
$$

where $\Gamma\subset\mathbf P^{a-1}$ is the residual reduced section of three general linear sections. Then the number of minimal quintic equations of the full section ring is

$$
\boxed{\beta_{1,5}(R)=\beta(\delta_2-1).}
\tag{2}
$$

The first subscript denotes the first Tor group of the ring over its minimal weighted polynomial presentation. The condition $a\ge3$ is essential to the argument below; the two-dimensional linear space is not included. The residual degree requirement in (1) is already part of the exact cubic-quotient hypothesis.

## The mixed Artin ring

Choose three general linear parameters and a quadratic parameter $\eta$ nonvanishing on their finite complete intersection $Z=Z_{\mathrm{base}}\sqcup\Gamma$. Put

$$
Q=R/(s_1,s_2,s_3,\eta).
\tag{3}
$$

The established mixed-parameter construction makes $Q$ an Artin Gorenstein algebra with socle degree five, generated in degrees at most three. Its degree-one space is the restriction space $F_1$, and its degree-two space is $F_2/\mathbf C\eta$. Since $B\ne\varnothing$, the quadratic parameter is an indecomposable generator of $R$: it is nonzero on $B$, where every product of linear sections vanishes. Thus the numbers of primitive quadratic and cubic generators of $Q$ are respectively

$$
e=\delta_2-1,\qquad c=\beta.
\tag{4}
$$

Choose minimal generators $x_i,y_j,z_k$ of $Q$ of weights one, two, and three. The socle trace identifies the dual of the weight-five first Koszul homology with arrays

$$
b_{x_i}\in Q_1,\qquad
b_{y_j}\in Q_2,\qquad
b_{z_k}\in Q_3,
\tag{5}
$$

satisfying

$$
v b_w-w b_v=0
\quad\text{for every pair of generator variables }v,w,
\tag{6}
$$

modulo the scalar boundary $b_v=\lambda v$. This follows by dualizing the variable Koszul complex against the degree-five socle, exactly as in [the sextic relation calculation](sextic-relation-count-and-single-base-tangent.md#the-top-equation-count). Here the boundary coefficient space is $Q_0$, whereas it was zero in the sextic calculation.

## Residual position removes the linear component

Write $V=Q_1=F_1$, and view the assignment $x_i\mapsto b_{x_i}$ as a linear endomorphism $D:V\to V$. The equations in (6) for two linear variables say that

$$
xD(y)-yD(x)\in\mathbf C\eta\subset F_2.
\tag{7}
$$

Thus there is a fixed alternating form $c\in\bigwedge^2V^*$ such that, at every point $p\in\Gamma$,

$$
v_p\wedge D^*v_p=\eta(p)c,
\tag{8}
$$

where $v_p\in V^*$ is the evaluation vector in a chosen local trivialization. Each $\eta(p)$ is nonzero. If $c\ne0$, equation (8) makes $c$ decomposable of rank two, and every $v_p$ belongs to its fixed two-dimensional support. This contradicts the fact that $\Gamma$ spans $\mathbf P(V^*)$ and $\dim V=a\ge3$. Hence $c=0$.

Equation (8) now says that every $v_p$ is an eigenvector of $D^*$. Choose $a$ evaluation vectors as a basis. By (1) and linear general position, an additional evaluation vector has every coordinate nonzero in that basis. Its eigenvector equation forces all $a$ eigenvalues to agree. Consequently $D$ is scalar. Subtracting the scalar boundary in (5) leaves

$$
\boxed{b_{x_i}=0\quad\text{for every }i.}
\tag{9}
$$

This is where the geometric residual section is used. Socle degree and generator weights alone do not force (9).

## The remaining pairing

Set

$$
U=(\operatorname{ann}_Q Q_1)_2,\qquad
W=(\operatorname{ann}_Q Q_1)_3.
$$

The perfect Gorenstein pairings give

$$
\boxed{
U\simeq\bigl(Q_3/(Q_1Q_2)\bigr)^*,\qquad
W\simeq\bigl(Q_2/Q_1^2\bigr)^*.
}
\tag{10}
$$

Thus $\dim U=c$ and $\dim W=e$. Equations (6) involving one linear variable reduce (5) to

$$
b_{y_j}\in U,\qquad b_{z_k}\in W.
\tag{11}
$$

One has $UQ_2=0$: a product in $UQ_2\subset Q_4$ annihilates $Q_1$, and the pairing $Q_4\otimes Q_1\to Q_5$ is perfect. Hence the equations for two quadratic variables are automatic. The equations for two cubic variables are also automatic, since their products lie above the socle degree. The only remaining equations are

$$
y_j b_{z_k}=z_k b_{y_j}\quad\text{in }Q_5.
\tag{12}
$$

Through (10), they identify the two $e\times c$ coefficient matrices as transposes. The resulting cycle space has dimension $ec$. There is no remaining boundary after the scalar one has been removed in (9), so

$$
\boxed{\beta_{1,5}(Q)=ec=\beta(\delta_2-1).}
\tag{13}
$$

Passing between the minimal polynomial presentations of $R$ and $Q$ changes the first Tor group only by the parameter relations in weights one and two. Equivalently, tensor a minimal resolution with the Koszul complex on the regular sequence in (3), then eliminate those parameter variables. Thus the quintic relation count is unchanged, proving (2).

## A single base and a single quadratic generator

Suppose now that $Y$ is the canonical ample model of a smooth strict Calabi–Yau threefold and that $\beta=\delta_2=1$. Impose also the residual degree hypothesis of [the sextic count](sextic-relation-count-and-single-base-tangent.md#result), namely $d\ge2a-1$, and the Chern ceiling $c_2(X)H\le2H^3+24$.

Equation (2) says that there are no minimal quintic relations. The sextic count gives exactly one sextic relation $F$, and all other minimal relations have weight at most four. The [cyclotomic theorem](highest-cone-weight-cyclotomic-restriction.md) gives $T_R^1(-6)=0$.

Let $c_4$ denote the constant-value map from $T_R^1(-4)$ on the quartic relations. If a class lies in $\ker c_4$, its only possible nonzero value is $\varphi(F)=p\in R_2$. For every syzygy $bF+\sum b_iF_i=0$, compatibility gives $\overline b\,p=0$ in the domain $R$. If $p\ne0$, the assignment $F\mapsto1$, $F_i\mapsto0$ would therefore define a nonzero weight-minus-six class. This is impossible. Thus

$$
\boxed{c_4\text{ is injective when }\beta=\delta_2=1
\text{ under the stated ceiling and residual hypotheses}.}
\tag{14}
$$

The [quartic constant obstruction](quartic-cone-constant-obstruction.md) places the zero locus of the primary quadratic obstruction inside $\ker c_4$. Hence in this branch that zero locus contains only the zero tangent vector, and

$$
\boxed{\dim T_R^1(-4)\le\dim T_R^2(-8).}
\tag{15}
$$

This does not prove either group vanishes. It identifies a branch where a nonzero weight-minus-four tangent cannot integrate. For larger $\beta$ or $\delta_2$, the several quintic and sextic values require additional compatibility, so the same division argument is not asserted.
