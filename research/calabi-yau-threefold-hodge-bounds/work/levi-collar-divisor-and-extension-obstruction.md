# Levi collar, divisor incidence, and extension obstruction

Batch-thirty-six advance: [simultaneous collars and the volume flow](simultaneous-collar-and-volume-flow.md), under the explicit smooth-representative hypothesis for two distinct isotropic classes, give a complete common holomorphic C-action preserving every positive current in the Lorentz cone. The joint period group is nondiscrete and the overlap is not holomorphically convex. No global extension or radical bound follows.

This batch35 exploration keeps the extra hypothesis that a rational isotropic boundary class has at least two smooth semipositive representatives. It does not infer this hypothesis from zero Lelong numbers, nefness, or nonrigidity of positive currents. The collar construction and its period criterion from the preceding batch are used as accepted inputs, without a new audit.

The new endpoint deduction is that every regular collar level meets every nonexceptional prime divisor. Consequently neither of its two compatible side flat connections can extend to a global meromorphic connection. Its nonzero closed holomorphic transverse one-form also cannot extend meromorphically. Separately, projectivity, simple connectedness, rationality of the square-zero class, and a Zariski-dense essential set do not force discrete transverse periods: a classical nine-point blow-up gives a countermodel, including a threefold version with a vanishing second-Chern pairing.

These deductions have complete arguments below and await independent review. They do not prove the endpoint impossible or bound the Lorentz radical.

## Setting

Let \(g:X\to Y\) be the accepted crepant model, with \(X\) a smooth simply connected projective Calabi–Yau threefold and \(Y\) canonical and projective. Write \(D_X=g^*D\). The accepted endpoint includes

\[
D^2\ne0,
\qquad D^3=0,
\qquad D^2\cdot E>0
\quad\text{for every prime divisor }E\subset Y.
\]

Choose a nonzero rational future isotropic class \(a\in W\), and scale it so that \(a=c_1(L)\) for a Cartier line bundle \(L\) on \(Y\). Put \(\alpha=g^*a\). The Lorentz intersection identity gives

\[
\alpha D_X=cD_X^2,
\qquad c=Q(a,D)>0.
\tag{1}
\]

The endpoint says that \(L\) is nef and no positive power is effective. Assume additionally that \(\alpha\) has two distinct smooth semipositive representatives. The accepted application of Koike's theorem gives the remaining case with a pluriharmonic function \(h\) on the complement of an essential closed set, compact regular level components, and a holomorphic foliation tangent to those levels.

Fix a connected regular compact level \(M\). It has a collar

\[
N\simeq M\times(-\varepsilon,\varepsilon)
\]

on which \(dh\ne0\). The accepted collar construction supplies, in every sufficiently small such collar, a smooth closed semipositive form

\[
\beta=\chi(h)\,dh\wedge d^ch,
\qquad [\beta]=t\alpha,
\qquad t>0,
\tag{2}
\]

extended by zero outside that collar. Normalizing \(\chi\) fixes \(t\), but no argument below needs this normalization. It also supplies a cover by two thickened sides \(A,B\), with \(A\cap B=N\), and holomorphic flat connections \(\nabla_A,\nabla_B\) on \(g^*L\) over the respective sides. These are the connections obtained by subtracting the two collar curvature potentials from one global metric. They extend across \(M\), and their difference on \(N\) is a nonzero constant multiple of \(\partial h\).

The accepted period criterion says that discrete periods of \(d^ch|_M\) would make \(L\) semiample. In the endpoint they are therefore dense, and every leaf in \(M\) is dense in \(M\).

## Divisor incidence

**Proposition 1.** Every prime divisor \(E\subset X\) disjoint from \(M\) is \(g\)-exceptional. Thus every nonexceptional prime meets every regular Koike level.

**Proof.** If \(E\cap M=\varnothing\), compactness permits the collar in (2) to be chosen disjoint from \(E\). Hence

