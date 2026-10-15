# Divisorial obstruction to finite uniformization of the null pencil

Date: 2026-10-16. Status: a proved global exclusion for a specified class of branched holomorphic factorizations. A compact strict Calabi–Yau countermodel with a genuine non-elementary action exists in [the companion construction](quotient-null-compact-branch.md), but it has effective Chern-null divisors. The theorem here identifies the obstruction to importing that mechanism into the actual residual geometry. It does not assert that an arbitrary measurable degeneration set is analytic. The [unitary branch continuation](quotient-null-unitary-branch.md) extends the exclusion to arbitrary unitary monodromy on the complement of an analytic set, without a finite-uniformization assumption.

## Actual numerical input

Let \(X\) be the smooth projective threefold in the accepted residual geometry. In particular, \(\pi_1(X)\) is finite. Let

\[
L:\operatorname{Sym}_2(\mathbf R)\longrightarrow
\{\text{real closed }(1,1)\text{-currents with continuous local potentials}\}
\]

be the actual linear pencil, positive on positive semidefinite matrices. Write

\[
P=L(I),\qquad D=[P].
\]

For an interior class, the established identities and divisor exclusion give

\[
D^2=\kappa c_2(X),\qquad \kappa>0,
\qquad
D^2\cdot B>0
\quad\text{for every prime divisor }B\subset X.
\tag{1}
\]

