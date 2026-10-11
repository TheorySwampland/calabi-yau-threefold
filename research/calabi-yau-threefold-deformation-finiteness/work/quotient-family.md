# Quotient family reduction

Later continuation: [generic-cone folding](quotient-cone-action.md) makes finite strict CY deformation classes algebraically bounded and controls all Picard-rank-preserving free quotients. The unrestricted faithful-action case remains open; [cone criteria](quotient-cone-criterion.md) give further sufficient conditions.

The subsequent [cohomological transport theorem](quotient-kernel.md), [Chern-cone result](quotient-c2.md), and [restricted rank-three criterion](rank-three-quotient.md) control additional higher-rank sectors. They do not settle arbitrary finite quotients in every rank.

Date: 2026-10-12. Status: a topological reduction in every Picard rank and a deformation reduction for quotient Picard rank at most two. The rank-two extension is a deduction from Wilson's proof with the replacements below, not the literal statement of his theorem.

## Result

Use the input's strict Calabi–Yau convention: smooth connected complex projective threefolds with \(K_X\simeq\mathcal O_X\) and \(H^1(X,\mathcal O_X)=H^2(X,\mathcal O_X)=0\). Consider those with finite fundamental group, so their universal covers are simply connected strict Calabi–Yau threefolds.

Suppose the simply connected covers under consideration occupy finitely many smooth deformation classes. Then:

1. All their strict Calabi–Yau finite free quotients have finitely many underlying diffeomorphism types, in every Picard rank.
2. Those quotients with \(\rho(X)\le2\) have finitely many smooth deformation classes in the precise relation of the input. No restriction on the Picard rank of the covering threefold is needed.
3. The unresolved equivariant deformation step is consequently restricted to quotient Picard rank at least three, with bounded finite fundamental groups, finitely many integral cubic and \(c_2\) forms, and finitely many underlying smooth manifolds.

For conclusion 1, even finiteness of the covers' diffeomorphism types suffices. For conclusion 2, the proof only needs finitely many covering triples
\[
\left(H^2(Y,\mathbb Z),\ \mu_Y,\ c_Y\right),
\qquad
\mu_Y(u,v,w)=\int_Yuvw,\quad c_Y(u)=\int_Yc_2(Y)u.
\]
These weaker hypotheses are consequences of finite covering deformation classes. Neither conclusion assumes that a finite list of unpolarized deformation classes supplies an algebraically bounded collection of covers.

## Input from the order reduction

The established [finite quotient reduction](finite-quotient.md) proves, for every free finite action on a simply connected strict Calabi–Yau threefold \(Y\),
\[
|G|\mid
\iota_\chi(Y)^2
\left|\operatorname{GL}_{b_2(Y)}(\mathbb F_3)\right|,
\qquad
\iota_\chi(Y)
=
\gcd_{L\in\operatorname{Pic}(Y)}\chi(Y,L)>0.
\tag{1}
\]
The line-bundle Euler index is determined by \((\mu_Y,c_Y)\), since
\[
\chi(Y,L)=\frac{c_1(L)^3}{6}+\frac{c_2(Y)c_1(L)}{12}.
\tag{2}
\]
Thus finitely many such triples give a uniform integer bound \(B\) for all deck-group orders, including for covers with Euler characteristic zero.

The arithmetic stabilizer and integral transfer argument in that note also gives finitely many quotient triples
\[
\left(\operatorname{Pic}(X)/\operatorname{tors},\ \mu_X,\ c_X\right).
\tag{3}
\]
Its proof needs only a finite list of covering triples and the order bound. In particular it does not require a bounded polarized family representing every covering complex structure.

## The topological reduction

**Proposition.** Let \(M_1,\ldots,M_s\) be closed simply connected smooth six-manifolds, and fix an integer \(B\). The smooth quotients \(M_i/G\) arising from free actions with \(|G|\le B\) occupy finitely many diffeomorphism types.

