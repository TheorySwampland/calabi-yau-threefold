# An actual irrational tangent envelope

Date: 2026-10-23. Status: explicit geometric counterexample to rational selection inside the minimal rational envelope, together with a sharp distinction between rank two and rank three in the abelian model. The general deformation-finiteness problem remains unresolved.

Subsequent update: the [general rank-two theorem](general-rank-two-null-selection.md) gives a rational-square versus quadratic-conjugate dichotomy outside the abelian model. One rational pseudoeffective direction suffices for selection. The nonscalar branch, if realized, has only its irrational nef ray in the whole envelope's pseudoeffective cone; no such rank-two geometric example is asserted here.

Further continuation: [tangent rank and bounded-cubic approximation](general-tangent-rank-approximation.md) gives an actual six-dimensional rational envelope with rank-four semidefinite tangent Hessian and no nonzero rational nef class. A separate formal cubic obstructs bounded-cubic lattice approximation; that obstruction is not asserted for the actual Calabi–Yau example. Neither result contradicts selection under a positive local-defect hypothesis.

## Result

There is a smooth strict projective Calabi–Yau threefold \(X\) and a real nef class \(\alpha\) such that

\[
\alpha^3=0,\qquad \alpha^2\ne0,\qquad c_2(X)\alpha=0,
\tag{1}
\]

whose minimal rational linear envelope \(W\) has dimension three and satisfies

\[
\alpha^2W=0,
\qquad
W\cap\overline{\operatorname{Eff}}(X)
=W\cap\operatorname{Nef}(X)
=\mathbb R_{\ge0}\alpha.
\tag{2}
\]

