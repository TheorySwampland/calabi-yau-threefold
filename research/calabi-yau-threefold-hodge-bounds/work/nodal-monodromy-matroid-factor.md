# Matroid factor in nodal monodromy

Research date: 2026-10-16. Status: new deduction, pending independent mathematical review. This refines the integral monodromy bound for an actual transverse projective nodal transition; it does not bound the monodromy determinant uniformly.

## Result

Use the notation of [nodal-integral-monodromy-bound.md](nodal-integral-monodromy-bound.md). Thus there are $N$ nodes, exceptional-curve rank $r$, Hodge gain $g=N-r$, vanishing-cycle lattice $L$, and normalized determinant

\[
D=\det(BB^{\mathsf t}),
\]

where the columns of the integral $g\times N$ matrix $B$ generate $L$ in an integral basis. Let $M$ be their rational column matroid. Write its connected-component decomposition as

\[
M=M_1\oplus\cdots\oplus M_k,
\qquad N_i=|M_i|,\qquad g_i=\operatorname{rank}M_i,
\qquad r_i=N_i-g_i.
\]

Then $g_i,r_i\ge1$, $\sum_i g_i=g$, $\sum_i r_i=r$, and there are positive integers $D_i$ with

\[
\boxed{D=\prod_iD_i\ge\prod_i(g_ir_i+1).}
\tag{1}
\]

In particular, if the vanishing-cycle matroid is connected,

\[
\boxed{D\ge gr+1,\qquad r\le\left\lfloor\frac{D-1}{g}\right\rfloor.}
\tag{2}
\]

Equality in the earlier bound $D\ge N$ has only the following forms:

* $M$ is connected and $g=1$ or $r=1$;
* $N=4$, $g=r=2$, and $M=U_{1,2}\oplus U_{1,2}$.

In either case every nonzero maximal minor in an integral basis of $L$ has absolute value one. Conversely these stated matroid conditions together with that integral-minor condition imply $D=N$.

## Integral factorization

The prior surgery argument proves that no column of $B$ is zero and that $B$ has a kernel vector with all entries strictly positive: pair the exceptional curves with any ample divisor on the resolution. Thus $M$ has neither a loop nor a coloop. Every connected component has positive rank and corank.

Let $W_i\subset L\otimes\mathbf Q$ be the rational span of the columns in $M_i$, and let $L_i$ be their integral span. A direct sum of representable matroids gives

\[
L\otimes\mathbf Q=\bigoplus_iW_i.
\]

Because the columns generate $L$, it follows integrally that

\[
L=\bigoplus_iL_i.
\]

Choose an integral basis in each $L_i$. In their combined basis $B$ is block diagonal, up to a permutation of columns. Set $D_i=\det(B_iB_i^{\mathsf t})$. This proves the exact product in (1). The saturation of $L$ inside the full integral third homology may couple these rational summands; that coupling has already been removed by the normalization $D=d/s^2$. No splitting of that ambient saturated lattice is asserted.

## Connected basis count

The Dinolt–Murty minimum-basis theorem, stated in [Ferroni, Theorem 2.1](https://arxiv.org/html/2003.02679v3#S2), says that a connected rank-$a$ matroid on $a+b$ elements has at least $ab+1$ bases. Its equality case is unique: the graphic matroid of a cycle of length $a+1$ with one edge replaced by $b$ parallel edges, as described in Proposition 2.2 there.

Cauchy–Binet gives

\[
D_i=\sum_{|I|=g_i}\det((B_i)_I)^2.
\]

Each basis contributes a positive integer square, so $D_i\ge g_ir_i+1$. This proves (1) and (2). For a connected $M$, equality $D=gr+1$ requires both the stated minimum-basis matroid and absolute value one for every nonzero maximal minor. These two conditions also suffice.

For every pair $g,r\ge1$, the integral matrix

\[
B=[I_g\mid-\mathbf1\mid\cdots\mid-\mathbf1],
\]

with $r$ copies of $-\mathbf1$, has this minimum-basis matroid and

\[
\det(BB^{\mathsf t})=\det(I_g+r\mathbf1\mathbf1^{\mathsf t})=1+gr.
\]

Its kernel contains the strictly positive vector with first $g$ entries $r$ and last $r$ entries one. Thus the bound is sharp under the integral and positivity constraints used here. This matrix construction does not assert realization by a compact Calabi–Yau transition.

## Equality at node count

For each component,

\[
g_ir_i+1-N_i=(g_i-1)(r_i-1)\ge0.
\]

All $N_i\ge2$. Therefore

\[
D\ge\prod_i(g_ir_i+1)\ge\prod_iN_i\ge\sum_iN_i=N.
\]

When $k=1$, equality forces $g=1$ or $r=1$. The corresponding loopless or coloopless connected matroid is respectively $U_{1,N}$ or $U_{N-1,N}$. When $k=2$, the product equals the sum only for $N_1=N_2=2$. When $k\ge3$, the product is strictly greater than the sum: the expression $\prod_iN_i-\sum_iN_i$ increases in each integer $N_i\ge2$, and its minimum is $2^k-2k>0$. Cauchy–Binet gives the additional integral-minor condition in every equality case.

For $g=1$, this recovers the requirement that all local vanishing cycles equal a fixed generator of $L$ up to sign. The [actual 53-node circuit](schoen-fifty-three-node-circuit.md) has exactly that property and remains a sharp compact example. At $r=1$, equality instead makes the primitive positive relation among vanishing-cycle columns have all coefficients one; the exceptional curves consequently have equal rational homology classes, though integral torsion differences are not excluded.

## Scope

Connectedness here concerns the rational linear dependence structure of the actual vanishing cycles, not spatial connectedness of the singular points. The arithmetic proof in this note alone does not construct geometric intermediate models. The subsequent [geometric factorization theorem](nodal-matroid-geometric-factorization.md) supplies projective partial contractions and nodal smoothings for every union of blocks, and an actual factorization in any block order with final endpoint deformation equivalent to the original one. It also identifies the normalized determinants of those actual steps with the factors $D_i$ here. That extension remains pending independent review.

These restrictions distinguish the configurations which can use a small monodromy determinant efficiently. They leave both the determinant and the gain-one circuit size unbounded in the unrestricted problem. The bounded-ancestor theorem obtains its uniform node bound by a separate geometric argument and does not imply an upper bound on $D$.
