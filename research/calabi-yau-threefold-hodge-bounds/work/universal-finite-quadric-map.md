# A universal finite map to a six-quadric

Research date: 2026-10-22. Status: new general deductions, pending separate mathematical review. Every integral projective threefold has a nondegenerate finite morphism to one fixed normal rational threefold in a smooth six-dimensional quadric, with hyperplane pullback $3A$ for any very ample $A$. The earlier quadratic construction has hyperplane pullback $2A$ and a nonnormal image. Thus neither finite projection nor normality of the image narrows the class of underlying threefolds when divisibility is allowed. Both constructions leave open the primitive-polarization question in [the rank-eight route](rank-eight-quadric-ruling-obstruction.md).

## Statement

Let $X$ be an integral projective threefold over $\mathbf C$, and let $A$ be a very ample divisor. For $j=2$ and $j=3$, there is a finite morphism

$$
f_j:X\longrightarrow Z_j\subset Q_j^6\subset\mathbf P^7
$$

such that $Q_j^6$ is smooth, $Z_j$ is a fixed linearly nondegenerate rational threefold independent of $X$, and

$$
f_j^*\mathcal O_{\mathbf P^7}(1)=\mathcal O_X(jA).
$$

Both corresponding rank-eight quadratic relations have vertex disjoint from $X$. The target $Z_2$ has degree eight, normalization $\mathbf P^3$, and is not normal. The target $Z_3$ is normal of degree nine and is a quotient of $\mathbf P^3$ by a group of order three. In particular, existence of a vertex-disjoint rank-eight relation with finite vertex projection and normal image imposes no restriction on the class of underlying projective threefolds when the polarization may be divisible.

## Quadratic construction

In this section write $Z=Z_2$, $f=f_2$, and $Q^6=Q_2^6$.

Choose four general sections $s_0,s_1,s_2,s_3$ of $A$. They have no common zero: four general hyperplanes miss the three-dimensional complete embedding of $X$. They define

$$
g:X\longrightarrow\mathbf P^3,
\qquad g^*\mathcal O_{\mathbf P^3}(1)=\mathcal O_X(A).
$$

This morphism is finite. Any positive-dimensional projective fiber would contain a curve on which $A$ has degree zero, contradicting ampleness. Its image has dimension three and is closed, hence is all of $\mathbf P^3$. Its degree is $A^3$.

Define

$$
\begin{aligned}
h:\mathbf P^3&\longrightarrow\mathbf P^7,\\
[x_0:x_1:x_2:x_3]&\longmapsto
[x_0^2:x_1^2:x_2^2:x_3^2:x_0x_1:x_1x_2:x_2x_3:x_3x_0].
\end{aligned}
$$

The four square coordinates make the system basepoint free. Its hyperplane pullback is $\mathcal O_{\mathbf P^3}(2)$, so the same ampleness argument proves that $h$ is finite. Its eight coordinate quadrics are linearly independent.

Writing the target coordinates as $z_0,\ldots,z_7$, the image lies in

$$
q=z_0z_1+z_1z_2+z_2z_3+2z_3z_0-z_4^2-z_5^2-z_6^2-2z_7^2=0.
$$

The substitution defining $h$ makes the four positive monomials cancel the four square monomials. The quadratic form has rank eight. Indeed, its last four variables form a nondegenerate diagonal block. After grouping the first four variables as $(z_0,z_2)$ and $(z_1,z_3)$, the mixed block is

$$
\begin{pmatrix}1&2\\1&1\end{pmatrix},
$$

whose determinant is $-1$; the associated four-variable symmetric form therefore has rank four. Consequently $Q^6=\{q=0\}\subset\mathbf P^7$ is smooth.

Set $Z=h(\mathbf P^3)$ and $f=h\circ g$. The eight sections of $2A$ defining $f$ remain independent because $g$ is surjective. They have no common zero, and their quadratic relation is the rank-eight form $q$. Extending these eight sections to a basis of $H^0(X,2A)$ realizes $f$ as projection from the vertex of the associated rank-eight quadric containing the complete embedding of $X$. That vertex is disjoint from $X$ precisely because the eight sections have no common zero.

## Target singularity

On the dense torus, the ratios

$$
\frac{x_1}{x_0}=\frac{z_4}{z_0},\qquad
\frac{x_2}{x_0}=\frac{z_5}{z_4},\qquad
\frac{x_3}{x_0}=\frac{z_7}{z_0}
$$

recover the point of $\mathbf P^3$. Thus $h$ is birational. Since it is finite and its source is normal, it is the normalization of $Z$. The degree formula gives

