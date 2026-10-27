# Chern descent on the rational movable boundary

**Scope correction (2026-10-27).** The [type-III Euler correction](general-type-iii-euler-correction.md) identifies a missing singular-image/conductor contribution in the cited proof of the universal prime bound. The rational movable descent and real movable-null nefness below remain valid. The unrestricted prime bound (9), affine constraint (10), pseudoeffective length bound (11), and closed-effective-cone Chern–Dickson theorem are now conditional on an independently established prime bound for all relevant models. The displayed type-III table is justified only in the verified classical conic sector, including normal terminal divisors. No counterexample to the numerical bound itself is asserted.

Date: 2026-10-23.

Status: derived results for the present exploration, subject to independent mathematical review. The general deformation-finiteness problem remains open in this unit. This note uses the accepted numerical semiampleness input only in the effectivity corollary; the Chern descent and finite-chamber statements do not require that input.

Subsequent update: the [fibration-face theorem](general-chern-chamber-selection.md) constructs absolute rational polyhedral neighborhoods at every real ample pullback from a lower-dimensional contraction whose fibrewise birational group is finite. It controls approaching chambers as well as incident ones. Under finite absolute birational group, accumulation is therefore restricted to irrational nonbig directions outside all such contraction faces. That note also identifies precisely when the Chern infimum over models is attained for a real movable class.

## Result

Let \(Z\) be a smooth projective strict Calabi–Yau threefold. Identify divisor spaces of its smooth marked birational models by strict transform, and write \(c_X(D)=c_2(X)\cdot D_X\).

* Every integral class in \(\overline{\operatorname{Mov}}(X)\) reaches a nef class on a smooth projective model after at most \(\lfloor c_X(D)/2\rfloor\) \(D\)-negative flops. Effectivity of the boundary class is not assumed.
* For real classes, including irrational boundary classes, \(\overline{\operatorname{Mov}}(X)\cap\ker c_X=\operatorname{Nef}(X)\cap\ker c_X\).
* Every prime effective divisor \(E\) on a smooth projective strict Calabi–Yau threefold satisfies \(c_2(X)\cdot E\geq-6\). Consequently the Chern forms of all marked models obey one fixed affine constraint in the dual of the closed effective cone.
* A rational polyhedral cone contained in \(\overline{\operatorname{Eff}}(Z)\) meets only finitely many distinct marked ample-chamber interiors.

The last assertion includes rational polyhedral cones whose generators are only pseudoeffective, rather than known effective. It concerns ample-chamber interiors, not the number of closed nef chambers passing through a boundary point.

## Rational boundary descent

We use the following two established ingredients. First, a big movable rational divisor on a smooth projective Calabi–Yau threefold admits a directed sequence of projective flops to a nef model. The intermediate models remain smooth. Second,

\[
c_X(D)\geq0
\qquad
\left(D\in\overline{\operatorname{Mov}}(X)\right).
\tag{1}
\]

