# Bounded mass selects finitely many birational partner classes

Date: 2026-10-23. Status: a new boundedness argument for arbitrary point complexes, using explicitly identified stability inputs from July and August 2026. The new deduction awaits independent review. No global upper bound on the resulting categorical height, and no infinite family of partners, is obtained.

Subsequent update: the [mass-selection obstruction](general-partner-mass-selection.md) proves that a Fourier–Mukai family cannot be assembled in \(K_0\) entirely from families varying over bases of dimension at most two. It also constructs unstable point images on a strict Calabi–Yau threefold whose stable HN factors are both nonrigid. These are not optimized mass minima; the example leaves the finite-sublevel theorem below intact while showing why rigid-factor descent alone cannot supply its missing global bound.

## Main result

Fix a smooth projective strict Calabi–Yau threefold \(X\) and one numerical Bridgeland stability condition \(\sigma\) on \(D^b(X)\) satisfying:

* the support property with respect to \(K_{\mathrm{num}}(X)\);
* a mass–Hom bound: for every perfect \(G\), there is a constant \(C_G\) such that

    \[
    \dim\operatorname{Hom}(G,E)\le C_Gm_\sigma(E)
    \quad\text{for every }E\in D^b(X).
    \tag{1}
    \]

Here \(m_\sigma(E)\) is the sum of the absolute central charges of the Harder–Narasimhan factors of \(E\).

**Theorem 1.** For every \(M>0\), only finitely many birational classes of smooth projective Fourier–Mukai partners \(Y\) can satisfy

\[
m_\sigma(F(\mathcal O_y))\le M
\tag{2}
\]

for some equivalence \(F:D^b(Y)\xrightarrow{\sim}D^b(X)\) and even one point \(y\in Y\).

The image \(F(\mathcal O_y)\) need not be a sheaf or a stable object for \(\sigma\). No numerical class, rank, support dimension, or cohomological amplitude is prescribed. The equivalence and point may be chosen separately for each partner.

If \(\rho(X)=1\), the same collection contains only finitely many isomorphism classes, and hence finitely many deformation classes. In higher Picard rank the theorem only counts birational classes; it does not settle the remaining birational-model problem.

## Exact scope of the stability input

The existence of a suitable \(\sigma\) is supplied by the following new preprint statements. They are literature inputs to this note, not one of the unit's separately accepted papers, and their proofs have not been independently audited here.

