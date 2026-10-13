# Smooth fiber of the excess-two hyperplane divisor

Date: 2026-10-14. Status: conditional deductions, pending independent review.

## Setting and conclusion

Retain the excess-two setting with $\dim Y=n=r+3\ge11$, $\rho(Y)=1$, $E$ ample of rank $r$, and $\det E=-K_Y$. On $p:P=\mathbf P_Y(E)\to Y$, let $\xi=\mathcal O_P(1)$ and let

$$
D=(r+2)\xi+p^*K_Y
$$

support the birational second contraction $\varphi:P\to T$. Assume its exceptional divisor is a prime relative hyperplane

$$
A\in|\xi-p^*L|,
\qquad A=(t=0),\qquad
0\ne t\in H^0(Y,E\otimes L^{-1}),
$$

where $L\cdot C=2$ for the chosen minimal free curves. Their general bundle splitting is $\mathcal O(2)^2\oplus\mathcal O(1)^{r-2}$. Set $Z=\varphi(A)$ and $Z_0=Z(t)\subset Y$. The established dimension bounds in the higher-degree branch give

$$
r\le m:=\dim F\le r+2,
\qquad \dim Z=2r+1-m
$$

for a general fiber $F$ of $A\to Z$. The projection $p$ is finite on every $\varphi$-fiber.

**Conditional conclusion.** If the general fiber $F$ is smooth, then $m=r+2$. Moreover $F$ must meet $p^{-1}(Z_0)$, and a general such fiber satisfies

$$
\dim\bigl(F\cap p^{-1}(Z_0)\bigr)\ge3.
\tag{1}
$$

In particular, $t$ cannot be nowhere zero: a nowhere-zero $t$ would give a vector-bundle quotient $E\twoheadrightarrow Q$, with $A=\mathbf P_Y(Q)$ smooth, and hence a smooth general fiber. The proof does not establish that $t$ is nowhere zero, nor that the general fiber is smooth. Smoothness of $A$ would imply smoothness of its general fiber, but smoothness of $F$ alone does not resolve the zero-locus alternative in (1).

## Restriction to a smooth fiber

Put $j=p|_F$ and $H=\xi|_F$. Since $L\cdot C=2$ while $-K_Y\cdot C=r+2$, Picard number one and $D|_F\equiv0$ give

$$
j^*L\equiv2H,\qquad -A|_F\equiv H.
$$

After restricting to the flat locus over a smooth open subset of $Z$, Cartier adjunction gives

$$
-K_F\equiv(r+1)H.
\tag{2}
$$

Thus a smooth $F$ is Fano. Numerical equivalences between its line bundles are linear equivalences, since a smooth complex Fano variety has trivial $\operatorname{Pic}^0$ and no torsion in its Picard group. In particular $j^*L\simeq2H$.

Define

$$
B=j^*E\otimes H^{-1},\qquad
G=\Omega_{P/Y}|_F.
$$

The relative Euler sequence yields

$$
0\longrightarrow G\longrightarrow B\longrightarrow\mathcal O_F\longrightarrow0,
\qquad
\operatorname{rk}G=r-1,\qquad c_1(G)=c_1(B)=2H.
\tag{3}
$$

The normalized tautological class $\eta$ on $\mathbf P_F(B)$ satisfies

$$
\theta^*D=(r+2)\eta,
$$

