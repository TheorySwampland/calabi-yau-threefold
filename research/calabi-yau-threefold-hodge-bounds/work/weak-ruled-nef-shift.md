# A nef shift along a smooth ruled weak divisor

## Result

In the remaining strong–weak configuration, suppose the irrational ruled weak surface is itself smooth and geometrically ruled. Its positive restricted normal class then produces a rational nef divisor of numerical dimension two on the ambient threefold. Under the residual hypothesis \(n(N)=3\), this new divisor cannot be semiample. The semiampleness-or-Euler-sign theorem in [the exceptional-surface note](exceptional-surface.md) therefore gives

\[
2\leq h^{2,1}(X)\leq h^{1,1}(X),
\qquad e(X)\geq0.
\tag{1}
\]

Thus a negative-Euler residual example cannot have a smooth geometrically ruled weak divisor. This is a global projective consequence; it does not assert that the local infinite Bott character vanishes.

The numerical construction and its proof are given below, pending independent review. The surface hypotheses are essential to this batch: an arbitrary resolution of a nonnormal or nonminimal weak surface does not automatically satisfy the required normal-class proportionality.

## Numerical criterion

Let \(X\) be a smooth projective threefold, and let \(N\) be a rational nef divisor with \(\nu(N)=1\). Let \(B\subset X\) be a prime divisor, and let

\[
g:T\longrightarrow B\hookrightarrow X
\]

be a resolution of its normalization. Write

\[
L=g^*N,\qquad M=g^*B.
\]

Suppose \(L\not\equiv0\) and

\[
M\equiv-\lambda L
\quad\text{on }T,
\qquad \lambda\in\mathbf Q_{>0}.
\tag{2}
\]

Then

\[
D=N+\lambda^{-1}B
\tag{3}
\]

is nef and satisfies

\[
\boxed{\nu(D)=2,\qquad N\cdot D^2=0,\qquad g^*D\equiv0.}
\tag{4}
\]

No foliation or canonical-bundle hypothesis is required for this numerical criterion.

To prove nefness, let \(R\subset X\) be an irreducible curve. If \(R\not\subset B\), the effective Cartier divisor \(B\) has \(B\cdot R\geq0\), so \(D\cdot R\geq0\). If \(R\subset B\), some curve in \(T\) maps onto \(R\); equation (2) makes the pullback of \(D\) numerically trivial on that curve. Thus \(D\cdot R=0\).

Since \(N^2\equiv0\), projection formula gives

\[
L^2=N^2\cdot B=0,
\qquad
N\cdot B^2=L\cdot M=0,
\qquad
B^3=M^2=0.
\tag{5}
\]

Let \(H\) be an ample divisor on \(X\), and set

\[
\mu=N\cdot B\cdot H=L\cdot g^*H.
\]

Here \(\mu>0\). Indeed, \(g^*H\) is nef and big on \(T\). If its intersection with the nonzero nef class \(L\) vanished, the surface Hodge index theorem would give \(L^2<0\), contrary to (5).

Again by projection formula,

\[
B^2\cdot H=M\cdot g^*H=-\lambda\mu.
\]

Consequently

\[
\begin{aligned}
D^2\cdot H
&=2\lambda^{-1}\mu+\lambda^{-2}B^2\cdot H
=\lambda^{-1}\mu>0,\\
D^3&=0,\\
N\cdot D^2&=0.
\end{aligned}
\tag{6}
\]

Together with nefness, these identities prove (4).

## Covering curve consequence

Suppose now that \(K_X\simeq\mathcal O_X\). If the divisor \(D\) in (3) is semiample, its connected-fiber morphism has a surface as base because \(\nu(D)=2\). A smooth general fiber \(F\) is a genus-one curve: its normal bundle is trivial and adjunction gives \(K_F\simeq\mathcal O_F\).

The numerical class of \(D^2\) is a positive rational multiple of the class of a general fiber. Equation (4) therefore gives

\[
N\cdot F=0.
\tag{7}
\]

These curves cover \(X\). Hence \(n(N)\leq2\). In particular, when \(n(N)=3\), the constructed divisor \(D\) is not semiample.