* [Li–Liu–Liu–Macrì–Perry–Stellari–Zhao, *Stability conditions and moduli spaces on projective families*, arXiv:2607.28411v1](https://arxiv.org/pdf/2607.28411v1), Theorem 1.1 and its absolute formulation in Theorem 6.2, construct a nonempty distinguished component containing geometric stability conditions for every projective scheme over a field. Initially the central charge and support property use a specified finite-rank quotient \(\Lambda_H\) of numerical \(K\)-theory. Definition 7.1 is the all-object inequality (1), and Theorem 7.5 supplies it throughout that distinguished component. The BMT conjecture is assumed only in the later comparison with threefold tilt-stability in §7.2, not in this existence statement.
* [Cheng, *A remark on the full support property*, arXiv:2608.14540v1](https://arxiv.org/html/2608.14540v1), Theorem A / Theorem 2.1, proves that a numerical pre-stability condition with a mass–Hom bound has the support property for the full group \(K_{\mathrm{num}}(X)\). Corollary B applies this to the preceding construction. The source states these as theorems without an additional conjectural assumption.

Thus, taking these preprint theorems as inputs, every smooth projective \(X\) has at least one \(\sigma\) satisfying the two displayed requirements. This is an existence assertion; it does not say that every stability condition has a mass–Hom bound.

Cheng's polarization-independence theorem compares distinguished components on the same variety. It does not assert that an arbitrary equivalence \(D^b(Y)\simeq D^b(X)\) identifies their distinguished components. The proof below needs no such assertion and fixes \(\sigma\) on \(X\) throughout.

## A phase-gap bound from Calabi–Yau duality

Choose a norm on \(K_{\mathrm{num}}(X)_\mathbf R\) whose nonzero lattice vectors have norm at least one. The support property gives a constant \(c>0\) such that every nonzero \(\sigma\)-semistable object \(Q\) satisfies

\[
|Z_\sigma(Q)|\ge c\|[Q]\|\ge c.
\tag{3}
\]

The numerical class of \(Q\) cannot be zero, since its central charge is nonzero.

Let \(E\) be indecomposable, with Harder–Narasimhan factors of decreasing phases

\[
\phi_1>\phi_2>\cdots>\phi_k.
\]

**Lemma 2.** Every consecutive phase gap is at most two:

\[
\phi_i-\phi_{i+1}\le2.
\tag{4}
\]

**Proof.** Cut the Harder–Narasimhan filtration after the \(i\)-th factor, giving a triangle

\[
E_{\mathrm{high}}\longrightarrow E\longrightarrow E_{\mathrm{low}}
\longrightarrow E_{\mathrm{high}}[1].
\]

If \(\phi_i>\phi_{i+1}+2\), slicing orthogonality gives

\[
\operatorname{Hom}(E_{\mathrm{high}},E_{\mathrm{low}}[2])=0.
\]

The Serre functor on \(D^b(X)\) is \([3]\), so

\[
\operatorname{Hom}(E_{\mathrm{low}},E_{\mathrm{high}}[1])
\simeq
\operatorname{Hom}(E_{\mathrm{high}},E_{\mathrm{low}}[2])^\vee
=0.
\]

The triangle splits into two nonzero summands, contradicting indecomposability. \(\square\)

If \(m_\sigma(E)\le M\), equation (3) bounds the number of factors by

\[
k\le K:=\lfloor M/c\rfloor.
\tag{5}
\]

When \(K=0\), there are no nonzero objects under consideration. Otherwise (4) gives

\[
\phi_\sigma^+(E)-\phi_\sigma^-(E)\le2(K-1).
\tag{6}
\]

After an integral shift, we may put the largest phase in \((0,1]\). All Harder–Narasimhan phases then lie in the fixed interval

\[
[-W,1],\qquad W=2(K-1).
\tag{7}
\]

This is the point where the Calabi–Yau condition removes a separate phase-width or cohomological-amplitude hypothesis. Simplicity implies indecomposability, so it applies to every Fourier–Mukai image of a skyscraper.

## Bounded objects from bounded mass alone

Fix a compact generator \(G\) of \(D_{\mathrm{qc}}(X)\), which is a classical generator of \(D^b(X)\). For an object \(E\) normalized as in (7), slicing orthogonality and Serre duality give

\[
\operatorname{Ext}^j(G,E)=0
\]

unless

\[
\phi_\sigma^-(G)-1
\le j\le
\phi_\sigma^+(G)+3+W.
\tag{8}
\]

For the lower bound, nonvanishing requires that the largest phase of \(E[j]\) be at least the smallest phase of \(G\). For the upper bound, use

\[
\operatorname{Hom}(G,E[j])
\simeq
\operatorname{Hom}(E,G[3-j])^\vee.
\]

For every remaining integer \(j\), the same mass–Hom constant in (1) applies to \(E[j]\):

\[
\dim\operatorname{Ext}^j(G,E)
\le C_Gm_\sigma(E[j])
=C_Gm_\sigma(E)
\le C_GM.
\tag{9}
\]

Equations (8)–(9) give a single finite-support function \(\nu:\mathbf Z\to\mathbf N\) bounding all the generator Ext dimensions.

[Toën–Vaquié, *Moduli of objects in dg-categories*, published version, Proposition 3.20 and Corollary 3.31](https://www.numdam.org/item/10.1016/j.ansens.2007.05.001.pdf), show that the corresponding open substack of perfect complexes is strongly of finite presentation. Corollary 3.32 gives its equivalent formulation using finitely many ample line-bundle twists. Their Corollary 3.22 supplies the algebraic space of simple objects after removing scalar automorphisms.

We have proved:

**Proposition 3.** Indecomposable objects of \(\sigma\)-mass at most \(M\) form a bounded family after integral shifts. In particular, the normalized simple objects with no negative self-Ext lie in one finite-type open part \(\mathcal M_M\) of the algebraic space of simple perfect complexes.

No semistability assumption on these objects is used. The Harder–Narasimhan factors are used only to bound their phase width and then their generator Ext groups.

## Proof of partner finiteness

For each partner satisfying (2), choose one witnessing \(F\) and \(y\), and shift \(F\) so that \(F(\mathcal O_y)\) has the normalization (7). The chosen point image then belongs to \(\mathcal M_M\).

The entire family \(F(\mathcal O_{y'})\), \(y'\in Y\), defines an open copy of \(Y\) in the algebraic space of simple perfect complexes. To see this, on \(D^b(Y)\) the skyscraper sheaves form the open classical substack \(Y\times B\mathbf G_m\): near a length-one sheaf, openness of fiberwise Tor-amplitude and flatness preserves the Hilbert polynomial one. The Fourier–Mukai equivalence transports this open substack to the perfect-complex moduli of \(X\). Removing the scalar automorphisms gives the open copy of \(Y\).

Its intersection with \(\mathcal M_M\) is a nonempty open subspace. Importantly, other point images in this intersection need not still satisfy the original mass bound; the finite-type open was chosen from the generator Ext bounds and contains the selected point.

If the open copies from two partners \(Y_1,Y_2\) intersect, some object is simultaneously a shifted point image from both. The composed equivalence between \(Y_1\) and \(Y_2\) then sends a skyscraper to a shifted skyscraper. The [one-point recognition lemma](general-geometric-partner-selection.md#recognition-of-a-point-object) makes \(Y_1\) and \(Y_2\) birational.

Thus representatives of pairwise distinct birational classes determine pairwise disjoint nonempty open subsets of \(\mathcal M_M\). A finite-type algebraic space has only finitely many irreducible components, so it has only finitely many pairwise disjoint nonempty open subsets. This proves Theorem 1.

This argument does not assume that the simple-object moduli space is separated. That is why its unconditional conclusion is finiteness of birational classes rather than finiteness of all isomorphism classes.

For strict Calabi–Yau threefolds, derived equivalence preserves \(h^{1,1}\): the dimension of \(\mathrm{HH}_0\) is \(2+2h^{1,1}\). Hence if \(\rho(X)=1\), every partner also has Picard rank one. Two such smooth minimal threefolds cannot differ by a nontrivial projective flop, so birational partners are isomorphic. This proves the stated rank-one conclusion.

## A height on actual partner geometry

The theorem can be packaged without choosing a presentation in advance. For a birational class \(\mathfrak b\) represented by a smooth projective Fourier–Mukai partner of \(X\), set

\[
h_\sigma(\mathfrak b)=
\inf\left\{
m_\sigma(F(\mathcal O_y)):
Y\in\mathfrak b,\quad
F:D^b(Y)\xrightarrow{\sim}D^b(X),\quad
y\in Y
\right\}.
\tag{10}
\]

The infimum is attained. Indeed, the support property implies that the mass spectrum is locally finite. For objects of mass at most \(M\), every Harder–Narasimhan factor has numerical class in the finite set

\[
\{v\in K_{\mathrm{num}}(X):\|v\|\le M/c\},
\]

and there are at most \(\lfloor M/c\rfloor\) factors. Their masses are absolute values of central charges of those finitely many classes. Only finitely many sums can occur below \(M\).

Consequently

\[
\boxed{\quad
\#\{\mathfrak b:h_\sigma(\mathfrak b)\le M\}<\infty
\quad\text{for every }M.
\quad}
\tag{11}
\]

The height already minimizes over all autoequivalences implicit in the choice of \(F\), so unbounded complexity of an arbitrarily chosen spherical-twist presentation is not the quantity being measured.

Every model birational to \(X\) belongs to the same class in (10), and generic points under flop equivalences give

\[
h_\sigma([X]_{\mathrm{bir}})
\le m_\sigma(\mathcal O_x)
\]

for any suitable generic point \(x\). Thus this height is designed to control genuinely nonbirational partners; it cannot by itself distinguish infinitely many models inside one birational orbit.

An infinite sequence of pairwise nonbirational Fourier–Mukai partners must have unbounded \(h_\sigma\). In Picard rank one, this applies to every infinite sequence of pairwise nonisomorphic partners. Combining with [the fixed-partner finite-fiber theorem](general-counterexample-construction.md), such a rank-one sequence would also contain infinitely many deformation classes.

## Relation to the ample-tensor selector

The preceding [geometric selection theorem](general-geometric-partner-selection.md) recognizes the original birational class whenever a transported ample tensor has a point-to-point image. The present theorem applies beyond that branch: it allows arbitrary unstable complexes of any support and bounds the number of nonbirational geometries visible at a given mass.

The two statements address different tasks. The ample-tensor test can identify a birational class without bounding object complexity. The bounded-mass theorem controls how many different birational classes can occur after optimizing over equivalences.

The new stability papers also provide proper moduli for stable objects, but no common stable chamber is required in this argument. In particular, no claim that all partner chambers lie in one canonical component, or in one compact subset of a stability manifold, has been used.

## Remaining global step

No upper bound on \(h_\sigma\) across all partner birational classes has been proved. Equation (11) is an actual finiteness theorem for bounded mass, but it does not make the set of all levels finite.

A global partner bound would require a mechanism selecting an equivalence and at least one target point with uniformly bounded mass, or a different argument controlling the classes with unbounded minimum mass. An infinite construction would have to produce actual smooth projective partners for which this optimized mass diverges; merely choosing increasingly complicated kernels for a fixed partner does not do so.

The original deformation-finiteness problem remains unresolved. The new result provides a uniform positive control for arbitrary point complexes, with exact separation between the nonbirational partner problem and the birational-model problem.