The second assertion follows from nefness, the first assertion, and the absence of a nonzero effective divisor in \(\ker c_2(X)\). It is also the explicit input in [the potential quotient, equation (11)](quotient-null-potential-quotient.md#only-countably-many-fibers-can-fail-zariski-density). The proof below uses finite fundamental group and the strict divisorial inequality in (1); it needs no new regularity assertion about the measurable pencil.

## Restriction to a divisor

**Lemma.** Let \(P\) be a positive closed \((1,1)\)-current with continuous local potentials on a compact Kähler threefold. Let \(j:\widetilde B\to B\hookrightarrow X\) resolve a prime divisor. If

\[
(j^*P)^2=0
\quad\text{on }\widetilde B\setminus A
\tag{2}
\]

for a proper analytic subset \(A\subset\widetilde B\), then

\[
[P]^2\cdot B=0.
\tag{3}
\]

**Proof.** A continuous local plurisubharmonic potential of \(P\) pulls back to a continuous plurisubharmonic potential on \(\widetilde B\). Thus \(j^*P\) and its Bedford–Taylor square are defined, and

\[
\int_{\widetilde B}(j^*P)^2=[P]^2\cdot B.
\]

The square is a positive measure which gives zero mass to analytic subsets. Equation (2) therefore makes it zero everywhere. This is the usual locally bounded-potential case of the non-pluripolar product; see [Boucksom–Eyssidieux–Guedj–Zeriahi, §1.2](https://arxiv.org/pdf/0812.3674). \(\square\)

The condition is generic along the entire global divisor, with an analytic exceptional set. Vanishing on one small open piece of a divisor does not imply (3).

For the [branched local pencil](quotient-null-branched-pencil.md),

\[
u_M(z,w,t)=|z|^{2/m}
\bigl(M_{11}+2M_{12}\operatorname{Re}w+M_{22}|w|^2\bigr),
\qquad L(M)=i\partial\bar\partial u_M,
\tag{4}
\]

every potential restricts to zero on \(z=0\). Consequently \(P|_{z=0}=0\), including in the square-root case \(m=2\), where the ambient mixed square is smooth and nonzero. If (4) describes the pencil generically along a global prime divisor, (3) contradicts (1). Smoothness of the ambient mixed square does not prevent this obstruction: restriction of a continuous potential to the divisor detects information which that ambient measure misses.

More generally, (3) applies whenever the restricted pencil is a pullback under a holomorphic map of rank at most one on a dense analytic open subset of \(\widetilde B\).

## Finite uniformization theorem

Here is a formulation which allows singular normal covering spaces. For a normal variety \(Y\), a reflexive holomorphic one-form means a holomorphic one-form on its smooth locus, regarded as a section of \(\Omega_Y^{[1]}\).

**Theorem.** Assume \(X\), \(L\), and \(D\) satisfy (1), and that \(\pi_1(X)\) is finite. There is no connected finite normal Galois cover

\[
f:Y\longrightarrow X
\]

with global reflexive holomorphic one-forms \(a,b\), generically linearly independent, such that on \(Y_{\mathrm{reg}}\)

\[
f^*L(M)
=i\bigl(M_{11}a\wedge\bar a
+M_{12}(a\wedge\bar b+b\wedge\bar a)
+M_{22}b\wedge\bar b\bigr)
\quad(M\in\operatorname{Sym}_2(\mathbf R)).
\tag{5}
\]

The pullback on the left is defined by continuous local potentials. The assertion excludes a holomorphic factorization of the whole fixed pencil, rather than a factorization of just one positive current.

**Proof.** Put \(H=\operatorname{Gal}(Y/X)\).

First, deck invariance of (5) forces a common constant phase. On the open set where \(a,b\) are independent, preservation of the two diagonal rank-one forms gives

\[
h^*a=u_h a,\qquad h^*b=v_h b,
\qquad |u_h|=|v_h|=1.
\]

The ratios are holomorphic, hence locally constant. Preservation of the off-diagonal form gives \(u_h\overline{v_h}=1\), so \(u_h=v_h\). Analytic continuation across the complement yields a character

\[
\chi:H\longrightarrow U(1),\qquad
h^*a=\chi(h)a,\qquad h^*b=\chi(h)b.
\tag{6}
\]

Next let \(F\subset Y\) be a prime divisor and let \(I_F\) be its inertia group. At a generic point, \(Y\) and \(F\) are smooth and inertia fixes \(F\) pointwise. Restricting (6) tangentially gives

\[
a|_F=\chi(h)a|_F,\qquad
b|_F=\chi(h)b|_F
\qquad(h\in I_F).
\]

If \(\chi|_{I_F}\ne1\), both restrictions vanish. By (5), the pullback of \(P\) to the generic smooth part of \(F\) is zero. The finite map \(F\to B=f(F)\) is generically a local biholomorphism between the divisors, so \(P|_B=0\) away from a proper analytic subset. The restriction lemma gives \(D^2\cdot B=0\), contradicting (1). Therefore

\[
\chi|_{I_F}=1
\quad\text{for every prime divisor }F\subset Y.
\tag{7}
\]

Form the normal quotient

\[
Z=Y/\ker\chi.
\]

The finite map \(Z\to X\) has trivial inertia at every divisorial valuation lying over a divisor of \(X\). It is consequently étale in codimension one, and purity makes it étale everywhere because \(X\) is smooth. The precise input is [purity of the branch locus, Stacks Project, Lemma 58.21.4](https://stacks.math.columbia.edu/tag/0BJE).

Since \(a,b\) are \(\ker\chi\)-invariant, they descend to holomorphic forms on a dense open subset of the now smooth variety \(Z\). They also descend across every generic branch point of \(Y\to Z\): locally this is the cyclic quotient

\[
(s,w,t)\longmapsto(s^m,w,t).
\]

An invariant holomorphic form has tangential coefficients which are holomorphic in \(s^m\), and its \(ds\)-coefficient is \(s^{m-1}\) times such a holomorphic function. It therefore descends to a holomorphic form in the quotient coordinates. Hartogs extension fills the remaining subset of codimension at least two. We obtain global holomorphic one-forms \(\alpha,\beta\) on \(Z\) whose pullbacks are \(a,b\).

But \(Z\) is a connected finite étale cover of \(X\), so its fundamental group is finite. Since \(Z\) is smooth projective,

\[
H^1(Z,\mathbf C)=0,
\qquad H^0(Z,\Omega_Z^1)=0.
\]

This contradicts the generic independence of \(a,b\). \(\square\)

Equivalently, any finite normal holomorphic uniformization (5) on a smooth projective variety with finite fundamental group necessarily produces a prime divisor \(B\) with \(D^2\cdot B=0\). The proof does not require the source of the covering map to be smooth or to have trivial canonical bundle.

A nongalois finite normal cover reduces to this case by taking its normal Galois closure. The pullbacks of \(a,b\) are holomorphic near generic points of every divisor of the new cover; their definition on its smooth locus extends over the remaining codimension-two set. Thus allowing nongalois finite covers does not change the conclusion.

## A codimension-two variant

**Proposition.** Let \(A\subset X\) be an analytic subset of complex codimension at least two, with \(X\) smooth projective and \(\pi_1(X)\) finite. The full pencil cannot have generically independent local holomorphic factors \(a,b\) on \(X\setminus A\), with common constant unitary transition functions and a fixed global matrix parameter \(M\).

**Proof.** The factors define a unitary rank-one local system. Removing a complex analytic subset of codimension at least two from a smooth complex manifold preserves the fundamental group: paths and their homotopies can be moved away from a Whitney stratification of the subset by transversality. The monodromy group is therefore finite. Its killing cover extends to a finite étale cover of \(X\). There the factors become single-valued holomorphic one-forms outside an analytic subset of codimension at least two, so Hartogs extends them to the compact cover. Finite fundamental group and Hodge theory again make those forms zero. \(\square\)

This proposition does not follow from merely measurable common-phase factors. Their holomorphicity and the analytic nature of the removed set are explicit assumptions.

## Compact model and precise remaining gap

The [companion Borcea–Voisin construction](quotient-null-compact-branch.md) supplies a smooth projective simply connected Calabi–Yau threefold with the square-root model (4), a finite invariant holomorphic volume, and an injective three-dimensional cohomological pencil contained in \(\ker c_2(X)\), with a genuine non-elementary automorphism action. Thus compactness and finite fundamental group alone do not remove the local branch mechanism.

That construction has six effective divisors \(B\simeq\mathbf P^1\times E\), with

\[
N_{B/X}\simeq\mathcal O_{\mathbf P^1}(-2)\boxtimes\mathcal O_E,
\qquad
c_2(X)\cdot B=e(B)-B^3=0,
\qquad
L(M)|_B=0.
\]

It therefore violates both the actual absence of effective Chern-null divisors and the strict inequality in (1). Four further divisors \(B_a\simeq\mathbf P^1\times\mathbf P^1\) satisfy \(D^2\cdot B_a=0\) and \(c_2(X)\cdot B_a=-4\), so the model also fails the actual proportionality \(D^2=\kappa c_2(X)\). The example and theorem together separate a compact global countermodel from the actual residual case.

What remains open is the passage from the accepted absolutely continuous measurable pencil to any holomorphic uniformization or controlled analytic branch locus. The theorem supplies an obstruction once such a factorization is obtained. It does not prove that it exists, and it does not convert an arbitrary measurable low-rank or high-amplitude set into an analytic divisor. Nonflat holomorphic geometry and genuinely rough measurable degeneration still require separate input.
