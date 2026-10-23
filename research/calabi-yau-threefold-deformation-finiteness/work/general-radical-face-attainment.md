# Finite divisorial reduction of the radical face

Date: 2026-10-23.

Status: a new global description and contraction of the effective divisorial part of the exposed radical face. It does not prove nef attainment or deformation finiteness. Independent mathematical review remains pending.

Subsequent update: the [rational-displacement theorem](general-canonical-radical-selection.md) bounds rational directions in the span of the source radical movable face by \(\rho-r(D)\). In the one-prime, full-rational-rank reduction it makes the movable lift unique and linear. When the contraction source lies in the original smooth model system, boundary positive products transfer zero first volume slope to the canonical target. No target wall system or Hessian identification is asserted.

## Result

Use the setup of [the global cone theorem](general-global-chamber-selection.md). Thus \(X\) is a smooth strict projective Calabi–Yau threefold, \(\operatorname{Bir}(X)\) is finite, and \(0\ne D\in K=\overline{\operatorname{Mov}}(X)\) is a nonbig contact with infinitely many negative walls, finite full second wall energy, and \(\operatorname{vol}(D+tH)=o(t)\). Write \(P=\overline{\operatorname{Eff}}(X)\) and

\[
B=B_D,\qquad R=\operatorname{rad}B,\qquad d=\dim R,
\qquad F=P\cap R.
\tag{1}
\]

The preceding theorem gives

\[
B(K,P)\ge0,\qquad D\in R,
\qquad F=P\cap\ker B(H,-),
\tag{2}
\]

and excludes every nonzero actually effective movable class from \(F\). Here and below \(\operatorname{Eff}(X)\) denotes the unclosed cone of classes of effective real divisors.

**Theorem.** There are finitely many prime divisors \(E_1,\ldots,E_k\) with classes in \(F\). Their classes are linearly independent, and

\[
\begin{aligned}
F\cap\operatorname{Eff}(X)
&=\sum_{i=1}^k\mathbb R_{\ge0}[E_i],\\
F&=(F\cap K)+\sum_{i=1}^k\mathbb R_{\ge0}[E_i],\\
k&\le d-1.
\end{aligned}
\tag{3}
\]

The second equality is a Minkowski sum, not an assertion that every such presentation is unique.

There is a finite sequence of crepant small modifications and divisorial contractions

\[
X\dashrightarrow T
\tag{4}
\]

to a projective \(\mathbb Q\)-factorial canonical threefold with trivial canonical divisor. It contracts exactly the prime divisors \(E_i\). Under the induced numerical quotient, the bilinear form descends to \(B_T\), with

\[
\operatorname{rank}B_T=\operatorname{rank}B,
\qquad \dim\operatorname{rad}B_T=d-k.
\tag{5}
\]

The transformed class \(D_T\) remains nonzero, nonbig, movable, and radical. The descended global mixed inequality holds:

\[
B_T\bigl(\overline{\operatorname{Mov}}(T),
\overline{\operatorname{Eff}}(T)\bigr)\ge0.
\tag{6}
\]

Finally, the whole descended radical face is movable and contains no nonzero actually effective class:

\[
F_T:=\overline{\operatorname{Eff}}(T)\cap\operatorname{rad}B_T
\subseteq\overline{\operatorname{Mov}}(T),
\qquad
F_T\cap\operatorname{Eff}(T)=\{0\}.
\tag{7}
\]

This removes the fixed-divisor ambiguity left by the preceding global theorem. It reduces the residual face to an entirely movable, entirely noneffective face after finitely many explicitly identified divisorial directions have been removed. The target can be singular; no smooth finite-energy wall realization or Chern envelope on \(T\) is asserted.

## A pencil excludes a divisor relation

Suppose that distinct primes \(E_1,\ldots,E_s\) lie in \(F\) and have numerically dependent classes. Since their classes are integral, there is a rational dependence. Intersecting with an ample square shows that it has both signs. After clearing denominators it takes the form

\[
A\equiv B',
\tag{8}
\]

