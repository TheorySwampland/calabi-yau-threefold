# Bounded normalization cost for the absolute obstruction kernel

Date: 2026-10-25. Status: a new consequence of cotangent transitivity and the bounded relative normalization theorem, pending independent mathematical review. Normalization adds a bounded cost to the actual coefficient kernel and to every actual weight-minus-four obstruction subspace. The remaining potentially growing term is an image in genuine pure-algebra cotangent cohomology with coefficients in the full ring.

## Result

Retain all hypotheses of [bounded normalization lifting](bounded-normalization-lifting-obstruction.md). In particular,

$$
A_0=\mathbf C[s_1,s_2,s_3,\eta],\qquad
\deg(s_1,s_2,s_3,\eta)=(1,1,1,2),
\qquad S=\mathbf C[R_1,R_2]\subset R,
$$

and $R$ has exactly $\beta$ primitive cubic generators. The relative module $T^2(R/S,R)$ has bounded $A_0$-presentation format and finitely many possible graded Hilbert series depending only on $\beta$. Define a corresponding uniform bound

$$
\dim T^2(R/S,R)_{-4}\le C_{\beta,4}.
\tag{1}
$$

Let

$$
\alpha_R:T_R^2(-4)\longrightarrow
T^2(S/\mathbf C,R)_{-4}
\tag{2}
$$

be the map induced by $S\to R$. For every vector subspace $W\subseteq T_R^2(-4)$,

$$
\boxed{\dim W\le\dim\alpha_R(W)+C_{\beta,4}.}
\tag{3}
$$

In particular, for the actual degree-four constant-detection kernel,

$$
\boxed{
\dim K_4(R)\le
\dim\alpha_R(K_4(R))+C_{\beta,4},
\qquad K_4(R)=\ker\sigma_4.
}
\tag{4}
$$

No constant detector for $S$ is introduced or identified with $\sigma_4$. The first term on the right is the image of the actual kernel under the genuine cotangent map (2).

For one primitive cubic, one may take

$$
\boxed{C_{1,4}=7.}
\tag{5}
$$

Thus all volume-dependent growth of $K_4(R)$, beyond at most seven dimensions in that case, must occur in its image in $T^2(S/\mathbf C,R)_{-4}$. This does not prove that this pure obstruction image is bounded or zero.

## Cotangent transitivity with coefficients

For an $R$-module $M$, use

$$
T_R^i(M)=\operatorname{Ext}_R^i(\mathbb L_{R/\mathbf C},M),
\qquad
T_S^i(M)=\operatorname{Ext}_S^i(\mathbb L_{S/\mathbf C},M).
$$

