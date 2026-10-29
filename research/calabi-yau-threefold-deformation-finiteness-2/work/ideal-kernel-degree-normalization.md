# Eligible ideal kernels and degree selection

Author: Lacia. Date: 2026-10-28. Status: a new deformation transport deduction from a published kernel-deformation theorem, awaiting independent review. The selected degree is bounded for each fixed source deformation class; no bound uniform in that class is proved. Frozen source notes are unchanged.

## Result

An actual eligible curve-ideal equivalence can be transported with an arbitrary small deformation of its target. The entire ideal kernel and its required incidence geometry persist, and its ordinary transposed degree stays constant. For each fixed source smooth projective deformation class \(\alpha\), Noetherianity then gives a finite degree bound \(K_\alpha\), uniform over every target in the family that admits an eligible representative of \(\alpha\). This bound is allowed to depend on \(\alpha\).

Moreover, one very general fiber of each irreducible bounded target family already represents every source deformation class, and every pair of source class and degree, occurring over that family. Uniformity of \(K_\alpha\) as \(\alpha\) varies is not proved.

This is a reduction of the selection problem to a fixed very general target. It does not lower the degree of a given kernel, produce a new eligible autoequivalence, or prove finiteness of the resulting source classes.

The primary deformation input is [Morimura, *Algebraic deformations and Fourier–Mukai transforms for Calabi–Yau manifolds*, Proceedings of the AMS 151 (2023), 29–43, §§3.3–3.4 and Theorem 4.1](https://arxiv.org/html/2203.04901v1#S4). It deforms the specified Fourier–Mukai kernel over common smooth projective versal deformations of strict Calabi–Yau varieties of dimension greater than two. The ideal-sheaf recovery, preservation of the full eligible geometry, and very-general-target reduction below are deductions in this note.

## Eligible datum

Let

\[
\pi:\mathscr Y\longrightarrow T
\]

be a smooth projective family of strict Calabi–Yau threefolds over an irreducible complex variety, equipped with a relatively very ample line bundle \(H\). An eligible datum over \(t\in T\) consists of a smooth strict projective Calabi–Yau threefold \(X\) and

\[
\Theta=\Phi_{I_{\mathcal Z}}^{X\to Y_t}:D^b(X)\xrightarrow{\sim}D^b(Y_t),
\qquad
\mathcal Z\subset X\times Y_t,
\qquad p:\mathcal Z\to X,
\quad e:\mathcal Z\to Y_t,
\tag{1}
\]

with the following conditions.

* The morphism \(e\) is flat with connected reduced nodal curve fibers and smooth general fiber.
* No source point belongs to every fiber of \(e\).
* The generic transposed fiber of \(p\) is smooth and geometrically integral.

Write \(D_x\subset Y_t\) for an ordinary transposed fiber, and set

\[
d=H_tD_x>0.
\tag{2}
\]

No bound for \(d\), the genus, an inverse-image rank, or a source polarization is included in this definition. In particular, the datum retains the entire incidence, including every special fiber.

## Local transport of the actual kernel

**Proposition.** After an étale base change through \(t\) and shrinking around its chosen lift, the target family admits a smooth projective source family \(\mathscr X\), a relative closed incidence \(\mathscr Z\subset\mathscr X\times_T\mathscr Y\), and equivalences with kernels \(I_{\mathscr Z_s}\) extending (1). Every fiber is eligible and has the same degree \(d\).

First apply Morimura's theorem to the particular kernel \(I_{\mathcal Z}\). The theorem supplies a perfect relative kernel \(P\) over common versal families, specializing to this ideal sheaf. Here the deformation directions are ordinary complex-structure directions: for a strict Calabi–Yau threefold,

\[
HH^2(X)=H^1(X,T_X),
\qquad H^0(X,\wedge^2T_X)=H^2(X,\mathcal O_X)=0.
\tag{3}
\]

An ample line bundle on either factor extends locally because \(H^2(\mathcal O)=0\). The target versal family is an étale local deformation chart; pulling back along the prescribed family \(\mathscr Y/T\), after an étale localization, gives the required deformation of the particular equivalence. This is a local extension from an existing smooth equivalence. It is not a theorem extending an arbitrary generic equivalence through a missing boundary point.

The next step recovers an actual ideal, rather than assuming that a deformed perfect kernel has the desired form. Work first over the smooth versal base. After shrinking, openness of relative Tor amplitude makes \(P\) a sheaf flat over that base, and openness of fiberwise torsion-freeness makes every \(P_s\) torsion-free of rank one on the smooth product \(X_s\times Y_s\).

The determinant specializes to \(\mathcal O_{X\times Y_t}\). Since

\[
H^1(X\times Y_t,\mathcal O)=H^2(X\times Y_t,\mathcal O)=0,
\tag{4}
\]

the relative Picard space is étale at the trivial bundle. After the same type of localization, the determinant is trivial, up to a line pulled back from the base, which can also be trivialized locally. The smooth total product is regular; a torsion-free rank-one sheaf embeds in its reflexive hull, which is its determinant. Thus there is an inclusion

\[
P\hookrightarrow\mathcal O_{\mathscr X\times\mathscr Y}.
\tag{5}
\]

Its central restriction is the usual ideal inclusion up to a nonzero scalar: both maps agree on the complement of the codimension-two incidence. Fiberwise nonvanishing of this augmentation persists after shrinking. Since the fibers of \(P\) are rank-one torsion-free, these restrictions are injective. The local flatness criterion makes the quotient flat over the base; properness allows the base to be shrunk so this holds everywhere. Consequently

\[
P=I_{\mathscr Z}
\tag{6}
\]

for a relative closed subscheme \(\mathscr Z\), flat over the external deformation base. Pullback now also gives this ideal presentation on the prescribed target family.

All conditions in the eligible datum persist after a further shrink.

* Flat nodal relative curves form an open locus for \(\mathscr Z\to\mathscr Y\). The central morphism has this property over the entire proper \(Y_t\), so the bad locus has closed image in the external base, missing \(t\). Connectedness of the proper flat curve fibers persists as well. Existence of a smooth original fiber is open, giving a smooth general fiber on each nearby integral target.
* A common source point is exactly a point where the fiber of \(\mathscr Z\to\mathscr X\) has dimension three. This fiber-dimension locus is closed, and its proper image in the external base is closed. It misses the central point.
* On a nonempty open subset of the central \(X\), the transposed morphism is a smooth proper family of geometrically connected curves. Smoothness and geometric integrality extend on an open locus. Its image in the external base is open because \(\mathscr X\) is smooth there; after shrinking it is nonempty in every source fiber. Each nearby source is integral, so this supplies the required generic transposed condition.

In the first item, flatness is relative to \(\mathscr Y\), not merely to the external base. In the third item, no flatness of the entire transposed morphism is asserted.

To check the degree, extend any ample source line bundle \(A\). On each fiber, intersect in the smooth sixfold \(X_s\times Y_s\). The projection formula gives

\[
d=
\frac{-\int_{X_s\times Y_s}
\operatorname{ch}_2(P_s)\,\operatorname{pr}_X^*A_s^3\,
\operatorname{pr}_Y^*H_s}
{A_s^3}.
\tag{7}
\]

Indeed, \(-\operatorname{ch}_2(P_s)=[\mathscr Z_s]\), and the pushforward of \(H_s|_{\mathscr Z_s}\) to \(X_s\) is \(d[X_s]\), as can be computed over the ordinary transposed locus. Numerator and denominator are constant in a connected smooth family. This proves the proposition, including preservation of the original degree.

## A bound for one source deformation class

Fix a source smooth projective deformation class \(\alpha\). For every positive integer \(K\), define

\[
U_{\alpha,K}=\{t\in T:\text{an eligible datum over }Y_t
\text{ has source in }\alpha\text{ and degree at most }K\}.
\tag{8}
\]

The local transport proposition makes \(U_{\alpha,K}\) open: each witnessing datum persists over an étale neighborhood, whose image in \(T\) is open, and its smooth source family stays in \(\alpha\). Let

\[
U_\alpha=\bigcup_{K\ge1}U_{\alpha,K}.
\tag{9}
\]

This is the precise locus where \(\alpha\) has an eligible representative. The increasing union stabilizes because \(T\) is Noetherian. Equivalently, the open subspace \(U_\alpha\) is quasi-compact, so its cover by the nested opens in (8) has a finite subcover. Hence, whenever \(U_\alpha\ne\varnothing\), some finite integer \(K_\alpha\) satisfies

\[
\boxed{U_{\alpha,K_\alpha}=U_\alpha.}
\tag{10}
\]

Thus each target admitting this class admits an actual eligible representative of this class with degree at most \(K_\alpha\). The representative may be a different member of \(\alpha\) from a source initially supplied at that target.

More precisely, the minimum

\[
\mu_\alpha(t)=\min\{d:\text{an eligible datum over }Y_t
\text{ has source in }\alpha\text{ and degree }d\}
\tag{11}
\]

is an upper-semicontinuous positive integer-valued function on \(U_\alpha\), since its sublevel loci are (8). Equation (10) bounds it there. This proof gives no common \(K\) for infinitely many different \(\alpha\)'s; applying Noetherianity separately to each ascending chain does not yield such uniformity.

## A single very general target represents every class

**Theorem.** There is a countable union \(B\) of proper closed subsets of \(T\) such that, for every \(t_*\in T\setminus B\), every source arising in an eligible datum over any fiber \(Y_t\) is smoothly projectively deformation equivalent to a source in an eligible datum over \(Y_{t_*}\). The transported datum can have the same ordinary degree as the original one.

There are countably many source smooth projective deformation classes: embed sources by arbitrary very ample line bundles, use the countably many choices of ambient projective dimension and Hilbert polynomial, and take the finitely many connected components of each finite-type smooth Hilbert locus. Within such a component, a chain of normalized algebraic curves gives the exact deformation relation in the problem.

For each occurring pair \((\alpha,d)\), let

\[
U_{\alpha,=d}=\{t\in T:\text{an eligible datum over }Y_t
\text{ has source in }\alpha\text{ and degree exactly }d\}.
\tag{12}
\]

The local transport proposition makes this set open as well, because it preserves the actual degree. There are only countably many pairs \((\alpha,d)\). Each nonempty set in (12) is dense because \(T\) is irreducible. Choose

\[
t_*\in\bigcap_{U_{\alpha,=d}\ne\varnothing}U_{\alpha,=d}.
\tag{13}
\]

This intersection contains very general complex points. For every eligible datum over every target fiber, (13) supplies an eligible datum over \(Y_{t_*}\) with the same source deformation class and the same degree. This proves the theorem. It also shows that \(\mu_\alpha(t_*)\) equals the smallest degree attained by class \(\alpha\) anywhere in the target family.

The neighborhood and parameter component may depend on the kernel. No common neighborhood for infinitely many kernels is used. A finite bounded target frame is handled by taking finitely many irreducible base pieces and one very general point for each.

## What this says about selection

In the Picard-one target sector, the frozen [no-common-point kernel theorem](no-common-point-kernel-bound.md) bounds all source deformation classes once a common ordinary degree bound is supplied. The same conclusion holds in its stated higher-rank two-step sector, including ordinary transposed genus at least three.

For a fixed bounded frame in either sector, the transport theorem reduces the desired classwise assertion to

\[
\boxed{
\text{choose, over each selected very general target, one eligible}
\text{ datum per occurring source deformation class with }d\le K.
}
\tag{14}
\]

The representative in (14) may be a different eligible kernel from the one transported in the theorem. Its source need only belong to the same smooth projective deformation class. No statement that the original variety is isomorphic to that representative is made. In the higher-rank application, the sets in (8), (9), and (12) are restricted to the chosen two-step sector; ordinary genus at least three is preserved in the local transport.

If there are finitely many such source classes over the selected fibers, then (14) follows by choosing one existing eligible datum for each and taking the maximum of its finitely many positive degrees. Equation (10) then also gives a finite degree bound for eligible representatives at every target where each class occurs, by taking the maximum of finitely many \(K_\alpha\)'s. Conversely, a bound in (14), together with the frozen conditional kernel theorem and the transport theorem, gives finitely many source classes over the whole target frame. This equivalence is a precise reduction; neither of its finiteness antecedents is proved here.

For fixed \(X\) and \(Y\), there is also an actual rigidity statement:

\[
\operatorname{Ext}^1_{X\times Y}(I_{\mathcal Z},I_{\mathcal Z})
\simeq HH^1(X)
=H^0(X,T_X)\oplus H^1(X,\mathcal O_X)=0.
\tag{15}
\]

The first isomorphism follows by composing kernels with the inverse equivalence. Thus the supplied kernel has no first-order deformation while both factors remain fixed. Smooth transport through the local deformation chart keeps (7) constant. It therefore cannot itself perform a degree descent. A descent must choose a different eligible component or construct another actual equivalence whose full incidence still satisfies (1).

## Remaining obstruction

Target automorphisms preserve the primitive ample ray when \(\rho(Y)=1\), and hence preserve ordinary \(H\)-degree. Source automorphisms only reparameterize the ordinary curves. A line-bundle tensor changes the determinant of a normalized rank-one ideal; normalizing that determinant back removes this numerical change. None gives the missing degree selector.

The retained [spherical-pair identity](no-common-point-hodge-bound.md) remains

\[
d=h^0(Y,H)+\operatorname{rk}\Theta^{-1}(\mathcal O_Y(H))
-\operatorname{rk}\Theta^{-1}(\mathcal O_Y).
\tag{16}
\]

Its spherical-twist example does not preserve the eligible point family and cannot refute (14). Conversely, no bound for either inverse-image rank is available and none is assumed here.

The [full incidence identity](../../calabi-yau-threefold-deformation-finiteness/work/general-singular-curve-kernel-orthogonality.md#the-exact-incidence-identity) and its relative-dualizing slope calculation impose necessary positivity conditions. Their rank-one specialization gives lower curve-degree comparisons, while their Hodge determinant and higher mixed Chern data remain unbounded. Those identities do not select a different eligible component.

What remains is an actual theorem controlling the eligible components over the fixed very general targets in (14), or an eligibility-preserving replacement with a bound uniform in the source deformation class. No such theorem, uniform replacement, or actual escaping sequence of eligible source classes has been obtained. The new results are the full-kernel deformation transport, the individual bound \(K_\alpha\), and the fixed-target reduction.