where \(A\) and \(B'\) are nonzero effective integral combinations of the \(E_i\) with disjoint prime supports.

Because \(H^1(X,\mathcal O_X)=0\), the group of numerically trivial line bundles is finite. Thus a positive multiple of (8) is a linear equivalence. The two effective representatives generate a pencil with no fixed prime divisor. Its nonzero numerical class is both movable and actually effective. It lies in \(F\), since that face contains all the \(E_i\). This contradicts the controlled-null exclusion from the global theorem.

Consequently every finite collection of primes in \(F\) is linearly independent. There can be at most \(d\) such primes, proving finiteness and independence.

If an effective real divisor has class in \(F\), apply the supporting functional \(B(H,-)\) to its prime decomposition. Every summand is nonnegative and their sum is zero. Each component therefore belongs to \(F\), so it is one of the \(E_i\). This proves the first equality in (3).

In particular, if \(E=\sum_iE_i\), every effective divisor linearly equivalent to \(mE\) has support in this same finite list. Numerical independence forces its coefficient at every \(E_i\) to be \(m\). Hence

\[
|mE|=\{mE\}\quad(m\ge1),\qquad \kappa(E)=0.
\tag{9}
\]

## The entire face has a finite fixed part

For an arbitrary \(L\in F\), take its divisorial Zariski decomposition

\[
L=P_\sigma(L)+N_\sigma(L).
\tag{10}
\]

The positive part is closed movable, the negative part is an effective real divisor with finite support, and both parts are pseudoeffective. These are the properties in [Lehmann, Definition 2.1 and Proposition 2.3(1)](https://sites.bc.edu/lehmann/wp-content/uploads/sites/36/2019/12/movcone.pdf), which records the corresponding results of Nakayama.

Since \(F\) is a face of \(P\), both summands of (10) belong to \(F\). The negative part is therefore supported on the \(E_i\), while the positive part lies in \(F\cap K\). The reverse inclusion follows from convexity of the face. This proves the second equality in (3).

Thus the fixed part of an arbitrary real class in the face cannot introduce further prime directions, including at irrational noneffective points. The remaining variation is entirely in the closed movable part of the face.

## Contracting the finite fixed part

If \(k=0\), take \(T=X\). Otherwise choose a small positive rational \(\epsilon\) such that \((X,\epsilon E)\) is klt. Run a good threefold minimal model program for

\[
K_X+\epsilon E\sim_{\mathbb Q}\epsilon E.
\tag{11}
\]

The threefold effective log minimal-model and log-abundance inputs are the same inputs already used in [actual real-effective descent](general-wall-attainment.md#actual-real-effectivity); their validity is not re-audited here. They apply to this effective rational boundary without assuming that it is movable.

Every step is \(K\)-trivial. The successive models remain \(\mathbb Q\)-factorial and canonical with trivial canonical divisor, although they need not remain smooth. A divisor contracted at an \(E\)-negative step must be a component of the current transform of \(E\): a family of contracted curves covering a different prime divisor cannot have negative intersection with an effective divisor whose support does not contain that prime.

The final transform \(E_T\) is effective and \(K_T+\epsilon E_T\) is semiample. Its Iitaka dimension is the unchanged value zero from (9). A semiample divisor of Iitaka dimension zero is \(\mathbb Q\)-linearly trivial. Since \(K_T\sim0\), the effective divisor \(E_T\) must vanish. All the \(E_i\), and no other prime divisors, are therefore contracted. There are exactly \(k\) divisorial steps; the other steps are small.

This argument does not require a smooth crepant model mapping to \(T\). The cone and bilinear-form statements can be transported through the program one step at a time.

## Descent through one divisorial step

Suppose that

\[
f:Y\longrightarrow Y'
\tag{12}
\]

is one divisorial step, with exceptional prime \(S\). Assume inductively that the current bilinear form satisfies the global mixed inequality and that the current contact is nonzero, nonbig, movable, and radical. The class of \(S\) lies in the radical, because it is the transform of one of the \(E_i\).

The numerical splitting

\[
N^1(Y)_\mathbb R=f^*N^1(Y')_\mathbb R\oplus\mathbb R[S]
\tag{13}
\]

therefore gives a well-defined quotient form

\[
B_{Y'}(U,V)=B_Y(f^*U,f^*V).
\tag{14}
\]

Its rank is unchanged and its radical dimension drops by one.

### Movable lift

Every closed movable class \(U\) on \(Y'\) has a closed movable lift \(M\) on \(Y\) differing from \(f^*U\) by a multiple of \(S\). For a rational movable class represented by a system without fixed divisors, take the strict-transform system and remove its exceptional multiplicity. For a convergent sequence of such classes \(U_j\), this gives

\[
M_j=f^*U_j-m_jS\in\overline{\operatorname{Mov}}(Y),
\qquad m_j\ge0.
\tag{15}
\]

Fix an ample divisor \(A\) on \(Y\). Since \(M_jA^2\ge0\) and \(SA^2>0\),

\[
0\le m_j\le\frac{f^*U_jA^2}{SA^2}.
\tag{16}
\]

The coefficients are bounded, so a subsequence converges to the required lift. Finite positive combinations of movable systems give the same argument for the full defining cone of movable classes.

For \(G\in\overline{\operatorname{Eff}}(Y')\), its pullback is pseudoeffective. As \(B_Y(S,-)=0\), (15) gives

\[
B_{Y'}(U,G)=B_Y(M,f^*G)\ge0.
\tag{17}
\]

Thus the global mixed inequality descends. The descended radical intersection is again a proper exposed face. Indeed, for an ample \(A'\), the functional \(B_{Y'}(A',-)\) cannot vanish identically: applying (17) to \(A'\pm\epsilon V\) would then put both signs of every \(B_{Y'}(V,-)\) in the pointed dual cone and force \(B_{Y'}=0\), contrary to its unchanged positive rank. The same two-sided variation shows that its zero face is exactly the pseudoeffective radical intersection. Small modifications preserve the pseudoeffective, movable, and actual effective cones by the codimension-one identification, so they also preserve this inequality and face description.

### Survival of the contact

Write the current movable class as

\[
D_Y=f^*D_{Y'}-mS.
\tag{18}
\]

Movability makes its intersection with a general contracted curve covering \(S\) nonnegative. Since \(S\) has negative intersection with that extremal ray, \(m\ge0\). Therefore

\[
f^*D_{Y'}=D_Y+mS
\tag{19}
\]

belongs to the current exposed radical face. In particular it is nonbig, so \(D_{Y'}\) is nonbig. Pushforward preserves movability, and (14) puts \(D_{Y'}\) in the descended radical.

If \(D_{Y'}=0\), then (18) makes the nonzero movable pseudoeffective class \(D_Y\) a nonpositive multiple of the effective class \(S\), which is impossible in the pointed pseudoeffective cone. Thus the contact stays nonzero.

The same properties persist under small modifications, where volumes and divisor cones are identified. Applying this at all \(k\) divisorial steps proves (5)–(6) and the assertions about \(D_T\). Since \(D_T\ne0\) remains in the radical,

\[
d-k\ge1,
\tag{20}
\]

giving the sharper bound in (3).

## The reduced face is entirely movable

At a divisorial step, pushforward maps the current radical face onto the next one: a pseudoeffective radical class downstairs has pseudoeffective pullback upstairs, and that pullback is radical by (13)–(14). Small modifications identify the faces. Thus the composite numerical quotient \(\pi\) satisfies

\[
\pi(F)=F_T.
\tag{21}
\]

It kills every \([E_i]\). Pushing forward the decomposition of the face in (3) consequently gives

\[
F_T=\pi(F\cap K)\subseteq\overline{\operatorname{Mov}}(T).
\tag{22}
\]

Suppose a prime divisor \(G_T\) had class in \(F_T\). Follow its strict transform backwards through the program. At a divisorial step, its total pullback differs from the strict transform only by a multiple of the exceptional radical class. Thus the strict transform remains radical; it also remains an effective prime. The resulting prime on \(X\) would belong to the complete list \(E_i\), but those primes are all contracted and cannot have a prime transform on \(T\). This is a contradiction.

There is therefore no prime divisor in \(F_T\). Any effective real divisor in that exposed face would have each of its prime components in the face, so it must be zero. This proves (7).

The numerical span of the original \(E_i\) also meets the closed movable cone only at zero: a nonzero movable class in that span would be killed by \(\pi\), contrary to the nonvanishing argument used in (18)–(19). The finite divisorial part is therefore a genuine removable part of the face, rather than a hidden movable direction.

## What this changes

The previous global theorem left open whether effective fixed divisors in \(P\cap\operatorname{rad}B_D\) could account for the irrational face. They now form a finite rational cone of independent classes, bounded in number by \(\dim\operatorname{rad}B_D-1\), and can all be removed by an actual crepant program. After that reduction, the entire surviving face is movable and noneffective.

This does not force the surviving face to contain a rational class. Nor is it a Picard-rank induction proving attainment: the canonical target has a descended global bilinear form, but no argument here reconstructs the original finite-energy smooth-wall system or its minimized Chern functional on that target. In the maximal-rank case \(\dim\operatorname{rad}B_D=1\), the theorem already says that no effective divisorial part exists, and the purely noneffective movable ray remains.

The other requested mechanism, deriving \(\operatorname{vol}(D+tH)=o(t)\) solely from a zero Chern infimum, remains unproved. The first-order limiting curve \(B_D(D,-)\) is known to be pseudoeffective-dual and to support the pseudoeffective cone, but the Chern-envelope identities do not presently force that curve functional to vanish. The reduction above uses the zero-slope hypothesis already established for the quadratic-contact branch and does not silently extend it to every zero-envelope contact.
