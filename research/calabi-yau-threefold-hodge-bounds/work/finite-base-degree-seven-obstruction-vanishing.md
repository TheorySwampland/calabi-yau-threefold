# Degree-seven obstruction vanishing from two common annihilators

Date: 2026-10-25. Status: a new full-section-ring vanishing theorem, pending separate mathematical review. Two independent linear annihilators of the supported primitive cubics kill the constant values on sextic-product syzygies. Exact identities then remove both the alternating-quadratic and quartic-equation components of the degree-seven first-syzygy strand. The final passage uses the established full-ring constant detector, rather than claiming unrestricted obstruction vanishing on an Artin reduction.

## Result

Retain the Calabi–Yau, birational finite-base, exact cubic quotient, and residual general-position setting of [degree-eight obstruction vanishing](finite-base-degree-eight-obstruction-vanishing.md). Write

$$
a=h^0(Y,A)-3,\qquad
\beta=\operatorname{length}B>0,\qquad
g=\delta_2-1,\qquad
M=\operatorname{length}Z_{\mathrm{base}}-\beta.
$$

Assume

$$
a\ge M+3,\qquad d=\operatorname{length}\Gamma\ge2a+1.
\tag{1}
$$

Then the full section ring satisfies

$$
\boxed{T_R^2(-m)=0\qquad(m\ge7).}
\tag{2}
$$

The new endpoint is $m=7$; the cited theorem supplies $m\ge8$. The [exact degree-seven count](finite-base-degree-seven-syzygy-count.md) remains

$$
\dim\operatorname{Tor}_2^P(R,\mathbf C)_7
=\beta\left(e_4+\binom g2\right),
\qquad e_4=\dim\operatorname{Tor}_1^P(R,\mathbf C)_4.
\tag{3}
$$

Thus vanishing in (2) does not come from the absence of minimal syzygies or a bound on $e_4$. Their constant values are incompatible with identities involving lower-degree syzygies.

The established smooth-or-cDV finite-base branch with

$$
1\le\beta\le5,\qquad V=H^3\ge366,\qquad
0\le c_2(X)H\le2V+24
\tag{4}
$$

satisfies (1). No nonzero lower-weight tangent or primary-obstruction zero is supplied by this theorem.

## The common annihilator and the socle normalization

Choose three general linear parameters and an invertible quadratic parameter $\eta$, and set

$$
Q=R/(s_1,s_2,s_3,\eta).
$$

The [supported-lift construction](finite-base-degree-eight-obstruction-vanishing.md#a-supported-cubic-and-a-decomposable-socle) gives primitive cubic lifts $z_0,\ldots,z_{\beta-1}$ and a subspace $K\subset Q_1$ such that

$$
\dim K\ge a-M-1\ge2,\qquad
xz_i=0\text{ in }Q_4\quad(x\in K),
\qquad H=qz_0=\ell^2z_0\ne0\text{ in }Q_5.
\tag{5}
$$

Here $q=\ell^2$ is decomposable. The algebra $Q$ is Gorenstein with socle degree five; normalize its socle trace by $\operatorname{Tr}(H)=1$.

Choose primitive quadratic lifts $y_1,\ldots,y_g$. Replacing each $y_a$ by $y_a-\operatorname{Tr}(y_a z_0)q$ does not change its primitive quadratic class and ensures

$$
y_a z_0=0\text{ in }Q_5\quad(1\le a\le g).
\tag{6}
$$

The supported cubic lifts, $K$, and $H$ are unchanged. All later polynomial expressions use these normalized quadratic generators.

Fix a free relation module for a polynomial presentation of $Q$ with relation weights at most six. For any homogeneous relation $F$ of weight at most six, $[F]$ denotes a chosen homogeneous expression in that module. Expressions for $xz_i$ can be chosen linearly in $x\in K$. Different choices differ by lower-degree syzygies and do not affect the degree-minus-seven values used below. Let $N_Q$ be first syzygies modulo Koszul syzygies, and fix

$$
\theta:N_Q\longrightarrow Q
\quad\text{homogeneous of degree }-7.
$$

Such a map is zero on every syzygy of weight at most six. Its values on weight-seven syzygies are scalars.

## Two annihilators remove the sextic-product value

For any cubic polynomial $u$, not necessarily a primitive generator, $A_{u i}=u z_i$ is a sextic relation because $Q_6=0$. For $x\in K$, put

$$
R_{x i}=xz_i,\qquad
V_{x;u i}=x[A_{u i}]-u[R_{x i}].
\tag{7}
$$

The latter is an exact syzygy of weight seven. For $x,x'\in K$, one has the exact identity

$$
x'V_{x;u i}-xV_{x';u i}
=-u\bigl(x'[R_{x i}]-x[R_{x'i}]\bigr).
\tag{8}
$$

