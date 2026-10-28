# Nodal index escape on a fixed Calabi–Yau source

Date: 2026-10-28. Status: a low-rank boundedness result and higher-rank obstruction package, awaiting independent review. No compact example with unbounded nodal indices is constructed.

## Result

The fixed-source question left by [source transport](conifold-source-selector.md) has a positive answer in Picard rank at most two. For any algebraically bounded collection of strict CY3 sources of those ranks, all smooth projective conifold successors are bounded. The argument needs no cone conjecture: a rank-two source has at most two supporting nef rays, and primitive supporting polarizations transport with the actual nodal contractions.

In higher rank, any proposed unbounded-index mechanism must satisfy several simultaneous geometric requirements:

* Infinitely many nodal contraction orbits on one fixed source, with normalized supporting classes tending to the cubic-zero nef boundary.
* Adjacent projective nef chambers whose transverse widths tend to zero at a rate controlled by the indices.
* Negative prime divisors detecting the contracted curves whose generic multiplicities become large and whose log canonical thresholds collapse. Full-rank detector systems are needed to control a lattice saturation index.
* Infinitely many derived-autoequivalence orbits of the actual contractible spherical sheaves or their collections. The fixed pure \(H^3\) period and the usual free monodromy do not detect the relevant torsion.

The two detailed companion arguments are [nodal contraction lattice](nodal-contraction-lattice.md) and [nodal period index](nodal-period-index.md). They develop independent geometric and integral-period routes. The deductions here integrate them; they do not assume that all formal lattice data are realized by compact CY3s.

## Setup

Fix \(Y\in\mathcal C\) and a very ample integral divisor \(H\). For an actual projective nodal small contraction

\[
f:Y\longrightarrow Z
\]

write \(C_1,\ldots,C_k\) for its exceptional \((-1,-1)\)-curves. Let

\[
\gamma:\mathbf Z^k\longrightarrow H_2(Y,\mathbf Z),
\qquad e_i\longmapsto[C_i].
\]

On the free quotient \(\Lambda=H_2(Y,\mathbf Z)/\operatorname{torsion}\), put

\[
\overline I=\operatorname{im}\overline\gamma,
\qquad r=\operatorname{rank}\overline I,
\qquad \Delta(f)=[\overline I^{\mathrm{sat}}:\overline I],
\qquad \mu_i=\operatorname{div}_{\Lambda}[C_i].
\tag{1}
\]

