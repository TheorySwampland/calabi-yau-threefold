# Refining a divergent contact to one movable ray

Date: 2026-10-27. Status: a face-refinement argument for the zero-initial-volume-slope divergent branch. It produces an actual finite crepant reduction with a single noneffective movable face ray and unique movable lift, without a rational-rank assumption or a restriction on the actual flop centers or residue contacts. The target need not be the target obtained by contracting the entire original supporting face. The deductions await independent mathematical review; zero Chern infimum alone and unrestricted deformation finiteness remain unresolved.

## Result

Let \(X\) be a smooth strict projective Calabi–Yau threefold with finite \(\operatorname{Bir}(X)\). Work in the actual smooth-wall system of [the divergent-face reduction](general-divergent-face-reduction.md). Thus \(0\ne D\in\overline{\operatorname{Mov}}(X)\) is nonbig, \(H\) is an integral ample seed class, and

\[
a_\beta=-D\beta>0,\qquad h_\beta=H\beta>0,
\qquad
\sum_{\beta\in J_D}W_\beta a_\beta h_\beta^2=\infty.
\tag{1}
\]

Assume the explicit zero-slope condition

\[
\operatorname{vol}(D+tH)=o(t).
\tag{2}
\]

Let \(\mathcal E_D=\ker\xi_D\) be the finite-energy hyperplane, and put

\[
F=\overline{\operatorname{Eff}}(X)\cap\mathcal E_D,
\qquad G=F\cap\overline{\operatorname{Mov}}(X),
\qquad S=\operatorname{span}_{\mathbb R}G.
\tag{3}
\]

The divergent-face theorem supplies all the actual primes \(E_1,\ldots,E_k\) in \(F\), their numerical independence, and

\[
F=G+\sum_{i=1}^k\mathbb R_{\ge0}[E_i],
\qquad G\cap\operatorname{Eff}(X)=\{0\}.
\tag{4}
\]

Here \(\operatorname{Eff}\) denotes actual real effectivity, without taking a closure.

**Theorem.** There is a linear functional \(\eta\) on \(\operatorname{span}F\), nonnegative on \(F\), such that the relatively exposed face

\[
F^\dagger=F\cap\ker\eta
\tag{5}
\]

has the form

\[
\boxed{
F^\dagger=\mathbb R_{\ge0}D+
\sum_{i\in I}\mathbb R_{\ge0}[E_i],
\qquad
F^\dagger\cap\overline{\operatorname{Mov}}(X)
=\mathbb R_{\ge0}D,
}
\tag{6}
\]

where \(I=\{i:\eta(E_i)=0\}\). In particular \(D\) spans an extremal ray of the entire pseudoeffective cone. Neither global exposedness of that ray nor rationality of \(\eta\) is asserted.

Run the accepted effective log minimal-model program for a small rational multiple of \(\sum_{i\in I}E_i\). It contracts exactly those primes and produces an actual projective \(\mathbb Q\)-factorial canonical threefold \(T^\dagger\), with \(K_{T^\dagger}\sim0\). On this target, the image of \(F^\dagger\) is the face

\[
\boxed{
F^\dagger_{T^\dagger}=\mathbb R_{\ge0}D_{T^\dagger},
\qquad
F^\dagger_{T^\dagger}\cap\operatorname{Eff}(T^\dagger)=\{0\}.
}
\tag{7}
\]

Every class of this ray has a unique closed movable lift to \(X\). For every big class \(A\) on \(T^\dagger\),

\[
\boxed{
\operatorname{vol}_{T^\dagger}(D_{T^\dagger}+tA)=o(t),
\qquad
\frac{\operatorname{vol}_{T^\dagger}(D_{T^\dagger}+tA)}{t^2}
\longrightarrow\infty.
}
\tag{8}
\]

Consequently \(D_{T^\dagger}\) is not nef on any projective \(\mathbb Q\)-factorial small modification of \(T^\dagger\).

No assumption \(\mu(D)=0\), full rational rank, residue avoidance, smooth irreducible centers, or ordinary flop geometry is used. If \(\mu(D)=0\) also holds, the limiting form \(Q_{\mathcal E}\) descends through this program because the contracted primes lie in its radical, exactly as in the earlier full-face reduction. The numerical face and volume conclusions do not require that additional hypothesis.

## A finite transverse wall moment

