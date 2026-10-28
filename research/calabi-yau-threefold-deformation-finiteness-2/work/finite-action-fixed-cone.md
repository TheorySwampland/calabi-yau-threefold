# Finite action and the fixed ample cone

Date: 2026-10-28. Status: new selector criterion, centralizer reduction, and compact metric example, awaiting independent review. The unrestricted deformation-finiteness proposition remains unresolved.

## Result

Let \(\mathcal B\subset\mathcal C\) be an algebraically bounded collection of the strict smooth projective CY threefolds in the [problem](../input/56-calabi-yau-threefold-deformation-finiteness.md). For \(Y\in\mathcal B\) and a finite group \(G\le\operatorname{Aut}(Y)\), write

\[
\Lambda_G=N^1(Y)_{\mathbb Z}^{G},\qquad
V_G=\Lambda_G\otimes\mathbb R,\qquad
F_G(v)=v^3,
\]
\[
\mathcal A_G=\operatorname{Amp}(Y)\cap V_G,
\qquad
\mathcal N_G=\operatorname{Nef}(Y)\cap V_G.
\tag{1}
\]

All boundary and interior statements about these cones are relative to \(V_G\).

**Theorem A.** There is a constant \(B(\mathcal B)\) with the following property. If

\[
(\mathcal N_G\setminus\mathcal A_G)\cap\{F_G>0\}
=\varnothing,
\tag{2}
\]

then \(\Lambda_G\) contains an ample class \(A\) with

\[
0<A^3\le B(\mathcal B).
\tag{3}
\]

Condition (2) is equivalent to the absence of a nontrivial \(G\)-equivariant projective birational contraction of \(Y\). It allows arbitrary rank of the invariant divisor lattice and does not assume arithmeticity of \(\operatorname{Aut}(Y)\).

For free actions satisfying (2), the norm line bundle gives a uniformly bounded ample cube on \(Y/G\). Consequently those quotients form a bounded collection and have finitely many of the problem's smooth projective deformation classes.

The theorem isolates a geometric residual: an unbounded equivariant-selector or free-quotient sequence from a bounded source collection must eventually admit genuine invariant nef-big boundary classes and equivariant birational contractions. Their cube, index, singularities, or contraction targets are not bounded here.

Two further deductions explain the available reduction theory. Low-cube invariant ample classes have finitely many orbits under the actual centralizer of \(G\). Its action on \(\Lambda_G\) has finite index in the restricted-cubic group preserving the actual fixed ample cone. Arithmeticity in the full restricted-cubic group is equivalent to finiteness of that cone's orbit under the full arithmetic group; it is not automatic from the finite tensor list.

## Retained finite data

The [finite quotient numerical-data theorem](quotient-numerical-data.md) gives the input needed here. A bounded source collection has finitely many integral cubic-and-Chern lattice types. In each type, the ambient integral tensor stabilizer is arithmetic and has finitely many conjugacy classes of finite subgroups. Restricting to the invariant sublattice therefore gives finitely many pairs

\[
(\Lambda_i,F_i)
\tag{4}
\]

such that every \((\Lambda_G,F_G)\) is isomorphic to one of them. This is only a numerical coordinate change; it need not preserve the actual nef cone.

