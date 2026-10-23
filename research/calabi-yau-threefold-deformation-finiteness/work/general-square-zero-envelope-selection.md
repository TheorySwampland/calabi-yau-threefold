# A square-zero envelope with no rational pseudoeffective class

Date: 2026-10-23. Status: actual Calabi–Yau example and a general geometric restriction, with complete arguments below; independent review remains pending. The unrestricted deformation-finiteness problem remains unresolved.

## Result

There is a smooth strict projective Calabi–Yau threefold \(X\) and a nonzero real nef class \(\alpha\) such that

\[
\alpha^2=0,\qquad c_2(X)\alpha=0,
\tag{1}
\]

whose minimal rational envelope \(W\) has dimension three and satisfies

\[
W\cap\overline{\operatorname{Eff}}(X)
=W\cap\operatorname{Nef}(X)
=\mathbb R_{\ge0}\alpha,
\qquad
W_{\mathbb Q}\cap\overline{\operatorname{Eff}}(X)=\{0\}.
\tag{2}
\]

The form \(q_\alpha(u,v)=\alpha uv\) on \(W\) is negative semidefinite of rank two, with radical \(\mathbb R\alpha\). Thus the nonpositive-quadratic square-zero branch left by [small-fixed-part selection](general-exceptional-chern-correction.md) occurs on an actual smooth threefold, and its effective-approximation hypothesis can fail as strongly as possible.

This disproves a universal assertion that rational nef selection can always remain inside the minimal rational envelope of the original real class. It does not disprove selection somewhere in the full Chern-zero face: this particular \(X\) has rational nef big Chern-zero classes, as well as rational fibration classes, outside \(W\). It is one already known quotient construction, not an unbounded family.

The last section proves a general explanation for the obstruction. If \(\alpha^2=0\) and \(q_\alpha|_W\) is nonpositive and nonzero, then every rational effective class in \(W\) lies in a proper rational subspace which does not contain \(\alpha\). In that branch, effective approximation inside \(W\) is impossible.

## Quotient construction and Chern pairing

Let \(\zeta=e^{2\pi i/3}\), let \(E=\mathbb C/(\mathbb Z+\mathbb Z\zeta)\), and set

\[
A=E^3,\qquad
\pi:A\longrightarrow Q=A/\langle\zeta I\rangle,
\qquad
p:X\longrightarrow Q.
\tag{3}
\]

