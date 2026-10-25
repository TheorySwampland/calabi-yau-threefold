# Quadratic-weight production from the finite-cover different

Date: 2026-10-25. Status: a new exact description and finite construction of actual full-ring tangents, pending separate mathematical review. The relative weight-minus-two tangent space is a degree-three derivation space on the degree-five different divisor. An explicit matrix in the actual multiplication coefficients computes it, and division by the different constructs its compatible first-order products. Quotienting one known parameter direction gives the absolute tangent space. The matrix does not yet supply a rank estimate proving a nonzero absolute class.

## Setting and result

Use the normal full Calabi–Yau section ring in the birational finite-base setting of [the quadratic tangent and integration test](quadratic-weight-tangent-and-integration-test.md). The [mixed parameter construction](cubic-generator-conductor-detection.md#finite-birational-normalization) gives a polynomial subring

$$
A_0=\mathbf C[s_1,s_2,s_3,\eta]\subset R,
\qquad \deg s_i=1,\quad\deg\eta=2,
\tag{1}
$$

over which $R$ is finite free. The ring $R$ is a normal graded Gorenstein domain of dimension four with $a(R)=0$. Write

$$
V=A^3,\qquad r=\dim R_1,\qquad
a=r-3,\qquad b=V-r+2.
$$

Its homogeneous free basis over $A_0$ has degree multiplicities

$$
(m_0,m_1,m_2,m_3,m_4,m_5)=(1,a,b,b,a,1),
\qquad \operatorname{rank}_{A_0}R=2V.
\tag{2}
$$

The degree-one map is birational, so

$$
\operatorname{Frac}\mathbf C[R_1]=\operatorname{Frac}R.
\tag{3}
$$

There is a nonzero homogeneous Dedekind different generator $d\in R_5$, well defined up to a nonzero scalar. Put $D=R/(d)$. Then

$$
\boxed{
T^1(R/A_0,R)_{-2}\simeq
\operatorname{Der}_{A_0}(R,D)_3.
}
\tag{4}
$$

Let $q_\eta\in\operatorname{Der}_{A_0}(R,D)_3$ be the nonzero parameter derivation described below. Transitivity gives the exact sequence

$$
\boxed{
0\longrightarrow\mathbf Cq_\eta
\longrightarrow\operatorname{Der}_{A_0}(R,D)_3
\longrightarrow T_R^1(-2)\longrightarrow0.
}
\tag{5}
$$

Every vector on the middle term has an explicit compatible full-ring first-order product. This is a construction on $R$, with no lifting assertion from its Artin parameter quotient.

## The different and the codimension-one pole bound

Set $L=\operatorname{Frac}A_0$ and $K=\operatorname{Frac}R$. Finite freeness and relative duality give

$$
\operatorname{Hom}_{A_0}(R,A_0)
\simeq\omega_R\otimes_{A_0}\omega_{A_0}^{-1}
\simeq R(5).
\tag{6}
$$

Choose a homogeneous Frobenius functional $\tau:R\to A_0$ of degree minus five, so that $u\mapsto\tau(u\,\cdot)$ is the isomorphism in (6). The ordinary field trace is an $A_0$-valued functional of degree zero. Hence a unique $d\in R_5$ satisfies

$$
\operatorname{Tr}_{K/L}(u)=\tau(du)\qquad(u\in R).
\tag{7}
$$

Characteristic zero makes $K/L$ separable, so $d\ne0$. The trace codifferent is exactly

$$
\{v\in K:\operatorname{Tr}_{K/L}(vR)\subset A_0\}
=d^{-1}R.
\tag{8}
$$

Thus $(d)$ is the Dedekind different ideal in this Gorenstein setting. No assertion that $(d)$ equals a Kähler different ideal in higher codimension is needed.

At every height-one prime $\mathfrak p$ of $R$, its contraction $\mathfrak q$ to $A_0$ has height one. Both corresponding local rings are discrete valuation rings, and the finite normalization over $(A_0)_{\mathfrak q}$ has tame ramification, since all residue fields have characteristic zero. The local trace different has exponent $e_{\mathfrak p}-1$. Consequently

$$
d\,(\Omega_{R/A_0})_{\mathfrak p}=0.
\tag{9}
$$

This is only a codimension-one assertion. In particular, the possible failure of the cone to be a complete intersection in higher codimension is not being discarded.

The relative cotangent complex becomes zero after tensoring with $K$, since $K/L$ is separable algebraic. Applying its derived homomorphism functor to $0\to R\to K\to K/R\to0$ gives

$$
T^1(R/A_0,R)\simeq\operatorname{Der}_{A_0}(R,K/R).
\tag{10}
$$

For $\delta$ on the right, localizing at $\mathfrak p$ and using (9) shows $d\delta(u)=0$ in $K/R_{\mathfrak p}$ for every $u\in R$. Thus any fractional representative of $d\delta(u)$ belongs to every height-one localization of $R$. Normality gives

$$
R=\bigcap_{\operatorname{ht}\mathfrak p=1}R_{\mathfrak p}
\subset K,
\qquad
\delta(R)\subset d^{-1}R/R.
\tag{11}
$$

Conversely every derivation with values in $d^{-1}R/R$ is a derivation with values in $K/R$. Multiplication by $d$ identifies these coefficient modules with a degree shift of five. Taking degree minus two in (10) proves (4). The proof uses normality to remove the higher-codimension ambiguity in fractional values; it does not claim that $d$ annihilates $\Omega_{R/A_0}$ globally.

## The unique parameter direction

There are no degree-minus-two derivations $R\to R$: such a derivation kills $R_1$, hence kills $K$ by (3). On the other hand,

$$
\operatorname{Der}_{\mathbf C}(A_0,R)_{-2}
=\mathbf C\partial_\eta.
\tag{12}
$$

The transitivity triangle for $\mathbf C\to A_0\to R$, and freeness of $\Omega_{A_0/\mathbf C}$, now give (5).

More explicitly, $\partial_\eta$ extends uniquely to a derivation $\widetilde\partial_\eta:K\to K$. Its reduction modulo $R$ is $A_0$-linear as a derivation, because $\partial_\eta(A_0)\subset A_0$. Under (4), its value is

$$
q_\eta(u)=d\,\widetilde\partial_\eta(u)\pmod{dR}.
\tag{13}
$$

The pole bound already proves that the numerator belongs to $R$. This derivation is nonzero: otherwise $\widetilde\partial_\eta$ would preserve $R$, contradicting the vanishing of degree-minus-two derivations of $R$, because its value on $\eta$ is one.

Differentiating an actual multiplication table with respect to $\eta$ therefore yields a compatible relative tangent, but its absolute class is zero. The same holds after any change of the chosen $A_0$-basis: this operation is the parameter direction in (5), not evidence for a second direction.

## The finite matrix on the actual ring

Choose a homogeneous $A_0$-basis $b_0=1,b_1,\ldots,b_{2V-1}$ of $R$, and let $w_i=\deg b_i$. Write the actual products as

$$
b_i b_j=\sum_k c_{ij}^{k}b_k,\qquad
c_{ij}^{k}\in(A_0)_{w_i+w_j-w_k}.
\tag{14}
$$

These coefficients determine $d$ as well: compute the trace of each multiplication matrix and solve

$$
\tau(d b_j)=\operatorname{tr}(m_{b_j})
\quad\text{for all }j.
\tag{15}
$$

The perfect pairing supplied by $\tau$ makes the solution unique.

Let

$$
U=\bigoplus_{i=1}^{2V-1}D_{w_i+3}.
$$

For a tuple $(q_i)\in U$, set $q_0=0$. Extend $b_i\mapsto q_i$ $A_0$-linearly to $q:R\to D$. The entire derivation condition is the finite homogeneous linear system

$$
\boxed{
b_iq_j+b_jq_i-\sum_k c_{ij}^{k}q_k=0
\quad\text{in }D_{w_i+w_j+3},
\qquad1\le i\le j\le2V-1.
}
\tag{16}
$$

Call its matrix $\mathcal M$. Checking basis pairs suffices because multiplication and the Leibniz error are $A_0$-bilinear. Thus

$$
\ker\mathcal M=\operatorname{Der}_{A_0}(R,D)_3,
\qquad
T_R^1(-2)\simeq\ker\mathcal M/\mathbf Cq_\eta.
\tag{17}
$$

All row targets have degree at most thirteen. The entries are obtained from the actual products (14) and multiplication by the actual $d$; no hypothetical Artin tangent enters the construction.

For $n>0$, Riemann–Roch in this setting gives

$$
h_R(n)=\frac{n^3-n}{6}V+nr,\qquad h_R(0)=1,
\qquad h_R(n)=0\ (n<0).
$$

Because $d$ is a nonzerodivisor,

$$
h_D(n)=h_R(n)-h_R(n-5).
\tag{18}
$$

In particular,

$$
\begin{aligned}
h_D(4)&=10V+4r,&h_D(5)&=20V+5r-1,\\
h_D(6)&=35V+5r,&h_D(7)&=55V+5r,\\
h_D(8)&=80V+5r.
\end{aligned}
$$

The number of scalar unknowns is therefore

$$
\boxed{
\begin{aligned}
\dim U
&=a\bigl(h_D(4)+h_D(7)\bigr)
+b\bigl(h_D(5)+h_D(6)\bigr)+h_D(8)\\
&=55V^2+20Vr-r^2-6V-r-2.
\end{aligned}
}
\tag{19}
$$

The raw number of scalar row slots is

$$
\sum_{1\le u<v\le5}m_um_vh_D(u+v+3)
+\sum_{u=1}^5\binom{m_u+1}{2}h_D(2u+3),
\tag{20}
$$

where $(m_1,\ldots,m_5)=(a,b,b,a,1)$. For all arguments $n\ge6$ occurring here,

$$
h_D(n)=\frac52(n^2-5n+8)V+5r.
$$

The rows have substantial algebraic dependencies. Neither the raw row count nor the growing domain dimension proves a kernel beyond $\mathbf Cq_\eta$.

## Division constructs the first-order deformation

For $q\in\ker\mathcal M$, lift each $q_i$ homogeneously to $R$ and extend to an $A_0$-linear map $Q:R\to R$ of degree three, with $Q(1)=0$. Freeness of $R$ over $A_0$ makes this possible. Equation (16) says precisely that

$$
\mu(a,b)=\frac{Q(ab)-aQ(b)-bQ(a)}{d}\in R
\qquad(a,b\in R).
\tag{21}
$$

The map $\mu$ is $A_0$-bilinear, symmetric, unital in the sense $\mu(1,a)=0$, and has degree minus two. Over $K$ it is a Hochschild coboundary, so its Hochschild differential vanishes. Since its values are in $R$, the product

$$
a\star b=ab+t\mu(a,b),\qquad t^2=0,\quad\deg t=2,
\tag{22}
$$

is a commutative associative graded deformation on the free module $R\oplus tR$. It fixes the $A_0$-algebra structure. Changing the lift to $Q+dL$ changes $\mu$ by the relative coordinate coboundary of $L$, where $L$ has degree minus two. Thus (21) constructs the relative class corresponding to $q$, up to the harmless common sign convention in the connecting homomorphism.

In particular, every matrix solution produces compatible equation values for the full ring, including its cubic generators and all higher relation compatibilities. The remaining quotient by (13) is exactly the passage from relative to absolute deformations.

## Quadratic constants as explicit linear rows

Fix a minimal weighted presentation $R=\mathbf C[x_i,y_j,z_k]/I$ with generator weights one, two and three, as in the tangent test. Let $E_2=(I/P_+I)_2$. Its elements are pure quadratic forms in the $x_i$.

For $x\in R_1$, $q(x)$ lies in $D_4=R_4$, so it has a unique lift $q_x\in R_4$. For a quadratic equation $F$, the derivation identity modulo $d$ implies

$$
\sum_i\frac{\partial F}{\partial x_i}q_{x_i}\in dR_0.
$$

Define the scalar

$$
\Lambda_F(q)=\frac1d
\sum_i\frac{\partial F}{\partial x_i}q_{x_i}\in\mathbf C.
\tag{23}
$$

For the product (22), evaluation of $F$ gives $F_\star=-t\Lambda_F(q)$. Thus the corresponding lifted equation is $F+t\Lambda_F(q)$, and (23) is the quadratic-constant map, in this equation convention.

For $q_\eta$, the numerator is $d\widetilde\partial_\eta(F)=0$. Therefore $\Lambda$ descends through (5), and gives exactly

$$
\boxed{
\ker c_2\simeq
\frac{\{q\in\ker\mathcal M:\Lambda_F(q)=0
\text{ for every }F\in E_2\}}
{\mathbf Cq_\eta}.
}
\tag{24}
$$

For matrix implementation, the numerators in (23) are linear maps $U\to R_5$. Append their zero equations to (16), and denote the resulting matrix by $\mathcal M_0$. On $\ker\mathcal M$ each numerator is already a scalar multiple of $d$, so this adds at most $\dim E_2$ independent scalar conditions there. The exact dimension formula is

$$
\boxed{\dim\ker c_2=\dim\ker\mathcal M_0-1.}
\tag{25}
$$

This is an explicit full-ring production problem with a known one-dimensional subspace to remove. A second solution independent of $q_\eta$ gives an actual nonzero weight-minus-two tangent with zero quadratic constants. Formula (21) then supplies a representative to insert into the primary and third-order conditions of [the integration test](quadratic-weight-tangent-and-integration-test.md#the-complete-third-order-equation).

No rank surplus for $\mathcal M_0$ is established here. In particular, finite freeness, the Gorenstein pairing, and the size of the different divisor alone have not produced the nonzero tangent required by the remaining Calabi–Yau argument.