The [finite-cover note](finite-cover-descent.md#uniform-finite-group-bound) also supplies a uniform bound \(M(\mathcal B)\) for the orders of the finite groups. No simple-connectedness hypothesis is needed for either input. These statements are used at their recorded scope.

## A boundary-free fixed cone is a positive component

The cone \(\mathcal A_G\) is nonempty: average any ample class over the finite group. It is open, convex, and full dimensional in \(V_G\). Moreover,

\[
\overline{\mathcal A_G}=\mathcal N_G.
\tag{5}
\]

For the nontrivial inclusion in (5), add \(\epsilon H\), with \(H\) an invariant ample class, to any class in \(\mathcal N_G\).

**Lemma.** If (2) holds, \(\mathcal A_G\) is an entire connected component of the open real set \(\{F_G>0\}\).

**Proof.** Since it is connected, \(\mathcal A_G\) lies in one connected component \(P\) of \(\{F_G>0\}\). It is open in \(P\). Any point of its closure in \(P\) is nef by (5) and has positive cube. By (2), that point is ample, hence belongs to \(\mathcal A_G\). Thus \(\mathcal A_G\) is also closed in \(P\). Connectedness gives \(\mathcal A_G=P\). \(\square\)

Every set \(\{F_i>0\}\) in (4) is semialgebraic and has finitely many connected components. Each component is an open cone and contains a rational point, hence an integral point after positive scaling. Choose one such integral point in every component of every \(F_i\), and take the maximum of its positive cubic values.

For an actual action satisfying (2), the numerical isomorphism to (4) sends its fixed ample cone onto an entire positive component, by the lemma. The chosen point of that component therefore pulls back to an actual invariant ample class on \(Y\), with the same cube. This proves Theorem A.

The argument is exactly where the hypothesis (2) enters. Without it, the transported ample cone can be a proper subcone of a positive component, and its selected integral point need not pull back to a nef class.

## Equivariant birational interpretation

We use [Kawamata, *On the cone of divisors of Calabi–Yau fiber spaces*, arXiv:alg-geom/9701006v1, Theorem 1.9 and Proposition 1.10](https://arxiv.org/html/alg-geom/9701006): on the big locus the nef cone is locally rational polyhedral, and its faces correspond to birational contractions. The absolute case has base a point.

Suppose (2) fails at a real class \(D\). Then \(D\) is nef and big but not ample. Local rational polyhedrality provides a proper rational face through \(D\) on the big locus. The minimal such face is \(G\)-stable because \(D\) is fixed. Choose a rational nef-big class in its relative interior and average it over \(G\). The resulting nonzero class \(L\) is rational, invariant, big, and remains on that proper face. After scaling, \(L\) is integral.

Choose a line-bundle lift \(\mathcal L\) of \(L\), and form

\[
\mathcal L_G=\bigotimes_{g\in G}g^*\mathcal L.
\tag{6}
\]

This bundle has its permutation \(G\)-linearization and numerical class \(|G|L\). It is nef and big and remains nonample. A sufficiently divisible power is basepoint free; the resulting section ring carries the \(G\)-action. Its ample model gives a nontrivial projective birational contraction \(Y\to Z\) on which the group action descends. This handles both numerical torsion and linearization explicitly.

Conversely, let \(Y\to Z\) be a nontrivial \(G\)-equivariant projective birational contraction to a normal projective variety. Average an ample line bundle on \(Z\) by the same tensor construction. Its pullback is an invariant nef-big nonample class on \(Y\), so (2) fails.

Thus (2) is precisely the absence of this equivariant birational geometry. It is not a bound on the number of contractions or an assertion that their walls are uniformly separated.

For a free action, let \(n=|G|\) and \(p:Y\to X=Y/G\). If \(A\) is the class supplied by (3), the norm of a line-bundle lift descends to an ample bundle \(N\) with

\[
p^*N\equiv nA,
\qquad
N^3=n^2A^3\le M(\mathcal B)^2B(\mathcal B).
\tag{7}
\]

Boundedness and deformation finiteness follow from the retained bounded-volume criterion. In this free case, \(p^*\) identifies the real nef and ample cones of \(X\) with \(\mathcal N_G\) and \(\mathcal A_G\). Hence condition (2) can also be stated as absence of a nontrivial birational contraction of the quotient itself.

## Centralizer orbit finiteness

Now fix a single \(Y\) and finite \(G\), without assuming (2). Let

\[
C_G=C_{\operatorname{Aut}(Y)}(G)
\tag{8}
\]

be the actual centralizer. Use a left-action convention on numerical classes, for instance \(gL=(g^{-1})^*L\).

**Proposition.** For every \(\kappa\), the invariant integral ample classes of cube at most \(\kappa\) have finitely many \(C_G\)-orbits.

**Proof.** The [bounded orbit theorem](integral-boundary-selection.md) gives finitely many ordinary automorphism-orbit representatives \(H_1,\ldots,H_s\). Fix one representative \(H\), and write an invariant class in its orbit as \(L=\gamma H\). For every \(g\in G\),

\[
\rho_\gamma(g)=\gamma^{-1}g\gamma
\in\operatorname{Aut}(Y,H),
\tag{9}
\]

where the stabilizer fixes the numerical ample class. That stabilizer is a finite actual automorphism group: numerical equality differs by only finitely many Picard torsion twists, and a common power gives a polarized automorphism group with no infinitesimal automorphisms.

There are finitely many homomorphisms \(G\to\operatorname{Aut}(Y,H)\). If \(\rho_\gamma=\rho_\delta\), then \(\delta\gamma^{-1}\) centralizes \(G\) and sends \(\gamma H\) to \(\delta H\). Thus each ordinary orbit contributes only finitely many centralizer orbits. \(\square\)

There is a uniform version. Let \(N(\kappa)\) be the uniform numerical orbit bound and let \(M(\kappa)\) bound finite subgroup orders on the bounded collection \(\eta(Y)\le\kappa\). If invariant ample classes of cube at most \(\kappa\) exist, the argument gives the upper bound

\[
N(\kappa)M(\kappa)^{M(\kappa)}
\tag{10}
\]

for their centralizer-orbit count. This bounds the number of available small classes; it does not prove that one exists uniformly for every action.

## Exact arithmetic condition on the fixed cone

The non-equivariant finite-index mechanism is inherited from the old unit's [quotient global-period note, Proposition 1](../../calabi-yau-threefold-deformation-finiteness/work/quotient-global-period.md); the result below refines it to the actual centralizer of a fixed finite group acting on its invariant divisor lattice.

Define

\[
B_G=\operatorname{Aut}(\Lambda_G,F_G),\qquad
S_G=\{b\in B_G:b\mathcal A_G=\mathcal A_G\},
\tag{11}
\]

and let \(C_G^{\mathrm{num}}\) be the image of the actual centralizer in \(\operatorname{GL}(\Lambda_G)\). The group \(B_G\) is the integral-point group of the rational algebraic stabilizer of the restricted cubic, hence is arithmetic.

**Proposition.** The index \([S_G:C_G^{\mathrm{num}}]\) is finite.

**Proof.** Fix an invariant integral ample \(H\). The orbit \(S_GH\) consists of invariant ample classes of cube \(H^3\), so it has finitely many \(C_G\)-orbits by the preceding proposition. The stabilizer of \(H\) in \(B_G\) is finite: restriction of the Hodge-index positive form

\[
Q_H(u,v)=\frac{2(H^2u)(H^2v)}{H^3}-Huv
\tag{12}
\]

to \(V_G\) is positive definite, and that stabilizer preserves both the form and the lattice. The same finite-coset argument as in [arithmetic return](integral-boundary-selection.md#arithmetic-return-forces-geometric-symmetry) now proves the index statement. \(\square\)

It follows that the following conditions are equivalent:

1. \(C_G^{\mathrm{num}}\) is arithmetic in the full rational restricted-cubic stabilizer, meaning commensurable with \(B_G\).
2. \([B_G:S_G]<\infty\).
3. The set of cones \(\{b\mathcal A_G:b\in B_G\}\) is finite.

This identifies the missing cone-position statement exactly. Finite integral tensor types and bounded finite-subgroup orders do not, by themselves, prove condition 3. Under hypothesis (2), however, \(\mathcal A_G\) is a positive component of \(F_G\), of which there are finitely many. Thus all three conditions follow in that sector: arithmeticity of the centralizer action is then a conclusion, rather than an assumption.

## A compact obstruction to automatic metric completeness

The natural Hessian metric on the ample cone is

\[
g=-\partial^2\log F,
\qquad F(D)=D^3.
\tag{13}
\]

On the volume-one hypersurface it is a positive constant multiple of the Hodge metric studied in [Wilson, *Sectional curvatures of Kähler moduli*, arXiv:math/0307260v7, introduction](https://arxiv.org/pdf/math/0307260v7). The following direct calculation concerns completeness, without asserting a curvature sign in general.

Any invariant nef-big nonample class \(D\) is at finite distance from the interior of the normalized fixed ample cone. Choose invariant ample \(H\), and consider

\[
\gamma(t)=\frac{D+tH}{F(D+tH)^{1/3}},\qquad t>0.
\tag{14}
\]

Since \(F(D)>0\), the coefficients of (13) and the derivative of (14) stay bounded as \(t\to0\). Thus the path has finite length while its limit lies outside the ample cone. The normalized fixed ample cone is consequently incomplete whenever (2) fails.

Here is an actual compact example in which the metric is even flat. Choose smooth quartics \(a,c\) in \(\mathbb P^3\) meeting transversely, and let

\[
Y=\{a(x)t_0^2+c(x)t_1^2=0\}
\subset\mathbb P^1\times\mathbb P^3.
\tag{15}
\]

The Jacobian criterion proves smoothness: at \(t_0t_1\ne0\), a possible critical point would have \(a=c=0\), where \(da,dc\) are independent; at either endpoint of \(\mathbb P^1\), smoothness follows from the corresponding quartic. Adjunction and the Lefschetz theorem give \(K_Y\simeq\mathcal O_Y\), \(H^1(\mathcal O_Y)=H^2(\mathcal O_Y)=0\), and \(\operatorname{Pic}(Y)=\mathbb ZH_1\oplus\mathbb ZH_2\).

The sign involution \([t_0:t_1]\mapsto[t_0:-t_1]\) preserves \(Y\) and acts trivially on this lattice, so its fixed ample cone is the full ample cone. The two pullback classes are nef. The \(\mathbb P^1\)-fibers over \(\{a=c=0\}\) force the coefficient of \(H_1\) in a nef class to be nonnegative, and curves in a quartic fiber over \(\mathbb P^1\) force the coefficient of \(H_2\) to be nonnegative. Therefore the ample cone is \(a_1>0,a_2>0\), and

\[
F(a_1H_1+a_2H_2)=12a_1a_2^2+2a_2^3
=2a_2^2(6a_1+a_2).
\tag{16}
\]

The boundary class \(H_2\) has cube two and is nonample. Put

\[
u=\log a_2,\qquad v=\log(6a_1+a_2).
\]

A direct differentiation of (16) yields

\[
g=2\,du^2+dv^2.
\tag{17}
\]

The actual ample cone corresponds to the open half-plane \(v>u\). Its volume-one slice is the open half-line cut out by \(2u+v=-\log2\), and it has a finite-distance endpoint at \(a_1=0\). The larger index-cone component \(a_2>0,6a_1+a_2>0\) corresponds to all of \(\mathbb R^2\); it is complete for (17), but includes classes negative on the contracted \(\mathbb P^1\)-fibers.

Thus completing the ambient cubic metric and replacing the actual cone by the index cone are separate operations. The latter can introduce nonnef classes even on a compact smooth strict CY3 with a finite action. The involution in this example has fixed points; it is a metric and cone-position example, not a free-quotient counterexample. A completion retaining nef-big boundary classes could still be useful, but its appropriate fixed-point and algebraic-selection properties need their own proof.

## Remaining problem

The boundary-free fixed-cone sector now has a bounded invariant selector in every invariant rank. The residual contains actual equivariant birational contraction walls. Local rational polyhedrality identifies those walls but gives no uniform height or bounded list of targets as the action varies.

The centralizer proposition gives the correct geometric symmetry group for the remaining fixed cone, and the arithmetic criterion states precisely when full reduction theory becomes available. No finiteness of the ambient arithmetic cone orbit, bounded wall cube, or invariant selector in that residual has been established here.
