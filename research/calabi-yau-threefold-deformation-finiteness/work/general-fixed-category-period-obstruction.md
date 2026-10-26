# A common algebraic period base for a derived deformation component

Date: 2026-10-27. Status: a globalization of the common local period germ, and an obstruction to obtaining geometric compactness from its Hodge-theoretic completion. The deductions await independent mathematical review. No fixed-category partner-finiteness theorem or optimized-height bound is proved.

## One period closure

Let \(X\) be a strict Calabi–Yau threefold in the [input](../input/56-calabi-yau-threefold-deformation-finiteness.md). Write \(h=h^{2,1}(X)\), choose the symplectic lattice

\[
\Lambda=H^3(X,\mathbf Z)/\mathrm{tors},
\qquad \Gamma=\operatorname{Sp}(\Lambda),
\]

and let \(D\) be the period domain for polarized weight-three Hodge structures with Hodge numbers \((1,h,h,1)\). The full arithmetic quotient \(\Gamma\backslash D\) forgets the marking.

Choose a connected smooth algebraic versal deformation \(\mathcal X_U\to U\) of \(X\), shrinking so that the Kodaira–Spencer map is an isomorphism everywhere. Its dimension is \(h\). Such a projective algebraization exists because \(H^2(\mathcal O_X)=0\) permits extension of a polarization. Let

\[
\phi_U:U^{\mathrm{an}}\longrightarrow\Gamma\backslash D
\]

be its period map.

**Proposition.** The analytic closure of \(\phi_U(U)\) is the analytification of an irreducible quasi-projective variety \(P_X\) of dimension \(h\), embedded as a closed analytic subspace of \(\Gamma\backslash D\). It is independent of the chosen algebraic versal chart. Moreover,

\[
\boxed{
X\sim_{\mathrm{def}}Y\ \text{or}\ D^b(X)\simeq D^b(Y)
\quad\Longrightarrow\quad P_X=P_Y.
}
\tag{1}
\]

Consequently every threefold obtained from \(X\) by any finite alternation of these two relations has the same algebraic period closure.

