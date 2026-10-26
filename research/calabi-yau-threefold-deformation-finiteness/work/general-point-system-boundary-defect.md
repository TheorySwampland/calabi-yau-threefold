# Fixed-source rigidity eliminates the valuative boundary of an actual partner

Date: 2026-10-27. Status: a deduction from the no-deformation theorem for Fourier–Mukai partners and rigidity of equivalence kernels. The partner and its actual kernel descend through every field extension of \(\mathbf C\), without extending that field. Consequently a geometric point system in a fixed strict Calabi–Yau category always has a constant valuative extension; its curve-ideal Hilbert closure is itself constant. This strengthens the isotrivial-source case in the [categorical boundary note](general-categorical-boundary-extension.md). It does not prove that there are finitely many geometric point systems. The deduction awaits independent mathematical review.

## The statement for a fixed source

Fix a smooth projective connected strict Calabi–Yau threefold \(X/\mathbf C\). The kernel convention below is

\[
P\in\operatorname{Perf}(X\times Y),
\qquad
\Phi_P:D^b(Y)\xrightarrow{\sim}D^b(X).
\tag{1}
\]

An actual relative equivalence includes its kernel and convolution inverse. Merely specifying an abstract equivalence separately at each fiber is not sufficient for the assertions about families.

**Theorem 1.** Let \(S\) be a connected scheme of finite type over \(\mathbf C\), let \(\mathcal Y\to S\) be smooth and projective, and let \(P\) give an \(S\)-relative Fourier–Mukai equivalence between \(\mathcal Y\) and \(X\times S\). Then there exist a complex partner \(Y_0\), an equivalence kernel \(P_0\) on \(X\times Y_0\), an \(S\)-isomorphism

\[
\iota:\mathcal Y\xrightarrow{\sim}Y_0\times S,
\tag{2}
\]

and a line bundle \(L\) on \(S\) such that, under (2),

\[
P\simeq P_0\boxtimes L.
\tag{3}
\]

In particular, the actual kernel can vary only by a line bundle from the base after identifying the geometric target. This is stronger than potential isotriviality after a finite cover.

**Corollary 2.** Let \(K/\mathbf C\) be any field extension, and let a perfect kernel \(P_K\) give an actual equivalence

\[
D^b(Y_K)\xrightarrow{\sim}D^b(X_K),
\tag{4}
\]

with \(Y_K\) smooth and projective over \(K\). There exist a smooth projective complex partner \(Y_0\), an actual complex kernel \(P_0\), and a \(K\)-isomorphism \(Y_K\simeq (Y_0)_K\) under which

\[
P_K\simeq(P_0)_K.
\tag{5}
\]

No finite extension of \(K\) is needed. The assertion applies to the given kernel, not only to the existence of some other equivalence.

## The two local inputs