\[
0=\int_E\beta\wedge D_X
 =t\alpha\cdot D_X\cdot E
 =tcD_X^2\cdot E.
\tag{3}
\]

The first integral is the intersection pairing; it can be computed with any smooth representative of \(D_X\), since \(\beta\) vanishes near \(E\). If \(E\) is nonexceptional, the projection formula identifies the last intersection with the strictly positive intersection of \(D^2\) and the prime divisor \(g(E)\). This is a contradiction. \(\square\)

The statement deliberately allows exceptional primes on \(X\). The assumption excluding square-null primes is downstairs on \(Y\), and has not been strengthened silently.

There are useful consequences independent of any extension theorem:

* Every compact divisor contained in either open side is exceptional.
* A nonexceptional algebraic divisor cannot be placed outside the collar as a polar set for analytic continuation.
* If an irreducible compact curve \(C\subset X\) misses \(M\), the same localization gives \(\alpha\cdot C=0\). For a curve with \(D_X\cdot C>0\), the accepted Mori-cone description allows this for at most one future isotropic ray.

The last assertion is an incidence restriction on the higher Lorentz family. It does not identify the transverse period groups with algebraic intersection numbers on all of \(H_1(M)\); the side-cohomology kernel found in the preceding batch remains present.

## Meromorphic connection obstruction

**Proposition 2.** Neither \(\nabla_A\) nor \(\nabla_B\) is the restriction of a meromorphic connection on \(g^*L\) over all of \(X\).

**Proof.** Suppose such an extension \(\widetilde\nabla\) exists for \(\nabla_A\). Its polar divisor is disjoint from \(M\), because \(\nabla_A\) is holomorphic on a neighborhood of \(M\). Proposition 1 makes every polar component exceptional.

Choose a very ample divisor \(H\) on \(Y\). Two sufficiently general members of a sufficiently high multiple of \(|H|\) have a smooth complete-intersection curve \(C\subset Y_{\mathrm{reg}}\) avoiding the images of all exceptional components and the locus where \(g\) is not an isomorphism. These excluded loci have codimension at least two. Let \(\widetilde C\subset X\) be its lift.

Restricting \(\widetilde\nabla\) gives a holomorphic connection on \(g^*L|_{\widetilde C}\). A holomorphic connection on a line bundle over a compact smooth curve has degree zero: its curvature has type \((2,0)\), hence vanishes on the curve, and its de Rham Chern class is zero. On the other hand,

\[
\deg(g^*L|_{\widetilde C})
 =m^2a\cdot H^2>0.
\tag{4}
\]

The strict inequality follows because \(a\) is a nonzero nef class. For completeness, if a nef real divisor class \(a\) had \(aH^2=0\), the Hodge index theorem applied to \(a\) with respect to \(H\), together with \(a^2H\ge0\), would force \(a=0\) numerically. This contradiction proves the assertion. The proof for \(\nabla_B\) is identical. \(\square\)

Flatness of the proposed global meromorphic connection is not needed in this argument. It would follow anyway from agreement with the flat connection on an open set, but the positive-degree restriction already rules out the extension.

This is a statement about extending the specified connection, not about the existence of some meromorphic connection on \(g^*L\). Every line bundle can be meromorphically trivialized; the connection from such a trivialization generally fails to agree with either collar-compatible connection.

## Transverse differential obstruction

**Proposition 3.** The nonzero closed holomorphic one-form \(\vartheta=2\partial h\) on \(N\) has no meromorphic extension to \(X\).

**Proof.** A meromorphic extension could have poles only along primes disjoint from \(M\), and therefore only along exceptional primes by Proposition 1. It consequently descends to a regular holomorphic one-form on \(Y_{\mathrm{reg}}\).

Canonical singularities are klt. The extension theorem for differential forms on klt spaces extends this one-form holomorphically to a resolution; equivalently it has no exceptional poles. Applying this on a common resolution, and using descent of holomorphic one-forms through a modification between smooth manifolds, shows that the original meromorphic extension is holomorphic on \(X\). But

