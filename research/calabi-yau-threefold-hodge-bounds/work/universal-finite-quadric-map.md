# A universal finite map to a six-quadric

Research date: 2026-10-22. Status: new general deduction, pending separate mathematical review. This note shows that every integral projective threefold has a nondegenerate finite morphism to one fixed nonnormal threefold in a smooth six-dimensional quadric. The construction uses an even polarization and therefore does not decide the primitive-polarization question in [the rank-eight route](rank-eight-quadric-ruling-obstruction.md).

## Statement

Let $X$ be an integral projective threefold over $\mathbf C$, and let $A$ be a very ample divisor. There is a finite morphism

$$
f:X\longrightarrow Z\subset Q^6\subset\mathbf P^7
$$

such that $Q^6$ is smooth, $Z$ is a fixed linearly nondegenerate rational threefold independent of $X$, and

$$
f^*\mathcal O_{\mathbf P^7}(1)=\mathcal O_X(2A).
$$

The corresponding rank-eight quadratic relation for the complete embedding by $2A$ has vertex disjoint from $X$. The target $Z$ has degree eight, normalization $\mathbf P^3$, and is not normal. In particular, existence of a vertex-disjoint rank-eight relation with finite vertex projection imposes no restriction on the class of underlying projective threefolds when the polarization may be divisible.

## Construction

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

## Primitive scope

For a smooth strict Calabi–Yau threefold with $\operatorname{Pic}(X)=\mathbf ZA$, this construction uses $H=2A$, which is not primitive. It therefore does not disprove a selection or boundedness theorem that essentially uses $\operatorname{Pic}(X)=\mathbf ZH$. Existence of a finite nondegenerate map into a smooth $Q^6$ does not narrow the class of projective Calabi–Yau threefolds: every such threefold already admits one, even with fixed image $Z$. A uniform Hodge theorem for all these finite maps would itself settle the unrestricted question, rather than reduce it to a smaller class.

The standard fixed-source morphism theorem does not supply the missing primitive input. [Amerik, *On morphisms onto quadrics*, Theorem](https://arxiv.org/pdf/math/0606138) concerns a morphism $X^n\to Q^n$ of equal-dimensional smooth varieties. If $L$ generates the Néron–Severi group, $K_X\equiv kL$, $rL$ is very ample, and $f^*\mathcal O_Q(1)\equiv mL$, it bounds $m<3k+16r$ in dimension three. Its degree remains $m^3L^3/2$. For primitive very ample Calabi–Yau input, $k=0$, $r=m=1$, so this does not bound $L^3$; it also does not apply to the nonnormal three-dimensional image in $Q^6$ above.
