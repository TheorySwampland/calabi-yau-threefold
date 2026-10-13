# Cubic obstruction for a two-block Schoen smoothing

Research date: 2026-10-14. This is a new calculation for one of the first successors in [schoen-flop-small-transition.md](schoen-flop-small-transition.md). The result is pending independent review. It separates deformation classes with potentially misleading numerical similarities; it does not obstruct a chain of flops.

## Result

There is a first Schoen flop–small successor $Y$ with

\[
(h^{1,1},h^{2,1})(Y)=(3,56)
\]

for which no nonzero class $D\in H^2(Y,\mathbf C)$ satisfies $D^2=0$. Consequently no member of its smooth deformation class admits a surjective morphism to a curve. In particular, the class has no actual K3 or abelian-surface fibration.

This does not mean that $Y$ is not fibered. By [schoen-block-product-bridge.md](schoen-block-product-bridge.md), it has two actual genus-one fibrations over $\mathbf P^2$, and a further small transition to the bicubic family with Hodge pair $(2,83)$. The statement illustrates why genus-one fibrations, surface fibrations over a curve, and rational fibrations on other minimal models must be distinguished.

## Divisor space

Let $R_1,R_2$ be the rational elliptic surfaces defining a general original Schoen threefold $X$. Choose nine mutually disjoint sections on each, and blow them down to obtain a cubic-pencil presentation. Write

\[
\operatorname{Pic}(R_i)=\mathbf ZH_i\oplus\bigoplus_{j=1}^9\mathbf ZE_{i,j},
\qquad
F_i=3H_i-\sum_{j=1}^9E_{i,j}.
\tag{1}
\]

Here $H_i^2=1$, $E_{i,j}^2=-1$, and the other pairings among these basis elements vanish. The divisor space of $X$ is

\[
H^2(X,\mathbf Q)
\simeq
\frac{\operatorname{Pic}(R_1)_{\mathbf Q}\oplus\operatorname{Pic}(R_2)_{\mathbf Q}}
{\langle(F_1,-F_2)\rangle}.
\tag{2}
\]

Partition both sets of nine sections into sets of sizes two and seven. In the realizable block chamber, flop the fourteen section-pair curves in the $2\times7$ upper-right rectangle, then contract the two diagonal blocks of sizes $2\times2$ and $7\times7$. The latter contraction has

\[
N=2^2+7^2=53,\qquad
r=(2+2-1)+(7+7-1)=16.
\tag{3}
\]

Both blocks are smoothable, and the conifold formula gives the claimed Hodge pair.

Every divisor annihilating the contracted diagonal curves has a representative

\[
D_1=xH_1-t\sum_{j=3}^9E_{1,j},
\qquad
D_2=yH_2+t\sum_{j=3}^9E_{2,j}.
\tag{4}
\]

Indeed, a diagonal rectangular block imposes constant section degrees on its rows and the opposite constant on its columns. The relation $(F_1,-F_2)$ sets the first block's constant to zero, leaving precisely $x,y,t$.

For a nodal small transition, the image of $H^2(Y,\mathbf Q)$ in the small resolution's $H^2$ is the annihilator of the exceptional curves. One can obtain this directly by replacing each node link $S^2\times S^3$ by the resolution or smoothing neighborhood: a degree-two class extends across the smoothing exactly when its degree on the exceptional $S^2$ vanishes. The corresponding classes descend rationally to the nodal space, and their cubic intersections agree on the small resolution and smoothing. Thus (4) computes the entire cubic form of $Y$.

## Cubic form

Before the flop, the fiber-product intersection formula gives

\[
D^3=3D_1^2(D_2\cdot F_2)+3(D_1\cdot F_1)D_2^2.
\tag{5}
\]

For (4), the four surface pairings are

\[
D_1^2=x^2-7t^2,\quad D_1\cdot F_1=3x-7t,
\qquad
D_2^2=y^2-7t^2,\quad D_2\cdot F_2=3y+7t.
\]