The expression in parentheses is a syzygy of weight five. Applying $\theta$ gives

$$
x'\theta(V_{x;u i})=x\theta(V_{x';u i})\quad\text{in }Q_1.
\tag{9}
$$

For any nonzero $x\in K$, choose an independent $x'\in K$. Both values in (9) are scalars, so independence of $x,x'$ forces them to vanish. Consequently

$$
\boxed{\theta(V_{x;u i})=0
\quad\text{for every }x\in K,\ u\in P_3,\ i.}
\tag{10}
$$

The availability of arbitrary cubic $u$ will be needed for quartic equations containing linear-times-cubic terms. Restricting (10) to products of two primitive cubics would not suffice for that step.

## The alternating-quadratic component

For any quadratic polynomial $b$, define

$$
c_{b i}=\operatorname{Tr}(b z_i),\qquad
G_{b i}=b z_i-c_{b i}H,
$$

$$
U_{x;b i}
=x[G_{b i}]-b[R_{x i}]+c_{b i}q[R_{x0}].
\tag{11}
$$

The polynomial $G_{b i}$ is a quintic relation and $U_{x;b i}$ is an exact syzygy of weight six. For $b=y_a$, abbreviate them to $G_{a i}$ and $U_{x;a i}$, and write $c_{a i}=\operatorname{Tr}(y_a z_i)$. By (6), $c_{a0}=0$ and $G_{a0}=y_a z_0$.

For each $a,b,i$, the following is an exact weight-seven syzygy:

$$
W_{ab;i}
=y_a[G_{b i}]-y_b[G_{a i}]
+c_{b i}q[G_{a0}]-c_{a i}q[G_{b0}].
\tag{12}
$$

Direct expansion yields

$$
xW_{ab;i}
=y_aU_{x;b i}-y_bU_{x;a i}
+c_{b i}qU_{x;a0}-c_{a i}qU_{x;b0}.
\tag{13}
$$

All syzygies on the right have weight six. For any nonzero $x\in K$, applying $\theta$ makes the scalar $\theta(W_{ab;i})$ vanish.

