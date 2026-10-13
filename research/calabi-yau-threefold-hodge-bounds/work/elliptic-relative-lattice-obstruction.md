# Relative intersection obstruction for two elliptic threefolds

Research date: 2026-10-14. This is a new calculation for the two Hodge pair $(3,56)$ families in [block-cubic-fibration-obstruction.md](block-cubic-fibration-obstruction.md). The deduction is pending independent review. It concerns birational maps identifying specified projections to $\mathbf P^2$, up to an automorphism of that base; it does not exclude other birational identifications.

## Result

Let $Y$ be the canonical Schoen two-block successor with block dimensions $(2,2)+(7,7)$, and let

\[
C=\left[\begin{array}{c|cccc}
\mathbf P^1&1&1&0&0\\
\mathbf P^2&0&1&1&1\\
\mathbf P^4&1&2&1&1
\end{array}\right].
\]

Neither of the two product-model projections $Y\to\mathbf P^2$ can be birationally identified with the displayed projection $C\to\mathbf P^2$, even after arbitrary flops over the base. Their one-dimensional relative quadratic spaces are respectively

\[
\langle-42\rangle\qquad\text{and}\qquad\langle-32\rangle.
\tag{1}
\]

Their ratio $42/32=21/16$ is not a rational square, so they are not isometric over $\mathbf Q$. This proof does not require a Mordell–Weil rank calculation or a claim that all codimension-one fibers are irreducible.

Both specified genus-one fibrations nevertheless have rational sections. Their multisection index is one, so index does not distinguish them.

## Relative quadratic space

Let $f:V\to\mathbf P^2$ be one of these morphisms, and put $F=f^*\mathcal O_{\mathbf P^2}(1)$. On $N^1(V)_{\mathbf Q}$ define

\[
d_F(D)=F^2D,
\qquad
L_F=\ker(d_F)/\mathbf QF,
\qquad
q_F([D])=FD^2.
\tag{2}
\]

Here $F^3=0$, and adding $aF$ to a class in $\ker(d_F)$ does not change its square pairing with $F$. Thus $q_F$ is well-defined. In our rank-three cases, $d_F$ is nonzero and $L_F$ has dimension one.

A birational map of the two smooth Calabi–Yau threefolds over the same base factors into flops over that base; see [Kawamata, *Flops connect minimal models*, Theorem 1](https://www.kurims.kyoto-u.ac.jp/~prims/pdf/44-2/44-2-16.pdf). These maps identify rational divisor spaces and the pullback class $F$. The polarized cubic flop formula has correction terms proportional to

\[
(F\cdot\eta)(D\cdot\eta)(D'\cdot\eta)
\]

for contracted curve classes $\eta$. Each is zero because every such curve maps to a point on the base. Consequently both $d_F$ and the pairing $FDD'$ are preserved. The cubic formula is recorded in [Wilson, *Flops, Type III contractions and Gromov–Witten invariants on Calabi–Yau threefolds*, §2](https://arxiv.org/pdf/alg-geom/9707008).

Equivalently, a general line in the base avoids the images of the finitely many flopping curves in a factorization, so its inverse-image surface and the restricted divisor pairings are unchanged. A projective automorphism of $\mathbf P^2$ preserves its hyperplane class and hence does not affect this invariant.

## Schoen successor

Use the rational divisor coordinates $(x,y,t)$ from the block cubic calculation:

\[
\Phi_Y=9x^2y+9xy^2+21(x^2-y^2)t-63(x+y)t^2+14t^3.
\tag{3}
\]

For the projection with base pullback $F=H_x$, differentiation gives

\[
F^2D=3y+7t,
\qquad
FD^2=6xy+3y^2+14xt-21t^2.
\tag{4}
\]

The factors in (4) matter: the coefficient of $x^2y$ in $\Phi_Y$ is three times $H_x^2H_y$.

On $\ker(d_F)$ write $y=7u$, $t=-3u$. The terms involving $x$ cancel, and

\[
FD^2=3(7u)^2-21(-3u)^2=-42u^2.
\tag{5}
\]

For the other projection, $F=H_y$, one has $F^2D=3x-7t$. Writing $x=7u$, $t=3u$ gives the same quadratic form.

The displayed integer coordinates give integral divisor classes on $Y$: their integral representatives on the flopped Schoen model annihilate every contracted node curve, descend across the nodes, and extend through the smoothing. The local conifold cohomology sequence identifies degree-two classes of the smoothing with this annihilator integrally. Thus $y=-2,t=1$ gives a degree-one line bundle on the first generic genus-one fiber, and $x=-2,t=-1$ does so for the second.

## Complete intersection

Write $A,U,V$ for the ambient hyperplane classes from $\mathbf P^1,\mathbf P^2,\mathbf P^4$. Its Chow class is

\[
[C]=(A+V)(A+U+2V)(U+V)^2.
\tag{6}
\]

Extracting the coefficient of $AU^2V^4$ in $(aA+bU+cV)^3[C]$ gives

\[
\Phi_C=6ab^2+30abc+12ac^2+9b^2c+21bc^2+5c^3.
\tag{7}
\]

For $F=U$ this yields

\[
F^2D=2a+3c,
\qquad
FD^2=4ab+10ac+6bc+7c^2.
\tag{8}
\]

Write $a=3u,c=-2u$ on the degree-zero kernel. The $b$ terms cancel and

\[
FD^2=10(3u)(-2u)+7(-2u)^2=-32u^2.
\tag{9}
\]

The generic fiber is the complete intersection of bidegrees $(1,1),(1,2)$ in $\mathbf P^1\times\mathbf P^2$, hence a smooth genus-one curve. The line bundle $V-A$ has degree $3-2=1$ on it. On a smooth genus-one curve over its function field, Riemann–Roch produces a rational point from a degree-one line bundle. The same observation applies to the degree-one classes on $Y$ above.

## Scope

Equations (5) and (9) obstruct a birational map commuting with either known projection of $Y$ and the displayed projection of $C$, allowing an automorphism of the base. They do not classify all genus-one fibrations on either threefold, and they do not address an identification involving a nonregular birational transformation of the base. In particular, a global birational obstruction or a bridge through other fibrations remains open.

The quadratic forms may be compared with Mordell–Weil height pairings after establishing the needed description of vertical divisors and section lattices. No such interpretation is used here.