The ray in (2) has no nonzero rational point. In particular, \(W\) contains no nonzero rational pseudoeffective class at all. The hypothesis \(\alpha\in\overline{\mathcal E_W}\) in [small-fixed-part rational selection](general-exceptional-chern-correction.md#effective-approximation-in-the-rational-envelope) is therefore false for this actual numerical-dimension-two tangent class: here \(\mathcal E_W=\{0\}\).

This strengthens [the earlier abstract norm-form obstruction](general-tangent-cubic-selection.md) to an example inside the exact geometric class of the problem. The threefold itself has rational big nef Chern-zero classes outside \(W\), and is already fibered. It is not a counterexample to deformation finiteness or to rational selection somewhere in the full Chern-zero nef face.

## The quotient model

Let \(\zeta\) be a primitive cube root of unity, let \(E=\mathbb C/(\mathbb Z+\mathbb Z\zeta)\), and set \(A=E^3\). Blow up the twenty-seven fixed points of the scalar action \(\zeta I\), then take its quotient:

\[
A\xleftarrow{\ b\ }\widetilde A
\xrightarrow{\ q\ }X,
\qquad \deg q=3.
\tag{3}
\]

Equivalently, \(X\to A/\langle\zeta I\rangle\) resolves the twenty-seven singularities of type \(\tfrac13(1,1,1)\). The resulting \(X\) is smooth projective, has trivial canonical bundle, and has \(H^1(X,\mathcal O_X)=H^2(X,\mathcal O_X)=0\). If \(\ell_i\) is a line in the \(i\)-th exceptional plane, then

\[
c_2(X)=2\sum_{i=1}^{27}[\ell_i].
\tag{4}
\]

These facts and the quotient construction are explicit in [Filippini–Garbagnati, *A rigid Calabi–Yau 3-fold*, §1 and §1.4](https://arxiv.org/pdf/1102.1854).

The scalar action is trivial on \(N^1(A)\). There is consequently a rational linear injection

\[
\iota:N^1(A)_{\mathbb Q}\longrightarrow N^1(X)_{\mathbb Q},
\qquad
\iota(D)=\frac13q_*b^*D,
\qquad
q^*\iota(D)=b^*D.
\tag{5}
\]

The last equality also characterizes its real extension. Its image is the pullback of \(N^1(A/\langle\zeta I\rangle)\); it restricts trivially to every exceptional plane. Therefore (4) gives

\[
c_2(X)\iota(D)=0
\quad\text{for every }D\in N^1(A)_{\mathbb R}.
\tag{6}
\]

The product principal polarization identifies real symmetric \(3\times3\) matrices with a rational six-dimensional subspace of \(N^1(A)_{\mathbb R}\). In particular, every rational symmetric matrix gives a rational divisor class. One can obtain a rational basis from the pullbacks of a point by the coordinate maps and the pairwise-difference maps \(E^3\to E\). Write \(D_M\) for the class of a symmetric matrix \(M\), using the normalization

\[
D_M^3=6\det M,
\qquad
\iota(D_M)^3=2\det M.
\tag{7}
\]

The second equality follows directly from (3) and (5). The determinant description of the intersection form is also given in §2 of the same source.

On an abelian variety the pseudoeffective and nef divisor cones agree, and in this matrix model they are the positive semidefinite cone. For the equality of the two cones, translate any effective divisor away from a fixed curve and then pass to the closure; the matrix description follows from translation-invariant semipositive forms. The general description is recalled in [Debarre–Ein–Lazarsfeld–Voisin, *Pseudoeffective and nef classes on abelian varieties*, introduction](https://arxiv.org/pdf/1003.3183).

The transfer to \(X\) is exact for the classes considered here:

\[
\iota(D_M)\text{ is nef}
\Longleftrightarrow M\succeq0,
\qquad
\iota(D_M)\text{ is pseudoeffective}
\Longrightarrow M\succeq0.
\tag{8}
\]

The first equivalence uses nefness under finite and birational pullback in (5). For the second, pull back a pseudoeffective class by the finite morphism \(q\), then push it forward by \(b\). This produces the pseudoeffective class \(D_M\) on \(A\), which is nef. This proof avoids any issue with taking pullbacks of Weil divisors on the singular quotient.

## A rational matrix pencil

Put \(\theta=\sqrt[3]{2}\) and consider the rational three-dimensional matrix space

\[
\mathcal W=
\left\{
B(a,b,c)=
\begin{pmatrix}
a&b&c\\
b&-2c&-a\\
c&-a&-4b
\end{pmatrix}
:a,b,c\in\mathbb R
\right\}.
\tag{9}
\]

Define

\[
B_0=B\!\left(\theta,-\frac{\theta^2}{2},-1\right)
=
\begin{pmatrix}
\theta&-\theta^2/2&-1\\
-\theta^2/2&2&-\theta\\
-1&-\theta&2\theta^2
\end{pmatrix},
\qquad
v=\begin{pmatrix}\theta^2\\\theta\\1\end{pmatrix}.
\tag{10}
\]

The upper-left block of size two is positive definite: its leading principal minors are \(\theta>0\) and \(3\theta/2>0\). Direct multiplication gives \(B_0v=0\). Its Schur complement is therefore zero, so \(B_0\) is positive semidefinite of rank two. Direct calculation also gives

\[
\det B(a,b,c)=-a^3+6abc+4b^3+2c^3,
\qquad
\operatorname{adj}(B_0)=\frac{3\theta}{2}vv^{\mathsf T}.
\tag{11}
\]

For every \(B\in\mathcal W\), the relations \(\theta^3=2\) and \(\theta^4=2\theta\) give

\[
v^{\mathsf T}Bv=0.
\tag{12}
\]

Thus the derivative of the determinant at \(B_0\) vanishes on all of \(\mathcal W\). The restricted rational cubic in (11) is singular at the irrational point \((\theta,-\theta^2/2,-1)\).

The positive semidefinite part of \(\mathcal W\) is especially small. If \(B\succeq0\), equation (12) forces \(Bv=0\). The equations are

\[
a\theta^2+b\theta+c=0,
\qquad
b\theta^2-2c\theta-a=0,
\qquad
c\theta^2-a\theta-4b=0.
\tag{13}
\]

The first two imply \(a=-b\theta^2\) and \(c=b\theta\), and these also satisfy the third. Hence the solution space is \(\mathbb RB_0\). Positivity selects its nonnegative half:

\[
\mathcal W\cap\operatorname{Sym}_3^+(\mathbb R)
=\mathbb R_{\ge0}B_0.
\tag{14}
\]

Because \(1,\theta,\theta^2\) are linearly independent over \(\mathbb Q\), \(\mathcal W\) is the minimal rational linear space containing \(B_0\), and the ray in (14) contains no nonzero rational matrix. Equivalently, a rational matrix killing \(v\) must vanish, row by row.

In fact the cubic itself has no nonzero rational zero: for rational \(a,b,c\), its value is

\[
\det B(a,b,c)
=-N_{\mathbb Q(\theta)/\mathbb Q}(a-c\theta-b\theta^2).
\]

Thus a field norm obstruction is realized by the actual intersection cubic, rather than merely by abstract numerical data. The construction is trace-orthogonal to the matrix space in [the square-zero example](general-square-zero-envelope-selection.md): that space contains \(vv^{\mathsf T}\), and its trace-orthogonal complement is exactly (9).

## Geometric consequence

Set

\[
\alpha=\iota(D_{B_0}),
\qquad
W=\iota(D_{\mathcal W}).
\tag{15}
\]

The map \(\iota\) is a rational injection, so \(W\) is exactly the minimal rational linear envelope of \(\alpha\). Equations (6), (8), and the rank-two property of \(B_0\) prove (1). For numerical dimension, one can intersect \(\alpha^2\) with \(\iota(D_I)\): by polarizing (7),

\[
3\alpha^2\iota(D_I)
=2\operatorname{tr}\bigl(\operatorname{adj}(B_0)\bigr)>0.
\tag{16}
\]

For every \(B\in\mathcal W\), equations (11)–(12) similarly give

\[
3\alpha^2\iota(D_B)
=2\operatorname{tr}\bigl(\operatorname{adj}(B_0)B\bigr)=0.
\tag{17}
\]

This is precisely the tangent condition \(\alpha^2W=0\). Finally, (8) and (14) show that every pseudoeffective class in \(W\) is a nonnegative multiple of \(\alpha\); those multiples are themselves nef. This proves (2).

This example also has \(W\cap\operatorname{rad}(q_\alpha)=0\), where the radical is taken on all of \(N^1(X)_{\mathbb R}\). Indeed, the Hessian of the restricted determinant at \(B_0\) is

\[
\begin{pmatrix}
-6\theta&-6&-3\theta^2\\
-6&-12\theta^2&6\theta\\
-3\theta^2&6\theta&-12
\end{pmatrix}.
\]

Its first two leading principal minors are \(-6\theta<0\) and \(108>0\), and its kernel is the parameter vector of \(B_0\). It is therefore negative semidefinite of rank two. The restricted form \(q_\alpha|_W\) has radical \(\mathbb R\alpha\), while (16) shows that \(\alpha\) is not in the full radical. Consequently eliminating classes in the full radical does not address this tangent envelope.

There is nevertheless a rational big nef Chern-zero class on this same \(X\): take \(\iota(D_I)\), whose cube is \(2\) by (7). It lies outside \(W\). Also, projection onto an elliptic factor descends through the scalar quotient to a morphism from \(X\) to \(E/\langle\zeta\rangle\simeq\mathbb P^1\). Thus the example belongs to the already fibered collection.

The point is the location of a rational class, rather than its existence somewhere on this particular threefold. Even the closure of all actual effective rational classes lying in \(W\) is zero. Taking effective approximants elsewhere and then projecting or restricting their numerical classes to \(W\) cannot preserve pseudoeffectivity in general.

## Why rank two behaves differently in this model

The three-dimensional envelope above is the first possible dimension for this obstruction in the abelian matrix model. Suppose instead that \(\mathcal V\) is a rational linear space of Hermitian \(3\times3\) matrices, \(B_0\in\mathcal V\) is positive semidefinite of rank two, and

\[
\det B=0\quad\text{for all }B\in\mathcal V.
\tag{18}
\]

Then every matrix in \(\mathcal V\) kills \(\ker B_0\), and \(B_0\) is an interior point of the positive semidefinite cone relative to \(\mathcal V\). Consequently it can be approximated inside \(\mathcal V\) by nonzero rational positive semidefinite matrices.

To prove the common-kernel assertion, use unitary coordinates in which

\[
B_0=\begin{pmatrix}K&0\\0&0\end{pmatrix},
\qquad
C=\begin{pmatrix}U&u\\u^*&c\end{pmatrix}\in\mathcal V,
\qquad K>0.
\tag{19}
\]

For sufficiently small real \(t\),

\[
\det(B_0+tC)
=\det(K+tU)
\left(tc-t^2u^*(K+tU)^{-1}u\right).
\tag{20}
\]

This polynomial vanishes identically by (18). Its coefficient of \(t\) forces \(c=0\); its coefficient of \(t^2\) then forces \(u^*K^{-1}u=0\), hence \(u=0\). This proves the assertion for every \(C\). Positive definiteness of the remaining block is open, proving the relative-interior statement and rational approximation.

For a minimal rational envelope of dimension two in the tangent setting, [the binary-cubic argument](general-tangent-cubic-selection.md#rank-two-boundary) already proves that the restricted cubic vanishes identically. Thus (18) applies to a rank-two tangent class in this quotient model. The present rank-three example evades it because the nonzero cubic in (11) is singular at \(B_0\), but does not vanish identically on its envelope.

This matrix lemma uses the abelian semipositive-form model. It does not prove rational selection for an arbitrary Calabi–Yau threefold with a rank-two tangent envelope. That geometric branch remains open, as does a general method to leave a bad minimal envelope while staying in the full Chern-zero nef face.
