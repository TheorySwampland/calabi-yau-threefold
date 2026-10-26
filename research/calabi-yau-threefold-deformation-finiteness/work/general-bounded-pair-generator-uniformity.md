# Uniform generator complexity for bounded source and target families

Date: 2026-10-27. Status: a uniform optimized generator bound for the original members of two bounded strict Calabi–Yau threefold families. The proof combines algebraicity of period images, integral third-cohomology invariance, local Torelli, and algebraic deformation of the actual Fourier–Mukai kernel. The deductions await independent mathematical review. The bound is existential and does not prove that the unrestricted partner collection is bounded.

## Setting and result

Let \(\mathcal C\) denote the smooth connected projective complex threefolds satisfying

\[
K_X\simeq\mathcal O_X,
\qquad H^1(X,\mathcal O_X)=H^2(X,\mathcal O_X)=0.
\tag{1}
\]

Fix smooth projective families

\[
\mathcal X\longrightarrow S,
\qquad
\mathcal Y\longrightarrow T
\tag{2}
\]

with fibers in \(\mathcal C\), where \(S,T\) are smooth complex quasi-projective varieties of finite type. They need not be versal. Let \(G\in\operatorname{Perf}(\mathcal X)\). For a Fourier–Mukai equivalence \(\Phi:D^b(Y_t)\simeq D^b(X_s)\), set

\[
c_G(s,t,\Phi)
=\max_{y\in Y_t}\sum_j
\dim\operatorname{Ext}^j_{X_s}
\bigl(G_s,\Phi(\mathcal O_y)\bigr).
\tag{3}
\]

**Theorem.** There is an integer \(B\ge0\), depending only on (2) and \(G\), such that every pair \((s,t)\) whose fibers are derived equivalent has an equivalence \(\Phi\) satisfying

\[
\boxed{c_G(s,t,\Phi)\le B.}
\tag{4}
\]

The target is the original variety \(Y_t\). It is not replaced by a deformation-equivalent variety. The theorem optimizes the equivalence; it does not bound the complexity of every kernel between the same pair.

No generator assumption on \(G\) is needed for (4). If every \(G_s\) is a classical generator, (4) is a uniform bound for the optimized whole-family generator height. Finite lists of source and target families are covered by taking the maximum of finitely many bounds. Finite-type bases can be treated after finite stratification.

The key geometric assertion is that, after finite level covers and finitely many relative changes of level, the locus of derived-equivalent pairs is open in a finite-type algebraic isoperiodic correspondence. The proof must keep the integral Hodge isometry distinguished locally; forgetting that distinction before removing stabilizers can mix different branches.

## Algebraic period correspondence with level

After separating finitely many connected components, assume the source and target fibers have the same Hodge numbers in degree three. Components with different degree-three Hodge numbers contain no derived-equivalent pairs. Their torsion-free third cohomology groups carry unimodular symplectic forms from cup product, so choose one standard lattice \((\Lambda,Q)\) of the common rank.

The third-cohomology period point does not depend on a polarization chosen for the variety: \(H^1(X,\mathbf Q)=0\) makes all of \(H^3(X,\mathbf Q)\) primitive, and its polarization is the cup-product form. Let \(D\) be the classifying domain for the polarized weight-three Hodge structures with Hodge numbers \((1,h^{2,1},h^{2,1},1)\).

Put

\[
\Gamma=\operatorname{Sp}(\Lambda,Q),
\qquad
\Gamma(3)=\ker\bigl(\Gamma\longrightarrow
\operatorname{Sp}(\Lambda/3\Lambda)\bigr).
\tag{5}
\]