The [stronger movable-face moment](general-reduced-face-geometry.md#rational-directions-in-a-movable-lift-fiber) gives

\[
\sum_{\beta\in J_D}W_\beta h_\beta(U\beta)^2
\le HU^2<\infty
\qquad(U\in G).
\tag{9}
\]

For clarity, this is a consequence of actual movability on each changing model. The limiting form \(Q_{\mathcal E}\) is negative semidefinite on \(\mathcal E_D\), and every \(U\in G\) is radical. If \(L_t=(D+tH)_{Y_t}\) is ample on the selected smooth model, then

\[
\begin{aligned}
Q_t(U,U)
&=L_tU_{Y_t}^2\\
&=t\left(HU^2-\sum_{a_\beta>th_\beta}
W_\beta h_\beta(U\beta)^2\right)
-\sum_{a_\beta\le th_\beta}
W_\beta a_\beta(U\beta)^2\ge0.
\end{aligned}
\tag{10}
\]

Taking increasing finite heads proves (9). Differences and finite linear combinations extend the finiteness of the series to all of \(S\). Therefore

\[
\Gamma_H(U,V)=
\sum_{\beta\in J_D}W_\beta h_\beta(U\beta)(V\beta)
\qquad(U,V\in S)
\tag{11}
\]

is a well-defined positive-semidefinite bilinear form. Define the linear functional

\[
\eta_D(U)=HDU-\Gamma_H(D,U)
=HDU+\sum_{\beta\in J_D}W_\beta a_\beta h_\beta(U\beta).
\tag{12}
\]

Absolute convergence in (12) follows from Cauchy–Schwarz in (11), using the established finite first wall moment

\[
\Gamma_H(D,D)=\sum_\beta W_\beta h_\beta a_\beta^2<\infty.
\tag{13}
\]

## The null class is exposed within the movable face

The boundary positive-product identity and (2) give

\[
HD^2=\sum_\beta W_\beta h_\beta a_\beta^2
=\Gamma_H(D,D)>0.
\tag{14}
\]

The strict inequality uses the nonempty negative wall set. Thus \(D\) is a positive vector for the fixed ample Hodge form \(q_H(U,V)=HUV\). A nonzero \(U\in G\) satisfies \(HU^2\ge\Gamma_H(U,U)\ge0\) by (9), and \(H^2U>0\) because it is nonzero and pseudoeffective. Hence \(U\) lies in the same closed positive component of this Lorentz form as \(D\). Hodge index and Cauchy–Schwarz yield

\[
\begin{aligned}
HDU
&\ge\sqrt{HD^2\,HU^2}\\
&\ge\sqrt{\Gamma_H(D,D)\,\Gamma_H(U,U)}\\
&\ge\Gamma_H(D,U).
\end{aligned}
\tag{15}
\]

If equality holds between the first and last quantities, equality in the Hodge inequality with the positive vector \(D\) forces \(U\) to be proportional to \(D\). The proportionality factor is positive. Conversely (14) gives \(\eta_D(D)=0\). Therefore

\[
\boxed{
\eta_D\ge0\text{ on }G,
\qquad
G\cap\ker\eta_D=\mathbb R_{\ge0}D.
}
\tag{16}
\]

This is the additional conclusion supplied by the zero initial slope. It does not say that the whole original movable face \(G\) is a ray. Classes outside the distinguished ray have strictly positive \(\eta_D\)-value.

## Actual positive curves extend the new normal

For generic \(t>0\), define a functional on the common divisor space by

\[
\eta_t(U)=\frac1tL_tD_{Y_t}U_{Y_t}
=\frac1tQ_t(D,U).
\tag{17}
\]

It is nonnegative on the entire pseudoeffective cone. Indeed, the strict transform \(D_{Y_t}\) remains closed movable. Approximate it by positive combinations of linear systems with no fixed divisors. Intersecting a general member of such a system with any given prime divisor gives an effective curve cycle; its intersection with the ample \(L_t\) is nonnegative. Taking limits and then taking the closure of the effective divisor cone proves

\[
\eta_t\in\overline{\operatorname{Eff}}(X)^\vee.
\tag{18}
\]

The restriction of \(\eta_t\) to \(S\) converges to \(\eta_D\). To see this directly, put \(u_\beta=U\beta\). The boundary curve functional annihilates \(\mathcal E_D\), so for \(U\in S\),

\[
D^2U=\sum_\beta W_\beta a_\beta^2u_\beta.
\]

The actual wall formula gives

\[
\eta_t(U)=HDU+
\sum_{a_\beta>th_\beta}W_\beta a_\beta h_\beta u_\beta
+\frac1t\sum_{a_\beta\le th_\beta}W_\beta a_\beta^2u_\beta.
\tag{19}
\]

On the tail, \(a_\beta/t\le h_\beta\). The difference between (19) and (12) is bounded in absolute value by

\[
\sum_{a_\beta\le th_\beta}W_\beta a_\beta h_\beta|u_\beta|
\longrightarrow0,
\tag{20}
\]

using the absolute convergence already proved. This establishes convergence on \(S\), equivalently convergence in its finite-dimensional dual space.

The functionals \(\eta_t\) need not converge on all of \(F\): their values on its fixed prime generators can diverge. Finiteness of those generators nevertheless supplies an extension of their limit on \(S\). Set \(V=\operatorname{span}F\) and consider the polyhedral cone

\[
\mathcal C=\{\lambda\in V^*:\lambda(E_i)\ge0
\text{ for }1\le i\le k\}.
\tag{21}
\]

The image of a polyhedral cone under a linear map is polyhedral and closed; this follows, for example, by eliminating the finitely many auxiliary variables in its defining linear inequalities. Apply this fact to restriction \(V^*\to S^*\). Every \(\eta_t|_V\) lies in \(\mathcal C\) by (18), and their restrictions to \(S\) converge to \(\eta_D\). Hence there is \(\eta\in\mathcal C\) with

\[
\eta|_S=\eta_D.
\tag{22}
\]

Equations (4), (16), and (21) make \(\eta\) nonnegative on \(F\). A class \(U+\sum_i c_iE_i\), with \(U\in G\) and \(c_i\ge0\), has zero \(\eta\)-value exactly when \(U\in\mathbb R_{\ge0}D\) and every index with \(c_i>0\) has \(\eta(E_i)=0\). This proves (6).

The construction deliberately extends the normal only to \(\operatorname{span}F\). It does not claim a global nonnegative extension to the entire pseudoeffective cone. Nevertheless \(F^\dagger\) is a closed face of \(F\), and therefore a face of the entire pseudoeffective cone.

## The distinguished ray is extremal in the full cone

One can prove extremality without an exposedness assumption on the ray. Suppose

\[
D=A+B,\qquad A,B\in\overline{\operatorname{Eff}}(X).
\tag{23}
\]

Since \(D\in F^\dagger\) and \(F^\dagger\) is a face, both summands lie in \(F^\dagger\). By (6),

\[
A=aD+E_A,\qquad B=bD+E_B,
\qquad a,b\ge0,
\qquad E_A,E_B\ge0\text{ supported on the }E_i.
\]

Thus \((1-a-b)D=E_A+E_B\). If \(1-a-b>0\), then \(D\) is actually real effective, contradicting (4). If \(1-a-b<0\), a negative nonzero pseudoeffective class equals an effective class, contradicting pointedness of the pseudoeffective cone. Therefore \(a+b=1\) and \(E_A=E_B=0\). Both summands in (23) lie on the distinguished ray, proving extremality.

## A finite contraction of the refined fixed support

Let \(E^\dagger=\sum_{i\in I}E_i\). If \(I\) is empty, take \(T^\dagger=X\). Otherwise the proof in [the finite radical-face reduction](general-radical-face-attainment.md#contracting-the-finite-fixed-part) applies to this smaller support. Numerical independence of the original primes and the face property give

\[
|mE^\dagger|=\{mE^\dagger\},\qquad
\kappa(E^\dagger)=0.
\tag{24}
\]

The good minimal-model program for \((X,\epsilon E^\dagger)\), for sufficiently small rational \(\epsilon>0\), is crepant and contracts all and only these prime components. Its final effective semiample transform has Iitaka dimension zero and therefore vanishes.

For completeness, relative exposedness is enough to follow the face through this program. The global normal \(\xi_D\) annihilates every contracted prime and descends to each target. Its zero face is the image of the preceding \(F\): pullback of a pseudoeffective target class is pseudoeffective and has the same normal value. The second functional \(\eta\), defined on the span of that face, also annihilates every contracted prime. It descends there and remains nonnegative, again by pseudoeffectivity of pullback. Small modifications preserve both divisor cones and these identifications. Consequently the image of \(F^\dagger\) at every step is the zero face of the descended second functional inside the zero face of the first.

The image of \(D\) remains nonzero and movable. At a divisorial step \(f:Y\to Y'\) with exceptional prime \(E\), write

\[
D_Y=f^*D_{Y'}-mE,\qquad m\ge0.
\tag{25}
\]

The sign follows from movability on a family of contracted curves covering \(E\). If \(D_{Y'}=0\), (25) contradicts nonzero pseudoeffectivity of \(D_Y\). The descended face remains proper, so this image is nonbig. Formula (6) now gives the single ray in (7).

There is no actual prime divisor in the final ray face. Such a prime could be followed backwards as a strict transform: at a divisorial step its total pullback differs from its strict transform by the contracted direction, annihilated by both normals. It would give an actual prime in \(F^\dagger\), hence one of the \(E_i\) with \(i\in I\), all of which were contracted. This is impossible. A real effective divisor in a face has every prime component in that face, proving the second assertion in (7).

## Unique lift and the volume obstruction

Let \(\pi\) denote the numerical quotient to \(T^\dagger\). If a closed movable source class \(M\) pushes forward to \(cD_{T^\dagger}\), then the two descended normals show successively that \(M\in F\) and \(M\in F^\dagger\). Formula (6) makes \(M\) a multiple of \(D\), and \(\pi(D)\ne0\) forces

\[
M=cD.
\tag{26}
\]

This is uniqueness among all closed movable source lifts, not only among a previously chosen set of lifts. It is a statement for the refined target; it does not assert uniqueness for the target of the earlier full-face contraction.

Choose the simultaneous smooth morphism model \(g:Y\to T^\dagger\) from [the reduced-face geometry](general-reduced-face-geometry.md#exceptional-square-rigidity), using the strict transform of one sufficiently divisible ample target divisor. The pullback \(g^*D_{T^\dagger}\) lies in the transported refined face. Its divisorial positive part is movable, belongs to that face, and pushes forward to \(D_{T^\dagger}\). Hence (26) identifies it exactly:

\[
P_\sigma(g^*D_{T^\dagger})=D_Y.
\tag{27}
\]

The source zero slope says \(\langle D_Y^2\rangle=0\). Positive products are unchanged when the divisorial negative part is removed, so

\[
\left\langle(g^*D_{T^\dagger})^2\right\rangle
=\langle D_Y^2\rangle=0.
\tag{28}
\]

The boundary positive-product limit, volume differentiation in any big perturbing direction, and birational invariance of volume now give the first part of (8), exactly as in [the initial-slope transport proof](general-reduced-face-geometry.md#transfer-of-the-initial-slope). This does not identify a target wall system or a target volume Hessian.

The [quadratic-ratio transport](general-reduced-face-geometry.md#transfer-of-quadratic-ratio-divergence) applies to every such finite contraction, with no uniqueness or rational-rank hypothesis. Explicitly, \(g^*D_{T^\dagger}=D_Y+N\) with \(N\ge0\) exceptional. An ample target perturbation can be pulled back and decreased by a sufficiently small effective relatively antiample exceptional divisor to obtain an ample perturbation on \(Y\). Volume monotonicity bounds target volume below by the source volume, whose ratio to \(t^2\) diverges. A general big perturbation numerically dominates a positive multiple of an ample one. This proves the second part of (8).

Finally, if \(D_{T^\dagger}\) became nef on a projective \(\mathbb Q\)-factorial small modification, choose an ample class there. Its inward volume is the cubic polynomial of that nef class and the ample perturbation. The zero initial slope makes the linear coefficient vanish; nonbigness makes the constant coefficient vanish. The polynomial is then \(O(t^2)\), contradicting (8). This proves nonattainment.

## Remaining scope

The argument uses the actual positivity of \(L_tD_{Y_t}\) on effective divisors and the fixed ample Hodge form. It does not infer a rational selector from Chern values or assume a nef endpoint. It replaces the earlier need to control every movable lift over the full-face target by selecting a smaller face before running the finite contraction.

The zero-slope condition (2) remains essential to the proof: it is precisely the equality in (14) that makes the new functional vanish on \(D\). Zero Chern infimum has not been shown to imply (2). The positive-slope divergent branch, uniqueness over the original full-face target, and production of a rational or effective class on the surviving irrational ray remain open. The resulting nef-attainment obstruction is compatible with the existence of the original source and is not a deformation-finiteness conclusion.

## A frozen smooth exceptional surface

The following separate lemma concerns a prime divisor that becomes numerically invisible to the remaining directed walls. It is not needed for the face-refinement theorem.

Suppose \(\mu(D)=0\), let \(E\) be one of the exceptional primes in the original divergent face, and assume that \(E\) has finite support on the actual \(D\)-negative wall set. Choose a sufficiently late smooth model \(Y\), after all walls with \(E\beta\ne0\) have been crossed, and assume that its transform \(E_Y\) is smooth. Then

\[
D_Y^2E_Y=0,
\qquad D_YE_Y^2=0.
\tag{29}
\]

Indeed, the first quantity equals the boundary positive-product functional evaluated on \(E\), which vanishes on \(\mathcal E_D\). The second equals \(Q_{\mathcal E}(E,E)=0\), using the zero-Chern radical conclusion. All remaining wall corrections involving \(E\) vanish. Adjunction, with \(\alpha=D_Y|_{E_Y}\), therefore gives

\[
\alpha^2=0,
\qquad \alpha K_{E_Y}=0.
\tag{30}
\]

If \(E_Y^3=K_{E_Y}^2>0\), surface Hodge index makes the orthogonal complement of \(K_{E_Y}\) negative definite. Equation (30) then forces \(\alpha\equiv0\). Any finite \(E_Y\)-directed crepant program is consequently \(D\)-trivial: each negative center is contained in the current support of \(E_Y\), the degree of \(D\) on it is zero, and equality of pullbacks through a \(D\)-trivial step preserves numerical triviality on the transformed support. Thus a frozen smooth exceptional divisor of positive cube can be removed without changing the class under numerical pullback.

There is also a termination statement when the remaining flops are ordinary Atiyah flops. An ordinary center with \(EC=0\) either misses \(E\), or is a \((-2)\)-curve on the smooth surface \(E\). In the latter case the common blowup identifies the two surface transforms isomorphically, and restriction changes by

\[
\alpha\longmapsto\alpha+(\alpha C)C,
\qquad C^2=-2,
\qquad K_EC=0.
\tag{31}
\]

To justify the surface identification, the blowup along the Cartier curve \(C\subset E\) is the identity on its strict transform. Its intersection with the exceptional quadric has bidegree \((1,1)\), since both center multiplicities are one and \(EC=0\). The other blowdown is also an isomorphism on this surface. The usual common-blowup divisor formula then gives (31).

If this fixed smooth surface is birationally ruled over a curve \(B\) of positive genus, its ruling defines a morphism \(E\to B\). Every rational curve is vertical, because a rational curve cannot dominate \(B\). Thus its \((-2)\)-curves are contained in finitely many reducible fibres. They span a negative-definite subspace: a fibre intersection matrix is negative semidefinite with kernel generated by the whole fibre, whereas the \((-2)\)-components cannot comprise the whole fibre, since \(K_E\) has degree \(-2\) on a ruling fibre and degree zero on each such component. The integral reflection group generated by these roots is therefore finite.

Under the fixed surface identifications, every directed step touching \(E\) changes \(\alpha\) by a reflection from this finite group. For any fixed ample surface class \(A_E\), (31) changes its degree by

\[
(\alpha C)(A_EC)<0.
\tag{32}
\]

A finite reflection orbit cannot contain an infinite strictly decreasing sequence of these degrees. Hence only finitely many late directed ordinary flops can touch such an \(E\). This statement does not require finiteness of the ambient birational group once the stated surface and tail hypotheses hold.

The remaining smooth-surface case is rational \(E\) with \(K_E^2\le0\); singular surfaces require additional control as well. Negative exceptional cube is not excluded in compact Calabi–Yau geometry: [Wilson, Section 2](https://arxiv.org/pdf/1706.01268#page=7) includes exceptional conic bundles with negative cube. No compact realization of the required infinite frozen-surface tail with finite birational group, and no global exclusion of it, is supplied here.

Continuation (2026-10-27): the [infinite logarithmic budget](general-positive-slope-wall-selection.md) controls arbitrary residue contact and centers in the divergent branch with zero Chern infimum. It gives cofinal bounded exceptional incidence vectors and rational-annihilator concentration, and improves the positive-slope transverse error. It does not eliminate a sparse charged tail or prove that zero Chern infimum forces zero volume slope.