To identify precisely which minimal constants have been removed, use the [normalized dual degree-seven calculation](finite-base-degree-seven-syzygy-count.md#the-dual-degree-seven-cycle). After subtracting boundaries, its mixed linear/quadratic components satisfy $A_{x,y}=0$. For each primitive cubic $z_i$, its other components define assignments

$$
b_i:Q_1\to Q_2,\qquad d_i:Y\to Q_3,
\qquad b_i(x)=A_{x,z_i},\quad d_i(y)=A_{y,z_i},
$$

with

$$
xb_i(x')=x'b_i(x),\qquad xd_i(y)=yb_i(x).
\tag{14}
$$

Here $Y$ is the primitive quadratic generator space. The remaining alternating defect is

$$
\Delta_i(y_a,y_b)
=\operatorname{Tr}\bigl(y_a d_i(y_b)-y_b d_i(y_a)\bigr).
\tag{15}
$$

Write $e_v$ for a generator of the variable Koszul complex. A Koszul two-cycle associated with (12) is

$$
-z_i e_{y_a}\wedge e_{y_b}
-c_{b i}\ell z_0 e_\ell\wedge e_{y_a}
+c_{a i}\ell z_0 e_\ell\wedge e_{y_b}.
\tag{16}
$$

Its correction terms pair to zero with $A_{x,y}=0$. The dual cycle equation says

$$
z_i A_{y_a,y_b}
=-y_a d_i(y_b)+y_b d_i(y_a).
$$

Thus its pairing is exactly $\Delta_i(y_a,y_b)$. The vanishing of all values on (12) forces $\Delta_i=0$ for every $i$.

The dual count identifies the space of pairs satisfying (14) and $\Delta_i=0$, modulo the multiplication pairs $(b_i(x),d_i(y))=(xv,yv)$ for $v\in Q_1$, with the dual of the minimal quartic equation space. It remains to remove precisely this quartic component.

## The quartic-equation component

Let $F$ be any quartic equation. It admits a polynomial expression

$$
F=\sum_l x_l u_l+\sum_a y_a b_a,
\qquad u_l\in P_3,\quad b_a\in P_2.
\tag{17}
$$

Every weight-four monomial involving a cubic variable also has a linear factor, so no cubic variable is needed as the distinguished factor in (17). For each $i$, set $c_{a i}^{F}=\operatorname{Tr}(b_a z_i)$ and define

$$
T_{iF}
=z_i[F]
-\sum_l x_l[A_{u_l i}]
-\sum_a y_a[G_{b_a i}]
-q\sum_a c_{a i}^{F}[G_{a0}].
\tag{18}
$$

This is an exact polynomial syzygy of weight seven: substituting $A_{u_l i}=u_lz_i$ and $G_{b_a i}=b_a z_i-c_{a i}^{F}H$, the remaining socle terms cancel because $H=qz_0$ and $G_{a0}=y_a z_0$.

The exact multiplication identity is

$$
\begin{aligned}
xT_{iF}
={}&R_{x i}[F]-F[R_{x i}]\\
&-\sum_l x_l V_{x;u_l i}
-\sum_a y_a U_{x;b_a i}
-q\sum_a c_{a i}^{F}U_{x;a0}.
\end{aligned}
\tag{19}
$$

The first line is a Koszul syzygy. Every $U$ has weight six, while (10) removes the values on every $V$. Applying $\theta$ therefore gives $x\theta(T_{iF})=0$. For nonzero $x\in K$, its scalar value must vanish.

These values detect the remaining quartic component without any assertion about lifting an Artin tangent. The associated variable Koszul two-cycle is

$$
\kappa_{iF}
=\sum_l u_l e_{x_l}\wedge e_{z_i}
+\sum_a b_a e_{y_a}\wedge e_{z_i}
+\sum_a c_{a i}^{F}\ell z_0 e_\ell\wedge e_{y_a}.
\tag{20}
$$

Its differential is zero in $Q$. Indeed, $F=0$, every $u_lz_i$ has degree six and vanishes, and $b_a z_i=c_{a i}^{F}H$; the final correction cancels these socle terms using (6). Lifting its differential to the polynomial ring produces exactly the relations and coefficients in (18).

Pairing (20) with the normalized dual degree-seven cycle gives

$$
\sum_l\operatorname{Tr}\bigl(u_l b_i(x_l)\bigr)
+\sum_a\operatorname{Tr}\bigl(b_a d_i(y_a)\bigr).
\tag{21}
$$

The correction again pairs to zero with $A_{x,y}=0$. Since $\Delta_i=0$ has already been proved, the pair $(b_i,d_i)$ extends to a dual quartic Koszul cycle. The vector with components $(u_l,b_a,0)$ represents $F$ in the weight-four first Koszul homology, so (21) is precisely the perfect pairing of its quartic class with $F$.

As $F$ ranges over the minimal quartic equations, the vanishing of (21) forces this dual quartic class to be zero. Together with (15), this removes every normalized dual degree-seven class in the exact count (3). Equivalently,

$$
\boxed{
\theta:N_Q\to Q\text{ of degree }-7
\quad\Longrightarrow\quad
\theta\text{ vanishes on every weight-seven syzygy}.
}
\tag{22}
$$

This statement concerns the constant part of such an Artin syzygy map. It does not assert that its weight-eight or weight-nine values vanish on the Artin ring.

## Passage to the full section ring

Let an actual class in $T_R^2(-7)$ be represented by $\theta_R:N_R\to R$. There are no relation-module coboundaries in this degree because all equation weights are at most six. The established regular-parameter calculation identifies $N_Q$ with $N_R\otimes_R Q$ after adding and eliminating the parameter equations, and reduces $\theta_R$ to a degree-minus-seven map on $Q$.

Equation (22) kills its degree-seven constants. These are unchanged by coefficient reduction. The parameter-preserving minimal resolution identifies the weight-seven first-syzygy space of $R$ with that of $Q$, so every actual degree-seven constant is zero.

Under (1), the [full-ring degree-seven constant detector](finite-base-degree-eight-obstruction-vanishing.md#the-lower-obstruction-residue) is injective. It removes the actual degree-eight linear values by the common-annihilator identity and parameter variation, and the actual degree-nine quadratic tail by the fixed quadratic-value lemma. Applying that detector now gives $\theta_R=0$. This proves the new endpoint of (2); the already established higher obstruction vanishing supplies the rest.

No arbitrary Artin obstruction or tangent has been lifted. The two-annihilator identities constrain reductions of actual full-ring classes, and the full-ring detector supplies the required control of their higher syzygy values.

The [one-dimensional degree-six residue theorem](degree-six-obstruction-one-dimensional-residue.md) continues this analysis below the vanishing range: under its additional projection inequality \(a\ge\beta(\beta+1)/2+2\), the kernel of the degree-six constant map on \(T_R^2(-6)\) has dimension at most one. The cubic primary obstruction lands in that kernel. Consequently \(\dim\ker c_3\ge2\) gives a nonzero primary zero, and the vanishing proved here removes its later obstructions. This bounds the remaining constant-zero residue; it does not assert \(T_R^2(-6)=0\).