The second statement follows on the big movable cone by the directed flop formula and nef Chern nonnegativity, and then on its closure by continuity. These are the inputs used in [general-polarization-reduction.md](general-polarization-reduction.md) and [general-flop-cohomology-bound.md](general-flop-cohomology-bound.md). Wilson records the movable Chern nonnegativity in Remark 1.2 of [Calabi–Yau threefolds with Picard number two](https://arxiv.org/pdf/1706.01268). Smoothness across threefold flops is the standard result in Kollár's [Flops, Theorem 2.4](https://doi.org/10.1017/S0027763000001240).

### Available negative flop

Suppose that \(D\in\overline{\operatorname{Mov}}(X)\) is real and not nef. Choose a curve \(C\) with \(D\cdot C<0\) and an ample class \(A\). For sufficiently small \(\epsilon>0\), \(D+\epsilon A\) is big movable and still has negative intersection with \(C\). Choose a rational big movable class \(L\) close enough to \(D+\epsilon A\) that

\[
L-D\ \text{is ample},
\qquad
L\cdot C<0.
\tag{2}
\]

The first step of an \(L\)-directed flop sequence contracts a ray \(R\) with \(L\cdot R<0\). Since \((L-D)\cdot R>0\), this flop is also \(D\)-negative. After the flop the transform of \(D\) still belongs to the closed movable cone. Thus a nonnef real closed movable class always has an available negative projective flop.

The auxiliary class \(L\) is chosen anew on each model. A single perturbation is not being asserted to direct an entire boundary-class sequence.

### Discrete height

For a flop directed negatively by \(D\), choose the positive primitive numerical curve class \(\eta\) on the source. The usual local multiplicities \(n_d\) are nonnegative integers and not all zero. The Chern transformation is

\[
c_{X'}(D')
=c_X(D)+2(D\cdot\eta)\sum_{d>0}d\,n_d.
\tag{3}
\]

For integral \(D\), a negative step decreases the integer \(c_X(D)\) by at least \(2\). Formula (1) supplies a lower bound of zero on every model. Repeatedly applying the available-negative-flop construction therefore reaches a nef class after at most

\[
N\leq \left\lfloor\frac{c_X(D)}2\right\rfloor.
\tag{4}
\]

If a nonnef endpoint remained, the construction would provide another strict decrease, contradicting the lower bound. Clearing denominators gives the corresponding existence result for every rational closed movable class.

This is an absolute projective argument. It is not a statement about relative movable cones. In particular, it does not conflict with the rational relative boundary phenomenon in Example 3.8(2) of Kawamata's [On the cone of divisors of Calabi–Yau fiber spaces](https://arxiv.org/pdf/alg-geom/9701006). Nor does (4) bound \(D\)-trivial flops.

### The real null case

If \(D\) is real, closed movable, and \(c_X(D)=0\), a negative flop would make the right side of (3) strictly negative. That contradicts (1) on the new model. The available-negative-flop construction consequently proves

\[
\overline{\operatorname{Mov}}(X)\cap\ker c_X
=\operatorname{Nef}(X)\cap\ker c_X.
\tag{5}
\]

There is no rationality or bigness assumption in (5). For an irrational class with positive Chern height, the strict decreases need not have a uniform positive size, so this proof does not give termination.

### Effectivity under the accepted semiampleness input

Apply the accepted numerical semiampleness input to a rational nef endpoint \(D'\). Since the strict Calabi–Yau hypothesis makes the numerically trivial discrepancy torsion after clearing denominators, a positive multiple of the original rational divisor is semiample on the endpoint. Sections of integral multiples are unchanged by a small birational modification. Hence

\[
\overline{\operatorname{Mov}}(X)_{\mathbb Q}
\subseteq \operatorname{Eff}(X)_{\mathbb Q}
\quad\text{under that input}.
\tag{6}
\]

A nonzero rational nonbig class therefore determines a fibration on a suitable smooth birational model. This establishes what happens to a rational boundary point; it neither supplies such a point in an arbitrary boundary face nor proves a finite number of models.

For an integral nonbig \(D\), the nef endpoint has cube zero. With the positive integral flop weights \(q_j\), repeated according to multiplicity, the cubic formula gives

\[
D^3=-\sum_jq_j^3\leq0,
\tag{7}
\]

and equality holds precisely when \(D\) was already nef. In particular, a movable nonbig divisor need not have cube zero on its original model.

## A uniform lower bound for a prime divisor

Let \(E\) be a prime effective divisor on a smooth projective strict Calabi–Yau threefold. Run an \(E\)-directed threefold log minimal model program, with a sufficiently small positive coefficient on \(E\), until \(E\) becomes nef or a divisorial contraction occurs. A fibre-type contraction cannot be \(E\)-negative, because its contracted curves cover the ambient variety. Before the first divisorial contraction all steps are smooth flops.

If the transform of \(E\) becomes nef, its Chern intersection is nonnegative. Otherwise it is the exceptional divisor of a primitive contraction of type II or III. For type III, assume here that its geometry has independently been verified to lie in the classical conic sector over a smooth curve. Under that additional hypothesis the numerical alternatives are

\[
\begin{array}{c|c|c}
\text{contraction} & \text{numerical relation} & \text{Chern lower bound}\\
\hline
\text{II}
 & 2E^3+c_2E=12,\quad E^3\leq9
 & c_2E\geq-6\\
\text{III, genus }0
 & 2E^3+c_2E=12,\quad E^3\leq8
 & c_2E\geq-4\\
\text{III, genus }g>0
 & 2E^3+c_2E=12(1-g),\quad E^3\leq8(1-g)
 & c_2E\geq4(g-1).
\end{array}
\tag{8}
\]

The exceptional elliptic quasi-ruled case has \(c_2E=0\). The reduction beginning with an arbitrary irreducible surface is described in Wilson's [Calabi–Yau threefolds with Picard number two, §2](https://arxiv.org/pdf/1706.01268); the type III numerical formulas and the elliptic case are given in Wilson's [Flops, Type III contractions and Gromov–Witten invariants on Calabi–Yau threefolds, §3](https://arxiv.org/pdf/alg-geom/9707008).

Each preceding \(E\)-negative flop decreases \(c_2E\), by (3). The original value is therefore at least its terminal value, and (8) proves

\[
c_2(X)\cdot E\geq-6
\quad\text{for every prime effective }E.
\tag{9}
\]

This estimate is retained only for the terminal sector just specified. For arbitrary nonnormal type III, the correct identity is \(2E^3+c_2E=12(1-p_a(C))\), and no replacement for the required cube bound is proved here. The remaining sections assume a prime bound on every relevant marked model.

### One affine constraint for every marked model

Fix a very ample integral class \(H\) on \(Z\), and put \(\nu(D)=H^2\cdot D\) on the common divisor space. A prime divisor on any marked smooth model corresponds to a prime divisor on \(Z\). Its \(\nu\)-degree is a positive integer. Thus (9), applied on each model, gives

\[
\ell_X:=c_X+6\nu
\ \in\ \overline{\operatorname{Eff}}(Z)^\vee
=\overline{\operatorname{Mov}}_1(Z)
\qquad\text{for every marked model }X.
\tag{10}
\]

Here the dual cone is taken in \(N_1(Z)_{\mathbb R}\). The equality is the effective-divisor/movable-curve duality of [Boucksom–Demailly–Păun–Peternell, Theorems 2.2 and 2.4](https://arxiv.org/pdf/math/0405285). The direct inequality on the left is already enough for the arguments below.

For an integral class \(D\in\overline{\operatorname{Eff}}(Z)\), any sequence consisting of \(D\)-negative smooth flops consequently has length at most

\[
N\leq
\left\lfloor
\frac{c_Z(D)+6H^2D}{2}
\right\rfloor.
\tag{11}
\]

Indeed, the Chern value decreases by at least two at every step and never falls below \(-6\nu(D)\). Outside the closed movable cone this does not claim a nef endpoint: a divisorial contraction can intervene.

If the Chern forms of marked models have unbounded norm, every convergent subsequence of their normalized directions lies in \(\overline{\operatorname{Eff}}(Z)^\vee\), by dividing (10) by the norm. This improves the weaker movable-divisor dual constraint: the affine bound holds before taking a limit.

## Dickson finiteness in the closed effective cone

Let

\[
P=\operatorname{Cone}(E_1,\ldots,E_r)
\subseteq\overline{\operatorname{Eff}}(Z)
\tag{12}
\]

be rational polyhedral. Scale each generator to an integral divisor class. No effectiveness of the individual \(E_i\) is required.

For every marked ample chamber \(\operatorname{Amp}(X)\) whose interior meets \(P\), associate the vector

\[
v_X=\bigl(\ell_X(E_1),\ldots,\ell_X(E_r)\bigr)
\in\mathbb Z_{\geq0}^{\,r}.
\tag{13}
\]

Suppose two distinct such chambers have \(v_X\geq v_Y\) coordinatewise. Then \(c_X-c_Y\) is nonnegative on \(P\), since the common term \(6\nu\) cancels. Choose a rational class \(A\in P\cap\operatorname{Amp}(X)\), and scale it to be integral. On \(Y\), its transform is big movable. An \(A\)-directed flop sequence ends at its ample model \(X\). Distinct marked chambers require at least one negative step, so (3) gives

\[
c_Y(A)>c_X(A).
\tag{14}
\]

This contradicts the nonnegativity of \(c_X-c_Y\) on \(P\). Equality of vectors is also impossible for distinct chambers.

The vectors belonging to distinct chambers thus form an antichain in \(\mathbb Z_{\geq0}^{\,r}\). Dickson's lemma makes that antichain finite. For completeness, its sequence formulation follows by repeatedly extracting an infinite nondecreasing subsequence in each coordinate of any infinite sequence of nonnegative integer vectors. A comparable pair then exists.

We have proved:

> Every rational polyhedral cone in the closed effective cone meets only finitely many distinct marked ample-chamber interiors.

The argument does not require \(P\) to span the whole divisor space. It uses one ample rational class in each intersection.

### Scope and comparison

The corresponding finite-chamber result for rational polyhedral cones in the actual effective cone is already available in [Gachet–Lin–Stenger–Wang, Proposition 4.13](https://arxiv.org/pdf/2406.07307). The present Chern-height argument reaches generators in the closed effective cone without assuming they are effective.

An immediate sufficient condition for finitely many marked smooth birational models is the existence of a rational polyhedral envelope

\[
\overline{\operatorname{Mov}}(Z)
\subseteq P
\subseteq\overline{\operatorname{Eff}}(Z).
\tag{15}
\]

Every ample chamber then meets \(P\), so the preceding theorem applies. This implication is stronger than finiteness of isomorphism classes within a birational orbit, but constructing such an envelope is additional cone geometry. Neither finite \(\operatorname{Bir}(Z)\) alone nor the established polarization bounds have supplied (15).

The use of chamber interiors is essential. Infinitely many closed nef chambers can contain the same rational boundary class. For example, on a general tetraquadric the class \(H_3+H_4\) is fixed by the two coordinate involutions in the first two factors and belongs to the corresponding boundary nef faces. The current theorem does not count those boundary incidences; see the tetraquadric geometry in [general-high-degree-flop.md](general-high-degree-flop.md).

## Remaining global question

The new descent mechanism removes effectivity as an obstacle for a rational closed movable boundary class. The prime-divisor estimate also supplies a uniform affine constraint on all Chern forms, and converts any rational polyhedral envelope in the closed effective cone into finite marked chambers.

The unresolved step is to control all chamber interiors without presupposing such an envelope, or to obtain enough uniform geometry after minimizing over markings. In particular, these results do not establish a uniform positive log-canonical coefficient for a transformed seed hyperplane, do not bound the minimized first-twist cohomology defect, and do not settle unrestricted deformation finiteness.
