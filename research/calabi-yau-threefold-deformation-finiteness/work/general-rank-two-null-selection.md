# Rank-two null selection and a rational square ray

**Dependency correction (2026-10-27).** The [type-III Euler correction](general-type-iii-euler-correction.md) restricts the earlier positive-cube and two-flop arguments for a negative-Chern prime. Any conclusion in this note using that shortcut, or the resulting universal negative-prime nullity theorem, is conditional on the required Chern and cubic bounds along its actual program; arbitrary nonnormal terminal type III is not covered by the cited classification. Assertions proved without that dependency retain their stated scope. In particular, no universal bound of two or three null flops is currently justified by that route.

Date: 2026-10-23. Status: derived pseudoeffective selection criterion and rank-two intersection dichotomy; independent review remains pending. Neither the remaining scalar case nor unrestricted deformation finiteness is resolved.

Subsequent update: [Euler selection](general-irrational-euler-selection.md) supplies a rational pseudoeffective direction, hence the nef endpoint here, when \(c_3(X)\ne0\) and the real class restricts amply to a smooth ample surface. In the no-negative-prime proportional-square branch, the covering-curve and null-prime alternatives remove that restriction at the cost of allowing an attained crepant divisorial contraction after at most three flops.

## Result

Let \(X\) be a smooth strict projective Calabi–Yau threefold, let \(0\ne\alpha\) be real nef with \(c_2(X)\alpha=0\), and let \(W\) be its minimal rational linear envelope.

**Selection criterion.** If \(\dim W=2\) and \(W\) contains any nonzero rational pseudoeffective class, then it contains a nonzero rational nef Chern-zero class. No effectivity or approximation of \(\alpha\) by rational effective classes is assumed.

Now suppose also that \(\nu(\alpha)=2\) and \(\alpha^2W=0\). Fix a rational ample class \(H\). The intersection forms on \(W\) satisfy exactly one of the following alternatives.

* All forms \(q_D|_W\), where \(q_D(u,v)=Duv\), are scalar multiples of \(q_H|_W\). Equivalently, \(\mathbb R\alpha^2\) is a rational curve-class line. In this case the multiplication map from \(\operatorname{Sym}^2W\) to numerical curve classes has one-dimensional rational image.
* The ray of \(\alpha\) is quadratic irrational. Its conjugate ray is \(W\cap\operatorname{rad}q_\alpha\), and has negative \(H\)-square. In this case

\[
W\cap\overline{\operatorname{Eff}}(X)
=W\cap\operatorname{Nef}(X)
=\mathbb R_{\ge0}\alpha.
\tag{1}
\]

The second alternative is a conditional description of a possible branch, not a claimed geometric example or an exclusion theorem. The [rank-three quotient example](general-tangent-envelope-geometry.md) does not establish its existence in rank two.

Combining this dichotomy with [the full-face theorem](general-full-chern-face-selection.md), when \(c_2(X)\ne0\) the nonscalar branch necessarily has a negative-Chern prime and therefore an attained \(\alpha\)-trivial crepant divisorial reduction after at most two flops. With no negative-Chern prime, the global square is proportional to \(c_2(X)\), so only the scalar alternative remains. The contraction target can be canonical rather than smooth.

In the first alternative, the further condition \(\alpha^2=\lambda c_2(X)\), with \(\lambda>0\), implies the exact identity

\[
uvD=\frac{Huv}{c_2(X)H}\,c_2(X)D
\quad
(u,v\in W,\ D\in N^1(X)_{\mathbb R}).
\tag{2}
\]

In particular \(W^2c_2(X)^\perp=0\). This identifies the remaining intersection structure but does not establish pseudoeffectivity of a rational class in \(W\).

## Small fixed part for a pseudoeffective integral class