The [cotangent transitivity triangle](https://stacks.math.columbia.edu/tag/08QR) is

$$
\mathbb L_{S/\mathbf C}\otimes_S^{\mathbf L}R
\longrightarrow\mathbb L_{R/\mathbf C}
\longrightarrow\mathbb L_{R/S}
\longrightarrow.
\tag{6}
$$

Derived adjunction and $R\operatorname{Hom}_R(-,M)$ give the exact segment

$$
T^2(R/S,M)\longrightarrow T_R^2(M)
\xrightarrow{\alpha_M}T_S^2(M)
\longrightarrow T^3(R/S,M).
\tag{7}
$$

For $M=R$, the kernel of $\alpha_R$ is the image of the first map. Hence its weight-minus-four dimension is at most (1). Restricting $\alpha_R$ to $W$ gives

$$
0\longrightarrow W\cap\ker\alpha_R
\longrightarrow W\longrightarrow\alpha_R(W)\longrightarrow0,
$$

which proves (3)–(4). This argument uses only the bounded relative group in cohomological degree two. It does not assume bounds for higher homology of $\mathbb L_{R/S}$ or for higher relative cotangent cohomology.

The same conclusion applies to the linear span of the actual quadratic primary obstruction on any specified tangent subspace. Its image under (2) still has to be controlled; it is not replaced by an arbitrary independently chosen pure-algebra obstruction class.

## The actual coefficient-reduction kernel

Put $Q=R/(s_1,s_2,s_3,\eta)$. Define

$$
\begin{aligned}
\mathcal K_R&=\ker[T_R^2(R)_{-4}\longrightarrow T_R^2(Q)_{-4}],\\
\mathcal K_S&=\ker[T_S^2(R)_{-4}\longrightarrow T_S^2(Q)_{-4}].
\end{aligned}
\tag{8}
$$

The four parameters are regular on $R$, so $T_R^2(Q)\simeq T_Q^2$ by the regular-quotient cotangent triangle. Thus $\mathcal K_R$ is exactly the full-ring-to-Artin kernel appearing in the [coefficient filtration](weight-four-coefficient-kernel-filtration.md). No regularity of these parameters on $S$ is needed for the definition of $\mathcal K_S$.

Functoriality in $M$ makes (7) commute with the coefficient map $R\to Q$. Therefore

$$
\alpha_R(\mathcal K_R)\subseteq\mathcal K_S.
$$

The kernel of this restricted map is contained in $\ker\alpha_R$, so

$$
\boxed{
\dim\mathcal K_R
\le\dim\alpha_R(\mathcal K_R)+C_{\beta,4}
\le\dim\mathcal K_S+C_{\beta,4}.
}
\tag{9}
$$

For $\beta=1$, the additive cost is at most seven. The earlier finite filtration describes $\mathcal K_R$ using parameter multiples and several higher absolute cotangent groups. Equation (9) supplies a different rigorous comparison: the entire normalization contribution to this actual coefficient kernel is bounded at once. The pure coefficient kernel remains.

## The one-cubic numerical bound

For $\beta=1$, use the notation established in the proof of [the relative bound](bounded-normalization-lifting-obstruction.md#one-primitive-cubic):

$$
\Omega_{R/S}\simeq U(-3),\qquad
B=A_0/(f_4,g_4),\qquad
\omega_B\simeq B(3),
\tag{10}
$$

where $f_4,g_4$ are a regular pair and $U$ is a homogeneous quotient of $B$. The conductor has codimension at least two, so the established truncation and finite Gorenstein duality give, for each integer $m$,

$$
\begin{aligned}
T^2(R/S,R)_{-m}
&\simeq\operatorname{Ext}_{A_0}^2(U,\omega_{A_0})_{3-m}\\
&\simeq\operatorname{Hom}_B(U,B(3))_{3-m}
\hookrightarrow B_{6-m}.
\end{aligned}
\tag{11}
$$

The last map evaluates a homomorphism on the quotient generator $1$. The shift is $6-m$: the differential of the cubic generator contributes three, and $\omega_B=B(3)$ contributes another three.

The regular pair has degree four, so the pieces of $B$ in degrees zero through three equal those of $A_0$. Consequently

| Weight | Upper bound for $\dim T^2(R/S,R)$ |
| --- | ---: |
| $-3$ | $13$ |
| $-4$ | $7$ |
| $-5$ | $3$ |
| $-6$ | $1$ |

For every $m\ge7$, the right side of (11) is zero. The $-6$ bound controls the normalization contribution at the tertiary target of a weight-minus-two direction, but it does not bound the whole absolute group $T_R^2(-6)$.

## What follows for ordinary differential defects

Let

$$
J=\operatorname{im}[R\otimes_S\Omega_{S/\mathbf C}^1
\longrightarrow\Omega_{R/\mathbf C}^1],
\qquad C=\Omega_{R/S}.
$$

There is an exact sequence

$$
0\longrightarrow J\longrightarrow\Omega_R^1
\longrightarrow C\longrightarrow0.
\tag{12}
$$

The bounded $A_0$-format of $C$ also bounds each fixed graded local-cohomology piece $H^i_{\mathfrak m}(C)_k$ solely in terms of $\beta,i,k$. Indeed the irrelevant ideals of $A_0$ and $R$ have the same radical on these finite modules; graded local duality over the fixed four-variable $A_0$ computes the pieces from Ext modules of bounded presentations. The same finite coefficient-stratification argument used for the relative obstruction module bounds these Ext formats.

Write $b_{i,k}(\beta)$ for such a bound. The local-cohomology sequence of (12) gives

$$
\begin{aligned}
0&\le\dim H^0_{\mathfrak m}(\Omega_R^1)_k
-\dim H^0_{\mathfrak m}(J)_k\le b_{0,k}(\beta),\\
\dim H^1_{\mathfrak m}(\Omega_R^1)_k
&\le\dim H^1_{\mathfrak m}(J)_k+b_{1,k}(\beta),\\
\dim H^1_{\mathfrak m}(J)_k
&\le\dim H^1_{\mathfrak m}(\Omega_R^1)_k+b_{0,k}(\beta).
\end{aligned}
\tag{13}
$$

Thus the absolute differential-defect strands in degrees six, seven, and eight differ by bounded errors from those of the pure differential image $J$. This is not an absolute bound for either side.

For the conormal strand, (6) gives instead

$$
H^{-1}(\mathbb L_S\otimes_S^{\mathbf L}R)
\longrightarrow H^{-1}(\mathbb L_R)
\longrightarrow H^{-1}(\mathbb L_{R/S})
\longrightarrow R\otimes_S\Omega_S^1.
\tag{14}
$$

The bounded presentation of $C=H^0(\mathbb L_{R/S})$ controls neither of the outer negative-homology modules in (14). In particular it does not by itself bound the degree-nine conormal torsion in the coefficient filtration.

## Scope

The new conclusion is a bounded normalization cost for genuine absolute obstruction images and coefficient kernels: (4), (9), and the explicit costs in (11). The remaining possible volume growth is isolated in the actual pure image $\alpha_R(K_4(R))$ or the pure coefficient kernel $\mathcal K_S$.

No absolute support claim is inferred from conductor annihilation of a relative module. No uniform bound for $K_4(R)$, the five absolute defect strands, or the primary obstruction image is established here. Removing or bounding the identified pure term is the additional step still required.
