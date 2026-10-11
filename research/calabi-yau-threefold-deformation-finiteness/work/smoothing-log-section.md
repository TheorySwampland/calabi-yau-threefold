# Generic toric structure and the joint identity

## Status

This note gives a new argument upgrading the established toricity of a general transverse algebraic slice along a zero-charge coordinate line to toroidality of the actual total pair near the generic point of that line. The argument uses a countable field of definition and finite-presentation descent. It then explains why the resulting generic ghost data are coherent and why unequal node orders in the smoothing parameter do not obstruct the logarithmic joint identity.

The argument is recorded for research use and remains to be independently reviewed. It requires an algebraic family of finite type; arbitrary complex analytic families are not covered by the countable-field argument. It does not claim extension of the actual divisorial log structure through every exceptional closed point of a coordinate line. The separate identification of fixed projective node coefficients, isolated in [smoothing-zero-affine.md](smoothing-zero-affine.md), is supplied by the subsequent [marked node-parameter calculation](smoothing-node-parameter.md).

## Generic upgrade

Let \(f:\mathcal X\to\Delta\) be the algebraic smoothing under consideration, with reduced central divisor \(D\), and let \(C\subset D\) be a coordinate line. Suppose a general transverse hyperplane slice at a general point of \(C\) is, as a marked germ over the smoothing parameter \(t\), a full-boundary toric monomial germ.

Then \((\mathcal X,D)\) is toroidal on a neighbourhood of a nonempty Zariski open subset of \(C\). More precisely, after an étale base change along a suitable pencil coordinate, the pair has a common étale neighbourhood with the product of an affine toric pair and an open curve. The parameter \(t\) is the distinguished toric monomial.

Choose a general pencil of hyperplanes and write its local parameter as \(w=L_1/L_0\). Its restriction to the coordinate line has degree one. After restricting to an open subset, \(C\) is therefore a section of the morphism \(\mathcal X\to\mathbf A^1_w\). Choose the pencil so that its general members belong to the already established good transverse-slice locus.

All the algebraic data involved use finitely many complex coefficients. They descend to a countable subfield \(k_0\subset\mathbf C\). Include the coefficients of the pencil, the central components and their markings, and the parameter \(t\) in this field. Put \(K=k_0(w)\).

Choose \(c\in\mathbf C\) transcendental over \(k_0\) and belonging to the good set of pencil parameters. The embedding

\[
K\hookrightarrow\mathbf C,\qquad w\longmapsto c,
\]

identifies the complex slice \(\mathcal X_c\) with the base change of the generic pencil fiber \(\mathcal X_K\). The intersection point with \(C\) is the base change of its distinguished \(K\)-rational point. Thus the known toric formal germ of the slice is a toric formal germ of this generic fiber after extension of its ground field.

The established marked version of Artin approximation now gives a common étale neighbourhood

\[
\mathcal X_K\times_K\mathbf C
\longleftarrow V_{\mathbf C}
\longrightarrow Z_{\mathbf C},
\]

