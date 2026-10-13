# Tonoli degree-sixteen negative tangent vanishing

Status: the finite-field calculation proves the negative normal-section count needed for a characteristic-zero vanishing argument. The lifting, semicontinuity, and Picard-rank arguments below are complete, pending review. No smoothness assertion about the finite-field fiber is used.

## Result

There is a nonempty open subset of the smooth complex Tonoli degree-sixteen family on which

\[
h^0\bigl(N_{X/\mathbb P^6}(-1)\bigr)=7,
\qquad H^1(X,T_X(-1))=0.
\]

These members have Hodge numbers \((h^{1,1},h^{2,1})=(1,31)\).

Consequently, the criterion in [the preceding obstruction note](primitive-negative-tangent-extension-obstruction.md) excludes a normal canonical Gorenstein Fano fourfold anticanonical extension with normal bundle \(\mathcal O_X(m)\), for every \(m\geq1\). The simple-connectedness argument is in [the separate geometric note](degree-sixteen-simply-connectedness.md); it is not an output of the finite-field calculation.

## Pfaffian model

Let \(k=\mathbb F_{101}\), \(S=k[x_0,\ldots,x_6]\), and choose the matrix \(\psi\) using Macaulay2 seed \(21016\):

\[
F=\ker\bigl(\mathcal O^{13}\xrightarrow{\psi}\mathcal O(1)^2\bigr),
\qquad \sigma\in H^0(\mathbb P^6,\wedge^2F(1)).
\]