**Proof.** There are finitely many abstract finite groups of order at most \(B\). For each fixed \(M_i\) and \(G\), Nabutovsky–Weinberger state finiteness of conjugacy classes of free \(G\)-actions on a simply connected manifold of even dimension greater than four. The precise source is Remark 2 following Theorem 1, preprint pp. 4–5, in [*Algorithmic aspects of homeomorphism problems*](https://arxiv.org/pdf/math/9707232), published in *Contemporary Mathematics* **231** (1999), 245–250, [DOI](https://doi.org/10.1090/conm/231/03363). The remark attributes the assertion to Sullivan–Wilkerson arithmeticity and surgery. It is a stated result with a brief explanation, rather than a separate numbered theorem with a full proof there.

This gives finitely many quotient homeomorphism types. It is enough to use the topological conclusion; no category ambiguity in the formulation of the cited remark needs to be resolved more strongly.

A fixed closed smoothable topological six-manifold \(N\) has finitely many smooth structures. In this dimension its marked smoothing classes are classified by
\[
[N,\operatorname{TOP}/O]\cong H^3(N;\mathbb Z/2),
\tag{4}
\]
a finite set. The dimensional connectivity statement is recorded in [Hambleton–Kreck, Remark 1.4](https://ms.mcmaster.ca/ian/papers/hambleton_kreck_revision.pdf), with reference to Kirby–Siebenmann, Theorem 5.4, p. 318. Forgetting the marking cannot increase the number. Therefore there are finitely many quotient diffeomorphism types. \(\square\)

Smooth deformation equivalence of covers gives finitely many underlying covering manifolds by Ehresmann's theorem. Applying (1) and the proposition proves conclusion 1.

There is a stronger formulation. On a strict Calabi–Yau threefold,
\[
p_1(Y)=c_1(Y)^2-2c_2(Y)=-2c_2(Y).
\tag{5}
\]
Consequently the pairings in (2), and hence the positive gcd \(\iota_\chi(Y)\), are determined by the oriented diffeomorphism type. Allowing orientation reversal only changes the signs of the evaluations and does not change the gcd. Thus finitely many simply connected covering diffeomorphism types already give the order bound (1). Applying the proposition yields
\[
\boxed{
\begin{gathered}
\text{finitely many simply connected covering diffeomorphism types}\\
\Longrightarrow
\text{finitely many finite-fundamental-group quotient diffeomorphism types}.
\end{gathered}}
\tag{6}
\]
This closes the finite-cover issue for the topological part of the main finiteness problem, conditional on the simply connected topological problem. The separate arithmetic reduction of (3) is not needed for (6).

Bounded order matters. The fixed six-manifold \(S^3\times S^3\) has free cyclic actions of every order, with quotients \(L(m,1)\times S^3\) distinguished by fundamental group. This is only a topological illustration; these manifolds do not provide projective Calabi–Yau counterexamples.

## A rank-two extension with torsion

**Proposition.** Fix a rank-two lattice \(\Lambda\), an integral cubic form \(\mu\), an integral linear form \(c\), and an integer \(B\). There are finitely many smooth deformation classes of strict Calabi–Yau threefolds \(X\) satisfying
\[
|\pi_1(X)|\le B,\qquad
\left(\operatorname{Pic}(X)/\operatorname{tors},\mu_X,c_X\right)
\simeq(\Lambda,\mu,c).
\tag{7}
\]

This is the conservative conclusion needed here. It does not assert that all complex structures in those unpolarized deformation classes constitute an algebraically bounded collection.

The starting point is [Wilson, *Boundedness questions for Calabi–Yau threefolds*, Theorem 0.3](https://arxiv.org/html/1706.01268v8). That paper uses a simply connected convention. The following paragraphs explain why its proof gives (7) after explicit replacements. Simply connectedness is not silently dropped from the printed theorem.

### Free class and actual divisor

The exponential sequence gives
\[
\operatorname{Pic}(X)\simeq H^2(X,\mathbb Z).
\tag{8}
\]
The universal coefficient theorem identifies the torsion subgroup with the torsion in \(H_1(X,\mathbb Z)\), up to the usual noncanonical identification of a finite abelian group with its character group. Its exponent divides \(|\pi_1(X)|\). Therefore
\[
N=\operatorname{lcm}(1,2,\ldots,B)
\tag{9}
\]
annihilates the Picard torsion for every threefold in (7).

All cone calculations and integral choices are made in \(\Lambda=\operatorname{Pic}(X)/\operatorname{tors}\). Choose actual line bundles lifting the finitely many free classes used in the proof. Their Riemann–Roch polynomials and numerical positivity depend only on those free classes. When a relation between free classes is used to obtain linear equivalence, multiply by \(N\). Thus an equality in \(\Lambda\) becomes an equality of actual line bundles with a uniform multiplier.

For example, a minimal dependence among rigid prime classes gives two effective divisors with disjoint supports having the same free class. After multiplication by \(N\), they belong to one actual linear system and have no common fixed component. This is precisely the moving-divisor conclusion needed from that dependence. In addition, two distinct rigid prime divisors cannot have the same free class: their \(N\)-fold multiples would give such a moving system and contradict rigidity. Thus counting rigid numerical classes does not omit arbitrarily many primes with different torsion lifts.

The irrational-divisor construction in the later part of the proof is also compatible with torsion. If \(D_0\) is an actual integral lift and \(E_1\) is the actual prime divisor, take
\[
D=D_0+\lambda E_1,\qquad
\lceil mD\rceil=mD_0+\lceil m\lambda\rceil E_1.
\tag{10}
\]
The fractional part is supported only on \(E_1\). The vanishing argument therefore applies to the actual divisor in (10); it does not replace numerical equivalence by linear equivalence.

### Geometric input

The remaining inputs of the preliminary argument have the required scope.

* Since \(\pi_1(X)\) is finite, the linear form \(c_X\) is nonzero. If it vanished, the Ricci-flat metric would be flat, so \(X\) would have a finite étale abelian cover and infinite fundamental group. This is the same curvature argument appearing in Wilson's introduction, with “finite fundamental group” sufficient for its contradiction.
* Numerical Hodge index, Riemann–Roch, surface vanishing, contraction classification, and the cubic and \(c_2\) flop formulas are unchanged on the free lattice.
* The rigid-divisor deformation input is local deformation and Hodge theory, not a classification by simply connected topology. In particular, the distinction between a type III contraction over a positive-genus curve and a persistent rigid divisor continues to hold. The scope of its older source is discussed below.
* Strictness gives \(H^0(X,T_X)=0\), extension of line bundles through local deformations, and projectivity of sufficiently small deformations. Bogomolov–Tian–Todorov gives a smooth deformation germ. None requires simple connectedness.

For precision, the type III deformation input is [Wilson, *Symplectic deformations of Calabi–Yau threefolds*, §4, preprint pp. 22–23](https://arxiv.org/pdf/alg-geom/9707007), in the unnumbered argument following Proposition 4.2. The cohomological surjection \(H^1(T_X)\twoheadrightarrow H^1(\omega_{\widetilde E})\) comes from Hodge theory and the contraction's quotient singularities, and implies generic disappearance in the positive-genus case. Proposition 4.2 itself is a different, Gromov–Witten statement. For persistence of a type II exceptional del Pezzo surface, the embedded-deformation obstruction group is \(H^1(E,N_{E/X})=H^1(E,\omega_E)=0\), using adjunction and \(H^1(E,\mathcal O_E)=0\); this argument has no fundamental-group condition. The same vanishing treats the genus-zero type III persistence case. These are the local ingredients needed in the rigid-divisor case division.

For any effective nef divisor \(D\), choose a small rational \(\epsilon>0\) with \((X,\epsilon D)\) klt. Threefold log abundance makes \(K_X+\epsilon D=\epsilon D\) semiample, hence \(D\) semiample. The relevant primary source is [Keel–Matsuki–McKernan, *Log abundance theorem for threefolds*, Theorem 1.1 and the introductory corollary on p. 2](https://mathweb.ucsd.edu/~jmckerna/Papers/abu.pdf). This replaces semiampleness citations whose stated Calabi–Yau convention might otherwise need examination.

The big-movable conclusion used in Wilson's Proposition 1.1 also has the required scope. Directed flops decrease the nonnegative \(c_2\)-degree by positive even integers, bounding their number; the transformed big nef class has bounded cube and \(c_2\)-degree. Its projective model lies in finitely many Hilbert schemes. The subsequent control of the flopping curves and their deformation transport uses these numerical bounds and smooth strict Calabi–Yau deformation theory. Torsion does not enter the degree bounds. At the level needed here, this gives finitely many deformation classes from a finite list of big movable numerical classes.

### Replacement of the fibration step

The only additional replacement needed in the rank-two argument is the conclusion drawn from a known nonzero movable class \(L\) which is represented by an effective divisor or has an effective positive multiple. A “known” class here means one in a finite list determined by the input forms and the uniform multiplier (9).

Let \(P^\circ\) be the component of the positive-index cone containing the ample cone, and let \(P\) be its closure. There are only finitely many possible components for the fixed cubic.

If \(L\) is big, the preceding big-movable argument applies. Suppose that \(L\) is not big. A sequence of \(L\)-directed flops makes its transform \(L'\) nef and effective. It is semiample and nonbig, so
\[
(L')^3=0.
\tag{11}
\]
For an \(L\)-negative flop, with primitive contracted class \(\eta\), the formula is
\[
L_{\mathrm{new}}^3
=
L_{\mathrm{old}}^3
-
(L_{\mathrm{old}}\cdot\eta)^3
\sum_{d>0}n_dd^3.
\tag{12}
\]
Every nontrivial step strictly increases the cube, because \(L_{\mathrm{old}}\cdot\eta<0\). In particular \(L^3\le0\).

There are two cases.

* If \(L\notin P\), rank-two cone geometry gives a rational class \(D'\) in the interior of \(\operatorname{Cone}(L,P)\) outside \(P\). Choose such a class, and multiply it to be integral. The same class lies in the interior of \(\operatorname{Cone}(L,H)\) for every ample \(H\in P^\circ\). Thus \(D'\) is big and movable. Its cube and \(c_2\)-degree are known, and the big-movable argument applies.
* If \(L\in P\), then \(L^3\ge0\) by continuity from \(P^\circ\). Together with (11)–(12), this forces \(L^3=0\) and forbids any nontrivial \(L\)-negative flop. Therefore \(L\) was already nef on \(X\). Semiampleness produces an actual fibration of \(X\), with base of dimension one or two.

The actual fibration in the second case is the needed distinction. It permits direct application of [Engel–Filipazzi–Greer–Mauri–Svaldi, Corollary 8.3](https://arxiv.org/html/2507.00973v1#S8): Calabi–Yau threefolds admitting a fibration are bounded. This statement covers the smooth strict threefolds here without a simple-connectedness hypothesis.

The construction is the cone/flop part of Wilson's Theorem 5.7(i), followed by this newer fibration theorem. It bypasses his Theorem 5.7(ii), including its use of simple connectedness to identify an elliptic base as rational. It does not infer boundedness of all flopped models merely from boundedness of fibered models.

### Completion of the rank-two argument

With the replacements above, the case division in Wilson's §§5–7 produces a finite list of suitable classes. The role of each result is:

| Configuration | Step in Wilson's proof |
| --- | --- |
| No rigid divisor | Theorem 0.1 |
| One rigid divisor | Theorem 6.2, then Proposition 6.1 |
| Two rigid divisors with nonnegative \(c_2\)-degrees | Theorem 6.3, then Proposition 6.1 |
| Two rigid divisors with opposite \(c_2\)-signs | Theorem 7.1 |
| Exceptional Hessian configuration | Proposition 5.5 and Remark 5.6 |

Proposition 5.1 and Lemma 5.4 give at most two rigid classes, on opposite sides of \(P\) when both occur. The listed arguments consist of real cone geometry, intersection inequalities, and effectivity of actual linear systems; the torsion modifications (9)–(10) retain their conclusions. The output is a known big movable class, a known nonzero effective movable class to which the preceding dichotomy applies, or a known big semiample class in the exceptional case.

Work first at a general point of each local deformation germ, as in the original proof. Every original threefold is deformation equivalent to such a point and retains its free forms and fundamental-group order. The finitely many resulting classes are therefore covered by the big-movable conclusion or the bounded fibered family. These supply finitely many deformation classes. The conversion of a smooth projective analytic deformation segment into the algebraic deformation relation used in the input is recorded in [the deformation-and-birational closure note](rank-two-closure.md#algebraic-meaning-of-the-analytic-segment). This proves the proposition.

The proof establishes the claimed deformation finiteness. It does not need an inference that a finite list of deformation classes bounds all their members by one finite list of polarization polynomials.

## Rank-two quotient consequence

Apply the rank-two proposition to the finite list of quotient triples (3) and the common bound \(B\) from (1). This yields finitely many deformation classes for all quotient-rank-two threefolds. The rank-one case was already proved in [the preceding reduction](finite-quotient.md#complete-rank-one-quotient-reduction). Thus
\[
\boxed{
\begin{gathered}
\text{finitely many simply connected covering deformation classes}\\
\Longrightarrow
\text{finitely many quotient deformation classes with }\rho(X)\le2.
\end{gathered}}
\tag{13}
\]
The covering threefold may have Picard rank greater than two; the fixed-form boundedness argument is applied downstairs.

In fact finite covering triples suffice for this argument: they give the common order bound and finite quotient triples before the rank-two proposition is applied. This observation does not prove that such covering triples are globally finite.

## The remaining global step

The topological proposition does not count complex deformation components. For a fixed free holomorphic action \(Y\to X=Y/G\), the local equivariant deformation description
\[
\operatorname{Def}(X)\simeq\operatorname{Def}(Y)^G
\tag{14}
\]
controls a neighborhood of that action. The local germ is unobstructed. It does not show that the loci of compatible \(G\)-invariant Calabi–Yau complex structures have finitely many components across an entire unpolarized covering deformation class.

Nor does finiteness of the underlying quotient smooth manifolds provide the missing complex statement. One still needs to bound the number of strict projective Calabi–Yau deformation components on each of those manifolds, or construct finitely many global equivariant families meeting all actions.

The present result locates that remaining issue in quotient Picard rank at least three. It is now a fixed-topology and fixed-numerical-data deformation problem; deck-group orders and the number of quotient smooth types are no longer additional obstructions under the simply connected finiteness hypothesis. A higher-rank extension of fixed-form boundedness, or a genuinely global equivariant deformation theorem, would complete this finite-fundamental-group reduction.
