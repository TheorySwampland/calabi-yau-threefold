# An elliptic-quartic obstruction in point blowups

## Result and scope

Let

\[
\beta:M=\operatorname{Bl}_{P_1,\ldots,P_N}\mathbf P^4
\longrightarrow\mathbf P^4
\]

be the blowup at finitely many distinct points. Let \(Y\in|-K_M|\) be integral, and assume that its entire singular locus \(C\) has the exact nodal A1 crossing geometry of the [intrinsic calculation](nodal-a1-curve-intrinsic-cost.md): transverse A1 along the smooth stratum, equation \(xy=z^2w^2\) at every node, and no other singular piece.

Suppose \(C\) is an elliptic-normalization tree: it has one smooth elliptic component \(E\), all other components are rational, and its dual graph is a tree. Assume that \(\beta(E)=E_0\) is a smooth elliptic curve of degree at most four, and that \(E\) is its strict transform.

Then

\[
\boxed{\operatorname{val}(E)\ne1.}
\tag{1}
\]

In particular, this compact ambient cannot realize an exact one-tail neutral transition with such an elliptic image. The exclusion also applies when a longer rational tree is attached to \(E\) at just one point.

There is a sharper statement for any positive valence \(k=\operatorname{val}(E)\):

\[
\boxed{
\begin{array}{c|c}
\deg E_0 & \text{remaining possible }k\\
\hline
3 & 3,\ 6\\
4 & 4,\ 7,\ 10
\end{array}}
\tag{2}
\]

These are necessary possibilities, not existence assertions.

This is a genuinely non-nef ambient class: once at least two points are blown up, the strict transform of the line through two of them has negative anticanonical degree. The proof goes beyond the preceding degree budget. In the only low-degree candidate for \(k=1\), six required triple points force the downstairs quintic to contain an entire hyperplane and hence to be reducible.

The result is new and pending separate independent review. It does not cover higher-degree elliptic images, singular images that become smooth after blowing up, or positive-dimensional and infinitely near blowup centers. No neutral example or higher-order Kuranishi equation is obtained.

## The anticanonical degree and the downstairs equation

Write \(H=\beta^*\mathcal O_{\mathbf P^4}(1)\), and let \(D_i\) be the exceptional divisor over \(P_i\). The canonical blowup formula gives

\[
-K_M=5H-3\sum_{i=1}^N D_i.
\tag{3}
\]

An integral member \(Y\) is not an exceptional divisor, since its class has positive \(H\)-coefficient. Its image is therefore an integral quintic hypersurface

\[
Y_0=\{F=0\}\subset\mathbf P^4,
\]

and \(Y\) is its strict transform. Comparing divisor classes in (3) shows

\[
\operatorname{mult}_{P_i}(F)=3
\qquad\text{for every center }P_i.
\tag{4}
\]

For the argument below, multiplicity at least three would already suffice. No ordinary-triple-point analytic model is assumed.

Let \(e=\deg E_0\), and let \(n\) be the number of centers lying on \(E_0\). Since \(E_0\) is smooth, its strict transform is isomorphic to it and intersects each corresponding exceptional divisor with degree one. Thus

\[
(-K_M)\cdot E=5e-3n.
\tag{5}
\]

The established [normal-Hessian identity](neutral-crossing-ambient-normal-obstruction.md) is

\[
(-K_M)|_C\simeq\omega_C^{\otimes2}.
\]

On the elliptic component, it yields

\[
\boxed{5e-3n=2k.}
\tag{6}
\]

A smooth elliptic curve of degree at most four has degree three or four. This also follows from Riemann–Roch on the elliptic curve: the embedding line bundle has \(h^0=e\), and degree at most two cannot embed a smooth genus-one curve.

If \(e=3\) and \(k=1\), (6) becomes \(15-3n=2\), which is impossible. More generally, positive integral \(k\) and nonnegative integral \(n\) give exactly \(k=3\) or \(6\).

If \(e=4\) and \(k=1\), (6) forces

\[
n=6.
\tag{7}
\]

The rest of the proof excludes this numerically consistent case by the global quintic equation.

## The spanning hyperplane of an elliptic quartic

A smooth elliptic quartic \(E_0\subset\mathbf P^4\) spans a hyperplane

\[
A\simeq\mathbf P^3.
\]

Indeed, Riemann–Roch gives \(h^0(E_0,\mathcal O_{E_0}(1))=4\), so the span has dimension at most three. It cannot be a plane: a smooth plane quartic has genus three. Nor can it lie in a line.

Inside \(A\), the curve is a complete intersection of two quadrics:

\[
I_{E_0/A}=(Q_1,Q_2).
\tag{8}
\]