**Proof.** [Bakker–Brunebarbe–Tsimerman, Theorem 1.1](https://benjamin-bakker.github.io/griffiths.pdf#page=1) factors \(\phi_U\) through a dominant algebraic map \(U\to P_U\) and a closed analytic immersion \(P_U^{\mathrm{an}}\hookrightarrow\Gamma\backslash D\), with \(P_U\) quasi-projective. Dominance makes \(\phi_U(U)\) analytically dense in \(P_U\). Irreducibility follows from that of \(U\), and local Torelli gives \(\dim P_U=h\).

Two full versal charts at the same variety have the same unpolarized deformation germ. Their period-image germs therefore coincide. Each image closure is irreducible of dimension \(h\); two irreducible closed analytic subspaces sharing an open germ of that dimension coincide. To compare algebraic structures, apply the period-image theorem to the disjoint union of the two charts. Each restricted factor map is dominant onto the common analytic closure, so the theorem's uniqueness clause identifies the combined algebraic structure with each original one. Thus \(P_U\) is independent of \(U\).

For derived-equivalent \(X,Y\), the actual kernel induces an integral polarized isometry of \(H^3/\mathrm{tors}\), by [Ottem–Rennemo, Proposition 2.1](https://www.mn.uio.no/math/personer/vit/johnco/papers/mainrevised.pdf#page=4). [Morimura, Proposition 3.3 and Theorem 4.1](https://arxiv.org/pdf/2203.04901) gives common algebraic versal deformations carrying that kernel. Their integral period variations agree on this common neighborhood. Hence their images in the full arithmetic quotient have the same germ, and the same identity argument proves \(P_X=P_Y\).

For smooth deformation, embed each family in a finite chain defining the exact relation into a relative projective space. Its connected base maps into a connected smooth strict Calabi–Yau Hilbert chart. The full Hilbert chart supplies the whole unpolarized deformation germ at each of its points, with projective-frame directions added. Its period-image closure is irreducible of dimension \(h\), so all its fibers have the same \(P_X\). At consecutive families' shared fibers, changes of polarization do not change the unpolarized germ: both line bundles extend locally since \(H^1(\mathcal O)=H^2(\mathcal O)=0\). This propagates equality through the finite chain. The Hilbert-chart comparison is the one used in the [generic-source selection argument](general-generator-uniform-selection.md). Induction proves the last assertion. \(\square\)

This proposition does not assert global commutation of the deformation and Fourier–Mukai relations. It constructs an invariant of their alternating closure.

## What the common base controls

Every finite-type smooth projective family whose fibers lie in this alternating component has an algebraic period map to \(P_X\). To see algebraicity without assuming functoriality of separate period-image constructions, apply the same theorem to the disjoint union of its base and one fixed full versal chart of \(X\). The common image closure is \(P_X\), and the resulting factor maps are algebraic.

For a full versal chart \(U_Y\) of any partner \(Y\), the map

\[
U_Y\longrightarrow P_X
\tag{2}
\]

is dominant and quasi-finite after shrinking to the locus where its Kodaira–Spencer map is an isomorphism. Local Torelli gives zero-dimensional fibers; algebraicity and finite type turn them into finite fibers. Zariski's Main Theorem realizes \(U_Y\) as an open part of a variety finite over \(P_X\). On a further dense open this finite map is étale.

Thus an infinite partner sequence cannot escape by producing infinitely many different global period-image closures. It would instead produce infinitely many geometric realizations over the same finite-type period base, all with a fiber over the fixed period point of \(X\).

This does not give a uniform finite cover. The finite extensions of \(\mathbf C(P_X)\), their omitted loci, and the attached geometric families may vary with \(Y\). Even a bound on covering degree would not by itself bound the number of geometric realizations: distinct families can have the same underlying period cover. In the rigid case \(h=0\), \(P_X\) is already a point, and the covering degree of every full versal chart is one. The remaining geometric multiplicity is still present in that case.

In particular, noetherianity of \(P_X\) cannot be applied to the disjoint union of all such charts without proving that this union, modulo geometric identifications, is quasicompact. The elementary model \(\coprod_{n\ge1}P_X\to P_X\) has identical local period behavior and finite fibers on each component, but infinite total fibers. This is a logical model of the missing hypothesis, not a construction of infinitely many Calabi–Yau partners.

## The full local variation does not select a polarization

The common Morimura neighborhood identifies the entire variation of polarized integral \(H^3/\mathrm{tors}\), not merely its central value. Its period derivatives, Yukawa cubic, and all higher period jets agree after the induced change of deformation coordinates and Hodge-line trivialization.

There is an actual geometric distinction invisible to this entire local package. The Pfaffian–Grassmannian pair in [Borisov–Căldăraru, Theorem 0.3 and paragraph 0.5](https://sites.math.rutgers.edu/~borisov/pubs/pdf/0608404.pdf#page=2) has Picard rank one and primitive ample generators with cubes

\[
H_X^3=42,\qquad H_Y^3=14.
\tag{3}
\]

The varieties are derived equivalent. Their full local period variations and \(P_X\) therefore agree by (1), while their integral rank-one cubic forms differ. Since smooth deformation preserves the integral cup product, they belong to different exact deformation classes.

This example excludes reconstructing the primitive polarization volume or deformation class from the full local period germ. It does not exclude a finite bound on how many different geometric realizations one germ admits, and the two values in (3) are not an unbounded sequence.

## A period completion need not fill the geometry

A possible next step would try to extend all maps (2) over their missing finite-monodromy points and then use a common finite cover. The required geometric extension does not follow from period theory.

[Cynk–van Straten, main theorem and Section 3.2](https://arxiv.org/html/1812.01622v1) construct a projective strict Calabi–Yau threefold degeneration whose smooth fibers have \((h^{1,1},h^{2,1})=(41,1)\). Its degree-three monodromy has order two; after the quadratic base change all cohomological monodromy is trivial. The limiting third-cohomology Hodge structure is pure and splits as

\[
H^3_{\lim}
=H^3(Z_0,\mathbf Q)\oplus H^1(E,\mathbf Q)(-1),
\tag{4}
\]

where \(Z_0\) is a rigid Calabi–Yau threefold and \(E\) is an elliptic curve. Nevertheless this degeneration has no smooth filling. The older terminal \(A_2\)-quintic obstruction is proved in [Wang, Section 4](https://www.math.ntu.edu.tw/~dragon/Research%20papers/MRL-1997-0004-0001-A-014.pdf).

After killing finite monodromy, the polarized variation extends with a pure polarized limit, so the missing geometric point is not explained by failure of the degree-three period to remain inside its ordinary period domain. Allowing terminal or canonical central fibers changes the deformation relation and cannot be used to count the exact smooth classes in the input.

These examples do not prove failure of extension for a partner family whose source has a smooth projective extension together with a smooth proper categorical model. No such stronger counterexample is asserted. They isolate the extra assertion that would be needed: geometric good reduction from the actual categorical family, beyond the extension of its integral period variation.

## Remaining fixed-category gap

The period-image part of a fixed-category argument is now finite type and, in fact, consists of one canonical image closure. Adding further local period derivatives cannot distinguish its geometric partner branches. Completing that period image also does not automatically complete the smooth geometries.

A successful continuation therefore needs a theorem controlling the number of geometric realizations over this common base, or categorical good reduction together with a separate bound on the number of resulting geometric families. Neither follows from the existing local kernel theorem, local Torelli, or algebraicity of period images. No fixed-category finiteness or unbounded optimized-height example has been obtained here.