Here \(p\) is the blowup of the twenty-seven singular points of type \(\tfrac13(1,1,1)\). This is the smooth projective crepant Calabi–Yau resolution recalled in [Oguiso–Truong, §1.3, pp. 364–365](https://www.ms.u-tokyo.ac.jp/journal/pdf/jms220112.pdf). The scalar action has no invariants on \(H^{0,1}(A)\) or \(H^{0,2}(A)\), and the quotient singularities are rational; hence \(H^1(X,\mathcal O_X)=H^2(X,\mathcal O_X)=0\). This is the same threefold used in [the earlier bounded-sequence example](general-null-effectivity.md#an-actual-bounded-sequence-with-a-noneffective-limit).

Under the product principal polarization, real symmetric rational matrices give rational divisor classes on \(A\); integral symmetric matrices give integral classes. The corresponding invariant real \((1,1)\)-form is semipositive exactly when the matrix is positive semidefinite. For divisors on an abelian variety, the pseudoeffective, nef, and semipositive cones agree; see [Debarre–Ein–Lazarsfeld–Voisin, introduction, p. 2](https://arxiv.org/pdf/1003.3183). In the usual product normalization, the cubic is \(D_M^3=6\det M\).

Scalar multiplication by \(\zeta\) fixes every divisor class. Finite quotient descent therefore identifies \(N^1(Q)_{\mathbb Q}\) with \(N^1(A)_{\mathbb Q}\) through \(\pi^*\); a suitable power of the norm of a line bundle supplies the descent. Real classes descend by linearity. Nefness is detected by the finite pullback \(\pi^*\), and is preserved by \(p^*\).

Every class pulled back from \(Q\) has zero Chern pairing on \(X\). To see this directly, take a general very ample Cartier surface \(S\subset Q\), avoiding the finite singular set. Its inverse image \(\widetilde S\subset A\) is smooth, and \(\widetilde S\to S\) is étale of degree three. Since \(c_2(A)=0\), adjunction on \(A\) and the covering degree give

\[
e(S)=\frac{e(\widetilde S)}3
=\frac{\widetilde S^3}{3}=S^3.
\tag{4}
\]

The surface \(p^{-1}S\) is isomorphic to \(S\). Adjunction on the smooth Calabi–Yau \(X\) consequently yields

\[
c_2(X)\,p^*[S]=e(S)-(p^*[S])^3=0.
\tag{5}
\]

Very ample rational classes span \(N^1(Q)_{\mathbb R}\), so (5) holds for every pulled-back class.

## Irrational rank-one class

Put \(\theta=\sqrt[3]{2}\), and define

\[
v=\begin{pmatrix}\theta^2\\\theta\\1\end{pmatrix},
\qquad
M(x,y,z)=
\begin{pmatrix}
2y&2x&z\\
2x&z&y\\
z&y&x
\end{pmatrix}.
\tag{6}
\]

The identity \(\theta^3=2\) gives

\[
M(1,\theta,\theta^2)=vv^{\mathsf T}.
\tag{7}
\]

Let \(\alpha_A\) be the class represented by this matrix, let \(\alpha_Q\) be its descent, and set \(\alpha=p^*\alpha_Q\). The rank-one semipositive form representing \(\alpha_A\) has square zero, so \(\alpha_A\) is nonzero nef of numerical dimension one.

The square-zero equality also holds on \(X\). Against a pulled-back divisor it follows by finite pullback to \(A\) and the projection formula. Against an exceptional divisor it follows because \(p^*\alpha_Q\) restricts numerically trivially to that divisor. Pullbacks from the \(\mathbb Q\)-factorial quotient and the exceptional divisors span \(N^1(X)_{\mathbb R}\). Thus \(\alpha^2=0\), while \(\alpha\ne0\) and nefness are preserved by pullback. Equation (5) gives \(c_2(X)\alpha=0\).

The matrices \(M(1,0,0)\), \(M(0,1,0)\), and \(M(0,0,1)\) are linearly independent rational classes. Because \(1,\theta,\theta^2\) are linearly independent over \(\mathbb Q\), their span is exactly the minimal rational envelope of (7). The rational pullback identifications preserve this minimality. We write \(W\) for the resulting three-dimensional subspace on \(X\).

## Intersection with the actual cone

A direct determinant calculation gives

\[
\det M(x,y,z)
=-4x^3-2y^3-z^3+6xyz.
\tag{8}
\]

Its real factorization is

\[
\det M
=-(z+\theta y+\theta^2x)
\left[
\left(z-\frac{\theta y+\theta^2x}{2}\right)^2
+\frac34(\theta y-\theta^2x)^2
\right].
\tag{9}
\]

If \(M\) is positive semidefinite, its diagonal entries give \(x,y,z\ge0\). For a nonzero such matrix the first factor in (9) is strictly positive. Positive semidefiniteness also requires \(\det M\ge0\), so the bracket must vanish. This is equivalent to

\[
z=\theta y=\theta^2x,
\qquad
(x,y,z)=x(1,\theta,\theta^2),
\qquad x\ge0.
\tag{10}
\]

Conversely (7) makes every matrix in (10) positive semidefinite. Therefore the pseudoeffective cone of \(A\) intersects this rational matrix subspace in precisely the single irrational ray of \(\alpha_A\).

This statement transfers to the full pseudoeffective cone on the resolution. If \(\gamma\in W\) is pseudoeffective on \(X\), birational pushforward gives a pseudoeffective class \(p_*\gamma\) on the \(\mathbb Q\)-factorial quotient, and finite pullback gives the corresponding pseudoeffective class \(\pi^*p_*\gamma\) on \(A\). The pushforward map here is the rational linear projection which discards exceptional divisor classes. The preceding calculation forces \(\gamma\in\mathbb R_{\ge0}\alpha\). Conversely that ray is nef on \(X\), hence pseudoeffective. This proves (2), including the assertion for rational classes.

In particular, there is no nonzero rational effective divisor class in \(W\). The cone \(\mathcal E_W\) of [the effective-approximation theorem](general-exceptional-chern-correction.md#effective-approximation-in-the-rational-envelope) is exactly \(\{0\}\), even though \(\alpha\) is nef.

## Nonpositive quadratic form and global endpoint

In the matrix coordinates, the restricted intersection cubic on \(X\) is \(2\det M\): the cubic on \(A\) is \(6\det M\), the finite quotient has degree three, and the resolution preserves products of pulled-back divisors. At \((1,\theta,\theta^2)\),

\[
\frac16\operatorname{Hess}(\det M)
=
\begin{pmatrix}
-4&\theta^2&\theta\\
\theta^2&-2\theta&1\\
\theta&1&-\theta^2
\end{pmatrix}.
\tag{11}
\]

The negative of this matrix has positive diagonal entries, principal minors of order two equal to \(6\theta\), \(3\theta^2\), and \(3\), and determinant zero. Its kernel is \(\mathbb R(1,\theta,\theta^2)\). Thus \(q_\alpha|_W\), which is twice (11), is negative semidefinite of rank two.

The full Chern-zero face nevertheless contains rational big nef classes: take \(p^*B\) for any ample rational class \(B\) on \(Q\), and use (5). The product polarization is one such choice, and its matrix is not in \(W\). A projection to one elliptic factor also descends to \(Q\to E/\langle\zeta\rangle\simeq\mathbb P^1\), giving a rational fibration class on \(X\). These classes necessarily lie outside \(W\) by (2).

This example has \(\nu(\alpha)=1\). It is distinct from the purely numerical, numerical-dimension-two extension in [the earlier tangent-cubic note](general-tangent-cubic-selection.md). Here the cone calculation and the smooth Calabi–Yau realization are actual geometry. The existence of this example changes the selection target from the original minimal rational envelope to the full Chern-zero face; it does not contradict global rational selection or deformation finiteness.

## A general effective-class restriction

**Proposition.** Let \(X\) be a smooth projective Calabi–Yau threefold, let \(\alpha\ne0\) be nef with \(\alpha^2=0\), and let \(W\) be its minimal rational envelope. If \(D\ge0\) is a rational divisor with \([D]\in W\), then

\[
\alpha D^2\ge0.
\tag{12}
\]

Write \(D=\sum_i d_iE_i\), with distinct primes and \(d_i>0\). Suppose \(\alpha DE_i<0\) for some component. For \(j\ne i\), the intersection \(E_iE_j\) is an effective curve cycle, so \(\alpha E_iE_j\ge0\). Consequently \(\alpha E_i^2<0\).

On a resolution \(S_i\) of the normalization of \(E_i\), the restricted pullback \(\alpha_i\) is nonzero nef and satisfies

\[
\alpha_i^2=0,
\qquad
K_{S_i}\alpha_i\le\alpha E_i^2<0.
\tag{13}
\]

The adjunction inequality and the surface cone argument from [the rational-support calculation](general-null-surface.md#rational-support-combination) apply also to singular or nonnormal \(E_i\). They imply that \(\mathbb R\alpha_i\) is a rational ruling ray.

Restriction \(r_i:W\to N^1(S_i)_{\mathbb R}\) is a rational linear map. The inverse image of the rational line \(\mathbb R\alpha_i\) is therefore a rational subspace containing \(\alpha\); minimality forces \(r_i(W)\subset\mathbb R\alpha_i\). In particular, \(D|_{S_i}\) is proportional to \(\alpha_i\), giving

\[
\alpha DE_i=\alpha_i\cdot D|_{S_i}=0,
\]

a contradiction. Hence every \(\alpha DE_i\ge0\), and summing with the positive coefficients \(d_i\) proves (12).

Now assume \(q_\alpha|_W\le0\). Let \(T\) be the restricted rational intersection tensor, and define its common radical

\[
R_f=\{u\in W:T(u,W,W)=0\}.
\tag{14}
\]

This is a rational linear subspace. For a rational effective \(D\) as above, (12) and nonpositivity give \(q_\alpha(D,D)=0\). Semidefiniteness then gives \(T(\alpha,D,w)=0\) for every \(w\in W\). For rational \(w\), the functional \(u\mapsto T(u,D,w)\) is rational and annihilates \(\alpha\); it therefore annihilates all of \(W\). Extending by linearity in \(w\) proves \(D\in R_f\).

Consequently

\[
\mathcal E_W\subset R_f.
\tag{15}
\]

If \(q_\alpha|_W\) is nonzero, then \(R_f\ne W\). Minimality gives \(\alpha\notin R_f\), and the closedness of \(R_f\) shows

\[
\alpha\notin\overline{\mathcal E_W}.
\tag{16}
\]

Thus the nonpositive but nonzero branch cannot be completed by producing rational effective approximants inside the same envelope. If \(q_\alpha|_W=0\), rational minimality instead forces the restricted cubic to vanish identically, and (15) imposes no proper-subspace obstruction. That zero-form subcase remains distinct.

The matrix identity, determinant, and Hessian in (7)–(11) were checked symbolically modulo \(\theta^3-2\). The cone argument and the geometric transfer above are exact; no numerical approximation is used in the conclusions.
