# Equivariant orbit selection

Date: 2026-10-28. Status: third-batch reduction, explicit compact obstruction, and conditional metric selector. No unconditional equivariant selector is proved.

## Result

For \(X\) in the [specified class](../input/56-calabi-yau-threefold-deformation-finiteness.md), let \(\Lambda_X=N^1(X)_{\mathbb Z}\) and let \(G\le\operatorname{Aut}(X)\) be finite. Define

\[
\eta_{\mathrm{amp}}(X,G)
=\min\{A^3:A\in\Lambda_X\text{ is ample and }g^*A=A\text{ for every }g\in G\}.
\tag{1}
\]

This minimum exists: averaging any integral ample class over \(G\) gives an invariant one. Numerical invariance is the intended condition in (1).

The new deductions are:

* For one fixed \(X\), boundedness of (1) over all its finite automorphism subgroups is equivalent to finiteness of their conjugacy classes in the actual automorphism group.
* A bound on group order and on the cubes of the individual classes being averaged does not bound the average cube. A fixed finite group on an actual strict Enriques CY threefold exhibits this failure, while admitting a different invariant class of cube six.
* A precise sufficient metric condition is available: every finite-group fixed locus in the projectivized ample cone should contain a point at uniformly bounded Hilbert distance from a low-cube integral ample ray. This condition gives an explicit bound for (1), and for norm polarizations on free quotients.
* The stronger demand that low-cube integral rays be coarsely dense throughout the ample cone fails on that same compact example.

The accompanying [polarization graph note](equivariant-selector-complex.md) supplies a distinct combinatorial formulation: an equivariant finite dismantlable hull gives a bounded invariant clique sum. It also proves that connectedness of the low-cube graph at some finite threshold is equivalent, for fixed \(X\), to finite generation of the numerical automorphism group. Neither property follows merely from the finite numerical orbit count.

## Input retained

The [integral boundary selection theorem](integral-boundary-selection.md) bounds the number of actual automorphism orbits of integral nef-big classes at every prescribed cube cutoff, uniformly in \(X\). Its ample-completion lemma supplies a bounded ample class whenever \(\eta(X)\) is bounded.

