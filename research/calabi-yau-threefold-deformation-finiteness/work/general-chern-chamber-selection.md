# Local chamber finiteness at a fibration face

**Scope correction (2026-10-27).** The [type-III Euler correction](general-type-iii-euler-correction.md) leaves the unrestricted prime bound and closed-effective-cone Chern–Dickson theorem without a proof in arbitrary nonnormal type III. The local finiteness conclusions obtained here by applying that theorem, and the final affine constraint on Chern forms, must therefore be read conditionally on that input. Construction of the stated polyhedral cone and rational movable Chern descent remain separate statements. No unconditional reduction of all accumulation to irrational directions is imported from this argument.

Date: 2026-10-23.

Status: a derived local finiteness theorem, subject to independent mathematical review. It constructs the required polyhedral coverage near a geometric class of boundary points. It does not prove unrestricted model or deformation finiteness.

Subsequent update: the [wall-attainment theorem](general-wall-attainment.md) extends this control to the entire closed nonbig face whenever it has a nonzero rational relative-interior point, under finite absolute birational group. It also excludes actually real-effective accumulation directions, proves a critical-volume-growth obstruction on rational two-planes, and gives a second wall-moment criterion for attainment. The unrestricted irrational noneffective residual remains.

## Result

Let \(X\) be a smooth projective strict Calabi–Yau threefold and

\[
f:X\longrightarrow S,\qquad 0<\dim S<3,
\tag{1}
\]

be a projective contraction to a normal projective variety. Suppose that the fibrewise birational automorphism group \(\operatorname{Bir}(X/S)\) is finite.

**Local theorem.** For every real ample class \(A\) on \(S\), the class \(D=f^*A\) has a neighborhood \(U\) in \(N^1(X)_{\mathbb R}\) and a rational polyhedral cone \(P\) such that

\[
P\subseteq\overline{\operatorname{Mov}}(X),
\qquad
U\cap\overline{\operatorname{Mov}}(X)=U\cap P.
\tag{2}
\]

Only finitely many absolute marked ample-chamber interiors meet \(U\).

The conclusion counts chambers approaching \(D\), including chambers whose closures do not contain \(D\). Finiteness of relative models by itself would count only models over the given base and would not establish this conclusion.

Rationality of \(D\) is unnecessary once the contraction \(f\) is given. In particular, the theorem covers irrational points in \(f^*\operatorname{Amp}(S)\).

**Finite-group corollary.** Suppose that \(\operatorname{Bir}(Z)\) is finite. Under the accepted numerical semiampleness input, every nonzero rational ray in \(\overline{\operatorname{Mov}}(Z)\) has a neighborhood meeting only finitely many marked ample-chamber interiors. Consequently, any infinite chamber sequence must accumulate at an irrational nonbig direction outside the pullback of the ample cone of every positive-dimensional contraction on every smooth marked model.

