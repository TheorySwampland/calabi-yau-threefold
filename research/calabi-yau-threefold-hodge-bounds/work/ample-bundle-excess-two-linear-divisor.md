# Linear exceptional divisor in excess two

Date: 2026-10-14. Status: new internal deduction, pending independent review.

## Setup

Let $Y$ be a smooth Fano $n$-fold with $\operatorname{Pic}(Y)=\mathbf Z[H]$, let $r=n-3\ge8$, and let $E$ be ample of rank $r$ with $\det E=-K_Y$. Fix the unsplit dominating family $V$ of minimal free rational curves of anticanonical degree $\ell=r+2$. Write

$$
-K_Y=iH,\qquad H\cdot C=d,\qquad id=r+2
$$

for a member $C$ of this family. Use the established comparison theorem and fiber-type exclusion: on $p:P=\mathbf P_Y(E)\to Y$, the divisor

$$
D=(r+2)\xi+p^*K_Y
$$

supports the birational second elementary contraction $\varphi:P\to T$. Its ray has length $r$, and $p$ is finite on every $\varphi$-fiber.

Suppose $\varphi$ is divisorial with prime exceptional divisor $A$ dominating $Y$. Write

$$
A\in|b\xi-p^*L|,\qquad b>0.
$$

The first assertion below does not assume either of the two possible generic splitting types of $E|_C$.

## Four-space criterion

Suppose there is a finite morphism $h:\mathbf P^4\to P$ into a $\varphi$-fiber, with $h^*\xi=\mathcal O(1)$, whose projected image meets a suitable general open subset of $Y$. Then $b=1$.

Set $j=p\circ h$, which is finite, and

$$
G=j^*E\otimes\mathcal O_{\mathbf P^4}(-1).
$$

The restriction of $D$ to the fiber gives $j^*(-K_Y)=(r+2)\mathcal O(1)$. Consequently $G$ is nef and $c_1(G)=2c_1(\mathcal O(1))$. The tautological divisor $\eta$ on $Q=\mathbf P_{\mathbf P^4}(G)$ satisfies

$$
\theta^*D=(r+2)\eta
$$

for the natural finite map $\theta:Q\to P$ onto $p^{-1}(j(\mathbf P^4))$. The morphism $\varphi\circ\theta$ is generically finite onto its image, since this image meets the complement of $A$. Its contracted curves are precisely the $\eta$-trivial curves. In particular, $\eta$ is big.