The effectivity hypothesis in the [small-fixed-part lemma](general-exceptional-chern-correction.md#an-integral-divisor-with-a-small-fixed-part) can be removed.

Fix prime divisors \(E_1,\ldots,E_r\), and choose positive rational \(\delta_i\) with \((X,\delta_iE_i)\) klt. Set

\[
q_i=\frac6{\delta_i},\qquad
c_i=c_2(X)E_i,\qquad c_i^- =\max\{-c_i,0\}.
\tag{3}
\]

**Lemma.** Suppose an integral pseudoeffective class \(L\) satisfies

\[
c_2(X)L=0,
\qquad
L=P+\sum_i a_iE_i,
\qquad
P\in\overline{\operatorname{Mov}}(X),\quad a_i\ge0.
\tag{4}
\]

If \(\sum_i a_i(q_i+c_i^-/2)<1\), then \(L\) is nef.

Assume instead that \(LC<0\) for a curve \(C\). Choose a rational ample class \(A\) and a sufficiently small positive rational \(\epsilon\) with \((L+\epsilon A)C<0\). The class \(L+\epsilon A\) is big and rational, so it has an effective rational representative. Applying the cone theorem to a small klt multiple of that representative gives a contracted extremal ray with primitive numerical generator \(\eta\) such that

\[
(L+\epsilon A)\eta<0.
\]

Since \(A\eta>0\) and \(L\) is integral, \(L\eta\le-1\). The fixed-prime cone-length estimate \(-E_i\eta\le q_i\), whenever \(E_i\eta<0\), gives

\[
P\eta\le-1+\sum_i a_iq_i<0.
\tag{5}
\]

Movability of \(P\) forces this contraction to be small. After its smooth flop, the transformed \(P'\) is movable and has nonnegative Chern degree. The same local flop formula as in the preceding lemma therefore yields

\[
c_2(X)P\ge2\left(1-\sum_i a_iq_i\right),
\qquad
c_2(X)P=-\sum_i a_ic_i\le\sum_i a_ic_i^-.
\tag{6}
\]

These inequalities contradict the assumed bound. This proves the lemma. The only new step is extracting the ray from the big perturbation \(L+\epsilon A\); no effective representative of \(L\) itself is used.

Consequently integral pseudoeffective Chern-zero classes whose divisorial Zariski negative parts tend coefficientwise to zero on one fixed finite support are eventually nef.

## One rational pseudoeffective direction

Suppose \(\dim W=2\), and let \(D\in W_{\mathbb Q}\) be nonzero and pseudoeffective. Minimality makes the ray of \(\alpha\) irrational, so \(\alpha,D\) are independent. The set

\[
U=\{a\alpha+bD:\tfrac12<a<\tfrac32,
\ \tfrac12<b<\tfrac32\}
\tag{7}
\]

is bounded and relatively open in \(W\), and all its classes are pseudoeffective. Let \(N_\sigma(D)=\sum_i d_iE_i\), a finite effective divisor. Subadditivity and homogeneity of divisorial asymptotic multiplicities, together with \(N_\sigma(\alpha)=0\), give

\[
N_\sigma(u)\le\tfrac32N_\sigma(D)
\quad(u\in U).
\tag{8}
\]

Minimality of \(W\) makes the positive tails of \(t\alpha\) dense in the torus \(W/(W\cap N^1(X)_{\mathbb Z})\), as in [the preceding integral approximation](general-null-envelope-geometry.md#integral-approximation-with-the-correct-sign). For any positive \(\epsilon_j\to0\), choose \(t_j\to\infty\) and \(u_j\in U\) such that

\[
L_j=t_j\alpha+\epsilon_ju_j
\quad\text{is integral}.
\tag{9}
\]

These classes are pseudoeffective and nonzero for large \(j\). Rationality of the Chern functional gives \(c_2(X)|_W=0\), while

\[
N_\sigma(L_j)\le\tfrac32\epsilon_jN_\sigma(D).
\tag{10}
\]

Apply the lemma to their divisorial Zariski decompositions. Every sufficiently large \(L_j\) is nef, proving the selection criterion.

The same proof works in dimension \(d=\dim W\) if \(W\) contains \(d-1\) linearly independent rational pseudoeffective classes: their rational span cannot contain \(\alpha\), and their positive cone together with \(\alpha\) supplies the open set (7). The negative parts of the finitely many selected classes supply one fixed support. This is a sufficient criterion, not an assertion that such classes always exist.

## Joint intersection matrix

Assume from now on that \(\dim W=2\), \(\nu(\alpha)=2\), and \(\alpha^2W=0\). The [binary cubic argument](general-tangent-cubic-selection.md#rank-two-boundary) gives \(w^3=0\) identically on \(W\). In particular \(q_\alpha|_{W\times W}=0\).

Write \(Q=q_H|_W\). Since \(Q(\alpha,\alpha)=\alpha^2H>0\), the ample Hodge-index theorem makes \(Q\) nondegenerate of signature \((1,1)\). The full form \(q_\alpha\) has one positive direction, and its isotropic hyperplane has radical \(\mathbb R\alpha+\operatorname{rad}q_\alpha\). Hence

\[
W=\mathbb R\alpha\oplus\mathbb Rr,
\qquad
0\ne r\in\operatorname{rad}q_\alpha,
\qquad
Q(\alpha,r)=0,\quad Q(r,r)<0.
\tag{11}
\]

For every divisor class \(D\), set \(Q_D=q_D|_W\). The equality \(\alpha r=0\) of numerical curve classes says \(Q_D(\alpha,r)=0\). Therefore

\[
A_D=Q^{-1}Q_D
\tag{12}
\]

is diagonal in the same two lines \(\mathbb R\alpha\) and \(\mathbb Rr\). For rational \(D\), it is a rational matrix.

If all \(A_D\) are scalar, write \(A_D=\ell(D)I\). The function \(\ell(D)=\tfrac12\operatorname{tr}(A_D)\) is a rational linear functional with \(\ell(H)=1\), and

\[
uvD=Q(u,v)\ell(D),
\qquad
\alpha^2=Q(\alpha,\alpha)\ell.
\tag{13}
\]

Thus \(\mathbb R\alpha^2\) is rational and the multiplication image has dimension one.

Conversely suppose \(\alpha^2\) spans a rational line \(\mathbb R\gamma\). For rational \(D\in\gamma^\perp\), both \(Q_D(\alpha,\alpha)=0\) and \(Q_D(\alpha,r)=0\). Thus the rational matrix \(Q_D\) annihilates \(\alpha\). Each rational row functional annihilating \(\alpha\) must vanish on its minimal rational envelope, so \(Q_D=0\). All \(Q_D\) consequently factor through the single functional \(\gamma(D)\), proving that all \(A_D\) are scalar. Taking \(\gamma=c_2(X)\) in (13) proves (2).

## Quadratic conjugate branch

If some rational \(A_D\) is nonscalar, its irrational eigenline \(\mathbb R\alpha\) forces its characteristic polynomial to be irreducible of degree two over \(\mathbb Q\). Its other eigenline is \(\mathbb Rr\). Both eigenvalues are real by (11)–(12). After rescaling the generators, these lines are therefore Galois conjugate over a real quadratic field; write their generators as \(\beta\) and \(\beta'\), with \(\beta\) a positive multiple of \(\alpha\). They satisfy

\[
\beta\beta'=0,
\qquad
H\beta^2>0,
\qquad
H(\beta')^2<0.
\tag{14}
\]

There is no nonzero square-zero class in \(W\). Indeed, for \(w=a\beta+b\beta'\), the two equations \(Q(w,w)=Q_D(w,w)=0\), for the chosen nonscalar \(A_D\), imply \(a=b=0\): in the diagonal basis the second equation weights the two terms of the first by distinct eigenvalues.

If \(0\ne\eta\in W\) is nef, its cube is zero. The preceding paragraph excludes numerical dimension one, so \(\eta^2H>0\). Repeating (11)–(12) with \(\eta\) shows that it is an eigenvector of the same nonscalar \(A_D\). The other eigenline has negative \(H\)-square and cannot be nef. Thus

\[
W\cap\operatorname{Nef}(X)=\mathbb R_{\ge0}\alpha.
\tag{15}
\]

The selection criterion then excludes every nonzero rational pseudoeffective class in \(W\). If a real pseudoeffective class in \(W\) were independent of \(\alpha\), their positive cone would have nonempty interior in \(W\), and would contain a nonzero rational pseudoeffective class. The pseudoeffective cone cannot contain the negative ray of \(\alpha\), since an ample-square functional is strictly positive on its nonzero classes. These observations prove (1).

The conjugate also supplies a curve-cone restriction. For every ample \(D\), the form \(Q_D\) has signature \((1,1)\), its value on \(\beta\) is positive, and its mixed value on \(\beta,\beta'\) is zero. Hence \(D(\beta')^2<0\). Passing to nef limits shows that \(- (\beta')^2\) is a nonzero class in \(\overline{\operatorname{NE}}(X)\). This does not provide an actual effective curve in that class or an attained contraction.

## Remaining geometric requirement

In the rank-two tangent case, every rational nef class selected above has cube zero, so accepted semiampleness gives a fibration. What remains in the rational-square branch is to supply one nonzero rational pseudoeffective class in \(W\), or to produce a rational endpoint elsewhere in the full Chern-zero face. Formula (2) alone gives neither.

The nonscalar branch describes an isolated irrational cone section if it occurs. The calculation does not rule it out on an arbitrary Calabi–Yau threefold. It does show why a proof based only on the binary cubic or on the Hessian radical cannot silently assume that nearby rational classes are pseudoeffective.

Continuation on 2026-10-27, thirty-seventh batch: The [surface-duality selector](general-smooth-euler-zero-selector.md) closes the proportional-square rank-two branch: the zero binary cubic and Hodge index give one-dimensional products, and testing on ample surfaces on arbitrary modifications supplies the required rational pseudoeffective cone. The nonscalar branch and the higher-rank nonzero cubic are not identified with this completed case.