The construction uses the [Chern–Dickson theorem](general-exceptional-selection.md#dickson-finiteness-in-the-closed-effective-cone). The new step is the production of \(P\), not a new assumption that such a cone exists.

## Removing the relative numerical kernel

Write

\[
q:N^1(X)_{\mathbb R}\longrightarrow N^1(X/S)_{\mathbb R}.
\]

The relative numerical space is defined using intersections with curves contracted by \(f\). In general its kernel can be larger than \(f^*N^1(S)_{\mathbb R}\); a numerical dimension count cannot replace a proof.

**Kernel lemma.** Under the finite fibrewise group hypothesis,

\[
\ker q=f^*N^1(S)_{\mathbb R}.
\tag{3}
\]

### Generic fibre

It suffices to treat an integral divisor \(L\) with \(L\equiv_f0\). Let \(\eta\) be the generic point of \(S\). The restriction \(L_\eta\) is numerically trivial.

Apply [Li, Theorem 4.9](https://arxiv.org/pdf/2309.04673) with the identity as the intermediate fibration and an ample divisor \(H\) on \(X\). It gives \(h\in\operatorname{Aut}^0(X_\eta)\) and an integer \(\ell>0\) such that

\[
h\cdot H_\eta-H_\eta\sim\ell L_\eta.
\tag{4}
\]

A generic-fibre automorphism induces a birational selfmap of \(X\) over \(S\). Thus \(h\) has finite order. The map \(h\mapsto h\cdot H_\eta-H_\eta\) to \(\operatorname{Pic}^0(X_\eta)\) is a group homomorphism, as used in the same theorem. Formula (4) therefore makes \(L_\eta\) torsion.

This argument handles K3, abelian-surface, and genus-one generic fibres uniformly. In the abelian cases its geometric content is that a nontorsion generic \(\operatorname{Pic}^0\) class, through a polarization isogeny, would supply a nontorsion fibrewise translation.

After taking a positive multiple and extending a rational trivialization from the generic fibre, we obtain

\[
mL\sim V
\tag{5}
\]

for a vertical divisor \(V\). The divisor \(V\) is still numerically trivial over \(S\).

### Vertical divisor

[Ambro, Theorem 0.2](https://arxiv.org/pdf/math/0308143), applied to \((X,0)\) and \(K_X\sim_{\mathbb Q}f^*0\), gives an effective boundary \(B_S\) for which \((S,B_S)\) is klt. This applies to the original base \(S\). A normal curve is smooth and a klt surface is \(\mathbb Q\)-factorial, so \(S\) is \(\mathbb Q\)-factorial in both possible dimensions.

Choose an effective Cartier divisor \(B\) on \(S\) whose support contains the images of all negative components of \(V\). Increasing its multiplicity gives

\[
V+f^*B\geq0.
\tag{6}
\]

This also works for vertical divisors mapping to points. The left side remains numerically trivial over \(S\). [Lehmann, Numerical triviality and pullbacks, Theorem 1.2](https://arxiv.org/pdf/1109.4382) then gives an \(\mathbb R\)-Cartier divisor \(B'\) on \(S\) with

\[
V+f^*B\equiv f^*B'.
\tag{7}
\]

Thus \(L\) is numerically a pullback. No equidimensionality assumption has entered.

The kernel of \(q\) is a rational linear subspace: it is cut out by integral curve-intersection equations in a finite-dimensional rational divisor space. Applying the argument to a rational basis proves (3) for real classes.

## Relative cone and movable lift

Let

\[
C_S=\overline{\operatorname{Mov}}(X/S).
\]

The relative cone theorem applies because the fibres have dimension at most two. More precisely, [Li, Theorem 1.3 and the proof of Corollary 6.3](https://arxiv.org/pdf/2309.04673) provide a rational polyhedral cone \(Q\) inside the cone of actual relative movable divisors, whose fibrewise pseudo-automorphism translates cover the rational relative movable classes.

There are only finitely many such translates under the current hypothesis. Their union is closed. Taking closures of the covered rational points consequently gives

\[
\overline{\operatorname{Mov}}(X/S)
=\operatorname{Mov}(X/S)
=\bigcup_{g\in\operatorname{Bir}(X/S)}gQ.
\tag{8}
\]

This is a convex rational polyhedral cone, generated by actual relative movable classes. The use of actual movable generators matters: a weak fundamental domain in the rational hull alone would not immediately supply the sections needed below.

Choose finitely many relative movable Cartier divisors \(M_i\) whose classes generate \(C_S\). To justify this choice from rational generators, express each generator as a positive real combination of finitely many relative movable Cartier classes; the resulting rational linear system has a nonnegative rational solution. Clear denominators and the relative base-locus multiples.

Fix an ample integral divisor \(A_0\) on \(S\). For large enough \(n_i\),

\[
f_*\mathcal O_X(M_i)\otimes\mathcal O_S(n_iA_0)
\]

is globally generated. Its evaluation on \(X\) shows that

\[
L_i=M_i+n_i f^*A_0
\tag{9}
\]

has no divisorial base component. Hence each \(L_i\) is globally movable, and

\[
C_S=\operatorname{Cone}\bigl(q(L_1),\ldots,q(L_r)\bigr).
\tag{10}
\]

The twists in (9) can depend on \(i\). There are only finitely many of them, and no uniform twist over an infinite collection is being assumed.

## Constructing the absolute neighborhood

Put \(K=f^*N^1(S)_{\mathbb R}\), which is the kernel in (3). Choose rational ample classes \(A_1,\ldots,A_t\) such that \(A\) lies in the interior of their cone in \(N^1(S)_{\mathbb R}\). This is possible because the ample cone is open. Set

\[
C_K=\operatorname{Cone}(f^*A_1,\ldots,f^*A_t),
\qquad
P=\operatorname{Cone}(C_K,L_1,\ldots,L_r).
\tag{11}
\]

All its generators are movable, so \(P\) is rational polyhedral and contained in the absolute closed movable cone. The class \(D=f^*A\) is interior to \(C_K\) relative to \(K\).

Fix norms. Finite polyhedral generation in (10) supplies a constant \(C\) such that every \(w\in C_S\) has a presentation

\[
w=\sum_i a_iq(L_i),
\qquad
a_i\geq0,
\qquad
\sum_i a_i\leq C\lVert w\rVert.
\tag{12}
\]

One proof uses conic Carathéodory to restrict a presentation to linearly independent generators and takes the maximum inverse-matrix norm over the finitely many possible subsets. This also handles a cone with lineality.

For \(v\in\overline{\operatorname{Mov}}(X)\) tending to \(D\), its image \(q(v)\) belongs to \(C_S\) and tends to zero. Choose coefficients as in (12). Then

\[
r(v):=v-\sum_i a_iL_i\in K,
\qquad
r(v)\longrightarrow D.
\tag{13}
\]

Since \(D\) is relative interior to \(C_K\), we have \(r(v)\in C_K\) for every sufficiently close \(v\). Therefore \(v\in P\). This proves the neighborhood equality (2).

Apply the accepted Chern–Dickson theorem to \(P\subseteq\overline{\operatorname{Eff}}(X)\). Only finitely many marked ample-chamber interiors meet \(P\), and hence only finitely many meet \(U\). Homogeneity permits the same assertion in a projective neighborhood of the ray through \(D\).

## Consequence for a finite birational group

Let \(Z\) have finite \(\operatorname{Bir}(Z)\), and let \(D\neq0\) be rational and closed movable.

If \(D\) is big, local chamber finiteness is already the established big-cone result of [Kawamata, Theorem 2.6](https://arxiv.org/pdf/alg-geom/9701006).

If \(D\) is nonbig, the [rational boundary descent](general-exceptional-selection.md#rational-boundary-descent) gives a smooth marked model \(X\) on which \(D_X\) is nef. Under the accepted numerical semiampleness input, a positive multiple defines a contraction \(f:X\to S\), with \(0<\dim S<3\), and \(D_X=f^*A\) for an ample rational class \(A\) on \(S\). Birational conjugation identifies \(\operatorname{Bir}(X)\) with \(\operatorname{Bir}(Z)\), so the fibrewise subgroup is finite. The local theorem applies, and strict transform identifies its neighborhood with one in the original common divisor space.

More generally it applies at any real class that becomes a pullback of a real ample class under a contraction on a smooth marked model.

Thus an infinite sequence of distinct marked ample chambers, with normalized ample classes converging to \(D_\infty\neq0\), can have an accumulation point only if

\[
\begin{gathered}
D_\infty\in\overline{\operatorname{Mov}}(Z)\setminus\operatorname{Big}(Z),\\
\mathbb R_{\geq0}D_\infty\text{ is irrational},\\
D_\infty\notin
\bigcup_{X\ {\rm marked}}\ \bigcup_{\substack{f:X\to S\\0<\dim S<3}}
f^*\operatorname{Amp}(S).
\end{gathered}
\tag{14}
\]

The last line is interpreted in the common divisor space. It excludes some irrational directions as well as every rational one.

This restriction is stronger than finiteness of chambers incident to a prescribed rational ray. It rules out all nearby approaching chambers by an explicit absolute polyhedral neighborhood.

## An envelope from actual flop lines

A second consequence of the accepted enumerative input describes precisely what a real boundary class would have to do if it has no nef model.

Fix an ample integral class \(H\) on the seed \(Z\). Let \(\mathcal W\) be the set of primitive numerical lines that actually occur as elementary flop rays on smooth marked models, oriented so that \(H\beta>0\). This is the set of actual global walls, not the larger set of rays having positive finite Gromov–Witten spectra.

For \(\beta\in\mathcal W\), let \(n_\beta(d)\) be its finite nonnegative virtual multiplicity spectrum and put

\[
w_\beta=\sum_{d>0}d\,n_\beta(d)\in\mathbb Z_{>0}.
\tag{15}
\]

These data can be read on \(Z\) with the chosen orientation. Indeed, the coefficientwise transformation in [Li–Ruan, Theorem A, Corollary A.1 and Proposition 2.9](https://arxiv.org/pdf/math/9803036) preserves the entire spectrum away from the exceptional line; crossing that line reverses its orientation. Starting at a model where the ray is contracted, transport along any finite flop path therefore leaves exactly one of its two orientations with a nonzero exceptional spectrum. That orientation is effective. The local positivity and finite multiplicities are [Wilson, Proposition 2.1](https://arxiv.org/pdf/alg-geom/9707008), already used in [the low-degree budget](general-dual-contact.md).

It follows that the hyperplane \(\beta^\perp\) meets no marked ample chamber: one of \(\pm\beta\) is effective on every model. Consequently the inversion set

\[
I_X=\{\beta\in\mathcal W:A_X\beta<0\},
\qquad A_X\in\operatorname{Amp}(X),
\tag{16}
\]

is independent of \(A_X\). Read an \(H\)-directed sequence from \(X\) to \(Z\). Each step removes one negative-\(H\) orientation, while all other wall orientations remain unchanged. Hence \(I_X\) is finite and is exactly the set of lines crossed by that sequence. In particular it is independent of the path.

The transformation formulas become

\[
\begin{aligned}
c_X&=c_Z+2\sum_{\beta\in I_X}w_\beta\beta,\\
F_X&=F_Z-\sum_{\beta\in I_X}\sum_{d>0}
n_\beta(d)(d\beta)^3,
\end{aligned}
\tag{17}
\]

where \(F_X(D)=D_X^3\). Distinct marked ample chambers have distinct inversion sets: equality would give equal Chern forms, contradicting the strict directed-flop comparison at an ample class.

### Real boundary formula

For every real \(D\in\overline{\operatorname{Mov}}(Z)\), define \(\mu(D)=\inf_X c_X(D)\), with all smooth marked models included. Then

\[
\boxed{
\begin{aligned}
\mu(D)
&=c_Z(D)-2\sum_{\beta\in\mathcal W}
w_\beta(-D\beta)_+,\\
\operatorname{vol}(D)
&=D_Z^3+
\sum_{\beta\in\mathcal W}\sum_{d>0}
n_\beta(d)(-dD\beta)_+^3.
\end{aligned}}
\tag{18}
\]

Both sums converge. Here \(x_+=\max\{x,0\}\).

To prove this, take \(\epsilon_j\downarrow0\) avoiding the countably many wall values \(-D\beta/(H\beta)\). Each \(D_j=D+\epsilon_jH\) is in the interior of the big movable cone and avoids every actual flop hyperplane, so it is ample on a marked model \(X_j\). Its inversion set is

\[
I_j=\{\beta:D\beta+\epsilon_jH\beta<0\}.
\]

These finite sets increase to \(J(D)=\{\beta:D\beta<0\}\). Evaluating the first formula in (17) at \(D\), rather than only at \(D_j\), gives

\[
0\leq c_{X_j}(D)
=c_Z(D)-2\sum_{\beta\in I_j}w_\beta(-D\beta).
\]

Thus the increasing first sums converge and are bounded by \(c_Z(D)/2\). For any other marked model, its finite inversion sum has value at least the first expression in (18). The \(X_j\) evaluations tend to that value, proving the infimum formula. For cubes, apply (17) to \(D_j\), use volume continuity, and pass to the limit by monotone convergence of the nonnegative summands.

### Attainment and the remaining irrational case

For a real closed movable class,

\[
\boxed{
\begin{aligned}
&D\text{ is nef on a smooth marked model}\\
&\quad\Longleftrightarrow
J(D)=\{\beta\in\mathcal W:D\beta<0\}\text{ is finite}\\
&\quad\Longleftrightarrow
\mu(D)\text{ is attained by some }c_X(D).
\end{aligned}}
\tag{19}
\]

If \(D\) is nef on \(X\), every \(\beta\) with \(D\beta<0\) must have its opposite orientation effective on \(X\). Thus \(J(D)\subseteq I_X\) is finite. Conversely, if \(J(D)\) is finite, all sufficiently small generic \(D+\epsilon H\) have exactly the inversion set \(J(D)\), hence belong to the same ample chamber. Closedness puts \(D\) in that model's nef cone. Its Chern form attains (18). If \(J(D)\) is infinite, every finite inversion set misses a strictly negative term, so its Chern value is strictly larger than \(\mu(D)\).

For a real nonbig closed movable class, (18) also gives

\[
D_Z^3\leq0,
\qquad
D_Z^3=0
\quad\Longleftrightarrow\quad
D\in\operatorname{Nef}(Z).
\tag{20}
\]

In the equality case every negative wall contribution vanishes. The classes \(D+\epsilon H\) therefore have the seed's empty inversion set and lie in its ample chamber; their limit is nef on \(Z\).

If \(J(D)\) is infinite, the precise necessary summability conditions are

\[
\sum_{\beta\in J(D)}w_\beta(-D\beta)\leq\frac{c_Z(D)}2,
\qquad
\sum_{\beta,d}n_\beta(d)(-dD\beta)_+^3
=\operatorname{vol}(D)-D_Z^3.
\tag{21}
\]

Because the weights are positive integers, the negative pairings tend to zero along any sequence of distinct elements of \(J(D)\). Rational \(D\) cannot have this behavior, consistently with the earlier rational descent theorem. Irrational classes can admit arbitrarily small nonzero integral-lattice pairings, and the sums in (21) do not rule them out.

In particular, an unattained value \(\mu(D)=0\) is not an equality \(c_X(D)=0\) on a fixed model. The real Chern-null nefness theorem applies to the latter. Replacing it by the former would assume the missing attainment.


## The Chern contact that remains

The earlier affine estimate supplies, for a fixed very ample class \(H\) and \(\nu=H^2\),

\[
c_X+6\nu\in\overline{\operatorname{Eff}}(Z)^\vee.
\tag{22}
\]

Distinct marked ample chambers have distinct integral Chern forms, and these forms are nonnegative on the common closed movable cone. If infinitely many chambers exist, their values on \(H\) are therefore unbounded: bounded values would place integral forms in a compact dual-cone slice.

Choose a subsequence, write \(t_n=c_{X_n}(H)\to\infty\), and take an ample-on-\(X_n\) class \(A_n\), normalized in a compact section of the closed movable cone. The directed flop comparison gives \(c_{X_n}(A_n)\leq c_Z(A_n)\). Passing to subsequences produces

\[
\frac{c_{X_n}}{t_n}\longrightarrow\ell_\infty,
\qquad
A_n\longrightarrow D_\infty,
\qquad
\ell_\infty(D_\infty)=0,
\qquad
\ell_\infty\in\overline{\operatorname{Eff}}(Z)^\vee.
\tag{23}
\]

The construction here now forces the contact direction in (23) into the residual set (14) when \(\operatorname{Bir}(Z)\) is finite. A rational fibration direction can no longer serve as the contact point of such an infinite chamber sequence.

What is still missing is control of the residual irrational nonbig directions that are not contained in any contraction face of this kind. The argument supplies no global finite cover of them and no bound for the minimized first-twist cohomology defect. The unrestricted target therefore remains unresolved.