The geometric input is [Stacks Project, Lemma 57.16.5, Tag 0G0S](https://stacks.math.columbia.edu/tag/0G0S). For a fixed smooth proper variety over an algebraically closed field, a smooth proper family equipped with an actual relative equivalence to that fixed variety is Zariski locally a product. [Kurama, Proposition 3.3](https://arxiv.org/pdf/2410.14064#page=5) extends this statement to a noetherian relative base. Only the Stacks special case over \(\mathbf C\) is needed here. Neither statement assumes a stability condition or a compact moduli space of objects.

The kernel input is the equality

\[
\operatorname{Ext}^i_{X\times Y_0}(P_0,P_0)
\simeq HH^i(X).
\tag{6}
\]

Indeed, convolution with an inverse equivalence on the \(Y_0\)-factor is an equivalence of the product derived categories and takes \(P_0\) to \(\mathcal O_{\Delta_X}\). For this connected smooth projective variety,

\[
HH^{<0}(X)=0,
\qquad HH^0(X)=\mathbf C.
\]

For the strict Calabi–Yau threefold in this note,

\[
HH^1(X)
=H^1(X,\mathcal O_X)\oplus H^0(X,T_X)=0.
\tag{7}
\]

The second summand vanishes because contraction with a volume form identifies \(T_X\) with \(\Omega_X^2\), and \(h^{2,0}(X)=h^{0,2}(X)=0\).

Thus an equivalence kernel on a fixed product is a simple universally gluable perfect complex with zero first self-Ext. [Lieblich, Theorem 3.1.1 and Corollary 4.3.3](https://arxiv.org/pdf/math/0502198#page=10) identify its first-order deformation space with \(\operatorname{Ext}^1\), and give a \(\mathbf G_m\)-gerbe over an algebraic space locally of finite presentation parametrizing simple complexes. Equivalently, one may use [Toën–Vaquié, Corollaries 3.17 and 3.22](https://www.numdam.org/item/10.1016/j.ansens.2007.05.001.pdf#page=44).

At the point represented by \(P_0\), this algebraic space has zero tangent space. Its local ring is therefore \(\mathbf C\), and this point is an open reduced point. The gerbe above it is neutralized by \(P_0\) itself. Consequently a connected family of equivalence kernels between two fixed partners is

\[
P_0\boxtimes L
\tag{8}
\]

for a base line bundle \(L\). Locally around any specified fiber the same conclusion holds without assuming the entire parameter space connected. No vanishing of \(HH^2(X)\) is needed: the existing constant object supplies the deformation, while (7) supplies uniqueness of its class.

## Global gluing of the target and kernel

**Proof of Theorem 1.** Apply Tag 0G0S around a closed point \(s\in S\). On an open neighborhood \(U\), identify \(\mathcal Y_U\) with \(Y_s\times U\). After further shrinking around \(s\), (6)–(8) identify the kernel with \(P_s\boxtimes L_U\). Every closed point has such a neighborhood, and these neighborhoods cover \(S\), since a scheme of finite type over \(\mathbf C\) is Jacobson.

The isomorphism class of the equipped complex pair \((Y_s,P_s)\), where the target may be reparametrized by an isomorphism, is therefore locally constant. Connectedness of \(S\) makes this one class. Fix a representative \((Y_0,P_0)\). The local trivializations can be chosen in the form

\[
\mathcal Y_{U_i}\simeq Y_0\times U_i,
\qquad
P|_{U_i}\simeq P_0\boxtimes L_i.
\tag{9}
\]

It remains to check that the target trivializations glue; local constancy alone would not settle this. On \(U_i\cap U_j\), their transition is an automorphism \(g\) of \(Y_0\times(U_i\cap U_j)\). The two descriptions of \(P\) give

\[
(\mathrm{id}_X\times g)^*P_0
\simeq P_0\otimes p_{U_i\cap U_j}^*(L_i\otimes L_j^{-1}).
\tag{10}
\]

Convolve (10) with the constant inverse kernel. Up to reversing the graph convention, the result is

\[
\mathcal O_{\Gamma_g}
\simeq \mathcal O_\Delta\otimes p_{U_i\cap U_j}^*(L_i\otimes L_j^{-1}).
\tag{11}
\]

Their scheme-theoretic supports are equal, so \(\Gamma_g=\Delta\) and \(g=\mathrm{id}\). This also handles nonreduced bases. The target trivializations therefore glue to (2).

Once (2) is fixed, the sheaf of isomorphisms between the constant kernel and \(P\) is a \(\mathbf G_m\)-torsor over \(S\). Equivalently, the local lines in (9) glue to a line bundle \(L\), and evaluation gives (3). This proves the theorem. \(\square\)

This argument explains why a finite automorphism or monodromy ambiguity does not survive the actual kernel. An automorphism preserving the equipped kernel would give the diagonal kernel after composing with its inverse, and is therefore the identity.

## Descent over the original field

**Proof of Corollary 2.** Choose a finitely generated \(\mathbf C\)-subalgebra \(A\subset K\) over which the projective target, kernel, inverse kernel, and their convolution identities descend. After enlarging \(A\) and inverting one nonzero element, there is a smooth projective family \(\mathcal Y\to S=\operatorname{Spec}A\) and an actual relative equivalence to \(X\times S\) whose pullback to \(K\) is the original data. Descent of the kernel and the equivalence identities is precisely the limit statement in [Stacks Project, Lemma 57.15.4, Tag 0G0L](https://stacks.math.columbia.edu/tag/0G0L). Smoothness, projectivity, and the chosen morphisms also descend by finite presentation.

Since \(A\) is a subring of a field, \(S\) is integral and connected. Apply Theorem 1. Pulling its conclusion back to \(\operatorname{Spec}K\) gives (5), because a line bundle on a field spectrum is trivial. The map \(\operatorname{Spec}K\to S\) factors through every nonempty open subset used in the construction. Thus this argument never adjoins an element to \(K\). \(\square\)

Even without (7), Tag 0G0S and the same spreading argument already descend the underlying target to \(\mathbf C\) over the original field. The strict Calabi–Yau hypothesis makes the actual kernel descend as well.

Base change consequently gives a bijection between isomorphism classes of complex smooth projective Fourier–Mukai partners of \(X\) and actual untwisted partners of \(X_K\) over \(K\). Surjectivity is Corollary 2. For injectivity, a \(K\)-isomorphism between two complex projective varieties gives a point on their isomorphism scheme. A nonempty finite-type piece of this scheme has a complex point. This bijection makes no finiteness claim about either set.

## Valuative extension and the curve-ideal closure

Let \(R\) be a discrete valuation ring containing \(\mathbf C\), with fraction field \(K\). Keep the source literally constant:

\[
\mathcal X=X\times\operatorname{Spec}R.
\]

Corollary 2 gives an extension of every actual generic partner and its given kernel by

\[
\mathcal Y=Y_0\times\operatorname{Spec}R,
\qquad
P=(P_0)_R.
\tag{12}
\]

This is a smooth projective relative equivalence over the original DVR. In particular, its point images have

\[
\dim\operatorname{Ext}^1(E_y,E_y)=3,
\qquad
R\operatorname{Hom}(E_y,E_z)=0\quad(y\ne z)
\tag{13}
\]

in every geometric fiber. The object \(G_K=\Phi_{P_K}(\mathcal O_{Y_K})\) furnishing the Euler-one witness in the [gerbe-neutralization argument](general-categorical-boundary-extension.md#the-universal-object-gerbe-is-neutral) extends as the constant \(G_0=\Phi_{P_0}(\mathcal O_{Y_0})\). A different constant partner can furnish a different \(G_0\); no bound on those choices follows.

There is a stronger conclusion for a prescribed Hilbert-scheme presentation.

**Proposition 3.** Suppose the given generic kernel is

\[
P_K=I_{\mathcal Z_K},
\qquad
\mathcal Z_K\subset X_K\times Y_K,
\tag{14}
\]

a flat family of one-dimensional subschemes of \(X_K\). Fix a polarization on \(X\), and let \(p\) be their Hilbert polynomial. Then the schematic closure of the generic image of \(Y_K\) in

\[
\operatorname{Hilb}^{p}(X)\times\operatorname{Spec}R
\]

is a constant closed copy of \(Y_0\times\operatorname{Spec}R\). In particular, neither of the special Ext defects isolated in the preceding boundary note occurs in this Hilbert closure.

**Proof.** Identify \(Y_K\) with \((Y_0)_K\) using Corollary 2. The complex \(P_0\) is a sheaf, because it becomes the sheaf (14) after faithfully flat field extension. It is rank-one torsion-free on the smooth variety \(X\times Y_0\), with reflexive hull a line bundle. That hull becomes trivial over \(K\), since (14) is an ideal of codimension at least two. A line bundle on the proper complex variety \(X\times Y_0\) that becomes trivial after a field extension is already trivial: cohomology and field base change give a one-dimensional space of global sections, and its evaluation is an isomorphism after the faithfully flat extension.

Thus the canonical inclusion into the reflexive hull identifies

\[
P_0\simeq I_{\mathcal Z_0}
\tag{15}
\]

for a closed subscheme \(\mathcal Z_0\subset X\times Y_0\). Its base change is \(\mathcal Z_K\); changing the trivialization of the hull only multiplies the ideal inclusion by a nonzero scalar. Flatness over \(Y_0\) descends from (14), so (15) defines a morphism

\[
j:Y_0\longrightarrow\operatorname{Hilb}^{p}(X).
\tag{16}
\]

This is a closed immersion. Indeed, its composition with the simple-object moduli map is the open immersion defined by the Fourier–Mukai point family: an equivalence transports the open moduli locus of skyscraper sheaves to its point images. Hence \(j\) is a monomorphism. It is proper because \(Y_0\) is proper and the Hilbert scheme is separated; a proper monomorphism is a closed immersion.

The closed subscheme \(j(Y_0)\times\operatorname{Spec}R\) is flat over \(R\), and its generic fiber is exactly the prescribed generic Hilbert image. Its own generic fiber is schematically dense. It is therefore the schematic closure in question. Its universal ideal is the constant ideal (15), and (13) follows from full faithfulness of \(\Phi_{P_0}\). \(\square\)

This proposition uses the fixed Hilbert scheme of a fixed source. A moduli problem whose stability condition changes with the DVR parameter is not covered by the same closure argument.

## What this removes and what it leaves

For a fixed \(\operatorname{Perf}(X)\), essential bad reduction of an actual geometric point system cannot be the missing finiteness mechanism: the target and actual kernel already admit (12). In a curve-ideal Hilbert presentation, the proposed special Ext obstruction disappears even for the specified separated closure. No autoequivalence correction, stability assumption, or passage to a birational or fibered target is needed for this conclusion.

The distinction from a varying source is exact. In the [categorical boundary note](general-categorical-boundary-extension.md), the category \(\operatorname{Perf}(X_t)\) can vary with \(t\). Theorem 1 does not make that family constant, and it does not remove its possible boundary Ext defects. Nor does this note prove properness for arbitrary simple orthogonal collections that have not been reconstructed as an actual smooth projective partner with an untwisted kernel.

The missing global property is quasi-compactness of the collection of different geometric point systems, after identifying presentations of the same target. Rigidity and valuative extension alone cannot supply it: an arbitrary disjoint union of complex points is locally of finite type, has trivial deformation theory, and satisfies the existence and uniqueness parts of the DVR extension criterion, but need not be quasi-compact or finite. This is a logical obstruction to that inference, not a construction of infinitely many Calabi–Yau partners.

The existing [finite generator-sublevel theorem](general-generator-amplitude-finiteness.md) still supplies finiteness once a uniform optimized complexity bound is available. The present result neither supplies that bound nor constructs a sequence on which the optimized bound diverges. It establishes that, in the fixed-category problem, a further argument must control distinct discrete geometric components rather than merely fill their valuative boundaries.