Assume in addition that \(X\) is simply connected, as in the residual Calabi–Yau setting. The already established [exceptional-surface alternative](exceptional-surface.md) applies to the rational nef divisor \(D\) of numerical dimension two. Since its semiample alternative is excluded by (7), it gives (1).

This uses the modern Liu–Svaldi theorem together with the generic-deformation argument recorded in that note. It does not use the stronger nonrational-orthogonal-surface claim in Wilson's older paper; the ordinary/reflexive differential issue in that older proof remains separate.

## Smooth geometrically ruled application

Retain the residual configuration of [the normalized closed-form note](kupka-normalized-closed-form.md): the strong surface has rational normalization and elliptic monodromy of order \(3,4,6\), while the algebraic weak surface \(B\) is distinct and has irrational ruled normalization. The [weak-pencil theorem](zero-residue-weak-pencil.md) supplies its distinguished smooth elliptic curve \(C\), a genus-one pencil, and a positive restricted normal class.

For this application, impose the additional hypothesis that \(B\) itself is smooth and geometrically ruled over an elliptic curve:

\[
\pi:B\longrightarrow E.
\tag{8}
\]

The distinguished curve is an étale multisection of degree

\[
d=C\cdot\ell>0
\]

for a ruling fiber \(\ell\), and

\[
C^2=K_B\cdot C=0.
\tag{9}
\]

The established weak-pencil calculation gives

\[
N|_B\equiv aC,\qquad a\in\mathbf Q_{>0}.
\tag{10}
\]

A geometrically ruled surface over an elliptic curve has \(\rho(B)=2\) and \(K_B^2=0\). Since \(C\) is nonzero and isotropic, its orthogonal line in \(N^1(B)_{\mathbf R}\) is its own span. Equation (9), followed by intersection with \(\ell\), therefore gives

\[
K_B\equiv-\frac{2}{d}C.
\tag{11}
\]

Ambient adjunction gives \(B|_B\simeq K_B\). Equations (10)–(11) verify the numerical criterion with

\[
\lambda=\frac{2}{ad},
\qquad
\boxed{D=N+\frac{ad}{2}B.}
\tag{12}
\]

In particular,

\[
D|_B\equiv0,\qquad
D^2\cdot H=\frac{a^2d}{2}\,C\cdot H|_B>0,
\qquad
D^3=N\cdot D^2=0.
\tag{13}
\]

Thus (1) follows whenever \(n(N)=3\). The argument permits every distinguished torsion order and every étale multisection degree. It uses neither finiteness of the weak Bott character nor a global extension of the local closed meromorphic form.

## Boundary of the application

The general criterion applies beyond a smooth ruled divisor whenever the actual classes on its normalization resolution satisfy (2). The established weak-surface data alone do not yet imply this:

\[
M=K_T+\Gamma,\qquad
L=K_T+(k+1)C+E\equiv aC.
\tag{14}
\]

Although the conductor and cofactor boundaries are vertical for the weak genus-one pencil, an individual vertical divisor need not be numerically proportional to a full fiber. Components of reducible fibers carry negative intersection matrices. Consequently neither the conductor term \(\Gamma\) nor the exceptional contribution to \(K_T\) can be discarded in (14).

Even if \(B\) is smooth but nonminimal, a ruling \((-1)\)-curve \(R\) disjoint from \(C\) satisfies

\[
N\cdot R=0,\qquad B\cdot R=K_B\cdot R=-1.
\]

Thus \(N+tB\) fails to be nef for every \(t>0\) on that model. In a smooth ambient Calabi–Yau threefold its normal sequence gives \(N_{R/X}\simeq\mathcal O_{\mathbf P^1}(-1)^{\oplus2}\), but this local normal calculation alone does not provide a sequence of projective flops achieving (2). Such a birational reduction requires its own global argument.

Accordingly, the new conclusion removes the smooth geometrically ruled weak-divisor subcase from the negative-Euler residual problem. Nonnormal weak surfaces and nonminimal models without an established reduction remain outside this application.