Projectivity implies \(1\le r\le\rho(Y)-1\). The [local-to-global degree identity](conifold-polarization-index.md#local-algebraic-degree-index) identifies \(\mu_i\) with the algebraic local Cartier-degree index at the corresponding node.

If the source already has torsion \(T_Y\) in \(H_2\), the torsion of the surgery quotient fits into

\[
0\longrightarrow T_Y/(T_Y\cap\operatorname{im}\gamma)
\longrightarrow\operatorname{Tor}\bigl(H_2(Y,\mathbf Z)/\operatorname{im}\gamma\bigr)
\longrightarrow\overline I^{\mathrm{sat}}/\overline I
\longrightarrow0.
\tag{2}
\]

Thus on a fixed source, unbounded quotient torsion is equivalent to unbounded \(\Delta(f)\). Individual \(\mu_i\) and the joint \(\Delta(f)\) remain distinct: a collection of primitive columns can have large saturation index.

## Low-rank source closure

**Theorem.** Let \(\mathcal B\subset\mathcal C\) be algebraically bounded and satisfy \(\rho(Y)\le2\) for every member. Consider all actual projective small contractions from members of \(\mathcal B\) to nodal targets and all their smooth projective smoothing endpoints. These endpoints form an algebraically bounded collection and meet finitely many of the exact deformation classes in the problem.

The proof in [the contraction-lattice note](nodal-contraction-lattice.md) has three essential steps.

First, a rank-one source has no nontrivial projective small contraction. A rank-two source has a two-dimensional nef cone, hence at most two boundary rays. Any nontrivial nodal contraction has relative Picard rank one and its supporting nef-big classes occupy one of those rays. Classes in the interior of one ray define the same contraction.

Second, the primitive integral generator \(L\) of a big supporting ray descends to an ample Cartier class on the nodal target. At each node \(L C_i=0\); the degree map identifies the completed local divisor class group with \(\mathbf Z\), and the algebraic class group embeds in it. Thus the zero degree removes the local Cartier obstruction. The target has Picard rank one, and the descended positive class is ample. In particular the target's minimum ample Cartier cube is \(L^3\), without an uncontrolled denominator.

Third, an actual nodal contraction, its curves, and its primitive supporting class persist under all small source deformations, as in [source transport](conifold-source-selector.md). Within one smooth irreducible rank-two source family, every occurring primitive support cube therefore occurs on a nonempty Zariski-open subset. Three distinct values would occur simultaneously on a fiber in the intersection of their three opens, contradicting the two-ray bound. There are at most two values over that whole family.

Finite stratification of the bounded source collection gives a uniform target ample-cube bound. The [contraction-polarization theorem](conifold-polarization-index.md) then bounds the node indices and all smoothing endpoints. No assumption is made that the smoothing retains a fibration on its source, and no singular transition is identified with smooth deformation equivalence.

The bounded-source hypothesis remains essential. This theorem does not bound the unrestricted rank-two CY3 collection itself.

## Escape must approach the nonbig boundary

Let \(L=f^*A\) be any integral supporting class, with \(A\) ample Cartier on \(Z\), and normalize it by

\[
\ell=\frac{L}{H^2L},\qquad H^2\ell=1.
\tag{3}
\]

The normalized nef slice is compact. Indeed, the ample Hodge form implies that \(H^2D>0\) for every nonzero nef class \(D\), and a closed pointed cone cut by such a strictly positive linear functional has a compact slice.

The nef cone of a CY3 is locally rational polyhedral inside the big cone; see [Kawamata, *On the cone of divisors of Calabi–Yau fiber spaces*, Theorem 1.9 and §2](https://arxiv.org/pdf/alg-geom/9701006). In a compact subset of that big region, finitely many local polyhedral neighborhoods give only finitely many contraction faces, and hence finitely many actual nodal contraction targets from the fixed \(Y\).

Consequently, if \(\mu_{\max}(f_j)\) or \(\Delta(f_j)\) tends to infinity, every accumulation point of normalized supports (3) satisfies

\[
\alpha\ne0,\qquad \alpha\in\operatorname{Nef}(Y),\qquad \alpha^3=0.
\tag{4}
\]

In particular, a source whose nonzero real nef cone lies entirely in the big cone admits only finitely many nodal contraction targets. If the source is nonfibered, the accepted rational numerical-semiampleness input and [real-boundary equivalence](real-nef-boundary.md) imply that the class in (4) is outside the finite positive hull of rational nef classes. It cannot admit a finite effective real representative or a birational NQC weak Zariski decomposition. A fibered source can instead have a rational limit; no contradiction is asserted in that case.

## The opposite chamber has to narrow

The full flop of the disjoint nodal curves gives another smooth projective CY3 \(Y^+\). Mark divisors by strict transform. The class \(-H^+\) is relatively ample over \(Z\), so

\[
\ell-tH^+\text{ is ample on }Y^+
\quad\text{for all sufficiently small }t>0.
\]

Let \(\varepsilon_H(f,\ell)\) be the supremum of the initial interval of such nef parameters. Ordinary flop Chern transport and nef Chern positivity give

\[
\boxed{
\varepsilon_H(f,\ell)
\le\frac{c_2(Y)\ell}{c_2(Y)H+2\sum_i HC_i}.
}
\tag{5}
\]

The exact derivation, with the actual curve classes rather than primitive-ray substitutions, is in [the contraction-lattice note](nodal-contraction-lattice.md). The numerator is bounded on the compact slice (3), while \(HC_i\ge\mu_i\). Thus unbounded individual local index forces this adjacent nef width to zero.

For joint saturation, choose an integral basis of divisor classes and a constant \(a_H\) such that their absolute degrees on every effective curve are at most \(a_H HC\). This follows by making \(a_HH\pm D_j\) ample. A nonzero rank-\(r\) minor of the curve-degree matrix and Hadamard's inequality then give

\[
\Delta(f)\le r^{r/2}a_H^r\bigl(\max_i HC_i\bigr)^r.
\tag{6}
\]

Combining (5) and (6), with \(K_H=\max c_2\ell\) on (3), yields

\[
\varepsilon_H(f,\ell)
\le\frac{K_Ha_H\sqrt r}{2\Delta(f)^{1/r}}.
\tag{7}
\]

This is a necessary geometric degeneration of actual projective flop chambers. It does not prove a uniform positive lower bound for their widths. The fixed pure complex-structure period supplies no such lower bound by itself.

## Negative divisor detection

There is another actual geometric obstruction to large indices. If an effective Cartier divisor \(E\) has \(EC=-a<0\) on a nodal curve, its leading normal jet lies in

\[
H^0\!\left(C,\mathcal O_C(E)\otimes\operatorname{Sym}^{\nu_C(E)}N_{C/Y}^{*}\right).
\]

Since \(N_{C/Y}^{*}=\mathcal O(1)^{\oplus2}\), a nonzero leading jet requires

\[
a\le\nu_C(E),\qquad
\mu(C)\le a,\qquad
\operatorname{lct}_C(Y,E)\le\frac2{\mu(C)}.
\tag{8}
\]

In particular, a normal prime divisor negative on \(C\) is generically reduced and smooth along that codimension-one locus in the divisor. It has \(\nu_C(E)=1\), so \(EC=-1\) and \(\mu(C)=1\). Large local index therefore forces every negative prime detector to be nonnormal along the curve.

The threshold principle has a predecessor in [the local wall-length note](../../calabi-yau-threefold-deformation-finiteness/work/general-finite-birational-conductor.md#a-local-length-bound-at-one-wall). The new nodal argument retains the leading jet, derives the normal-prime conclusion, and applies determinant bounds to a full exceptional lattice.

Precisely, if \(r\) effective Cartier detectors have nonpositive degrees on all exceptional curves, their degree matrix has rank \(r\), and each detector has log canonical threshold at least \(\epsilon\) near the exceptional locus, then

\[
\Delta(f)\le D_r\left\lfloor\frac2\epsilon\right\rfloor^r,
\qquad
D_r=\max_{M\in\{0,1\}^{r\times r}}|\det M|\le r^{r/2}.
\tag{9}
\]

If the detectors are normal primes, their entries are zero or minus one, and \(\Delta(f)\le D_r\). In particular, \(D_1=D_2=1\), so such a detector system of relative rank at most two forces saturation.

Full strict-negative prime detector systems exist by transforming suitably chosen ample prime divisors from the opposite projective flop. Their positive thresholds are not uniformly controlled. Strict-negative normal systems cannot have rank at least two: every entry would be minus one. Thus the actual opposite-flop construction does not itself supply the normality hypothesis. Equation (9) gives a geometric sufficient condition for bounded saturation, while index escape forces failure of every full detector system with a common positive threshold. This conclusion also applies when every individual curve class is primitive.

## What the fixed period loses

Assume here that \(H_2(Y,\mathbf Z)\) is torsion-free. The full contraction sequence is

\[
0\longrightarrow\operatorname{coker}\gamma^{\vee}
\longrightarrow H^3(Z,\mathbf Z)
\longrightarrow H^3(Y,\mathbf Z)
\longrightarrow0.
\tag{10}
\]

Its new torsion is the dual of \(\overline I^{\mathrm{sat}}/\overline I\), while its free weight-two part is controlled by the relation lattice \(R=\ker\gamma\). The old [single-node endpoint note](../../calabi-yau-threefold-deformation-finiteness/work/general-integral-endpoint-selection.md#primitivity-is-a-target-torsion-question) already records the one-curve case. The companion [period note](nodal-period-index.md) gives the many-node integral surgery argument, retaining torsion before taking a free quotient.

For a transverse one-parameter smoothing, the free vanishing lattice is \(R^*\), primitive in the free third homology, and, up to the common Picard–Lefschetz sign convention, the nonzero monodromy block is the Gram form of \(R\subset\mathbf Z^k\). An explicit family of integral curve maps can keep \(R=\mathbf Z(1,1,-1)\) and this Gram form \([3]\) fixed while its Smith torsion is \(\mathbf Z/m\). This is a demonstration of information lost by the free period data, not a geometric CY realization.

There is an intrinsic categorical detector for the actual curves. Their spherical sheaves \(E_i=\mathcal O_{C_i}(-1)\) satisfy

\[
\chi(E_i,F)=c_1(F)C_i,
\qquad
\mu_i=\gcd_{F\in D^b(Y)}\chi(E_i,F).
\tag{11}
\]

Thus local index is preserved under every derived autoequivalence, and the torsion cokernel of the simultaneous Euler map recovers the dual saturation group. An unbounded-index configuration sequence on fixed \(Y\) must occupy infinitely many derived-autoequivalence orbits. Spherical twists in these sheaves act trivially on \(H^3\); their even numerical action still retains the index. Merely fixing the source's pure \(H^3\) Hodge structure cannot identify those orbits.

## Remaining fixed-source problem

The low-rank theorem excludes index escape from bounded rank-two sources. The higher-rank deductions isolate the remaining possibility: an actual sequence of contractible nodal configurations on a fixed source of Picard rank at least three, accumulating at a nonbig nef direction, with narrowing opposite chambers and increasingly singular negative divisor detectors.

Neither the local algebraic node construction nor a formal relation matrix produces that global geometry. No theorem here rules it out in every higher-rank source, and no compact realization has been found. A useful next step is a uniform lower threshold for a full detector system, a geometric lower width bound for these particular nodal walls, or a finiteness theorem for the Euler-divisibility orbits of contractible spherical collections. Each would add information absent from the fixed pure period.