$$
\deg Z=(2\mathcal O_{\mathbf P^3}(1))^3=8.
$$

It is not an isomorphism: the distinct points $[1:0:1:0]$ and $[1:0:-1:0]$ have the same image. Therefore $Z$ is nonnormal. In particular, replacing this finite map by a smooth embedding, or assuming that its image is normal, would discard an actual feature of the construction.

## Normal cubic construction

Use the same finite morphism $g:X\to\mathbf P^3$ and define

$$
\begin{aligned}
h_3:\mathbf P^3&\longrightarrow\mathbf P^7,\\
[x_0:x_1:x_2:x_3]&\longmapsto
[x_0^3:x_0^2x_1:x_0x_1^2:x_1^3:
x_2^3:x_2^2x_3:x_2x_3^2:x_3^3].
\end{aligned}
$$

The pure cubes make this system basepoint free, and $h_3^*\mathcal O(1)=\mathcal O_{\mathbf P^3}(3)$ is ample, so $h_3$ is finite. The eight coordinate monomials are independent. The image $Z_3$ lies in

$$
q_3=z_0z_3-z_1z_2+z_4z_7-z_5z_6=0.
$$

Each four-variable block is nondegenerate, so $q_3$ has rank eight and $Q_3^6=\{q_3=0\}$ is smooth.

For normality, put $B=\mathbf C[x_0,x_1,x_2,x_3]$ and let $G=\mu_3\times\mu_3$ act by independent scalar multiplication on $(x_0,x_1)$ and $(x_2,x_3)$. An invariant monomial has degree divisible by three in each pair. Every such monomial is a product of the eight displayed cubic monomials. Consequently, after regrading each cubic to degree one, the homogeneous coordinate ring of $Z_3$ is

$$
B^G=
\mathbf C[x_0,x_1]^{(3)}\otimes_{\mathbf C}
\mathbf C[x_2,x_3]^{(3)}.
$$

This invariant ring is normal. Explicitly, an element of its fraction field integral over $B^G$ is integral over $B$, hence lies in the integrally closed ring $B$; being in $\operatorname{Frac}(B^G)$ it is invariant, so belongs to $B^G$. Thus $Z_3$ is normal. The tensor-product presentation also identifies it as the projective join of two twisted cubic curves in disjoint $\mathbf P^3$'s.

The diagonal subgroup of $G$ acts trivially on projective space. The effective projective action is therefore the order-three action

$$
[x_0:x_1:x_2:x_3]\longmapsto
[\zeta x_0:\zeta x_1:x_2:x_3],\qquad \zeta^3=1,
$$

and $h_3$ is its quotient map. In particular $\deg h_3=3$, so

$$
\deg Z_3=\frac{\mathcal O_{\mathbf P^3}(3)^3}{3}=9.
$$

The invariant function field is rational, as is also immediate from the join presentation. The composite $f_3=h_3\circ g$ is a finite map onto this fixed normal rational target, of degree $3A^3$, with hyperplane pullback $3A$. Its eight coordinate sections remain independent by surjectivity of $g$, and their absence of common zeros makes the rank-eight relation vertex disjoint from $X$ in the complete $3A$ embedding.

## Primitive scope

For a smooth strict Calabi–Yau threefold with $\operatorname{Pic}(X)=\mathbf ZA$, the constructions use $H=2A$ and $H=3A$, neither of which is primitive. They therefore do not disprove a selection or boundedness theorem that essentially uses $\operatorname{Pic}(X)=\mathbf ZH$. Existence of a finite nondegenerate map into a smooth $Q^6$ does not narrow the class of projective Calabi–Yau threefolds, even if its image is required to be normal: every such threefold already admits one with the fixed image $Z_3$. A uniform Hodge theorem for all these finite maps would itself settle the unrestricted question, rather than reduce it to a smaller class.

The standard fixed-source morphism theorem does not supply the missing primitive input. [Amerik, *On morphisms onto quadrics*, Theorem](https://arxiv.org/pdf/math/0606138) concerns a morphism $X^n\to Q^n$ of equal-dimensional smooth varieties. If $L$ generates the Néron–Severi group, $K_X\equiv kL$, $rL$ is very ample, and $f^*\mathcal O_Q(1)\equiv mL$, it bounds $m<3k+16r$ in dimension three. Its degree remains $m^3L^3/2$. For primitive very ample Calabi–Yau input, $k=0$, $r=m=1$, so this does not bound $L^3$; it also does not apply to a three-dimensional image inside $Q^6$.