The [finite-cover note, Proposition 2](finite-cover-descent.md#uniform-finite-group-bound), already proves that the orders of all finite automorphism subgroups are uniformly bounded on an algebraically bounded source collection. In particular, this applies when \(\eta(X)\le\kappa\), by the supplied boundedness interface. That proof and its Picard-torsion treatment are retained without repetition.

These two bounds concern different objects. One counts low-cube polarization orbits; the other bounds finite subgroup orders. They do not yet place a finite subgroup inside the stabilizer of one of those low-cube classes.

## Fixed-variety conjugacy criterion

**Proposition.** For a fixed \(X\in\mathcal C\), the following are equivalent:

1. There is \(B_X\) with \(\eta_{\mathrm{amp}}(X,G)\le B_X\) for every finite \(G\le\operatorname{Aut}(X)\).
2. The group \(\operatorname{Aut}(X)\) has only finitely many conjugacy classes of finite subgroups.

**Proof.** Assume condition 1. Integral ample classes of cube at most \(B_X\) have finitely many actual automorphism orbits. Choose representatives \(A_1,\ldots,A_s\). Every finite subgroup is conjugate to a subgroup of one of the numerical stabilizers

\[
\operatorname{Aut}(X,A_i)_{\mathrm{num}}
=\{\phi:\phi^*A_i=A_i\}.
\tag{2}
\]

Each group in (2) is finite. Indeed, \(\operatorname{Pic}(X)\simeq H^2(X,\mathbb Z)\), and numerically trivial line bundles form a finite torsion group. Killing that torsion makes every member of (2) preserve a fixed ample line bundle. The resulting polarized automorphism group is of finite type and has zero Lie algebra because

\[
H^0(X,T_X)\simeq H^0(X,\Omega_X^2)=0.
\tag{3}
\]

There are finitely many subgroups of each finite group in (2), proving condition 2.

Conversely, choose finite subgroup representatives \(G_1,\ldots,G_t\). Fix an integral ample \(H\), and set \(A_i=\sum_{g\in G_i}g^*H\). Take \(B_X=\max_iA_i^3\). Conjugation transports these invariant ample classes to all finite subgroups without changing their cubes. \(\square\)

This is a criterion in the actual automorphism group. Finiteness of conjugacy classes in an ambient lattice group would not prove condition 2. Even finite generation or finite presentation of an integral linear group is insufficient as an abstract group-theoretic substitute: [Bridson, *Finiteness properties for subgroups of* \(\mathrm{GL}(n,\mathbb Z)\), Math. Ann. 317 (2000)](https://link.springer.com/article/10.1007/PL00004417) constructs finitely presented integral linear subgroups with infinitely many conjugacy classes of finite subgroups. Those groups are not asserted to occur as CY automorphism groups.

The criterion is for one fixed \(X\). Finitely many subgroup conjugacy classes on each member of a bounded collection would still need a uniform geometric bound to imply a common \(B_X\).

## Relation to free quotient boundedness

If \(G\) acts freely and an invariant integral ample numerical class \(A\) has been found, choose any line-bundle lift \(\mathcal L\). The norm on \(p:X\to X/G\) satisfies

\[
p^*\operatorname{Nm}_p(\mathcal L)
\equiv |G|A,
\qquad
\operatorname{Nm}_p(\mathcal L)^3=|G|^2A^3.
\tag{4}
\]

Thus numerical invariance suffices; no linearization of the original lift is assumed. Uniform control of (1) on a bounded source collection, combined with its existing group-order bound, would bound all free quotient geometries by the nef-big boundedness theorem.

The [quotient-cone route](quotient-cone-selection.md) studies a complementary invariant: a norm polarization has controlled Chern degree even before its cube is controlled. The example below explains why that degree control requires an additional cone-positioning argument.

## Actual averaging obstruction

Use the generic Enriques CY threefold from [real nef boundary](real-nef-boundary.md#compact-example-with-minimum-cube-six):

\[
X=(\widetilde S\times E)/\langle(\iota,-1_E)\rangle,
\qquad f:X\to S,
\qquad T=s(S).
\tag{5}
\]

The lattice of a generic Enriques surface is \(U\oplus E_8(-1)\). Let \(\tau\) act identically on \(U\) and by minus one on \(E_8(-1)\). It is an integral positive-cone isometry, is the identity modulo two, and hence is induced by an actual automorphism of \(S\), by [Cantat–Oguiso, arXiv:1107.5862v3, Theorem 5.1](https://arxiv.org/pdf/1107.5862v3).

A lift of this involution to the canonical K3 cover has square equal either to the identity or to its deck involution. Its product with \(1_E\) descends to an automorphism \(g\) of \(X\) of order \(n\in\{2,4\}\). The numerical action fixes \(f^*h,T\) and sends \(f^*v\) to \(-f^*v\), for the earlier classes

\[
h^2=2,\qquad v^2=-4,\qquad hv=0.
\tag{6}
\]

Let \(a_m^2-2b_m^2=1\) be the positive Pell sequence and set

\[
L_m=f^*(a_mh+b_mv)+T.
\tag{7}
\]

Each \(L_m\) is primitive ample, with \(L_m^3=6\) and \(c_2(X)L_m=12\). For this one fixed finite group \(G=\langle g\rangle\), the sum over its elements is

\[
\sum_{u\in G}u^*L_m
=n(a_mf^*h+T).
\tag{8}
\]

Consequently

\[
\left(\sum_{u\in G}u^*L_m\right)^3
=6n^3a_m^2\longrightarrow\infty,
\qquad
c_2(X)\sum_{u\in G}u^*L_m=12n.
\tag{9}
\]

Already the two distinct numerical orbit classes satisfy

\[
(L_m+g^*L_m)^3=48a_m^2\longrightarrow\infty.
\tag{10}
\]

Nevertheless \(L_0=f^*h+T\) is \(G\)-invariant and ample with cube six. The obstruction is therefore to averaging an arbitrary supplied small class without adjusting its position. It is not an obstruction to the existence of an invariant selector. The displayed action is not asserted free, so (9) is not a counterexample about free quotients.

This actual compact calculation also separates bounded Chern degree from bounded volume. In (9) the Chern degree is fixed while the invariant average cube diverges.

## A metric condition that supplies the selector

Let \(\mathcal A=\operatorname{Amp}(X)\), ordered by the closed nef cone. For ample real classes \(u,v\), define

\[
M(u/v)=\inf\{a>0:u\le_{\mathrm{nef}}av\},
\qquad
m(u/v)=\sup\{b>0:bv\le_{\mathrm{nef}}u\},
\]

\[
d_{\mathcal A}([u],[v])=
\log\frac{M(u/v)}{m(u/v)}.
\tag{11}
\]

This is the Hilbert projective metric of the proper open convex ample cone. Its order formula makes its invariance under actual automorphisms immediate. Normalize each ray by \(u^3=1\).

If \(u^3=v^3\), monotonicity of the cubic in the nef order implies \(m(u/v)\le1\le M(u/v)\). Thus

\[
d_{\mathcal A}([u],[v])\le R
\quad\Longrightarrow\quad
e^{-R}v\le_{\mathrm{nef}}u\le_{\mathrm{nef}}e^Rv.
\tag{12}
\]

Every finite group \(G\) has a fixed ray in \(\mathcal A\), obtained by averaging any ample class. Its positive scalar action on that ray is trivial, since \(G\) is finite.

**Conditional metric selector.** Suppose the fixed-ray locus \(\mathbb P(\mathcal A)^G\) contains a point \(x\) at distance at most \(R\) from an integral ample ray \([H]\) with \(H^3\le c\). Then

\[
\eta_{\mathrm{amp}}(X,G)
\le |G|^3e^{6R}c.
\tag{13}
\]

If the action is free, the corresponding norm polarization has cube at most

\[
|G|^2e^{6R}c.
\tag{14}
\]

**Proof.** Since \(x\) is fixed and the action is isometric,

\[
d_{\mathcal A}([H],[g^*H])\le2R.
\]

The two integral classes have the same cube, so (12) gives \(g^*H\le_{\mathrm{nef}}e^{2R}H\). Their invariant sum is at most \(|G|e^{2R}H\) in the nef order. Cubing proves (13); dividing by the degree of a free quotient proves (14). \(\square\)

For the bounded source class \(\eta(X)\le\kappa\), the existing results supply a uniform baseline ample cutoff \(c(\kappa)\) and a uniform group-order bound. What remains in this formulation is a common \(R(\kappa)\) for the distance between each finite-group fixed locus and the set of rays of those low-cube integral classes. The condition asks that each fixed locus meet the indicated neighborhood; it does not require every point of a fixed locus to lie there.

## Global coarse density is false

The metric condition cannot be replaced by uniform coarse density of low-cube integral rays throughout the whole ample cone. The failure occurs on the single Enriques threefold (5).

Every integral ample numerical class has the decomposition

\[
L=f^*A+dT,
\qquad d\in\mathbb Z_{>0},\quad
A\in\operatorname{Num}(S)\text{ ample},
\qquad L^3=3dA^2.
\tag{15}
\]

Let \(e\) be a primitive isotropic generator of the \(U\) summand with \(he=1\). The linear functionals

\[
\ell_1(L)=Ae,\qquad \ell_2(L)=d
\tag{16}
\]

are positive on the ample cone. For an integral ample \(L\) of cube at most \(c\), the even Enriques lattice gives \(A^2\ge2\), while \(Ae\) is a positive integer. Therefore

\[
\frac{\ell_1(L)}{\ell_2(L)}\ge\frac6c.
\tag{17}
\]

For two positive linear functionals on a cone, the logarithm of their ratio is 1-Lipschitz in the metric (11): both functional ratios between two vectors lie between the same \(m\) and \(M\). Now take the ample classes

\[
D_t=f^*h+tT,\qquad t\in\mathbb Z_{>0}.
\tag{18}
\]

Their ratio in (16) is \(1/t\). For every integral ample \(L\) of cube at most \(c\), equations (17)–(18) give

\[
d_{\mathcal A}([D_t],[L])\ge\log\frac{6t}{c}
\quad\text{when }6t\ge c.
\tag{19}
\]

The right side diverges. Thus even a fixed bounded source with minimum cube six need not have a coarsely dense set of ample rays of bounded integral cube. This does not refute the fixed-locus condition: a finite group's fixed locus may also contain a much closer point, as \(L_0\) does for the preceding involution.

## Direction supplied by the polarization graph

The [companion graph construction](equivariant-selector-complex.md) keeps two cutoffs: vertices have bounded individual cube, while edges bound pair-sum cube. Positivity gives uniform local finiteness and a bound for the cube of any clique sum. An invariant finite dismantlable hull therefore yields the selector without assuming arithmeticity of \(\operatorname{Aut}(X)\).

Two precise obstacles remain. Merely obtaining a connected graph at one finite interaction cutoff already requires finite generation of the actual numerical automorphism group. A fixed-clique argument then needs more than connectivity or general contractibility. An explicit four-cycle among minimum-cube Enriques classes disproves automatic weak systolicity for some natural cutoffs, while still admitting a useful central auxiliary vertex.

The next meaningful construction is consequently a controlled equivariant hull, or a direct bound for the distance of finite-group fixed loci from low-cube rays. Uniform orbit counts, bounded subgroup order, and the existence of real fixed points have all been supplied; none yet controls that geometric positioning. A universal bound for the underlying simply connected source geometries also remains separate.
