# Jumping curve local nonreduced model

This note studies the local obstruction in the ample-bundle route. It gives a complete local normal form and an explicit nonproper geometric model. It does not construct a projective Fano counterexample.

Write $r=n-3$, $F=E(-H)$, and let $p:U\to B$ be a smooth local family of the free rational curves under consideration. Their two allowed restrictions are

$$
F|_{C_b}\simeq
\begin{cases}
\mathcal O^{\oplus2}\oplus\mathcal O(-1)^{\oplus(r-2)},&\text{type }22,\\
\mathcal O(1)\oplus\mathcal O(-1)^{\oplus(r-1)},&\text{type }31.
\end{cases}
$$

The section is $t\in H^0(Y,F)$. The universal evaluation is denoted by $q:U\to Y$.

## Local normal form

Fix a type $31$ curve $C_0$ on which $t$ is not identically zero. Thus $t|_{C_0}$ has exactly one simple zero. After an analytic or étale localization of $B$ and trivialization of the $\mathbb P^1$-bundle, the family of bundles fits into an exact sequence

$$
0\longrightarrow\mathcal O_{\mathbb P^1}(-1)^{\oplus(r-1)}
\longrightarrow q^*F
\longrightarrow\mathcal O_{\mathbb P^1}(1)
\longrightarrow0.
$$

Indeed, the quotient on $C_0$ extends because $H^1(C_0,F|_{C_0}^*\otimes\mathcal O(1))=0$. Surjectivity persists after shrinking the base. Its kernel deforms $\mathcal O(-1)^{\oplus(r-1)}$, which is rigid, so the kernel is the displayed bundle after a local trivialization of its base factor.

The extension is specified by a vector of functions

$$
a=(a_1,\ldots,a_{r-1})\in\mathcal O_B^{\oplus(r-1)}.
$$

An explicit presentation is the pushout of the Euler sequence:

$$
q^*F\simeq
\frac{\mathcal O^{\oplus2}\oplus\mathcal O(-1)^{\oplus(r-1)}}
{\operatorname{im}\bigl(\mathcal O(-1)\xrightarrow{(-Y,X,-a)}
\mathcal O^{\oplus2}\oplus\mathcal O(-1)^{\oplus(r-1)}\bigr)}.
$$

The map in the denominator is a subbundle inclusion because $X,Y$ do not vanish simultaneously. The restriction has type $31$ exactly when $a=0$; otherwise a change of basis of the negative summand reduces the extension to one nonzero Euler extension, giving type $22$.

Both splittings have $h^0(F|_{C_b})=2$ and $h^1(F|_{C_b})=0$. Thus $p_*q^*F$ is locally free of rank two, and its formation commutes with base change. The jump is visible after twisting by $\mathcal O(-1)$: the connecting map is

$$
\mathcal O_B\xrightarrow{a}\mathcal O_B^{\oplus(r-1)},
$$

and the natural determinantal jump scheme is $J=V(a_1,\ldots,a_{r-1})$.

The image of $q^*t$ in $\mathcal O(1)$ is nonzero on $C_0$. A relative coordinate change makes this image $X$. Since $\mathcal O(-1)$ has neither $H^0$ nor $H^1$, this image has a unique lift. In the presentation above the lift is the first basis vector of $\mathcal O^2$. On the chart $Y=1$, with $z=X/Y$, the relation gives

$$
q^*t=(z,-a_1,\ldots,-a_{r-1})
$$

in a local frame. Consequently

$$
I_{q^{-1}Z}=(z,a_1,\ldots,a_{r-1}),\qquad
q^{-1}Z\simeq J
$$

locally, where the latter isomorphism is induced by $p$ near the unique zero on $C_0$.

This proves the following precise restriction. If $q$ is smooth and a component of $Z$ reached this way has codimension $c$, then the corresponding local component of the jumping locus has codimension $c-1$ in $B$. A jumping divisor is therefore compatible with a codimension-two zero component. A transverse versal jump has codimension $r-1$, corresponding to $\dim Z=n-r=3$.

The same normal form shows the gap in a reducedness argument. One simple zero along each curve does not impose reducedness of $J$. For example, $a_i=b_i^2$ gives a nonreduced ambient zero scheme while the curve coordinate occurs to first order. Smoothness of $q$ transports this issue without removing it.

At a zero, the differential satisfies

$$
\operatorname{rank}(dt_x)=1+\operatorname{rank}(da_b)
$$

when $q$ is smooth, because $q^*t$ has the displayed local form and $dq$ is surjective. Thus any proof of generic reducedness needs a genuine transversality statement for the classifying functions $a_i$; freeness alone does not supply one.

## Geometric model with smooth evaluation

The failure persists when one imposes the exact tangent splitting of the minimal free curves. Let

$$
Y_{\mathrm{loc}}=\operatorname{Tot}_{\mathbb P^1}
\bigl(\mathcal O(1)^{\oplus r}\oplus\mathcal O^{\oplus2}\bigr),
\qquad \pi:Y_{\mathrm{loc}}\to\mathbb P^1.
$$

This is smooth of dimension $n=r+3$. Set $H=\pi^*\mathcal O(2)$. Graphs of all global sections of the defining bundle are parametrized by