Each of the fourteen flopped curves has divisor degree $-t$. The ordinary-flop formula is $(D')^3=D^3-\sum_C(D\cdot C)^3$; see [Wilson, *Flops, Type III contractions and Gromov–Witten invariants on Calabi–Yau threefolds*, §2, p. 3](https://arxiv.org/pdf/alg-geom/9707008). Consequently the cubic on the smoothing is

\[
\boxed{
\Phi(x,y,t)=9x^2y+9xy^2+21(x^2-y^2)t-63(x+y)t^2+14t^3.
}
\tag{6}
\]

The last term is essential: applying the original Schoen cubic to the smoothing without first applying the flop correction gives the wrong obstruction.

## Absence of a square-zero class

Poincaré duality identifies $D^2=0$ with the vanishing of the three partial derivatives of $\Phi$. They are

\[
\begin{aligned}
\Phi_x&=18xy+9y^2+42xt-63t^2,\\
\Phi_y&=9x^2+18xy-42yt-63t^2,\\
\Phi_t&=21(x^2-y^2)-126(x+y)t+42t^2.
\end{aligned}
\tag{7}
\]

If $t=0$, the first two equations force $x=y=0$. Otherwise set $s=x+y$ and $d=x-y$. Subtracting the first two equations gives

\[
s(42t-9d)=0.
\]

The case $s=0$ is impossible because then $\Phi_t=42t^2$. Thus $d=14t/3$. Substitution in $\Phi_t=0$ gives $s=3t/2$. At these forced values,

\[
\Phi_x+\Phi_y=\frac{19}{8}t^2\ne0,
\]

again a contradiction. The cubic hypersurface in $\mathbf P(H^2(Y,\mathbf C))$ is therefore nonsingular, equivalently there is no nonzero square-zero class.

A surjective morphism $Y\to C$ to a projective curve pulls back a positive-degree divisor to a nonzero class whose square is zero. The calculation excludes such a morphism. The same conclusion holds throughout the smooth deformation class, since the cup-product ring is locally constant in a smooth proper family and the property of possessing a nonzero square-zero class is invariant under a change of marking.

## A distinct class with the same Hodge pair

There is a natural complete intersection with the same Hodge pair,

\[
C=
\left[\begin{array}{c|cccc}
\mathbf P^1&1&1&0&0\\
\mathbf P^2&0&1&1&1\\
\mathbf P^4&1&2&1&1
\end{array}\right].
\tag{8}
\]

Projection to $\mathbf P^1$ has K3 general fiber: after cutting by the first column, the fiber is the complete intersection of degrees $(1,2),(1,1),(1,1)$ in $\mathbf P^2\times\mathbf P^3$. These are ample divisors whose sum is anticanonical, so adjunction and Lefschetz give a K3 surface. The pullback $A$ of the hyperplane class of $\mathbf P^1$ is consequently nonzero with $A^2=0$.

For a direct Picard calculation, first intersect the last two columns to obtain the smooth fourfold

\[
V\subset\mathbf P^2\times\mathbf P^4,
\qquad [V]=(U+V_4)^2.
\]

Iterated Lefschetz gives $\operatorname{Pic}(V)=\mathbf ZU\oplus\mathbf ZV_4$. The first equation of (8) is $s\ell_0+t\ell_1=0$ for two general linear forms on $\mathbf P^4$. Its zero locus over $V$ is the blowup of $V$ along $\{\ell_0=\ell_1=0\}\cap V$. This center is smooth and connected: it is a general intersection of two ample $(1,1)$ divisors in $\mathbf P^2\times\mathbf P^2$. Thus the blowup has Picard rank three. The remaining equation of degree $(1,1,2)$ is the restriction of an ample divisor on the ambient product, so Lefschetz on the smooth blowup fourfold gives $h^{1,1}(C)=3$.

The two first columns split the $(1,3)$ column of the complete intersection with Hodge pair $(2,68)$ in [genus-one-small-transition.md](genus-one-small-transition.md). Eliminating $\mathbf P^1$ gives a determinant; its nodes occur at the common zeros of two sections of degree $(0,1)$ and two of degree $(1,2)$ on the fourfold $V$. Their number is

\[
[U^2V_4^4]\,(U+V_4)^2V_4^2(U+2V_4)^2=13.
\tag{9}
\]

General sections give transverse ordinary nodes, as in the local determinant calculation for the split quintic. Their projective small resolution is (8), and the relative numerical rank is $3-2=1$. Hence

\[
(h^{1,1},h^{2,1})(C)=(3,56),
\qquad
C\ \longrightarrow\ (2,68)\ \longrightarrow\ (1,101)
\tag{10}
\]

is a pair of projective small transitions, with 13 and 34 nodes respectively.

Despite the equal Hodge pair, $C$ and the two-block smoothing $Y$ are not smoothly deformation equivalent: $C$ has a nonzero square-zero class and $Y$ does not. In particular, (10) cannot be imported into the Schoen closure by identifying these two $(3,56)$ families from their Hodge numbers. Whether some projective flop sequence or a different reachable class links them is not settled by this computation.

## Scope of the obstruction

This rules out identification of the deformation class with any Calabi–Yau family carrying an actual fibration to a curve. In particular, a presentation having a genuine $\mathbf P^1$ factor as a fibration base cannot be inferred from equality of Hodge numbers.

The conclusion does not persist automatically through flops: equation (6) already records a nonzero change of the cubic under a flop. Therefore this calculation excludes a deformation identification, not a birational identification or a path through other minimal models. It also gives no obstruction to the two genus-one fibrations over surfaces in the product presentation. Their pullback divisors have cube zero and nonzero square, exactly as required.