where $\theta:\mathbf P_F(B)\to P$ is the finite base-change map onto $p^{-1}(j(F))$. Hence $B$ is nef and $\eta$ is semiample. The kernel of a trivial quotient of a nef bundle is nef, so $G$ is nef. This is the rank-independent restriction argument in [Kanemitsu, *Classification of Mukai pairs with corank 3*, Corollary 3.3 and its proof, arXiv numbering](https://arxiv.org/pdf/1704.04995).

The section on the fiber is

$$
t_F\in H^0(F,B\otimes H^{-1}).
$$

It is nonzero for a general fiber: otherwise $p^{-1}(Z_0)$ would contain a dense subset of $A$, contradicting that $A$ dominates $Y$ and $t\ne0$. Its divisor on $\mathbf P_F(B)$ is

$$
\theta^*A\in|\eta-H|.
\tag{4}
$$

Every component of (4) has dimension $m+r-2$ and maps into $Z$. Since

$$
m+r-2>2r+1-m=\dim Z
$$

for $m\ge r\ge8$, every such component must be contracted by the semiample $\eta$-morphism.

## Projective-space and quadric fiber

If $m=r$, (2) and the Kobayashi–Ochiai characterization give $(F,H)=(\mathbf P^r,\mathcal O(1))$. If $m=r+1$, they give $(F,H)=(Q^{r+1},\mathcal O(1))$.

Use [Ohno, *Nef vector bundles on a projective space or a hyperquadric with the first Chern class small*, Theorem 6.5](https://arxiv.org/pdf/1409.4191) in the projective-space case, and [Ohno, *Nef vector bundles on a hyperquadric with first Chern class two*, Theorem 1.1](https://arxiv.org/pdf/2312.09470) in the quadric case. The dimensions here exceed every exceptional dimension in those lists. For a nef bundle of rank $k=r-1$ and first Chern class two, the possibilities are the two split types or the three presentations

$$
0\to\mathcal O(-1)\to\mathcal O(1)\oplus\mathcal O^k\to G\to0,
$$

$$
0\to\mathcal O(-1)^2\to\mathcal O^{k+2}\to G\to0,
\qquad
0\to\mathcal O(-2)\to\mathcal O^{k+1}\to G\to0.
$$

Their degree-$r$ Chern classes are respectively

$$
2H^r,\qquad (r+1)H^r,\qquad 2^rH^r.
$$

These are nonzero on either $F$, contrary to $\operatorname{rk}G=r-1$. Thus $G$ splits. Its first cohomology vanishes, so (3) splits and

$$
B\simeq\mathcal O(2)\oplus\mathcal O^{r-1}
\quad\text{or}\quad
B\simeq\mathcal O(1)^2\oplus\mathcal O^{r-2}.
\tag{5}
$$

In the first case, $t_F$ is a nonzero section $s\in H^0(F,H)$ in the positive summand. Its divisor (4) is the sum of the relative divisor $\mathbf P_F(\mathcal O^{r-1})$ and the vertical divisor over $(s=0)$. The latter is nonempty. Away from the relative divisor, the tautological morphism is finite, since the positive coordinate and the very ample line bundle $2H$ recover the base point. A vertical divisor component therefore has image dimension $m+r-2$, contradicting (4).

In the second case, $t_F$ is a nonzero constant vector in the two positive summands. Its divisor is isomorphic to

$$
\mathbf P_F\bigl(\mathcal O(1)\oplus\mathcal O^{r-2}\bigr).
$$

The restricted tautological class is big: its top Segre class is $H^m>0$. Its image again has dimension $m+r-2$, the same contradiction. This excludes both $m=r$ and $m=r+1$, without any assumption that $t$ or $t_F$ is nowhere zero.

## Del Pezzo fiber away from the zero locus

Now let $m=r+2$, assume $F$ is smooth, and suppose $t_F$ is nowhere zero. There is then a vector-bundle quotient

$$
0\longrightarrow2H\longrightarrow j^*E\longrightarrow Q_F\longrightarrow0,
\qquad
\operatorname{rk}Q_F=r-1,\qquad\det Q_F=rH.
$$

The bundle $Q_F$ is ample. Hence

$$
\bigl(F,Q_F\oplus H\bigr)
$$

is a Mukai pair of dimension $m$ and rank $r=m-2$, with determinant $(r+1)H=-K_F$. By [Kanemitsu, *Classification of Mukai pairs with corank 3*, Theorem 1.3](https://www.numdam.org/item/10.5802/aif.3242.pdf), all its nonsplit possibilities have dimension at most six. Thus the bundle splits here. A smooth del Pezzo manifold of dimension at least five has Picard group $\mathbf Z[H]$: its pseudoindex is at least $m-1>m/2+1$, so the Picard-number bound of Wiśniewski applies; see [Watanabe, Theorem 2.4(iii)](https://arxiv.org/pdf/2309.03438). The polarization $H$ is primitive since an additional divisor of the index would violate the Kobayashi–Ochiai bound in this dimension. Ampleness and the determinant then give

$$
Q_F\simeq\mathcal O(2H)\oplus\mathcal O(H)^{r-2}.
$$

Consequently $Q_F\otimes H^{-1}=\mathcal O(H)\oplus\mathcal O^{r-2}$ has big tautological class. But $\mathbf P_F(Q_F)$ maps into $A$, and its normalized tautological morphism is induced by $\varphi$. Its image would therefore have dimension

$$
\dim\mathbf P_F(Q_F)=m+r-2>\dim Z,
$$

which is impossible. Thus a smooth general del Pezzo fiber must meet $p^{-1}(Z_0)$.

## Zero-locus boundary

Because $A$ is prime and dominates $Y$, $Z_0$ has no divisor component. However, this does not imply $Z_0$ is empty. Each nonempty irreducible component $Z_i$ of the zero locus of a section of a rank-$r$ bundle on the smooth $(r+3)$-fold $Y$ has codimension at most $r$, by the height bound for an ideal generated by $r$ functions. Thus $\dim Z_i\ge3$.

For $m=r+2$, one has $\dim Z=r-1$. The preceding exclusion means that $p^{-1}(Z_0)\to Z$ is dominant. Choose a component $p^{-1}(Z_i)$ dominating $Z$. It has dimension at least $r+2$, so its intersection with a general fiber has dimension at least three. This proves (1).

Finally, the usual chain argument for nowhere-vanishing sections does not apply to the entire chosen family. On a curve with splitting $\mathcal O(2)^2\oplus\mathcal O(1)^{r-2}$, the restriction of $t$ is constant in $\mathcal O^2$ after twisting by $L^{-1}$, and a zero propagates along that curve. But this generic splitting can specialize to $\mathcal O(3)\oplus\mathcal O(1)^{r-1}$. On such a special curve, the same section can be a nonzero section of $\mathcal O(1)$ and vanish at one point. The present argument supplies no way to cross all these special curves while preserving zero propagation.

The remaining smooth-fiber configuration is therefore specifically a del Pezzo fiber of dimension $r+2$ carrying this positive-dimensional zero locus. Fibers with persistent singularities are also outside the conditional exclusion. Neither unresolved case is replaced by an assumption of smoothness or global quotient-bundle descent.