$$
B=H^0\bigl(\mathcal O(1)^{\oplus r}\oplus\mathcal O^{\oplus2}\bigr)
\simeq\mathbb A^{2r+2}.
$$

Their universal curve is $\mathbb P^1\times B$, and evaluation to $Y_{\mathrm{loc}}$ is smooth of relative dimension $r=n-3$. Every graph $C_b$ satisfies

$$
T_{Y_{\mathrm{loc}}}|_{C_b}
\simeq\mathcal O(2)\oplus\mathcal O(1)^{\oplus r}\oplus\mathcal O^{\oplus2},
\qquad -K_{Y_{\mathrm{loc}}}\cdot C_b=r+2=n-1.
$$

Use the standard charts of $\mathbb P^1$ with $z=X/Y$ and $z^{-1}=Y/X$. On the first chart write $v_1,\ldots,v_r$ for the fiber coordinates of $\mathcal O(1)^{\oplus r}$. For an integer $k\geq1$, define a rank-$r$ bundle $F$ by the following change of local coordinates for bundle sections on the overlap:

$$
\begin{pmatrix} f_0\\g_0\end{pmatrix}
=
\begin{pmatrix}
z&0\\
(v_1^k,\ldots,v_{r-1}^k)^{\mathsf T}&z^{-1}I_{r-1}
\end{pmatrix}
\begin{pmatrix}f_\infty\\g_\infty\end{pmatrix}.
$$

This matrix is regular and invertible on the overlap. It defines an extension

$$
0\longrightarrow\pi^*\mathcal O(-1)^{\oplus(r-1)}
\longrightarrow F\longrightarrow\pi^*\mathcal O(1)\longrightarrow0.
$$

There is a global section specified by

$$
t_\infty=(1,0,\ldots,0),\qquad
t_0=(z,v_1^k,\ldots,v_{r-1}^k).
$$

Its zero scheme is entirely in the first chart and has ideal

$$
I_Z=(z,v_1^k,\ldots,v_{r-1}^k).
$$

It is a regular complete intersection of codimension $r$ and dimension three. For $k\geq2$, it is generically nonreduced, of generic multiplicity $k^{r-1}$. Its reduced support is an affine three-space, with coordinates $v_r$ and the two trivial fiber coordinates.

Set $E=F\otimes H$. The determinant and canonical bundle agree exactly:

$$
\det E=\pi^*\mathcal O(r+2)
=-K_{Y_{\mathrm{loc}}}
=\frac{r+2}{2}H.
$$

For odd $n$, the coefficient $(r+2)/2=(n-1)/2$ is integral.

A graph has $v_i(z)=\alpha_i+\beta_i z$. Its extension class is

$$
a_i=\alpha_i^k.
$$

To verify this, the lower-left transition entry is $(\alpha_i+\beta_i z)^k$. Changes of local lifts remove all terms in $z\mathbb C[z]+z^{-1}\mathbb C[z^{-1}]$, leaving exactly the constant coefficient $\alpha_i^k$ in $H^1(\mathbb P^1,\mathcal O(-2))$.

Therefore the graph restrictions of $E$ have exactly the required two types:

$$
E|_{C_b}\simeq
\begin{cases}
\mathcal O(2)^{\oplus2}\oplus\mathcal O(1)^{\oplus(r-2)},
& (\alpha_1,\ldots,\alpha_{r-1})\ne0,\\
\mathcal O(3)\oplus\mathcal O(1)^{\oplus(r-1)},
&\alpha_1=\cdots=\alpha_{r-1}=0.
\end{cases}
$$

On every jumping graph, the section has exactly one simple zero at $z=0$: modulo the graph equations its coordinates are $(z,\beta_1^kz^k,\ldots,\beta_{r-1}^kz^k)$, whose zero ideal on the curve is $(z)$. The jump scheme in $B$ has ideal $(\alpha_1^k,\ldots,\alpha_{r-1}^k)$. In universal-curve coordinates,

$$
I_{q^{-1}Z}=(z,\alpha_1^k,\ldots,\alpha_{r-1}^k).
$$

For a jumping divisor and an excess-dimensional zero scheme, replace the lower-left vector by $(v_1^k,0,\ldots,0)$. Then $J$ has ideal $(\alpha_1^k)$ and $Z$ has ideal $(z,v_1^k)$, of codimension two. All graph restrictions and the tangent splitting remain as above.

## Scope

The construction supplies smooth evaluation, the exact free tangent splitting, the required curve degrees, the determinant equality, and the two allowed bundle splittings. It supplies both an expected-dimensional nonreduced zero scheme and a divisor-jump excess-dimensional version.

It does not supply a complete Fano manifold, the globally primitive polarization, a complete unsplit family, or the prescribed birational contraction of $\mathbb P(E)$. Global ampleness of $E$ on this nonproper model is not asserted. In particular, it does not challenge a global projective exclusion of reduced three-dimensional zero schemes. Its role is to show that local universal-curve geometry and one simple zero on each jumping curve do not eliminate the remaining nonreduced or excess-dimensional cases. Any successful exclusion must use an additional global constraint or a separate theorem forcing the classifying map to be transverse.

The proof here is explicit and self-contained; no classification theorem is used.
