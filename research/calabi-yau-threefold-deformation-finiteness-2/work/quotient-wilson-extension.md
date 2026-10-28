# Wilson's rank-two argument and persistent quotient divisors

Date: 2026-10-28.

## Status

This note does **not** claim that Wilson's fixed-cubic-and-Chern boundedness theorem automatically extends to nonsimply-connected threefolds. It removes the Picard-torsion issue for quotients of bounded sources, isolates the fibered branch that is already covered by current boundedness, and identifies the remaining geometric hypothesis needed for a proof adaptation.

The remaining issue is the geometry of persistent nonmovable primes on generic quotient deformations, particularly the conductor of a singular Type-III image curve. A deformation argument controlling the genus of the normalization does not by itself control its arithmetic genus. This distinction affects both the lower Chern bound and the local singularity control used by Wilson.

The elementary deductions below are complete at their stated scope and await independent review. The theorem in [quotient numerical data](quotient-numerical-data.md) is used as an input, without re-auditing it.

## Source boundary

The relevant source is Wilson, [arXiv:1706.01268v8](https://arxiv.org/pdf/1706.01268v8), dated April 25, 2023. Its Theorem 0.3 is stated in a paper assuming simply connected CY3s. The proof sections read for this adaptation include Proposition 1.1, the persistent-prime package in §2, Theorem 4.5, Theorem 5.7, Proposition 6.1 and the divisor-selection arguments of Theorems 6.2, 6.3 and 7.1.

The particular input to Proposition 1.1's reverse-flop induction is a lower bound on \(c_2E\) for the rigid nonmovable primes occurring there. The rank-two selection also uses Proposition 2.2, the surface-section threshold in Lemma 2.3, and Lemma 2.4's cubic/Chern inequality. These are connected parts of one geometric package, rather than consequences of lattice rank alone.

## Uniform torsion removal

Let \(\mathcal B\) be a bounded collection in the problem class and let \(X=Y/G\), where \(Y\in\mathcal B\) and \(G\) acts freely. The first [cover note](finite-cover-descent.md) gives \(|G|\le N\) uniformly.

**Lemma 1.** There is a single integer \(e>0\), depending only on \(\mathcal B\), annihilating \(\operatorname{Pic}(X)_{\mathrm{tors}}\) for all these quotients.

**Proof.** Since \(H^1(Y,\mathcal O_Y)=0\), \(H_1(Y,\mathbb Z)\) is finite. Smooth proper stratification of the bounded source family supplies an integer \(t\) annihilating all these groups. The covering-group sequence gives an exact sequence

\[
H_1(Y,\mathbb Z)_G\longrightarrow H_1(X,\mathbb Z)
\longrightarrow G_{\mathrm{ab}}\longrightarrow0.
\]

Writing \(n=|G|\), multiplication by \(n\) sends every element of \(H_1(X,\mathbb Z)\) into the image of the first term; multiplication by \(t\) then kills it. Thus \(nt\) annihilates \(H_1(X,\mathbb Z)\).

The exponential sequence identifies \(\operatorname{Pic}(X)\) with \(H^2(X,\mathbb Z)\), because \(H^1(\mathcal O_X)=H^2(\mathcal O_X)=0\). The universal-coefficient theorem identifies its torsion with \(\operatorname{Ext}^1(H_1(X,\mathbb Z),\mathbb Z)\). Hence

\[
e=t\operatorname{lcm}(1,2,\ldots,N)
\tag{1}
\]

works. ∎

Consequently the assignment

\[
\operatorname{Pic}(X)/\mathrm{torsion}\longrightarrow\operatorname{Pic}(X),
\qquad [L]\longmapsto L^{\otimes e}
\tag{2}
\]

is well-defined and is a homomorphism. Numerical divisor calculations can be carried out on a fixed finite-index sublattice and then interpreted as actual line-bundle equalities. Cubes and Chern degrees are multiplied by \(e^3\) and \(e\), respectively. Riemann–Roch and numerical positivity are unchanged by torsion twists. This resolves the torsion-free Picard-group convention in Wilson's §1 for this bounded-source quotient setting; it does not resolve effectivity or cone position.

## Branch already covered

If \(c_2(X)\) is numerically zero, Ricci-flat Chern–Weil theory makes \(X\) a flat quotient; the infinite-fundamental-group classification recorded in [finite-cover descent](finite-cover-descent.md) supplies finiteness in that sector.

The simple-connectedness use in Wilson's Theorem 5.7(ii) is to obtain a rational base for an elliptic fibration. Once a fibration actually exists, the present project can use Engel–Filipazzi–Greer–Mauri–Svaldi, [arXiv:2507.00973v1](https://arxiv.org/html/2507.00973v1), Corollaries 1.2 and 8.3, directly. Their CY3 convention includes the cohomology-vanishing class here and does not require simple connectedness. Thus that rational-base step need not be extended to prove boundedness of the actual fibered quotients.

Neither replacement says that a nonfibered quotient can be deformed to a fibered member or that an arbitrary flop is a smooth deformation equivalence.

## What a movable witness proves

The first half of Wilson's movable-divisor argument has a useful quantitative form independent of a lower bound for exceptional primes.

**Lemma 2.** Let \(D\) be an integral big movable divisor on a smooth projective threefold with trivial canonical bundle. Let \((Y,D_Y)\) be obtained by a sequence of \(D\)-directed smooth flops with \(D_Y\) nef. Then

\[
0<D_Y^3\le D^3+\left(\frac{c_2(X)D}{2}\right)^3.
\tag{3}
\]

The number of nontrivial directed steps is at most \(c_2(X)D/2\).

**Proof.** The local flop formula writes the total positive Chern drop as

\[
c_2(X)D-c_2(Y)D_Y=2\sum_j a_j,
\]

and the total cube increase as

\[
D_Y^3-D^3=\sum_j a_j^3.
\]

Here each positive integer \(a_j\) is the degree of \(-D\) on a virtual local flopping curve, repeated according to its nonnegative multiplicity. Since \(D_Y\) is nef, \(c_2(Y)D_Y\ge0\). Thus \(\sum_j a_j\le c_2(X)D/2\), while \(\sum_j a_j^3\le(\sum_j a_j)^3\). Every nontrivial step contributes at least one positive integer. These give the two claims. ∎

Thus finitely many numerical possibilities for a big movable witness give bounded nef endpoints, by Martinelli–Schreieder–Tasin, Corollary 10. They give birational boundedness of the starting varieties. A bounded number of flops does not yet count the possible starting smooth models: their curve classes can have unbounded degree relative to a fixed ample class on the endpoint. This is why the reverse-flop portion of Wilson's proof contains additional prime-divisor information.

## Equivariant deformation

For an étale Galois cover \(p:Y\to X\), the identity \(T_Y\simeq p^*T_X\) and exactness of invariants in characteristic zero give

\[
H^1(X,T_X)\simeq H^1(Y,T_Y)^G.
\tag{4}
\]

Finite étale covers lift uniquely over infinitesimal thickenings; see [Stacks Project, §76.9, Lemma 76.9.6](https://stacks.math.columbia.edu/tag/05ZJ). The deformation problem for \(X\) therefore corresponds to the equivariant deformation problem for \(Y\). A statement about a generic point of the full deformation space of \(Y\) cannot simply be applied to its \(G\)-fixed locus.

There is, however, no obstruction from taking invariants **once the appropriate joint obstruction map is known to be surjective**. Explicitly, if

\[
\delta:V\twoheadrightarrow W
\]

is a \(G\)-equivariant linear map, then \(\delta:V^G\twoheadrightarrow W^G\) is surjective. For an invariant \(w\), average any preimage over \(G\). Thus a classical smooth-image ruling theorem formulated as a joint equivariant obstruction surjection descends without losing surjectivity. This note does not assert that a classical smooth ruled divisor can remain generically merely because a quotient is taken.

The point requiring geometric input is the precise target of that obstruction map for a nonnormal exceptional divisor or a singular image curve. A genus contribution visible on a normalization is not automatically the whole target.

## Conductor contribution

Let \(f:E\to C\) be an actual divisorial contraction over an integral reduced curve. Assume

\[
f_*\mathcal O_E=\mathcal O_C,
\qquad R^1f_*\mathcal O_E=0.
\tag{5}
\]

Write \(\nu:C^\nu\to C\) for the normalization and

\[
\delta(C)=\operatorname{length}(\nu_*\mathcal O_{C^\nu}/\mathcal O_C).
\]

**Lemma 3.** Under (5),

\[
h^1(E,\mathcal O_E)=p_a(C)=g(C^\nu)+\delta(C)
\tag{6}
\]

and

\[
2E^3+c_2(X)E=12\bigl(1-g(C^\nu)-\delta(C)\bigr).
\tag{7}
\]

**Proof.** The normalization sequence and the equality of the spaces of global constants give

\[
0\longrightarrow H^0(\nu_*\mathcal O_{C^\nu}/\mathcal O_C)
\longrightarrow H^1(C,\mathcal O_C)
\longrightarrow H^1(C^\nu,\mathcal O_{C^\nu})\longrightarrow0.
\]

Leray and (5) identify \(H^1(E,\mathcal O_E)\) with \(H^1(C,\mathcal O_C)\), proving (6). The Cartier-divisor exact sequence on \(X\), together with \(K_X\simeq\mathcal O_X\), gives

\[
\chi(\mathcal O_E)=\frac{E^3}{6}+\frac{c_2(X)E}{12}.
\]

Equation (5) identifies this Euler characteristic with \(1-p_a(C)\). This proves (7). ∎

Even if a deformation argument proves \(g(C^\nu)=0\), equation (7) retains \(-12\delta(C)\). Therefore an upper cube bound such as \(E^3\le8\) gives only

\[
c_2(X)E\ge-4-12\delta(C),
\]

unless the conductor term is controlled. Normalization genus alone does not restore a uniform prime Chern bound. This observation does not produce an actual counterexample to such a bound.

## Free stabilizer of a classical prime

**Lemma 4.** If a prime divisor \(E\subset Y\) satisfies \(\chi(\mathcal O_E)=1\), then its stabilizer in a finite group acting freely on \(Y\in\mathcal C\) is trivial.

**Proof.** Let \(K\) stabilize \(E\), and let \(q:Y\to Y/K\) be the quotient. The invariant Cartier ideal of \(E\) descends along the torsor, so \(E=q^*D\) for a Cartier divisor \(D\) on the smooth quotient. The ambient divisor Riemann–Roch formula, together with étaleness, gives

\[
\chi(\mathcal O_E)
=\frac{E^3}{6}+\frac{c_2(Y)E}{12}
=|K|\left(\frac{D^3}{6}+\frac{c_2(Y/K)D}{12}\right)
=|K|\chi(\mathcal O_D).
\]

Thus \(|K|\mid1\). This proof permits a singular \(E\). ∎

If, in addition, the translates of such an \(E\) are pairwise disjoint, the quotient map restricts to an isomorphism on \(E\) and on a sufficiently small analytic neighborhood. Classical contraction geometry then descends locally unchanged. This covers the disjoint-orbit sector of rational exceptional primes. Trivial stabilizer alone does not imply disjoint translates: intersections can be identified in the quotient and create nonnormal gluing. That is precisely why the lemma does not remove the conductor issue.

## Exact missing lemma

A sufficient statement for the intended Wilson adaptation is the following.

**Persistent-conic lemma, unproved here.** For every very general quotient deformation under consideration, and every rigid nonmovable prime on any smooth minimal model needed in the directed-flop argument, an appropriate directed sequence reaches a primitive divisorial contraction whose exceptional prime is either of Type II or belongs to the classical Type-III geometry over a smooth rational curve. In the latter case the generic normal-conic or \(\overline{\mathbb F}_{3,2}\) alternative used in Wilson's §2 must apply.

This hypothesis is deliberately about persistent primes in the relevant full quotient deformation space. It is not the assertion that every Type-III image on every special CY3 is smooth. Nor is it obtained by replacing a singular curve by its normalization.

Such a lemma would supply the local package needed by the proof: the Chern lower bound on rigid primes, the cube/Chern finiteness statements, and uniform control of the generic surface-section singularity in the zero or negative Chern cases. Together with Lemma 1 and the already-bounded fibered sector, it would permit the rank-two fixed-data argument to be transported. Proving only the torsion and fibration replacements leaves this package unproved.

A weaker replacement could suffice if it directly supplied the corresponding uniform numerical and threshold bounds, including the conductor contribution. No such replacement is established in this note.

## Consequence for the current route

The finite numerical-data theorem for quotients remains intact. This note isolates why it is premature to combine that theorem with Wilson's Theorem 0.3 and declare every rank-two quotient bounded. The remaining task is a geometric persistence statement, not the formal identification of integral divisor classes.

The independent [quotient-cone selector](quotient-cone-selection.md) instead uses the bounded Chern degree of an actual norm polarization and the fixed binary cubic to control volume directly in its stated sectors. It need not wait for the full persistent-conic lemma.