By [Ohno, *Nef vector bundles on a projective space or a hyperquadric with the first Chern class small*, Theorem 6.5](https://arxiv.org/pdf/1409.4191), the possibilities on $\mathbf P^4$ are

$$
\mathcal O(2)\oplus\mathcal O^{r-1},\qquad
\mathcal O(1)^{\oplus2}\oplus\mathcal O^{r-2},
\tag{1}
$$

or bundles with one of the presentations

$$
0\to\mathcal O(-1)\to\mathcal O(1)\oplus\mathcal O^r\to G\to0,
\tag{2}
$$

$$
0\to\mathcal O(-1)^2\to\mathcal O^{r+2}\to G\to0,
\qquad
0\to\mathcal O(-2)\to\mathcal O^{r+1}\to G\to0.
\tag{3}
$$

The exceptional case in that theorem occurs only on $\mathbf P^3$. The positive Segre series in (3) are $(1+t)^2$ and $1+2t$, respectively. Thus $s_4(G)=0$, contrary to bigness of $\eta$, so (3) is excluded.

In the first case of (1), the tautological morphism is finite away from the unique divisor $B=\mathbf P(\mathcal O^{r-1})$. In the second case its exceptional locus is $\mathbf P(\mathcal O^{r-2})$, of codimension two. These statements follow directly by recovering the base point from the degree-two, respectively degree-one, coordinates wherever a positive summand has nonzero quotient coordinate.

For (2), let $B$ be the zero divisor on $Q$ of the induced map $\mathcal O(1)\to G\to\mathcal O_Q(1)$. It is the only possible exceptional divisor: outside $B$, the global sections of this $\mathcal O(1)$ recover the base point, and global generation of $G$ then recovers the quotient point. Moreover $B$ is irreducible and has relative degree one. To verify the only possible issue, write the left-hand map in (2) as a quadratic form together with $r$ linear forms. Their common zero locus must be empty. The common zero locus of the linear forms is therefore empty or one point, because a nonzero quadratic cannot be nowhere zero on a positive-dimensional projective linear space. Away from that point, $B$ is a projective bundle of relative hyperplanes; the fiber over the point has too small a dimension to be an additional divisor component.

The fiber-locus inequality gives $\dim\varphi(A)\le r+1$. Every component of the effective Cartier divisor $\theta^*A$ has dimension $r+2$, and maps into $\varphi(A)$. Hence every such component is contained in the exceptional locus of the tautological morphism. The second case of (1) is impossible, and in either remaining case the support of $\theta^*A$ is its unique relative hyperplane divisor $B$.

The geometric generic fiber of $A\to Y$ is reduced: $A$ is integral and the ground field has characteristic zero. Shrink to the open subset where this remains true, and choose a point of $j(\mathbf P^4)$ there. On its projective-bundle fiber, $\theta$ is an isomorphism and $B$ is one hyperplane. Thus $A_y$ is one reduced hyperplane, proving $b=1$.

## Consequence for the cubic splitting type

Assume now that the general member of $V$ has

$$
E|_C\simeq\mathcal O(3)\oplus\mathcal O(1)^{r-1}.
\tag{4}
$$

Then $b=1$ forces $d=1$ and

$$
E\simeq M^{\otimes3}\oplus M^{\oplus(r-1)},\qquad
-K_Y=(r+2)M.
\tag{5}
$$

Indeed, $A$ is defined by a nonzero section $t\in H^0(Y,E\otimes L^{-1})$. Since $A$ is prime and dominates $Y$, the zero locus of $t$ has no divisor component: such a component would pull back to a vertical divisor contained in $A$. Negativity on a minimal lift gives $a=L\cdot C>1$, and (4) gives $a\le3$.

A general free curve avoids every fixed subset of codimension at least two. Explicitly, evaluation on the universal family over the free locus is smooth, so the inverse image of such a subset has codimension at least two; its image in the parameter space has codimension at least one. This is the standard deformation property of free maps, and supplies the avoidance here without any transversality assumption on the zero scheme.

If $a=2$, then $t|_C$ is a nonzero section of $\mathcal O(1)\oplus\mathcal O(-1)^{r-1}$, so it vanishes somewhere. This contradicts that avoidance. Therefore

$$
L\cdot C=3.
\tag{6}
$$

In fact $t$ is nowhere zero. Splitting type (4) holds for every curve of $V$: upper semicontinuity preserves the positive value of $h^0(E|_C(-3))$, while ampleness and total degree $r+2$ leave no other splitting with a summand of degree at least three. On each such curve, $t|_C$ is either nowhere zero or identically zero, because it is a section of $\mathcal O\oplus\mathcal O(-2)^{r-1}$. A zero would therefore propagate along chains from the covering unsplit family $V$. These chains connect $Y$, by the Picard-number-one rational-chain argument already used in [the excess-one note](ample-bundle-excess-one-fiber.md), forcing $t=0$, a contradiction.

Thus $t$ gives an exact sequence of vector bundles

$$
0\longrightarrow L\longrightarrow E\longrightarrow Q_0\longrightarrow0,
\qquad \operatorname{rank}Q_0=r-1.
$$

Put $\delta=(-K_Y)/(r+2)$ as a rational divisor. Restricting $D$ to $\mathbf P(Q_0)$ makes its normalized tautological class $\xi_{Q_0}-p^*\delta$ nef. Equation (6) gives $c_1(Q_0)=(r-1)\delta$ numerically.

For completeness, this implies semistability of every pullback of $Q_0$ to a smooth projective curve. If $R$ is a locally free quotient of rank $s$ of such a pullback, nefness on $\mathbf P(R)$ gives

$$
0\le\int_{\mathbf P(R)}(\xi_R-\delta)^s
=\deg R-s\deg\delta.
$$

This is precisely the quotient-slope condition for semistability, since the original bundle has slope $\deg\delta$. By [Druel, *Projectively flat foliations*, Theorem 2.11, conditions (5) and (2)](https://arxiv.org/pdf/2401.03311), $Q_0$ is projectively flat. A smooth complex Fano variety is simply connected, so its projective monodromy is trivial. Hence $\mathbf P(Q_0)$ is a trivial projective bundle, and $Q_0\simeq M^{\oplus(r-1)}$ for a line bundle $M$.

Restricting to $C$ gives $M\cdot C=1$. Since $\operatorname{Pic}(Y)=\mathbf Z[H]$, this forces $d=1$ and $M=H$. Equation (6) gives $L=M^{\otimes3}$. Finally the extension splits because $H^1(Y,M^{\otimes2})=0$ by Kodaira vanishing. This proves (5).

## Scope

The four-space criterion applies to every divisorial excess-two contraction dominating $Y$. Its splitting consequence here specifically uses generic splitting type (4). The other generic type, $\mathcal O(2)^2\oplus\mathcal O(1)^{r-2}$, is not silently identified with it.