Take finite étale covers \(S'\to S\) and \(T'\to T\) trivializing the symplectic local systems modulo three. These covers are algebraic by the comparison between finite topological covers and finite étale covers of complex varieties; the same construction is used in [Bakker–Brunebarbe–Tsimerman, proof of Theorem 6.8](https://benjamin-bakker.github.io/griffiths.pdf#page=39). Choose the level structures, obtaining period maps

\[
p_S:S'^{\mathrm{an}}\longrightarrow \Gamma(3)\backslash D,
\qquad
p_T:T'^{\mathrm{an}}\longrightarrow \Gamma(3)\backslash D.
\tag{6}
\]

The group \(\Gamma(3)\) is torsion-free. Since the stabilizer of a point of \(D\) in \(\Gamma\) is finite, the action of \(\Gamma(3)\) on \(D\) is free. Thus the quotient in (6) has no finite stabilizers obscuring a local Hodge isometry.

Let \(A=\Gamma/\Gamma(3)\), a finite group. Changing the relative level structure of a pair amounts to replacing \(p_T\) by \(a p_T\) for some \(a\in A\). Apply [Bakker–Brunebarbe–Tsimerman, *o-minimal GAGA and a conjecture of Griffiths*, Theorem 1.1](https://benjamin-bakker.github.io/griffiths.pdf#page=1) to the period map of the finite disjoint union of \(S'\) and the copies of \(T'\) carrying all these maps. It provides a quasi-projective variety \(P\), algebraic maps

\[
f_S:S'\longrightarrow P,
\qquad
f_{T,a}:T'\longrightarrow P,
\tag{7}
\]

and a closed analytic immersion \(P^{\mathrm{an}}\hookrightarrow\Gamma(3)\backslash D\) through which all the period maps factor. The source theorem explicitly gives “a closed immersion of analytic spaces,” rather than only a finite map from a normalization; this injectivity is what identifies the fiber product with equality of period points.

Consequently the equal-period correspondence

\[
Z_a=
\bigl(S'\times_{P,f_S,f_{T,a}}T'\bigr)_{\mathrm{red}}
\tag{8}
\]

is an algebraic variety of finite type. Its complex points are precisely the pairs whose level-three period points agree with the indicated relative change of level.

The reduction in (8) suffices because the theorem concerns actual fibers. Near the derived-equivalent pairs used below, the full versal correspondence is smooth and already reduced.

For every Fourier–Mukai kernel \(P_0\), its cohomological transform induces a polarized integral Hodge isometry

\[
g_{P_0}:H^3(Y_t,\mathbf Z)/\mathrm{tors}
\xrightarrow{\sim}
H^3(X_s,\mathbf Z)/\mathrm{tors}.
\tag{9}
\]

This is [Ottem–Rennemo, Proposition 2.1 and its proof](https://www.mn.uio.no/math/personer/vit/johnco/papers/mainrevised.pdf#page=4). The proof establishes integrality for the actual kernel-induced cohomological transform, rather than only existence of some unrelated integral Hodge isometry. Its reduction modulo three determines one of the finitely many \(a\)'s. Hence every derived-equivalent pair lifts to at least one \(Z_a\) with the relevant local isometry prescribed.

In a family of kernels, the transforms (9) form a morphism of integral local systems: the relative kernel's cohomological class is locally constant topologically, and its fiber maps preserve the integral lattices. The relative level choice can therefore be held fixed on a connected local kernel family.

## Local algebraic deformation of an isoperiodic pair

Fix a point \(z=(s',t')\in Z_a\) and a kernel \(P_0\) giving an equivalence whose isometry (9) has the relative level specified by \(a\).

First use full local deformation charts for the two central fibers. [Morimura, Proposition 3.3 and Theorem 4.1](https://arxiv.org/pdf/2203.04901) provides a common smooth algebraic versal base \((U,u)\), smooth projective families of the two fibers, and a perfect kernel extending \(P_0\). Shrinking through \(u\) makes every fiber transform an equivalence, as explained in the [local persistence lemma](general-relative-generator-finiteness.md#local-persistence-of-a-whole-equivalence).

For a strict Calabi–Yau threefold,

\[
H^0(X,T_X)=H^0(X,\Omega_X^2)=0.
\tag{10}
\]

The two formal deformation families on \(U\) are therefore universal, and their Kodaira–Spencer maps are isomorphisms. The same argument applies to \(Y\).

Choose sufficiently positive very ample line bundles on the two central fibers, with vanishing higher cohomology. Their obstruction and ambiguity groups for infinitesimal extension are \(H^2(\mathcal O)\) and \(H^1(\mathcal O)\), both zero. They extend on a pointed étale neighborhood of \(U\). Shrink again so their direct images are locally free and the line bundles are relatively very ample, then choose frames.

Let \(H_X,H_Y\) be the corresponding smooth open Hilbert charts, with their level-three covers understood. The maps

\[
U\times\operatorname{PGL}_{N_X+1}\longrightarrow H_X,
\qquad
U\times\operatorname{PGL}_{N_Y+1}\longrightarrow H_Y
\tag{11}
\]

are étale at the distinguished embedded fibers. This is the same formal deformation comparison used in the relative persistence lemma: a line bundle extends uniquely up to a base pullback, and the additional embedded data are precisely a projective frame. The smooth Hilbert charts and this relation to unpolarized deformations are also described in [Szendrői, Theorem 1.3 and Section 2](https://people.maths.ox.ac.uk/szendroi/finite_JLMS.pdf#page=2).

The simultaneous framed family gives an algebraic map

\[
F:
U\times\operatorname{PGL}_{N_X+1}
\times\operatorname{PGL}_{N_Y+1}
\longrightarrow Z^{\mathrm{full}}_a,
\tag{12}
\]

where \(Z^{\mathrm{full}}_a\) is the level isoperiodic correspondence for the full Hilbert charts. The map lands there because the extending kernel supplies the required equality of periods and levels. Level structures on \(U\) are obtained after another finite étale cover, with the distinguished choices fixed.

**Claim.** The morphism (12) is étale at the distinguished point.

The claim can be checked on completed local rings. On a small analytic neighborhood, each unpolarized universal period map is an embedding by Calabi–Yau local Torelli: contraction with the holomorphic three-form identifies

\[
H^1(T_X)\xrightarrow{\sim}
\operatorname{Hom}\bigl(H^{3,0}(X),H^{2,1}(X)\bigr).
\tag{13}
\]

The derivative of the period map is injective, so the period germ is a holomorphic embedding after shrinking. The common Morimura family identifies the two universal deformation germs, and its kernel identifies their period maps using (9).

Because \(\Gamma(3)\) is torsion-free, equality in the period quotient near this pair lifts to equality under one fixed local Hodge isometry. Thus the equalizer of the two universal period germs is exactly their common versal graph. Restoring the two independent projective frames makes the analytic germ of \(Z^{\mathrm{full}}_a\) exactly

\[
(U,u)\times
(\operatorname{PGL}_{N_X+1},1)\times
(\operatorname{PGL}_{N_Y+1},1).
\tag{14}
\]

In particular, (12) induces an isomorphism on completed local rings. For this finite-type morphism over \(\mathbf C\), that is the étale criterion. It proves the claim.

For the original families, local relative projective embeddings give maps from pointed étale neighborhoods of \(S'\) and \(T'\) to \(H_X\) and \(H_Y\). The auxiliary algebraic period image used to construct \(Z^{\mathrm{full}}_a\) may differ from \(P\) in (7), but the reduced equality correspondence is intrinsic. Both \(Z_a\) and the reduced inverse image of \(Z^{\mathrm{full}}_a\) are closed reduced algebraic subspaces of the same source–target product, and their complex points satisfy exactly the same level-period equality. They therefore coincide. Equivalently, one may apply the period-image theorem to the finite disjoint union that also includes these two full charts. Thus \(Z_a\) maps algebraically to \(Z^{\mathrm{full}}_a\), and pulling (12) back yields a pointed étale neighborhood

\[
(W,w)\longrightarrow (Z_a,z)
\tag{15}
\]

on which the pullbacks of the original \(\mathcal X\) and \(\mathcal Y\) carry an actual perfect Fourier–Mukai kernel extending \(P_0\). No versality assumption on \(S\) or \(T\) has been used: their correspondence is a base change of the full one. Restricting to reduced bases if necessary leaves the same complex fibers.

After shrinking \(W\), all transforms are equivalences. One may either pull this from the common versal kernel or use the proper supports of the cones of the relative adjunction unit and counit.

For each \(a\), let \(W_a^{\mathrm{FM}}\subset Z_a\) be the locus where some equivalence induces the relative level isometry specified by \(a\). The images of (15) are Zariski-open neighborhoods contained in this locus. Taking their union proves

\[
\boxed{W_a^{\mathrm{FM}}\text{ is Zariski open in }Z_a.}
\tag{16}
\]

This assertion does not say that every equal-period pair is derived equivalent. It says that the branch through a pair already equipped with an equivalence remains derived equivalent locally.

## Quasicompactness supplies finitely many kernels

The open space \(W_a^{\mathrm{FM}}\) is noetherian and quasicompact. Cover it by étale images of neighborhoods (15) carrying actual kernels. Select finitely many such images covering \(W_a^{\mathrm{FM}}\), and repeat for the finitely many \(a\)'s.

The neighborhoods can be chosen affine and of finite type. On each selected neighborhood \(W_i\), write \(P_i\) for the relative kernel, and set

\[
Q_i=
Rp_{\mathcal Y_i*}
\bigl(p_{\mathcal X_i}^*G^\vee\otimes P_i\bigr)
\in\operatorname{Perf}(\mathcal Y_i).
\tag{17}
\]

The derived fiber of \(Q_i\) at \(y\in(\mathcal Y_i)_w\) is

\[
\operatorname{RHom}_{(\mathcal X_i)_w}
\bigl(G_w,\Phi_{i,w}(\mathcal O_y)\bigr).
\tag{18}
\]

A perfect complex on the quasicompact scheme \(\mathcal Y_i\) has bounded total derived-fiber dimension. Equivalently, properness and upper semicontinuity allow a shrinking through its central fiber on which the cost is at most its central value. Therefore there is an integer \(B_i\) bounding (18) for all points of this selected family.

There are only finitely many selected neighborhoods, so take

\[
B=\max_i B_i.
\tag{19}
\]

Every original derived-equivalent pair \((X_s,Y_t)\) lifts to some \(W_a^{\mathrm{FM}}\) and then to one of these neighborhoods. The resulting fiber kernel gives an equivalence of these same varieties with cost at most \(B\). Descending an equivalence over a complex point requires no descent of a global kernel: all residue fields of the points used are \(\mathbf C\), and the pulled-back fibers are isomorphic to the specified \(X_s,Y_t\). Transporting the kernel along those isomorphisms proves (4). \(\square\)

The proof gives a finite collection of algebraic kernel families which collectively supply a bounded-cost equivalence for every pair under consideration. It does not provide an explicit list, an effective value of \(B\), or one global kernel over the entire equivalence locus.

## Consequence for an exact target deformation class

Fix the source family \(\mathcal X/S\), a fiberwise generator \(G\), and one exact smooth projective deformation class \(\mathcal D\) in the input.

The [boundedness theorem for an individual strict deformation class](general-birational-counterexample.md#proof-of-the-birational-criterion) puts all members of \(\mathcal D\) into a finite list of smooth projective families after stratification. Apply (4) to this target list. There is an integer \(B_{\mathcal D}\) such that

\[
\boxed{
\begin{gathered}
s\in S(\mathbf C),\quad
Y\in\mathcal D,\quad D^b(Y)\simeq D^b(X_s)
\\
\Longrightarrow
\min_{\Phi:D^b(Y)\simeq D^b(X_s)}
\max_{y\in Y}q_{G_s}\bigl(\Phi(\mathcal O_y)\bigr)
\le B_{\mathcal D}.
\end{gathered}}
\tag{20}
\]

This bounds the original target \(Y\), uniformly as both \(s\) and \(Y\) vary subject to the stated conditions. It strengthens the simpler noetherian argument for selecting some deformation-equivalent representative: that simpler argument does not keep the target isomorphism class fixed.

## Consequence for pointwise finiteness over a source family

The [generic-source selection theorem](general-generator-uniform-selection.md#pointwise-partner-finiteness-already-gives-bounded-family-saturation) proves that the following are equivalent for a fixed finite-type source family:

* Every source fiber has finitely many actual Fourier–Mukai partners.
* A very general source fiber has finitely many actual Fourier–Mukai partners.
* The union of all source-fiber partner collections meets finitely many exact deformation classes.
* That whole partner collection is algebraically bounded.

The present theorem adds another equivalent condition:

\[
\boxed{
\exists B\ \forall s\in S(\mathbf C)\
\forall Y\in\mathrm{FM}(X_s):
\min_\Phi\max_{y\in Y}
q_{G_s}\bigl(\Phi(\mathcal O_y)\bigr)\le B.
}
\tag{21}
\]

Indeed, algebraic boundedness of the target collection and (4) imply (21). Conversely (21) gives finitely many actual partners at each fixed source by the [fixed-generator finite-sublevel theorem](general-generator-amplitude-finiteness.md); a perfect generator is compared with a vector bundle generator by one finite thick construction.

Thus, once pointwise actual partner finiteness is known on a finite-type source family, a family-uniform optimized generator bound follows. It is no longer an additional independent hypothesis. The proof retains every original target, not merely its exact deformation class.

## Remaining limit

Neither source boundedness alone nor a fixed generic rank gives a target bound. The theorem requires a bounded target collection, or the separate pointwise finiteness input which the generic-source theorem converts into that boundedness.

No unconditional finiteness of all Fourier–Mukai partners of a strict Calabi–Yau threefold is obtained. No bounded source collection covering all threefolds in the input is constructed. Those remain the global gaps. The new result closes the additional passage from bounded geometric partners to a uniform positive optimized generator cost, including when the source varies.