For completeness, \(h^0(\mathcal O_A(2))=10\), whereas \(h^0(\mathcal O_{E_0}(2))=8\), so there are at least two independent quadrics containing \(E_0\). They have no common surface component: a shared plane would force the irreducible curve into a plane, and a shared irreducible quadric would make the two quadrics proportional. Their intersection has degree four and contains \(E_0\), so it is exactly \(E_0\).

Let

\[
G=F|_A\in H^0(A,\mathcal O_A(5)).
\]

The map \(\beta\) is an isomorphism away from the finitely many centers. Since \(Y\) is singular along \(E\), the quintic \(Y_0\) is singular along \(E_0\) away from those points. Its derivatives vanish along the whole of \(E_0\) by closure. Hence

\[
G\in H^0(A,I_{E_0/A}^2(5)).
\tag{9}
\]

Here the ordinary square is the ideal of the first infinitesimal neighborhood of the smooth complete intersection.

The square of the ideal in (8) has the resolution

\[
0\longrightarrow\mathcal O_A(-6)^{\oplus2}
\longrightarrow\mathcal O_A(-4)^{\oplus3}
\longrightarrow I_{E_0/A}^2
\longrightarrow0.
\tag{10}
\]

The three generators are \(Q_1^2,Q_1Q_2,Q_2^2\), with their two degree-six relations. Twisting by five and using \(H^1(A,\mathcal O_A(-1))=0\), equation (9) becomes

\[
\boxed{
G=L_1Q_1^2+L_2Q_1Q_2+L_3Q_2^2,
}
\tag{11}
\]

where each \(L_i\) is a linear form on \(A\).

## Six triple points force a hyperplane component

At every center \(P_j\in E_0\), equation (4) gives \(\operatorname{mult}_{P_j}(G)\ge3\). The two quadrics are local normal coordinates for \(E_0\subset A\), so the quadratic-normal part of (11) at that point is

\[
L_1(P_j)Q_1^2+L_2(P_j)Q_1Q_2+L_3(P_j)Q_2^2.
\]

Its vanishing is equivalent to

\[
L_1(P_j)=L_2(P_j)=L_3(P_j)=0.
\tag{12}
\]

There are six distinct such points by (7). Each restriction

\[
L_i|_{E_0}\in H^0(E_0,\mathcal O_{E_0}(1))
\]

is a section of a line bundle of degree four. A nonzero section cannot vanish at six distinct points. Thus all three restrictions vanish identically.

Because \(E_0\) spans \(A\), a linear form vanishing on \(E_0\) is zero on all of \(A\). Therefore \(L_1=L_2=L_3=0\), and (11) gives

\[
F|_A=0.
\]

The equation \(F\) is divisible by the linear equation of \(A\). Its residual factor has degree four, so \(Y_0\) is reducible or nonreduced. This contradicts the integrality of \(Y_0\), and proves (1).

The argument actually needs only five distinct triple points on the elliptic quartic. The single-attachment degree condition requires six, so it exceeds that obstruction threshold.

For \(e=4\), equation (6) gives

\[
(k,n)=(1,6),(4,4),(7,2),(10,0).
\]

The first pair has just been excluded, leaving the second row of (2).

## Why the smallest numerical construction fails

A natural first candidate in this ambient is an elliptic quartic joined to a rational conic. The desired one-tail component degrees are

\[
(-K_M)\cdot E=2,\qquad (-K_M)\cdot R=-2.
\]

For smooth images meeting the point centers transversely, the corresponding degree equations ask for six centers on the elliptic quartic and four on the conic. Sharing centers can reduce the total number of points blown up.

That numerical balance does not produce a target. The six centers on the elliptic quartic already force the quintic's hyperplane factor, independently of the conic, shared centers, or any proposed smoothing. Thus every such attempt fails before the crepant-resolution and global-smoothing questions arise.

The downstairs quintic is allowed to have a nonisolated singular locus in this discussion. Bounds or deformation formulas for quintics with only isolated ordinary triple points would not apply automatically, and none are used.

## Remaining limitation

For an exact crossed transition in this point-blowup ambient, zero gain still requires the elliptic-tree configuration by the accepted period theorem. This note excludes its single-attachment case when the elliptic image is smooth of degree at most four, and forces the larger root valences in (2) for any remaining such low-degree tree.

The proof does not show that the remaining valences can be realized, nor that they admit smoothings. It gives no restriction of this strength when the elliptic image has degree at least five or is singular downstairs. Those cases, other blowup centers, and universal higher-order obstruction theory remain unresolved.

Investigation was stopped at the requested batch boundary after this proof was recorded. Only the approved own-unit crossing inputs and the self-contained projective calculation above are used; no excluded branch finding, other research unit, or partner artifact is incorporated.
