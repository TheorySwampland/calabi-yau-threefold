# Tangent cubic obstruction to rational selection

Date: 2026-10-23. Status: exact algebraic obstruction, not a Calabi–Yau counterexample. The geometric tangent-envelope branch remains open.

Subsequent update: [an actual tangent envelope](general-tangent-envelope-geometry.md) realizes a norm cubic and a single irrational pseudoeffective ray inside the minimal rational envelope of a numerical-dimension-two Chern-null class on a smooth strict Calabi–Yau threefold. The global Chern-null face still has rational big classes. The [square-zero companion](general-square-zero-envelope-selection.md) gives the analogous obstruction in numerical dimension one.

## Setting

Let \(\alpha\ne0\) be a real nef Chern-zero class of numerical dimension two, and let \(W\) be its minimal rational linear envelope. The tangent case left in [the null-face analysis](general-null-face-realization.md) is

\[
\alpha^2W=0.
\tag{1}
\]

The rational intersection cubic \(f(w)=w^3\) restricted to \(W\) is singular at \(\alpha\). Its Hessian is six times the form \(q_\alpha(u,v)=\alpha uv\), whose restriction to \(W\) is negative semidefinite. These algebraic properties do not imply that \(f|_W\) vanishes identically or has a nonzero rational zero. A rank-three norm form gives a sharp explicit obstruction.

## Rank-three norm example

Put \(\theta=\sqrt[3]{2}\), and consider

\[
F(x,y,z)=x^3+2y^3+4z^3-6xyz,
\qquad
a=(\theta^2,\theta,1).
\tag{2}
\]

The coordinates of \(a\) are linearly independent over \(\mathbb Q\), so its minimal rational envelope is all of \(\mathbb R^3\). Direct calculation gives \(F(a)=0\) and \(\nabla F(a)=0\), while

\[
\frac{1}{6}\operatorname{Hess}F(a)
=
\begin{pmatrix}
\theta^2&-1&-\theta\\
-1&2\theta&-\theta^2\\
-\theta&-\theta^2&4
\end{pmatrix}
=B.
\tag{3}
\]

The diagonal entries are positive, its three principal minors of order two are \(3\), \(3\theta^2\), and \(6\theta\), and its determinant is zero. Moreover, \(Ba=0\). Hence \(B\) is positive semidefinite of rank two with radical exactly \(\mathbb Ra\). The rational cubic \(f=-F\) therefore has every required tangent property, including a Hessian that is negative definite modulo the irrational ray.

There is nevertheless no nonzero rational zero of \(F\). Indeed,

\[
F(x,y,z)
=N_{\mathbb Q(\theta)/\mathbb Q}
\bigl(x+\theta y+\theta^2z\bigr).
\tag{4}
\]

For rational \(x,y,z\), the field element inside the norm is nonzero unless all three coordinates vanish. Its norm is then nonzero.

Over \(\mathbb R\), the factorization is

\[
F=(x+\theta y+\theta^2z)
\left[
\left(x-\frac{\theta y+\theta^2z}{2}\right)^2
+\frac34(\theta y-\theta^2z)^2
\right].
\tag{5}
\]

The quadratic factor vanishes precisely on \(\mathbb Ra\), and the linear factor takes the positive value \(3\theta^2\) at \(a\). Thus \([a]\) is an isolated real point of the projective cubic. The other two projective singular points are nonreal conjugates. An argument using the line joining two real singular points does not apply, and uniqueness of the real singular point does not make it rational.

## Ambient Hodge signature

The example also extends to a rational cubic with the relevant pointwise ambient Hodge-index data. On \(V=\mathbb R\oplus\mathbb R^3\), set

\[
G(s,x)=3s\lVert x\rVert^2-F(x),
\qquad
\widetilde a=(0,a),\qquad e_0=(1,0).
\tag{6}
\]

Write \(T\) for the symmetric trilinear polarization of \(G\), so that \(G(v)=T(v,v,v)\), and put \(q_v=T(v,-,-)\). The minimal rational envelope of \(\widetilde a\) is \(W=\{s=0\}\). Moreover,

\[
G(\widetilde a)=0,
\qquad
T(\widetilde a,\widetilde a,W)=0,
\qquad
T(\widetilde a,\widetilde a,e_0)=\lVert a\rVert^2>0,
\qquad
q_{\widetilde a}
=\begin{pmatrix}0&a^{\mathsf T}\\a&-B\end{pmatrix}.
\tag{7}
\]