The degree-sixteen format and the existence of smooth complex members are described in [Kapustka–Kapustka, Table 2 and Example 3.1](https://arxiv.org/pdf/1310.0774#page=3). Write \(\Phi\) for the skew \(13\times13\) matrix of linear forms representing \(\sigma\), so \(\psi\Phi=0\), and let \(I\) be the saturation of its size-ten Pfaffian ideal.

The exact [ideal](tonoli-degree-sixteen/ideal.m2), [bundle map](tonoli-degree-sixteen/psi.m2), and calculation scripts are retained in [the computation directory](tonoli-degree-sixteen/). The model has codimension three and degree sixteen. Its minimal ideal generators consist of twenty-two quartics and one quintic. Its first relations consist of forty-eight degree-five and five degree-six relations.

The quadratic minors of \(\psi\) span all twenty-eight quadrics in \(S\), as the [lifting log](tonoli-degree-sixteen/lift.log) records. Thus \(\psi\) is surjective at every point of projective space and \(F\) is a rank-eleven vector bundle with \(c_1(F)=-2\). The codimension-three Pfaffian complex is exact and gives a locally Gorenstein threefold \(X_k\) with

\[
0\longrightarrow\mathcal O(-7)
\longrightarrow F^*(-4)
\longrightarrow F(-3)
\longrightarrow\mathcal I_{X_k}\longrightarrow0,
\qquad \omega_{X_k}\simeq\mathcal O_{X_k}.
\]

The canonical-bundle formula is also displayed as equation (1.1) in the cited paper. In this case its parameters are \(r=5\), \(t=1\), and \(s=c_1(F)+rt=3\). Smoothness of \(X_k\) is unnecessary for the following calculation.

## Full section module

Set

\[
K=\operatorname{Ext}^3_S(S/I,S(-7)).
\]

This module supplies the full sheaf sections, including those missing from the homogeneous coordinate ring. Indeed, graded local duality and projective local cohomology identify

\[
K_d\simeq H^4_{(x_0,\ldots,x_6)}(S/I)_{-d}^{\vee}
\simeq H^3(X_k,\mathcal O_{X_k}(-d))^{\vee}.
\]

Serre duality for the projective Gorenstein threefold, followed by \(\omega_{X_k}\simeq\mathcal O_{X_k}\), identifies this naturally with \(H^0(X_k,\mathcal O_{X_k}(d))\). These identifications respect multiplication by homogeneous polynomials. Thus they identify graded \(S\)-modules, not just individual vector-space dimensions. For the duality ingredients see [Stacks, dualizing modules](https://stacks.math.columbia.edu/tag/0DW3) and [Serre duality for proper Gorenstein schemes](https://stacks.math.columbia.edu/tag/0FY7).

The computed dimensions of \(K_d\), for \(d=0,\ldots,5\), are

\[
(1,7,30,85,188,355).
\]

In particular the degree-three dimension is \(85\), whereas \((S/I)_3\) has dimension \(84\). Replacing \(K\) by \(S/I\) would not compute the required sheaf Hom space. A minimal presentation of \(K\) has one generator of degree zero, two of degree two, and thirteen degree-three relations; both its [unreduced presentation](tonoli-degree-sixteen/canonical-presentation.m2) and [reduced presentation](tonoli-degree-sixteen/canonical-pruned.m2) are saved.

## Finite normal-section matrix

Let \(C_\bullet\to S/I\) be a graded free resolution, with

\[
C_1=S(-4)^{22}\oplus S(-5),\qquad
C_2=S(-5)^{48}\oplus S(-6)^5.
\]

The sheaf presentation of \(\mathcal I_{X_k}\) and the full section-module identification show that

\[
\operatorname{Hom}_{\mathbb P^6}(\mathcal I_{X_k},\mathcal O_{X_k}(t))
\simeq
\ker\bigl[(K\otimes C_1^*)_t
\xrightarrow{\,1\otimes d_2^*\,}
(K\otimes C_2^*)_t\bigr].
\]

This equality follows directly by applying sheaf Hom to the presentation and then taking global sections: only its left-exactness is needed. At \(t=-1\), the domain and target dimensions are respectively

\[
22\cdot85+188=2058,
\qquad48\cdot188+5\cdot355=10799.
\]

Macaulay2 1.26.06 computed rank \(2051\), hence kernel dimension \(7\), over \(\mathbb F_{101}\). See [the exact output](tonoli-degree-sixteen/normal-minus-one.log). No floating-point arithmetic occurs. The successful phase ran within a limit of 180 CPU seconds, with observed resident memory below 1.3 GiB.

## Lift to characteristic zero

Allow the 182 coefficients of \(\psi\) to vary over \(\mathbb Z[1/2]\). The exterior-square sequence gives a complex of spaces of global sections

\[
S_1^{78}\xrightarrow{\ B\ }S_2^{26}
\xrightarrow{\ D\ }S_3^3,
\]

of dimensions \(546,728,252\). Concretely, \(B(\Phi)=\psi\Phi\). For a \(2\times13\) matrix \(Z\) of quadrics, \(D(Z)\) has components

\[
\sum_j\psi_{0j}Z_{0j},\qquad
\sum_j(\psi_{1j}Z_{0j}+\psi_{0j}Z_{1j}),\qquad
\sum_j\psi_{1j}Z_{1j}.
\]

Skew-symmetry gives the polynomial identity \(DB=0\). At the chosen finite-field point, the exact ranks are

\[
\operatorname{rank}B=476,\qquad
\operatorname{rank}D=252.
\]

Invert minors witnessing these ranks and the spanning property of the quadratic minors of \(\psi\). On the resulting open neighborhood, \(D\) is surjective, its kernel has rank \(476\), and \(B\) surjects onto that kernel. Thus \(\ker B\) is a rank-seventy vector bundle, compatible with every base change. Its total space is an integral parameter space over an open subset of affine 182-space over \(\mathbb Z[1/2]\), and contains the calculated point \((\psi,\Phi)\). In particular the point is on a component dominating characteristic zero; a local trivialization also explicitly lifts its section coordinates over \(\mathbb Z_{(101)}\).

Restrict this total space to the open neighborhood where the Pfaffian locus has codimension three. The relative Pfaffian complex remains a resolution on every fiber. Its terms are vector bundles on relative projective space, so the relative fiberwise exactness criterion makes \(\mathcal O_{\mathcal X}\), and hence \(\mathcal I_{\mathcal X}\), flat over the parameter base. The characteristic-zero generic member is smooth by the known smoothness of general members of the Tonoli format.

For semicontinuity, use the perfect complex

\[
Rp_*R\mathcal Hom_{\mathbb P^6_B}
(\mathcal I_{\mathcal X},\mathcal O_{\mathcal X}(t)),
\]

where \(p:\mathbb P^6_B\to B\). The relative Pfaffian resolution gives a finite vector-bundle resolution of the first argument. Flatness of both arguments gives the correct derived restriction to every fiber. Properness gives a perfect complex on the base whose degree-zero fiber cohomology is the Hom space computed above. Consequently its dimension is upper semicontinuous. This argument does not assume that the relative normal sheaf is flat. Relevant precise forms are [Stacks, Lemma 36.28.3](https://stacks.math.columbia.edu/tag/08IF) and [Lemma 36.31.1](https://stacks.math.columbia.edu/tag/0BDI).

It follows that smooth complex members in a nonempty open subset have \(h^0(N_X(-1))\leq7\). For these strict Calabi–Yau threefolds, the Euler and normal sequences give

\[
h^0(N_X(-1))=7+h^1(T_X(-1)).
\]

Hence equality holds and \(H^1(T_X(-1))=0\), proving the stated result.

## Picard rank

The untwisted normal-section dimension can be computed algebraically. [Kapustka–Kapustka, Lemma 3.3, equation (3.1), p. 6](https://arxiv.org/pdf/1310.0774#page=6), gives a resolution of the normal sheaf of a smooth Pfaffian variety, viewed as a sheaf on the ambient projective space. With our rank-eleven bundle, \(s=3\), and \(t=1\), that resolution is

\[
0\longrightarrow F^*(-4)
\longrightarrow F(-3)\oplus\operatorname{Sym}^2F^*(-1)
\longrightarrow F\otimes F^*
\longrightarrow\wedge^2F(1)
\longrightarrow N_{X/\mathbb P^6}\longrightarrow0.
\]

Here the last sheaf is supported on \(X\); the preceding terms are vector bundles on \(\mathbb P^6\). This is exactly the normal sheaf appearing in the tangent-normal sequence, not an abstract deformation sheaf of the Pfaffian parameters.

The first two nonzero terms are acyclic. For \(F^*(-4)\) and \(F(-3)\), use the twisted dual and original Steiner sequences, whose line-bundle terms are respectively \(\mathcal O(-5)^2,\mathcal O(-4)^{13}\) and \(\mathcal O(-3)^{13},\mathcal O(-2)^2\). For the symmetric-square term, the exact complex is

\[
0\longrightarrow\mathcal O(-3)
\longrightarrow\mathcal O(-2)^{26}
\longrightarrow\mathcal O(-1)^{91}
\longrightarrow\operatorname{Sym}^2F^*(-1)\longrightarrow0.
\]

Every line bundle displayed here has zero cohomology in all degrees on \(\mathbb P^6\).

The ranks of \(B\) and \(D\), valid on the open parameter neighborhood established above, also show

\[
h^0(\wedge^2F(1))=70,
\qquad H^i(\wedge^2F(1))=0\quad(i>0).
\]

Indeed, the exterior-square sequence resolves this bundle by \(\mathcal O(1)^{78}\), \(\mathcal O(2)^{26}\), and \(\mathcal O(3)^3\), and its global-section complex is exact at its last two terms.

Finally tensor the original Steiner sequence by \(F^*\):

\[
0\longrightarrow\operatorname{End}F
\longrightarrow(F^*)^{13}
\longrightarrow(F^*(1))^2\longrightarrow0.
\]

The dual Steiner sequences give \(h^0(F^*)=13\), \(h^0(F^*(1))=13\cdot7-2=89\), and no higher cohomology for these two bundles. Thus

\[
h^0(\operatorname{End}F)-h^1(\operatorname{End}F)
=13^2-2\cdot89=-9,
\qquad H^i(\operatorname{End}F)=0\quad(i\geq2).
\]

Splitting the normal resolution into short exact sequences now gives

\[
h^0(N_{X/\mathbb P^6})
=70-h^0(\operatorname{End}F)+h^1(\operatorname{End}F)
=79.
\]

No simplicity assertion about \(F\), parameter-space dimension count, or local-completeness theorem is required for this equality.

For a smooth strict Calabi–Yau member, the Euler sequence gives \(h^0(T_{\mathbb P^6}|_X)=48\) and \(H^1(T_{\mathbb P^6}|_X)=0\). Also \(H^0(T_X)=0\). The tangent-normal sequence therefore yields

\[
h^{2,1}(X)=79-48=31.
\]

The degree is sixteen and the embedding has seven sections, so Riemann–Roch gives

\[
7=\frac{16}{6}+\frac{c_2(X)H}{12},
\qquad c_2(X)H=52.
\]

For the codimension-three embedding, the tangent-normal sequence gives

\[
\int_Xc_3(N_X)=35H^3-7c_2(X)H-\int_Xc_3(X).
\]

The self-intersection formula identifies its left side with \(\deg(X)^2=256\). Thus

\[
e(X)=35\cdot16-7\cdot52-256=-60,
\qquad h^{2,1}(X)=h^{1,1}(X)+30.
\]

It follows that \(h^{1,1}(X)=1\). This Picard-rank conclusion applies on the same nonempty open complex family as the negative tangent vanishing.

## Computation boundary

The calculation establishes existence and an open-family statement over \(\mathbb C\); it does not provide a small explicit list of rational coefficients for a smooth characteristic-zero member. The special fiber need not be smooth. Its fundamental group is not computed. The degree-zero normal-section calculation was stopped at its bounds of 180 CPU seconds and then 300 CPU seconds, before its finite matrix was finished; no numerical value of \(h^0(N_X)\) from that calculation is claimed. The Picard-rank proof above uses the normal-sheaf resolution and bundle cohomology instead. Failed attempts using the full normal module and repeated scalar coefficient extraction are likewise not used; the negative-twist matrix and lifting checks above completed exactly.
