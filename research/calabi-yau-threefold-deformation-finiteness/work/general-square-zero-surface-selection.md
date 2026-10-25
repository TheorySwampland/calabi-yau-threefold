# Square-zero selection through an auxiliary surface class

Date: 2026-10-25. Status: a derived rational-selection theorem in the cubic-zero envelope branch, and an actual obstruction to smooth semipositivity; independent mathematical review remains pending. Movable-ray attainment and unrestricted deformation finiteness remain unresolved.

Stronger consequence: the [equidimensional cover theorem](general-equidimensional-chern-cover.md#local-defect-becomes-a-global-exclusion) turns the rational span below into positive augmented irregularity. Since the target here is smooth, its product cover is étale and forces Euler number zero. The nonzero-Euler, cubic-zero, no-full-null-prime hypothesis package of this theorem is therefore excluded altogether. The separate current example retains its stated scope.

## Result

Let \(X\) be a smooth strict projective Calabi–Yau threefold, and let \(D\) be a nonzero real nef class such that

\[
D^2=0,
\qquad c_2(X)D=0,
\qquad \mathbb R_{\ge0}D\text{ is irrational}.
\tag{1}
\]

Write \(W\) for its smallest rational linear envelope. A prime divisor is fully null if the pullback of \(D\) to a resolution of its normalization is numerically trivial.

**Theorem.** Assume that

\[
c_3(X)\ne0,
\qquad W^3=0,
\qquad\text{there is no fully }D\text{-null prime divisor}.
\tag{2}
\]

Then rational nef Chern-zero classes span \(W\). In particular, \(W\) contains a rational nef class \(M\) with

\[
M^3=0,
\qquad M^2\ne0,
\qquad c_2(X)M=0.
\tag{3}
\]

It gives a genus-one fibration under the unit's accepted semiampleness input. Taking \(M\) to be a positive sum of a spanning selection also makes \(D\) numerically trivial on every fiber, and therefore forces \(n(D)\le2\). Every selected class annihilates every original \(D\)-null curve, because each such curve defines a rational linear equation vanishing on \(W\).

Here \(W^3=0\) means that the entire trilinear cubic restricts to zero on \(W\). This condition holds automatically when \(\dim W=2\). More generally, it is equivalent to \(Duv=0\) for all \(u,v\in W\).

The theorem does not restrict the nef dimension of \(D\). It therefore supplies a new selection mechanism in nef dimension three, beyond [selection from a nef reduction](general-nef-reduction-selection.md). It uses another class in \(W\) with ample surface restriction; the original square-zero class itself never has ample surface restriction.

A separate actual example below shows that (1), even with nef dimension three, does not ensure a smooth semipositive representative. Its unique positive current can have Hölder potentials and zero Lelong numbers while its coefficients are unbounded along divisors. That example has fully null primes and infinite birational automorphism group, and is not a counterexample to the theorem or to the finite-birational-group attainment problem.

## An ample restriction inside the envelope

Choose a very ample Cartier divisor \(A\). The fixed-point lemma and incidence bound in [the null-incidence argument](general-null-incidence-selection.md#a-family-through-one-point) do not use positive surface square. Absence of fully null primes bounds every parameter component of integral null curves by dimension two. Containment of a fixed curve imposes at least three conditions on \(|2A|\). Thus a very general smooth

\[
S\in|2A|
\tag{4}
\]

contains no \(D\)-null curve. The restriction \(D|_S\) is strictly nef and has square zero; it is not ample.

Put \(H=[S]\) and let

\[
Q(u,v)=Huv
\tag{5}
\]

be the Hodge-index form. Its restriction to the rational space \(W\) has a positive vector. Indeed, if the restriction had no positive vector, it would be negative semidefinite. Since \(Q(D,D)=0\), the class \(D\) would belong to its radical. This radical is defined over \(\mathbb Q\), and the Lorentz signature of the ambient form makes its dimension at most one. It would therefore make the ray of \(D\) rational, contrary to (1).

Choose a rational \(w\in W\) with

\[
Q(w,w)>0,
\qquad Q(D,w)>0.
\tag{6}
\]

The second inequality orients \(w\) toward the same component of the positive cone as an ample class. In particular, \(w|_S\) has positive square and positive ample degree, and is big by surface Riemann–Roch. Take a Kodaira decomposition

\[
w|_S\equiv B+G,
\qquad B\text{ ample real},\quad G\ge0.
\tag{7}
\]

For sufficiently small \(\epsilon>0\), the class

\[
u=D+\epsilon w
\tag{8}
\]

restricts amply to \(S\). Outside the finitely many components of \(G\), use the ample class \(D|_S+\epsilon B\) and the nonnegative intersection with \(G\). On those components, strict nefness of \(D|_S\) preserves positive intersection for small \(\epsilon\). The square is positive by (6), so \(u|_S\) is big and nef with no null curve, hence ample. This last real-class assertion follows from a Kodaira decomposition and a sufficiently small subtraction of an ample class, as in the cited incidence argument.

Consequently

\[
\mathcal U=\{u\in W:u|_S\text{ is ample}\}
\tag{9}
\]

is a nonempty relatively open cone. No class in \(\mathcal U\) has been declared nef on \(X\).

## Hyperplane vanishing without a global positivity hypothesis

**Lemma.** Let \(X\) be a smooth projective threefold, let \(S\) be a smooth ample divisor with \(H=[S]\), and let \(\mathcal F\) be a fixed vector bundle. There is an integer \(a\) such that every line bundle \(L\) satisfying

\[
L|_S-aH|_S\text{ is nef}
\tag{10}
\]

has

\[
H^i(X,\mathcal F\otimes L)=0
\qquad(i\ge2).
\tag{11}
\]

**Proof.** Fujita vanishing on the fixed surface, applied to \(\mathcal F|_S\) and the ample line bundle \(H|_S\), supplies an \(a\) such that (10) implies

\[
H^i\!\left(S,\mathcal F|_S\otimes L|_S\otimes\mathcal O_S(kH)\right)=0
\qquad(i>0,\ k\ge1).
\tag{12}
\]

For each \(k\ge1\), restrict \(\mathcal F\otimes L(kS)\) to the same divisor \(S\). Equation (12) makes the transition maps

\[
H^i\!\left(X,\mathcal F\otimes L((k-1)S)\right)
\longrightarrow
H^i\!\left(X,\mathcal F\otimes L(kS)\right)
\tag{13}
\]

isomorphisms for \(i\ge2\). For each individual \(L\), Serre vanishing makes the group on the right zero when \(k\) is sufficiently large. Iterating back proves (11). The terminal Serre twist may depend on \(L\); it is not required to be bounded. \(\square\)

The surface Fujita input is the same fixed-bundle vanishing used in [the earlier Euler argument](general-irrational-euler-selection.md#vanishing-for-an-approximation-with-bounded-error). The new point is to let the terminal twist depend on \(L\), while (12) controls every intervening layer. There is no global nefness, bounded-error approximation, or positivity assumption on \(L\) away from \(S\).

In particular, if \(u\) is rational and \(u|_S\) is ample, sufficiently divisible large multiples \(L=mu\) satisfy (11), for any fixed finite list of vector bundles.

## An exact Euler index

Minimality of \(W\) and the rational Chern functional imply

\[
c_2(X)|_W=0.
\tag{14}
\]

Fix any rational \(u\in\mathcal U\), and take a sufficiently divisible large integer \(m\), so that \(L=mu\) is integral and the preceding lemma applies to \(\Omega_X^1\) and \(\Omega_X^2\). By (2) and (14), Calabi–Yau Riemann–Roch gives exactly

\[
\chi(X,\Omega_X^1\otimes L)=-\frac12c_3(X),
\qquad
\chi(X,\Omega_X^2\otimes L)=\frac12c_3(X).
\tag{15}
\]

One of these numbers is positive. Higher cohomology in degree at least two vanishes, so the corresponding bundle has a nonzero section. The [twisted-differential pseudoeffectivity lemma](general-irrational-euler-selection.md#twisted-differential-and-pseudoeffectivity), obtained from Campana–Păun's quotient-determinant theorem, makes \(L\), and hence \(u\), pseudoeffective.

Thus every rational point of the open cone \(\mathcal U\) is pseudoeffective. In particular,

\[
\operatorname{span}_{\mathbb Q}
\bigl(W_{\mathbb Q}\cap\overline{\operatorname{Eff}}(X)\bigr)=W_{\mathbb Q}.
\tag{16}
\]

Only fixed one-forms and two-forms occur. A growing symmetric power and an estimate balancing its growth against a negative cubic are unnecessary because the cubic is identically zero on this envelope.

## Rational nef selection

Apply the existing [small-fixed-part criterion](general-rank-two-null-selection.md#small-fixed-part-for-a-pseudoeffective-integral-class) to (16). Here is the precise connection. Choose finitely many rational pseudoeffective classes spanning \(W\), and a bounded open set \(U\subset W\) inside their positive cone. Subadditivity of divisorial asymptotic multiplicity bounds all \(N_\sigma(u)\), \(u\in U\), on one finite set of prime divisors.

Minimality of \(W\) makes the flow \(tD\) dense in its lattice torus. Therefore one can choose integral classes

\[
L_j=t_jD+\epsilon_j u_j,
\qquad
t_j\longrightarrow\infty,
\quad\epsilon_j\longrightarrow0^+,
\quad u_j\in U.
\tag{17}
\]

They are pseudoeffective, have Chern degree zero, and have negative parts tending coefficientwise to zero on the fixed finite support. The cited criterion makes every sufficiently large \(L_j\) nef. If the rational span of all rational nef classes in \(W\) were proper, minimality would put \(D\) outside that span, whereas (17) and \(L_j/t_j\to D\) would put it inside. This proves the spanning assertion.

All selected classes have cube zero. Since \(\dim W\ge2\), choose two independent nonzero rational nef classes in \(W\). If one has numerical dimension two, take it. Otherwise both are square-zero; the ample Hodge-index form makes their mixed product with an ample class positive, so their sum has numerical dimension two. This proves (3). More strongly, take a finite spanning collection and let \(M\) be its sum. It still has numerical dimension two. On a curve contracted by the semiample morphism of \(M\), all the nonnegative summand degrees vanish, so every class of \(W\), including \(D\), has degree zero. Under accepted semiampleness this gives \(n(D)\le2\).

Finally, if \(\dim W=2\), the restricted rational binary cubic has a double zero at the irrational point \([D]\), because \(D^2=0\). A nonzero rational cubic cannot have an irrational repeated root: its minimal polynomial would have degree at least two, whose square would divide a polynomial of degree three. Therefore the restricted cubic is identically zero. In any rational rank, the condition \(Duv=0\) for all \(u,v\in W\) implies \(W^3=0\): for rational \(u,v\), the rational functional \(z\mapsto zuv\) vanishes on \(D\), hence on its minimal rational envelope. The converse is immediate. \(\square\)

## An actual obstruction to smooth semipositivity

The selection proof uses algebraic classes on an ample surface, not smooth representatives of \(D\). This distinction is necessary even in the square-zero, maximal-nef-dimension situation.

Let \(E=\mathbb C/(\mathbb Z+\mathbb Z\zeta)\), where \(\zeta\) is a primitive cube root of unity, let \(A=E^3\), and let \(X\) be the smooth crepant resolution of \(A/\langle\zeta I\rangle\). There is a diagram

\[
\widetilde A=\operatorname{Bl}_{27}A
\xrightarrow{\ q\ }X,
\qquad
\widetilde A\xrightarrow{\ b\ }A,
\tag{18}
\]

where \(q\) is finite of degree three and ramifies over the exceptional planes. The threefold \(X\) is strict and simply connected. The construction and the identity

\[
c_2(X)=2\sum_{i=1}^{27}[\ell_i]
\tag{19}
\]

are recorded in [Filippini–Garbagnati, §1, especially p. 8](https://arxiv.org/pdf/1102.1854), where \(\ell_i\) is a line in an exceptional plane. This is the same geometric threefold used in [the earlier real Chern-null example](general-real-null-selection.md).

Set

\[
\theta=dz_1+\sqrt2\,dz_2+\sqrt3\,dz_3,
\qquad \omega=i\theta\wedge\overline\theta.
\tag{20}
\]

Its class lies in \(N^1(A)_{\mathbb R}\) and is scalar-invariant. It descends to the quotient and defines a nef class \(D\) on \(X\) with \(q^*D=b^*[\omega]\). Thus \(D\ne0\), \(D^2=0\), and (19) gives \(c_2(X)D=0\).

Every nonconstant algebraic curve in \(A\) has positive \(\omega\)-degree. A null curve would have tangent directions in \(\ker\theta\); the positive-dimensional abelian subvariety generated by its translates would have tangent space in the same kernel. Every positive-dimensional abelian subvariety of \(E^3\) has a nonzero tangent vector in \(\mathbb Q(\zeta)^3\), contrary to the \(\mathbb Q(\zeta)\)-linear independence of \(1,\sqrt2,\sqrt3\). Consequently the \(D\)-null curves on \(X\) are exactly those lying in the exceptional planes, and

\[
n(D)=3.
\tag{21}
\]

The class \([\omega]\) has a unique positive closed current. To prove this, average any such current \(T\) over translations of the torus. The average equals \(\omega\), since invariant forms inject into torus cohomology. For every real \(v\in\ker\omega\), positivity and zero average force the measure \(T(v,Jv)\) to vanish. Positive-matrix Cauchy–Schwarz then gives \(\iota_vT=0\), and closedness gives \(\mathcal L_vT=0\). The kernel translations are dense: their real annihilator is the span of \(\operatorname{Re}\theta\) and \(\operatorname{Im}\theta\), containing no nonzero integral character because the displayed coefficient ratios are irrational. Hence \(T\) is invariant under every translation and equals \(\omega\).

If \(S\) is a positive current representing \(D\) on \(X\), then \(b_*q^*S=\omega\). The difference \(q^*S-b^*\omega\) is a closed order-zero current supported on the exceptional divisors of \(b\), hence a real linear combination of their integration currents. Its cohomology class is zero, and those exceptional classes are independent. Therefore

\[
q^*S=b^*\omega.
\tag{22}
\]

In a blowup chart \(z=(s,su,sv)\), the quotient coordinates are \((w,u,v)=(s^3,u,v)\). Equation (22) forces the local potential

\[
\Phi=|w|^{2/3}|1+\sqrt2u+\sqrt3v|^2.
\tag{23}
\]

At a generic exceptional point the normal coefficient of the current is

\[
\frac{|1+\sqrt2u+\sqrt3v|^2}{9}|w|^{-4/3}.
\tag{24}
\]

It is unbounded. Thus \(D\) has no smooth semipositive representative, or even one with continuous coefficients. Its unique positive current nevertheless has continuous Hölder-\(2/3\) potentials and zero Lelong numbers everywhere.

This does not obstruct rational selection elsewhere in the Chern-null face: the example already has rational Chern-zero classes, and its birational automorphism group is infinite. It specifically rules out promoting a square-zero class to a smooth semipositive form from numerical dimension, Chern degree, maximal nef dimension, current uniqueness, or vanishing Lelong numbers alone.

## Remaining boundary

The new selector covers the cubic-identically-zero envelope at nonzero Euler characteristic once fully null primes are absent. A negative nonzero restricted form \(Duv\) or Euler number zero is not eliminated by this smooth-source argument. The [square-zero canonical reduction](general-square-zero-null-contraction.md) now contracts every fully null prime of an attained irrational square-zero ray, retains the exact rational envelope and nef cone, and gives a separate fixed-index selector on the normal target. That continuation uses coherent surface vanishing and the actual reflexive tensor index; it does not transfer the smooth third-Chern formula across the contraction.

For an unattained movable radical ray, nefness is still missing and neither the surface argument nor a nef reduction can be invoked. The analytic example likewise supplies no finite-birational-group counterexample. Actual attainment remains open.