In the Euclidean decomposition \(\mathbb R^3=\mathbb Ra\oplus a^\perp\), the form \(q_{\widetilde a}\) is negative definite on \(a^\perp\). Its restriction to \(\operatorname{span}(e_0,\widetilde a)\) has zero diagonal entries and the nonzero off-diagonal entry \(\lVert a\rVert^2\), so it has signature \((1,1)\). These two summands are orthogonal. Consequently \(q_{\widetilde a}\) is nondegenerate of signature \((1,3)\).

For sufficiently small \(\epsilon>0\), put \(b_\epsilon=\widetilde a+\epsilon e_0\). Then \(G(b_\epsilon)=3\epsilon\lVert a\rVert^2>0\), and \(q_{b_\epsilon}\) still has signature \((1,3)\) by openness of the nondegenerate signature condition. Also \(T(\widetilde a,\widetilde a,b_\epsilon)>0\) and \(T(\widetilde a,b_\epsilon,b_\epsilon)>0\). A rational vector \(H\) sufficiently close to \(b_\epsilon\) therefore satisfies

\[
G(H)>0,\qquad
\operatorname{signature}(q_H)=(1,3),\qquad
T(\widetilde a,\widetilde a,H)>0,\qquad
T(\widetilde a,H,H)>0.
\tag{8}
\]

Thus adding these pointwise ambient signature and positivity conditions does not remove the example. This construction supplies no ample, nef, or effective cone, and does not realize the cubic on a Calabi–Yau threefold.

## Rank-two boundary

There is a genuine lower-rank distinction. If \(\dim W=2\), the ray of \(\alpha\) is irrational, and a rational binary cubic \(f\) is singular at \(\alpha\), then \(f\equiv0\).

To prove this, choose rational coordinates with \(\alpha_2\ne0\), set \(t=\alpha_1/\alpha_2\), and write \(p(T)=f(T,1)\). The number \(t\) is irrational and satisfies \(p(t)=p'(t)=0\). If \(p\ne0\), then \(t\) is algebraic and its irreducible polynomial over \(\mathbb Q\), of degree at least two, occurs with multiplicity at least two in \(p\). This contradicts \(\deg p\le3\). Therefore \(p=0\), and homogeneity gives \(f=0\).

In the geometric setting, polarization then gives \(q_\alpha|_{W\times W}=0\). On the full numerical divisor space, \(q_\alpha\) has one positive direction: this follows by taking limits of ample Hodge-index forms, while the plane spanned by \(\alpha\) and an ample class is indefinite because \(\alpha^3=0\) and \(\alpha^2H>0\). Modulo its radical \(R=\operatorname{rad}q_\alpha\), the form is Lorentzian. A totally isotropic subspace of a nondegenerate Lorentzian space has dimension at most one. Since \(\alpha\notin R\), it follows that

\[
W\subset\mathbb R\alpha+R,
\qquad
\dim(W\cap R)=1.
\tag{9}
\]

In particular, an irrational rank-two tangent envelope is impossible when \(q_\alpha\) is nondegenerate on the full numerical divisor space. When its radical is nonzero, (9) is a necessary kernel condition; it does not itself select a rational nef class.

## Geometric scope

The norm example is not claimed to be an intersection cubic of a Calabi–Yau threefold, and no nef or effective cone is constructed. It rules out a deduction based only on a rational restricted cubic, minimality of the rational envelope, singularity at the real class, and the semidefinite Hessian, even when supplemented by the ambient pointwise Hodge data in (7)–(8). The next step in the tangent branch must use additional geometry, such as actual effectivity inside \(W\), a contraction, or further restrictions on Calabi–Yau intersection cubics.

The identities in (2)–(3), the kernel vector, and the principal minors were checked symbolically modulo \(\theta^3-2\). The proof above is exact and does not depend on numerical eigenvalue calculations.

Continuation on 2026-10-27: [arithmetic selection on the full cubic](general-arithmetic-null-cone-selection.md) proves nonconicality on all of N¹(X) by Hodge index and rational density on the smooth real cubic when ρ≥19. This does not contradict a norm obstruction on the smaller tangent envelope. A finite local arrangement of actual big nef walls supplies a feasible rational nef null point; in the nonfibered high-rank residual, every nonbig nef ray must instead accumulate infinitely many actual small or positive-Chern type-III walls.