at the distinguished points, where \(Z\) is the affine toric model. Both arrows preserve \(t\) and the marked boundary components. The toric variety and its distinguished character are defined by integral monoid data. The ordinary common-neighbourhood statement is [Artin, Corollary 2.6](https://www.numdam.org/article/PMIHES_1969__36__23_0.pdf); preservation of the finitely many marked ideals is imposed by adjoining equations expressing both ideal inclusions to the approximation problem.

The important point is that this common étale neighbourhood is finite-presentation data. Spread its equations, its two maps, its marked point, the equations identifying the boundary ideals, and the equality of the two functions \(t\) over a finitely generated \(K\)-subalgebra \(A\subset\mathbf C\). After enlarging \(A\), the maps are étale and all these identities hold over \(A\). Such descent of finitely presented schemes, morphisms and equalities is [Stacks, Lemma 32.10.1](https://stacks.math.columbia.edu/tag/01ZM); étaleness can equivalently be retained in standard étale presentations.

Choose a closed point of the nonempty scheme \(\operatorname{Spec}A\). Its residue field \(L\) is finite over \(K\). Specializing the entire marked diagram at that point produces a common étale neighbourhood over \(L\). This step specializes finite algebraic data, not an infinite collection of formal coefficients.

Normalize an open part of the \(w\)-line in \(L\). Because the characteristic is zero, its finite map to the \(w\)-line becomes étale after deleting finitely many points. Spread the common neighbourhood and its marked maps over this curve and shrink the curve once more. The two maps are then étale near the spread distinguished section, one to the actual family after this étale base change, the other to the constant toric model times the curve. Their images contain a nonempty open subset of the lifted coordinate line. This proves the claimed toroidality near the generic point of \(C\).

The use of a general pencil is essential to the formulation: an arbitrary preselected pencil is not asserted to meet the good transverse-slice locus. Enlarging \(k_0\) to contain a suitable pencil occurs before choosing the transcendental value \(c\).

## Canonical ghost data

On the toroidal open part of the actual family, consider its divisorial log structure

\[
M_{\mathcal X}
=\mathcal O_{\mathcal X}\cap j_*\mathcal O_{\mathcal X\setminus D}^{\times}.
\]

It is intrinsic to the pair. In each toric chart it is the usual monomial log structure, and the global function \(t\) gives a distinguished section. Consequently the characteristic monoids and their generization maps obtained in different toric charts agree: they are stalks and maps of this one sheaf.

There is no residual ghost monodromy from choosing étale charts. The incident components of \(D\) are globally labelled and are smooth coordinate \(\mathbf P^3\)'s. On a toric chart, the sharp characteristic monoid injects by its vanishing orders into

\[
\mathbf N^{\{\text{incident boundary components}\}}.
\]

An automorphism of that monoid preserving each boundary component fixes every vanishing-order coordinate and is therefore the identity. Equivalently, the toroidal pair has no boundary self-intersection. Its characteristic data can be read in the Zariski topology.

Restrict the characteristic monoids and their maps to the finite poset of generic central strata whose generic models are toric, omitting the coordinate vertices. For each incident pair of strata the map is the canonical toric face quotient. The maps satisfy the cocycle relation because they come from the actual divisorial log sheaf. Extending this diagram constantly over each coordinate stratum supplies the coherent generic ghost data. This does not assert that the actual divisorial log sheaf has that constant characteristic at every exceptional closed point.

The distinguished element represented by \(t\) has order one on every central component. Thus, in each characteristic monoid \(P\),

\[
P\setminus(t+P)
=\bigcup_{F<P}F.
\]

The quotient by \(t\) gives the complete relative fan; at the generic point of a coordinate line this is the established smooth complete two-dimensional fan. At a generic double plane, the monoid is that of

\[
uv=t^{m_D}.
\]

Different double planes may have different positive integers \(m_D\). Their monoids and their common distinguished section still have canonical generization maps. No equality among the integers \(m_D\) is used.

## Joint identity

These data give the input for the generic logarithmic construction of [Corti–Ruddat, *How to Make Log Structures*](https://arxiv.org/pdf/2312.13867), Definition 2.12. Its marked central formal frames can be taken over the original residue fields: the central fiber is already the split coordinate Stanley–Reisner scheme, and a smooth fan with the given cycle has that same toric-face ring. Thus this central-frame assertion does not require descent of a chosen toric coordinate system on the total family. The required Cartier condition in Definition 2.16 holds here by the coordinate geometry of the central fiber. On a normalization component, prescribed boundary combinations are Cartier because the component is smooth. For a ray in a two-dimensional relative fan, the corresponding divisor on the union of its two incident normalization components is cut out by the shared coordinate; this also gives a Cartier divisor. The zero cone contributes only the zero divisor. No vertex case remains after the coordinate vertices are removed.

Near each relevant generic stratum, the actual divisorial log structure supplies the compatible log structure. Corollary 3.7 constructs the canonical joint isomorphism of the slab bundles; Definition 3.9 and Theorem 4.3 impose its multiplicative identity on the actual slab sections. Crucially, the identity is imposed at the generic point of the joint, as explicitly noted in Remark 3.11(2).

Accordingly, one does not need an actual toric model at either endpoint of the complete coordinate line to obtain the rational joint identity. Exceptional closed points may be omitted while deriving it. If the separate projective-coefficient identification makes the edge coefficients rational monomials \(q_i(w)=c_iw^{b_i}\), valuation at an endpoint can then be taken in this identity of rational functions. The resulting balancing identity is the shear cancellation proved in [smoothing-zero-affine.md](smoothing-zero-affine.md).

The new contribution of this note is the upgrade from transverse slices to the actual generic total pair, and hence a source of coherent ghost data. Combining it with the independent [projective-coefficient identification](smoothing-node-parameter.md) gives the joint compatibility needed for the affine argument.
