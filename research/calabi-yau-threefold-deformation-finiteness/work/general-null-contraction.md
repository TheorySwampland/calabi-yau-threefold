# Contraction of a nef-trivial divisor

Date: 2026-10-22. Status: derived birational reduction and explicit geometric counterexample to radical elimination; independent review remains pending. The general deformation-finiteness problem and positive-mass existence remain unresolved.

## Result

Let \(X\in\mathcal C\), and let \(\alpha\in N^1(X)_{\mathbb R}\) be nef with \(\alpha^3=0\) and \(\alpha^2\ne0\). Write

\[
K_\alpha=\ker\bigl((u,v)\longmapsto\alpha uv\bigr).
\tag{1}
\]

The prime divisors on which \(\alpha\) is numerically trivial can all be removed by a finite crepant birational sequence preserving \(\alpha\). Rationality of \(K_\alpha\) is unnecessary for this contraction statement. If their number is \(r\), the resulting projective \(\mathbb Q\)-factorial canonical threefold \(Y\) carries a nef class \(\beta\) of numerical dimension two and satisfies

\[
\rho(Y)=\rho(X)-r,\qquad
\dim K_\beta=\dim K_\alpha-r.
\tag{2}
\]

There are no \(\beta\)-trivial prime divisors on \(Y\). In particular, rationality of the intersection kernel survives this reduction.

The further proposed step, that removing these divisors removes the intersection kernel, is false on actual smooth strict Calabi–Yau threefolds. A general hypersurface of multidegree \((3,2,2)\) in \(\mathbb P^2\times\mathbb P^1\times\mathbb P^1\) has a real nef null class with a nonzero rational kernel and no numerically trivial prime divisor at all. This example is already fibered. It refutes radical elimination, without refuting a possible theorem producing a fibration by another argument.

## Finite support without a rationality assumption

Fix an ample integral divisor \(H\). A prime divisor \(D\) is \(\alpha\)-trivial if the pullback of \(\alpha|_D\) to a resolution of its normalization is numerically zero. For nef \(\alpha\), the following conditions are equivalent:

\[
\alpha|_D\equiv0,
\qquad \alpha DH=0,
\qquad [D]\in K_\alpha.
\tag{3}
\]

For the middle implication, surface Hodge index applied to the nef restricted class and the big nef pullback of \(H|_D\) gives numerical triviality. The other implications follow from intersection and restriction.

The form \(q_H(u,v)=Huv\) is negative definite on \(K_\alpha\). Indeed, \(\alpha^2H>0\), while \(q_H(\alpha,k)=0\) for \(k\in K_\alpha\). Different prime divisors have nonnegative mutual \(q_H\)-intersection. Thus the classes of distinct \(\alpha\)-trivial primes are linearly independent: a relation would give disjoint nonzero effective real divisors \(D_+,D_-\) of the same class in \(K_\alpha\), contradicting

\[
q_H(D_+,D_+)=q_H(D_+,D_-)\ge0.
\tag{4}
\]