\[
H^0(X,\Omega_X^1)=0
\]

by simple connectedness and the Kähler property. This contradicts \(dh\ne0\) on \(N\). \(\square\)

The external input here is the klt extension theorem of Greb–Kebekus–Kovács–Peternell, [Theorem 1.4 and Theorem 1.5](https://www.numdam.org/item/10.1007/s10240-011-0036-0.pdf). The pole-free conclusion uses klt singularities; a general log canonical pair would allow logarithmic poles over its non-klt locus.

Proposition 3 rules out extension of this differential. It does not rule out extension of the foliation after multiplication by a nonconstant meromorphic factor. Those are different continuation problems.

## Holomorphic function and convexity obstruction

The following elementary facts clarify why a generic Hartogs or strongly pseudoconvex extension argument does not follow from the collar.

**Proposition 4.** In the nonsemiample case, every holomorphic function on a connected collar of \(M\), or on either connected thickened side containing that collar, is constant.

**Proof.** Let \(f\) be such a function. The modulus of \(f|_M\) has a maximum. At a maximizing point, the maximum principle on the complex leaf makes \(f\) constant on that leaf. The leaf is dense in \(M\), so continuity makes \(f\) constant on \(M\). A holomorphic function vanishing on a real hypersurface vanishes identically near it, and then on the connected domain by analytic continuation. \(\square\)

**Proposition 5.** Neither component of \(X\setminus M\) admits an exhaustion whose Levi form has at least two positive eigenvalues outside a compact set. In dimension three, in particular, neither component is \(2\)-convex in the usual Andreotti–Grauert convention.

**Proof.** There are compact nearby levels \(M_s\) in each component, tending to its boundary \(M\). Let \(\varphi\) be a proposed exhaustion. For \(s\) close to the boundary, the entire \(M_s\) lies outside the exceptional compact set. At a maximum of \(\varphi|_{M_s}\), the Levi form of \(\varphi\) restricts nonpositively to the complex leaf tangent space, which has complex codimension one. A Hermitian form with this property has at most one positive eigenvalue, a contradiction. \(\square\)

This proof only needs the nearby compact Levi-flat levels; dense leaves are unnecessary for Proposition 5. It also excludes strong pseudoconvexity near the end. Strong convexity hypotheses in extension results are therefore genuinely unavailable here. The cohomological \(1\)-ampleness of \(D\) does not, by itself, supply such an exhaustion of either side.

For comparison with the literature, Adachi–Biard's [Theorem 1](https://arxiv.org/html/2011.06379v2) excludes a transversely affine real-analytic Levi-flat hypersurface in a compact Kähler surface when its complement is \(1\)-convex. Their assumption is stronger than the weak pseudoconvexity furnished by a Levi-flat boundary. In the present collar situation, Proposition 5 already explains the failure of that assumption directly.

## Projective countermodel to the coarse hypotheses

Here is a concrete reason not to deduce finite holonomy from projectivity, rationality, or \(H^1(X,\mathbb R)=0\). The geometric existence input is classical: choose nine suitable Diophantine points on a smooth cubic in \(\mathbb P^2\), so that on the blow-up \(S\) the strict transform \(C\) has a non-torsion unitary flat normal bundle and a holomorphically linearizable neighborhood. Koike describes this situation in [Section 7.3](https://arxiv.org/html/2110.04864v2#S7.SS3), using the earlier work of Arnol'd, Ueda, and Brunella. We now derive the relevant properties.

Put \(L_S=\mathcal O_S(C)\) and \(\alpha_S=c_1(L_S)\). Then \(S\) is rational and simply connected,

\[
C^2=0,
\qquad K_S=-C,
\qquad \alpha_S\ne0.
\tag{5}
\]

On the linearized neighborhood, use unitary transition functions for \(N_{C/S}\), with fiber coordinate \(w\). Then \(h=\log|w|^2\) is globally defined off \(C\). Choose a smooth convex function \(F\) which is constant for sufficiently small \(h\), equals \(h\) plus a constant for sufficiently large \(h\), and has \(F''\ge0\).

The metric with local weight \(F(h)\) is flat near \(C\). Outside a slightly larger neighborhood it glues to the metric for which the canonical section of \(\mathcal O_S(C)\) has constant norm. Its curvature is a smooth semipositive form supported in an annulus around \(C\). Varying \(F\) gives at least two distinct smooth semipositive representatives of \(\alpha_S\). In particular \(L_S\) is nef.

The line bundle is not semiample. Indeed, global generation of \(L_S^m\) would imply global generation of its restriction \(N_{C/S}^m\). A globally generated degree-zero line bundle on a compact curve is trivial, contradicting the non-torsion choice of \(N_{C/S}\).

A circle level of \(h\) has a transverse period group generated, up to a fixed normalization, by

\[
2\pi,\qquad \theta_1,\qquad \theta_2,
\tag{6}
\]

where \(e^{i\theta_1},e^{i\theta_2}\) are the normal bundle's unitary holonomies around generators of \(\pi_1(C)\). At least one \(\theta_j/(2\pi)\) is irrational. Otherwise both generators would have finite order and the bundle would be torsion. Thus the period group is dense, and the flat connection on the tubular side has infinite holonomy.

The accepted earlier implication, “rational square-zero class, \(q=0\), two smooth semipositive representatives, and essential set contained in a proper analytic subset imply semiampleness,” shows that this example's essential set is Zariski dense. It is therefore a countermodel even after adding that condition. Its effective divisor \(C\) does not exhaust the essential set.

There is also a threefold version. Take

\[
X_0=S\times\mathbb P^1,
\qquad L_0=\operatorname{pr}_S^*L_S,
\qquad \alpha_0=c_1(L_0).
\tag{7}
\]

Then \(X_0\) is smooth, projective, and simply connected, with \(h^{1,0}=h^{2,0}=0\). The class \(\alpha_0\) is integral, nef, nonzero, square-zero, smoothly semipositive, and nonsemiample. Every smooth \(\alpha_0\)-plurisubharmonic potential is constant on the \(\mathbb P^1\) fibers: its restriction is subharmonic on a compact curve. Thus the entire space of these potentials is pulled back from \(S\), and the essential set is the product of the essential set on \(S\) with \(\mathbb P^1\). It remains Zariski dense. The collar level is the product of the preceding level with \(\mathbb P^1\), so its period and infinite-holonomy obstruction persists.

Moreover,

\[
c_2(X_0)=\operatorname{pr}_S^*c_2(S)
 +\operatorname{pr}_S^*c_1(S)\operatorname{pr}_{\mathbb P^1}^*c_1(\mathbb P^1),
\]

and consequently

\[
c_2(X_0)\cdot\alpha_0=0,
\tag{8}
\]

because the first product vanishes by dimension and \(c_1(S)\alpha_S=\alpha_S^2=0\).

This is not an endpoint counterexample. Its canonical bundle is nontrivial, \(L_0\) is effective, and no full Lorentz cone with the endpoint's absence of square-null primes is asserted. It does show that the listed coarse arithmetic and topological properties, even together with a vanishing second-Chern pairing, do not force finite side holonomy.

## Remaining implication

The endpoint would have to combine dense transverse periods, infinite side holonomy, an absence of nonconstant holomorphic functions on the sides, and the nonextension conclusions of Propositions 2 and 3. The no-square-null-prime condition makes these continuation obstructions stronger; it does not itself turn the side flat bundles into algebraic local systems.

A successful continuation argument must therefore establish a new extension theorem using the Calabi–Yau structure, the higher Lorentz family, or some additional analytic control. It cannot invoke projectivity alone to extend a connection from an analytic open side, and cannot substitute weak pseudoconvexity for strong convexity. No new mechanism producing smooth representatives from zero-Lelong currents has been proved in this batch.
