# A Chern budget for movable polarization

Date: 2026-10-22. Status: general deductions from the threefold flop formulas, followed by an exact scalar criterion for a fixed birational orbit. The unrestricted deformation-finiteness proposition remains open. The new deductions have not undergone independent review.

The class is the smooth connected projective complex threefolds with trivial canonical bundle and \(h^1(\mathcal O)=h^2(\mathcal O)=0\). No simple-connectedness hypothesis is imposed on the quantitative calculation. A movable integral divisor means an actual Cartier divisor whose numerical class lies in the closed movable cone; it is also assumed big throughout the calculation.

## Result

The [ample-volume reduction](numerical-route.md) already identifies the unrestricted target with a uniform bound on the smallest ample cube attained in each deformation class. This note supplies a different bridge: a bounded-volume **movable** polarization suffices if its Chern height is bounded. It also measures the missing height by the cohomology of the doubled polarization.

Let \(D\) be big and movable on \(X\), and perform \(D\)-directed flops to a smooth minimal model \(X'\) where its strict transform \(D'\) is nef. Set

\[
v=\operatorname{vol}(D)=(D')^3,\qquad
c=c_2(X)D,\qquad c'=c_2(X')D',
\]

\[
S=\frac{c-c'}2,\qquad G=v-D^3.
\tag{1}
\]

Then

\[
S\in\mathbb Z_{\ge0},\qquad
S\le G\le S^3,\qquad
G\equiv S\pmod6,
\tag{2}
\]

and the number of nontrivial directed extremal flops is at most \(S\le c/2\). For every integer \(m>0\),

\[
h^1(X,mD)-h^2(X,mD)=\frac{m^3G-mS}{6}.
\tag{3}
\]

In particular,

\[
h^1(X,2D)-h^2(X,2D)=\frac{4G-S}{3}\ge S.
\tag{4}
\]

Consequently a big movable integral divisor satisfies the useful exact criterion

\[
\boxed{D\text{ is nef}\quad\Longleftrightarrow\quad H^1(X,\mathcal O_X(2D))=0.}
\tag{5}
\]

These statements require no uniform bound on Picard rank, no cone conjecture and no fibration. They do not produce the bounded movable volume or the bounded cohomology needed globally.

## Flop calculation

The geometric inputs are the existence of a finite sequence of \(D\)-directed flops making a rational big movable class nef, smoothness of the resulting threefolds, and the cubic/Chern transformation law. They are recorded together in [Wilson, *Boundedness questions for Calabi–Yau threefolds*, §1, equation (1) and the proof of Proposition 1.1](https://arxiv.org/html/1706.01268#S1); the local formula originates in [Wilson, *Flops, Type III contractions and Gromov–Witten invariants on Calabi–Yau threefolds*](https://arxiv.org/abs/alg-geom/9707008). These local and minimal-model facts apply to smooth projective \(K\)-trivial threefolds; fundamental-group information does not enter them.

Write the directed chain as

\[
(X_0,D_0)=(X,D)\dashrightarrow(X_1,D_1)\dashrightarrow\cdots\dashrightarrow(X_N,D_N)=(X',D').
\]

At the \(i\)-th extremal flop, let \(\eta_i\) be the primitive contracted curve class and let \(n_{i,d}\ge0\) be the finite collection of local virtual \( (-1,-1) \)-curve multiplicities of class \(d\eta_i\). Because the flop is \(D_i\)-negative,

\[
a_i=-D_i\eta_i\in\mathbb Z_{>0}.
\]

The formula gives

\[
D_{i+1}^3-D_i^3=\sum_{d>0}n_{i,d}(a_id)^3,
\]

\[
c_2(X_i)D_i-c_2(X_{i+1})D_{i+1}
=2\sum_{d>0}n_{i,d}a_id.
\tag{6}
\]

Form a finite multiset of positive integers \(q_j\) by repeating \(a_id\) exactly \(n_{i,d}\) times, for all steps. Telescoping yields

\[
S=\sum_jq_j,\qquad G=\sum_jq_j^3.
\tag{7}
\]

The inequalities in (2) follow from \(q^3\ge q\) and \(\sum_jq_j^3\le(\sum_jq_j)^3\). The congruence follows from \(q^3\equiv q\pmod6\). Every nontrivial step supplies at least one positive summand, proving \(N\le S\). Nef Chern nonnegativity gives \(c'\ge0\), so \(S\le c/2\). This also recovers \(c\ge0\) for big movable integral divisors.

The integer \(S\) bounds the total multiplicity of the virtual curves, every \(a_id\), and the number of directed steps. The integer \(G\) measures cubic loss on the original model, even though section-theoretic volume is unchanged. These are aggregate statements; they do not assert that a bounded number of arbitrary flops, without these weights, supplies a bounded family.

## Cohomological calculation

Strict transform under a flop preserves all section spaces, so

\[
h^0(X,mD)=h^0(X',mD')\qquad(m\ge0).
\]

Kawamata–Viehweg vanishing applies to the big nef divisor \(mD'\), giving \(h^i(X',mD')=0\) for \(i>0\). Also \(h^3(X,mD)=h^0(X,-mD)=0\), since \(D\) is big. Riemann–Roch on a strict Calabi–Yau threefold is

\[
\chi(X,mD)=\frac{m^3D^3}{6}+\frac{m\,c_2(X)D}{12}.
\]

Subtracting the two Riemann–Roch expressions proves (3). Equation (4) follows at \(m=2\).

If \(D\) is nef, vanishing proves the forward implication of (5). Conversely, if \(h^1(X,2D)=0\), (4) implies \(0\ge h^1-h^2\ge S\ge0\), so \(S=0\). Every nontrivial \(D\)-directed step would contribute a positive summand to (7); hence the sequence has no steps and \(D\) was nef.

The use of \(2D\) has a concrete purpose. A single unit contribution \(q_1=1\) has \(G=S=1\), hence

\[
h^1(X,D)-h^2(X,D)=0,
\qquad
h^1(X,2D)-h^2(X,2D)=1.
\]

Thus the first Euler characteristic can fail to detect a flop. The doubled one detects every positive contribution. No conclusion about the separate values of \(h^1(X,D)\) and \(h^2(X,D)\) follows from their equality.

## Boundedness bridge

Use the following movable boundedness input: a finite list of pairs \((D^3,c_2(X)D)\), with \(D\) big movable and integral on \(X\), gives finitely many smooth deformation classes of \(X\). [Wilson, Proposition 1.1](https://arxiv.org/html/1706.01268#S1) states the stronger algebraic boundedness conclusion under his simply connected convention. The extension of its argument to the present strict class is recorded in [the geometric-input paragraph of the quotient-family note](quotient-family.md#geometric-input): one uses actual line bundles, the same local flop formula and rigid-surface bound, and strict Calabi–Yau deformation theory. We use that recorded extension here; it is not a claim that Wilson's stated convention already includes arbitrary fundamental group.

**Proposition.** Suppose a collection of strict Calabi–Yau threefolds has, on each member, a big movable integral divisor \(D\) with

\[
\operatorname{vol}(D)\le V,\qquad c_2(X)D\le C,
\tag{8}
\]

for fixed constants \(V,C\). Then the collection has finitely many smooth deformation classes.

**Proof.** Since \(D'\) is integral and big nef, \(v=(D')^3\ge1\). Equations (1)–(2) give

\[
1-(C/2)^3\le D^3\le V,\qquad 0\le c_2(X)D\le C.
\tag{9}
\]

There are finitely many integer pairs in this range, so the movable boundedness input applies. \(\square\)

It suffices that one representative of each deformation class satisfy (8). Conversely, finitely many classes supply such representatives by choosing ample divisors. Hence (8), quantified over one freely chosen representative per class, is another exact formulation of the original global target. Its value over the ample formulation is that \(D\) can be selected birationally; the extra Chern budget measures the resulting loss of nefness.

There is an elementary replacement of the second bound when the chosen divisors are transported from a bounded polarized seed collection. Let \(H\) be ample on a seed \(Z\), let \(D\) be its strict transform on a smooth birational model \(X\), and assume the seed values \(H^3\le V\), \(c_2(Z)H\le C_0\) are uniformly bounded. The \(D\)-directed ample model is \(Z\), so (4) gives

\[
c_2(X)D=c_2(Z)H+2S
\le C_0+2h^1(X,2D).
\tag{10}
\]

Therefore a uniform bound on \(h^1(X,2D)\) yields finite deformation classes across all these birational models. This is a sufficient family-level condition without presuming the cone conjecture or a uniform finite list of relative minimal models.

## Exact criterion for one birational orbit

Fix one strict Calabi–Yau threefold \(Z\) and one ample integral divisor \(H\). Put

\[
v_0=H^3,\qquad c_0=c_2(Z)H.
\]

For an unmarked smooth projective birational model \(X\) of \(Z\), define

\[
\lambda_H(X)=\min_{\phi:X\dashrightarrow Z}
\left(c_2(X)\phi^*H-c_0\right),
\tag{11}
\]

where \(\phi^*H\) denotes strict transform, not a morphism pullback. Every term is a nonnegative even integer by (6); thus the minimum exists. Minimizing over all birational identifications prevents repeated markings of one underlying variety from masquerading as new models.

**Proposition.** The smooth projective birational orbit of \(Z\) has finitely many isomorphism classes if and only if \(\lambda_H(X)\) is uniformly bounded on the orbit.

**Proof.** If there are finitely many isomorphism classes, choose one birational map for each; their finitely many heights bound the minima. Conversely, a uniform bound \(\lambda_H\le B\) selects on every model a big movable integral \(D\) with \(\operatorname{vol}(D)=v_0\) and \(c_2(X)D\le c_0+B\). The preceding proposition gives finitely many deformation classes. The [direct class-boundedness lemma in the birational-counterexample note](general-birational-counterexample.md) makes each of them algebraically bounded: Lutz's generic-cone folding transports a fixed integral ample class to a big nef class of the same cube on every member, and Martinelli–Schreieder–Tasin, Corollary 10, bounds varieties with such a divisor. A finite union therefore has bounded ample volume. Finally [Szendrői, *Some finiteness results for Calabi–Yau threefolds*, Corollary 4.4](https://people.maths.ox.ac.uk/szendroi/finite_JLMS.pdf) gives finitely many isomorphism classes of smooth minimal models in a fixed birational class with bounded ample volume. \(\square\)

The class-boundedness input uses [Lutz, Theorem 1.4(1)](https://arxiv.org/html/2410.05949v3#S1) and [Martinelli–Schreieder–Tasin, Corollary 10](https://www.iag.uni-hannover.de/fileadmin/iag/homepages/schreieder/publications/BddPairs.pdf), as detailed in the linked note; it does not need the stronger common-ample-pair statement of the earlier generic-cone argument. A proof using Wilson's stronger algebraic boundedness extension can also bypass the class-boundedness step. Neither version establishes the requisite height bound.

There are two equivalent concrete tests. First, define the optimal transported cube

\[
\kappa_H(X)=\max_{\phi:X\dashrightarrow Z}(\phi^*H)^3.
\tag{12}
\]

The maximum exists because the values are integers bounded above by \(v_0\). Set \(g_H(X)=v_0-\kappa_H(X)\ge0\). Applying \(S\le G\le S^3\) to every marking, and then to a marking realizing (12), gives

\[
2g_H(X)^{1/3}\le\lambda_H(X)\le2g_H(X).
\tag{13}
\]

Thus orbit finiteness is equivalent to a uniform **lower** bound for the optimally transported intersection cube, although every transported divisor has the same positive section-theoretic volume \(v_0\).

Second, orbit finiteness is equivalent to a uniform bound on

\[
\min_{\phi:X\dashrightarrow Z}h^1(X,\mathcal O_X(2\phi^*H)).
\tag{14}
\]

The forward implication chooses one map for each of finitely many models. The reverse implication follows from (10) and (11). Equations (11)–(14) replace the orbit problem by Chern height, cubic loss, or doubled first cohomology; none is claimed bounded automatically.

## Global obstruction

The accepted [numerical-semiampleness theorem and Calabi–Yau corollary, October 3, 2026](../input/openai/numerical-semiampleness/sections/introduction.tex), convert nef rational classes into semiample numerical representatives under their hypotheses. They do not select a big movable integral class of bounded volume, bound its Chern height, or bound the doubled cohomology of a transported polarization. Consequently the new input does not by itself establish (8) or (10).

In Picard rank one, every big movable integral class is ample. There are no nontrivial directed flops, \(S=G=0\), and \(h^1(2D)=0\) automatically. Thus all the birational correction bounds can hold trivially while the smallest integral ample cube remains the original unresolved quantity. This isolates two logically separate global tasks:

* Find bounded-volume movable representatives for all deformation sectors, including the rank-one sector.
* Control their Chern height, or, for bounded polarized seeds, the doubled first cohomology of their transforms on all required smooth models.

The first task cannot be replaced by a theorem about the length of flops. The second now has the exact numerical and cohomological tests above. A finite list of primitive or fibered seeds would need both a genuine coverage theorem for the remaining sectors and control of this correction; singular-transition connectivity alone supplies neither the requested deformation relation nor these bounds.