Consequently there are finitely many, say \(D_1,\ldots,D_r\), with \(r\le\dim K_\alpha\). The finiteness argument in [the preceding support theorem](general-null-surface.md#finite-divisorial-support-in-the-residual-class) therefore applies independently of rationality of \(K_\alpha\), and independently of the nonfibered hypothesis. Those hypotheses were needed there to restrict Lelong support to these divisors.

## A crepant minimal model program

Set \(D=\sum_{i=1}^rD_i\). If \(r=0\), take \(Y=X\). Otherwise choose a sufficiently small positive rational \(\epsilon\) so that \((X,\epsilon D)\) is klt, and run its threefold log minimal model program. Since \(K_X+\epsilon D\equiv\epsilon D\) is pseudoeffective, a finite sequence ends with a nef log canonical divisor. A precise theorem covering this projective case is [Das–Hacon, On the minimal model program for Kähler 3-folds, Theorem 1.4](https://arxiv.org/pdf/2306.11708).

Every step preserves the nef class for an elementary reason. On a current model \(X_i\), a \(D_i\)-negative extremal curve must lie in the support of the effective divisor \(D_i\). Inductively, the nef class \(\alpha_i\) is numerically trivial on every component of that support. Therefore the extremal ray is \(\alpha_i\)-trivial.

For completeness, descent of a real class here does not require its ray to be rational. The contracted extremal ray has a rational curve generator, so its annihilator in \(N^1(X_i)_{\mathbb R}\) has a rational basis. Integral multiples of the basis classes descend by the line-bundle descent part of the contraction theorem. Their real linear combination gives the descended class. These are [Fujino, Fundamental theorems for the log minimal model program, Theorem 1.1(4)(iii) and (5)](https://arxiv.org/pdf/0909.4445).

The descended class is nef: every curve on the target can be lifted to a curve dominating it. For a flip, descend first to the common contraction and pull back to the flipped model. The two nef classes then have equal pullbacks on a common resolution.

Numerical triviality on a surviving component also persists. If a curve on its image is not contracted, lift it to the original component and use the projection formula; if it is contracted, its degree is zero by descent. This works in both directions across a flip. Thus every step needed by the log program is indeed \(\alpha_i\)-trivial. It also shows that no new numerically trivial prime divisor is created from a previously nontrivial one.

All steps are crepant for the canonical divisor. Starting with \(K_X\sim0\), pushforward preserves a trivial canonical divisor; its pullback is again zero. The flips are therefore also \(K\)-trivial. The final \(Y\) is projective, \(\mathbb Q\)-factorial and canonical with \(K_Y\sim0\). It need not be smooth or terminal: contracting a divisor crepantly gives a discrepancy-zero divisor over the target.

Let \(D_Y\) be the final effective transform. The log program makes \(D_Y\) nef, and the descended \(\beta\) is numerically trivial on its support. For an ample \(H_Y\),

\[
\beta D_YH_Y=0,
\qquad \beta^2H_Y>0,
\qquad D_Y^2H_Y\ge0.
\tag{5}
\]

Apply Hodge index on a resolution of a general ample surface section of \(Y\). The restricted nef class \(\beta\) has positive square, so its orthogonal complement is negative definite. Equations (5) force the restricted class of \(D_Y\) to be zero, hence \(D_YH_Y^2=0\). A nonzero effective divisor has positive ample degree, so \(D_Y=0\). Every original \(D_i\) has been contracted.

Conversely, every divisorial contraction in this program removes one of those components: its contracted curves are contained in the support of \(D_i\), so its exceptional prime is a component of that support. There are exactly \(r\) divisorial contractions; any other step is a flop. This proves the Picard-number formula in (2). Equality of nef pullbacks preserves numerical dimension and the zero cube.

This establishes contraction after a finite sequence of flops and divisorial contractions. It does not assert the existence of a single contraction morphism from the original smooth \(X\).

## What happens to the kernel

An \(\alpha\)-trivial flop preserves the bilinear form \(q_\alpha\) under strict transform. One can verify this on a common resolution: the difference of divisor intersection cycles is supported over the contracted locus, where the descended class has zero degree. Equivalently, the usual cubic correction for a flop vanishes whenever one argument is \(\alpha\).

At a divisorial step \(f:X_i\to X_{i+1}\), with exceptional prime \(E\),

\[
N^1(X_i)_{\mathbb R}
=f^*N^1(X_{i+1})_{\mathbb R}\oplus\mathbb R[E].
\tag{6}
\]

Here \(\alpha_i|_E\equiv0\), so every pairing with \([E]\) in \(q_{\alpha_i}\) is zero. The form on the first summand is exactly the pullback of \(q_{\alpha_{i+1}}\). Hence

\[
K_{\alpha_i}=f^*K_{\alpha_{i+1}}\oplus\mathbb R[E].
\tag{7}
\]

The linear identifications are rational. Iterating (7) and the flop invariance identifies the final kernel with the quotient of the original kernel by the rational span of \([D_1],\ldots,[D_r]\). This proves the second formula in (2) and preservation of rationality in both directions.

Thus the final form is nondegenerate exactly when the original kernel was spanned by the numerically trivial prime divisors. Negative definiteness of \(q_H\) on the kernel proves that available prime classes are independent; it supplies no effectivity for the other kernel directions.

## An actual surviving rational kernel

Let

\[
X\subset A=\mathbb P^2\times\mathbb P^1\times\mathbb P^1
\tag{8}
\]

be a general smooth hypersurface of degree \((3,2,2)\), and write \(h,a,b\) for the three restricted hyperplane classes. The hypersurface is anticanonical, so \(K_X\simeq\mathcal O_X\). The exact sequence

\[
0\longrightarrow K_A\longrightarrow\mathcal O_A
\longrightarrow\mathcal O_X\longrightarrow0
\]

and the cohomology of the product give \(H^1(X,\mathcal O_X)=H^2(X,\mathcal O_X)=0\). Weak Lefschetz gives \(\operatorname{Pic}(X)=\mathbb Zh\oplus\mathbb Za\oplus\mathbb Zb\) and, if the simply connected convention is used, \(\pi_1(X)=0\). Thus this is a member of the exact smooth strict class.

Projection to \(B=\mathbb P^1\times\mathbb P^1\) defines a genus-one fibration \(f:X\to B\). It is equidimensional. To check this directly, write its equation as a plane cubic with ten coefficients in \(H^0(B,\mathcal O_B(2,2))\). A general choice of the ten coefficient sections has no common zero: vanishing at a specified point imposes ten independent conditions, and the point varies in a surface. Every fiber is therefore a nonzero plane cubic and has dimension one.

Take

\[
\alpha=a+b=f^*c_1\bigl(\mathcal O_B(1,1)\bigr).
\tag{9}
\]

It is nef with \(\alpha^3=0\) and \(\alpha^2h=6>0\). No prime divisor can be \(\alpha\)-trivial. Indeed, numerical triviality of the pullback of an ample base divisor on a prime \(D\) forces \(f(D)\) to be a point. An equidimensional morphism with one-dimensional fibers cannot have a divisor in such a fiber.

The nonzero triple products needed here are

\[
h^2a=h^2b=2,\qquad hab=3.
\tag{10}
\]

In the basis \((h,a,b)\), the form (1) is

\[
[q_\alpha]=
\begin{pmatrix}
4&3&3\\
3&0&0\\
3&0&0
\end{pmatrix},
\qquad K_\alpha=\mathbb R(a-b).
\tag{11}
\]

The kernel is nonzero and defined over \(\mathbb Q\). It contains no nonzero effective real class. For example, \(H=h+a+b\) is ample and \(H^2(a-b)=0\), whereas every nonzero effective divisor has positive \(H^2\)-degree. The contraction theorem has nothing to remove, and the rational kernel survives intact.

The example is explicitly fibered. Its implication is precisely that a rational intersection kernel can contain directions unrelated to divisors eligible for contraction. An argument that obtains a fibration from the surviving kernel would need to use additional geometry, such as the base intersection form which explains (11) in this example.

## A limitation of the Riemann–Roch approach

Positive Chern pairing also does not justify discarding higher cohomology in a numerical-dimension-one approximation argument. An exact calculation already shows the obstruction on a rational ray.

Take a general smooth hypersurface \(Z\subset\mathbb P^3\times\mathbb P^1\) of degree \((4,2)\), and let \(F\) be the class of a K3 fiber over \(\mathbb P^1\). For \(m\ge2\), use

\[
0\longrightarrow\mathcal O(-4,m-2)
\longrightarrow\mathcal O(0,m)
\longrightarrow\mathcal O_Z(mF)\longrightarrow0.
\]

The product cohomology calculation gives

\[
h^0(Z,mF)=m+1,\qquad h^2(Z,mF)=m-1,
\qquad\chi(Z,mF)=2m.
\tag{12}
\]

Here \(F^2=0\) and \(c_2(Z)F=24>0\). Thus the proposed estimate \(h^2(mF)=o(m)\) fails even for a genuine semiample K3-fibration class with positive Chern pairing. It rules out that shortcut from Riemann–Roch to sections. The subsequent [surface-restriction theorem](general-null-envelope-geometry.md) proves rationality for every real square-zero nef ray with positive Chern pairing by constructing a different vanishing sequence under the contrary irrationality hypothesis. The [section-growth and rational-envelope argument](general-rational-envelope.md) is a key input to that theorem.

## Consequence for the unresolved bridge

The finite divisor support from the preceding note can be removed birationally, with exact control of Picard number and the intersection kernel. That part of the proposed strategy is established. The residual kernel need not vanish, and the resulting model generally has canonical singularities, so the smooth-class boundedness input cannot simply be applied to it.

The construction also gives no positive-current existence mechanism. In particular, pushing forward a current supported on a removed exceptional divisor sends that divisorial \((1,1)\)-current to zero, since its image has codimension at least two. Removing the possible support of known Lelong mass does not force new mass elsewhere.

What remains is an implication from the geometry of a nonfibered member to a positive-mass current or a rational fibration class after this reduction. The counterexample (8) prevents replacing that implication with the assertion that all rational kernel directions are exceptional divisors. No counterexample to deformation finiteness, and no general fibration theorem for the residual class, has been obtained.
