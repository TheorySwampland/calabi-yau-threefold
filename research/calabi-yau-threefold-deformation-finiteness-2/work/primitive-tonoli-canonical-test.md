# A primitive Tonoli cone without a canonical cap

Author: Lacia. Date: 2026-10-28. Status: an actual geometric existence argument with exact finite-field minor certificates and a characteristic-zero lifting argument; the new deductions await independent review.

## Result

There is a smooth strict projective Calabi–Yau threefold \(X\subset\mathbf P^6\), with \(H=\mathcal O_X(1)\), for which

\[
H^3=17,\qquad c_2(X)H=50,\qquad
(h^{1,1}(X),h^{2,1}(X))=(1,23),
\tag{1}
\]

and the full section ring

\[
R=\bigoplus_{j\geq0}H^0(X,jH)
\]

satisfies

\[
(T^1_R)_k=0\qquad(k<0).
\tag{2}
\]

The class of \(H\) generates \(\operatorname{Pic}(X)/\operatorname{tors}\). Every actual strictly negative-weight graded deformation of this full ring is trivial. Consequently \(X\) has no canonical Gorenstein Fano fourfold cap in which it is an ample anticanonical Cartier divisor with normal bundle \(H\), or any positive tensor power of \(H\). This excludes the canonical cap, not only a smooth cap.

The construction lies in the actual \(k=9\) Tonoli family. It does not consist merely of a candidate Hilbert series or an abstract graded algebra. The numerical finite-field member used below is not asserted to be smooth. Its role is to exhibit a nonempty rank open; the primary geometric construction supplies a nonempty smooth open in the same irreducible characteristic-zero family.

Simple connectivity and the absence of torsion in \(\operatorname{Pic}(X)\) are not established here. In particular, (1) is a Picard-number-one statement, not the assertion \(\operatorname{Pic}(X)=\mathbf Z[H]\). The obstruction concerns this actual polarized fiber. It does not show that its exact deformation class contains no other representative with a canonical cap.

## Primary geometric family

Use Kapustka–Kapustka, [*Tonoli's Calabi–Yau threefolds revisited*, arXiv:1310.0774v5](https://arxiv.org/pdf/1310.0774v5), 29 May 2015, with the following exact inputs.

* The introduction and Theorem 1.1, printed p. 2, identify the \(k=9\) family with general sixteen-dimensional spaces \(L\subset\mathbf C^3\otimes\mathbf C^7\) containing the graph of a second Veronese embedding \(\mathbf P^2\to\mathbf P^6\). They identify a nonempty open producing smooth degree-seventeen Calabi–Yau threefolds.
* Example 3.6, printed p. 7, states that the corresponding general bundle \(E\) has \(h^0(\Lambda^2E(1))=9\).
* The discussion preceding Lemma 5.11 and its proof, printed p. 14, give irreducibility of the graph family and explain that the spaces containing one fixed graph form \(\operatorname{Gr}(6,11)\).
* Lemma 3.3, printed p. 6, gives the exact Pfaffian normal-sheaf resolution used below.

Fix the graph

\[
(u,v,w)\otimes(u^2,uv,uw,v^2,vw,w^2,0).
\tag{3}
\]

Its ten coefficient vectors span a ten-dimensional subspace \(L_0\subset\mathbf C^3\otimes\mathbf C^7\). Adjoin six variable columns to obtain a matrix of linear forms

\[
M:\mathcal O_{\mathbf P^6}^{16}\longrightarrow
\mathcal O_{\mathbf P^6}(1)^3,
\qquad E=\ker M.
\tag{4}
\]

The open locus where the sixteen coefficient columns are independent is a frame cover, with translation along \(L_0\), of \(\operatorname{Gr}(6,11)\). It is irreducible. Fixing (3) does not remove the source's nonempty smooth locus: changes of coordinates in \(\mathbf C^7\) act transitively on the second Veronese embeddings appearing there.

On the open locus where (4) is surjective, \(E\) has rank thirteen and first Chern class \(-3H\). A section

\[
\sigma\in H^0(\mathbf P^6,\Lambda^2E(1))
\]

is represented by a skew-symmetric sixteen-by-sixteen matrix of linear forms satisfying \(M\sigma=0\). Its Pfaffian degeneracy locus \(X\) has codimension three on the source's nonempty smooth open. Here the Pfaffian parameters are \(r=6,t=1,s=c_1(E)+rt=3\), and the ideal resolution is

\[
0\longrightarrow\mathcal O(-7)
\longrightarrow E^*(-4)
\longrightarrow E(-3)
\longrightarrow\mathcal I_X
\longrightarrow0.
\tag{5}
\]

The canonical-bundle formula in the source gives \(K_X=0\). The line-bundle resolutions of \(E\) and \(E^*\), together with (5), give

\[
h^0(\mathcal O_X)=h^3(\mathcal O_X)=1,\qquad
h^1(\mathcal O_X)=h^2(\mathcal O_X)=0,\qquad h^0(X,H)=7.
\tag{6}
\]

In particular the embedding is linearly normal. More explicitly, the class of \(\mathcal O_X\) in \(K(\mathbf P^6)\) is

\[
[\mathcal O]+3[\mathcal O(-2)]-16[\mathcal O(-3)]
+16[\mathcal O(-4)]-3[\mathcal O(-5)]-[\mathcal O(-7)].
\]

Its Hilbert polynomial is

\[
\chi(X,jH)=\frac{17j^3+25j}{6}.
\tag{7}
\]

This also gives the first two numerical assertions in (1). It gives \(h^0(X,2H)=31\), whereas \(\dim\operatorname{Sym}^2H^0(X,H)=28\). The full section ring is therefore essential: the ring of the given projective embedding is not the full section ring.

## Exact algebraic certificate

The durable [certificate directory](primitive-tonoli-certificate/) contains the integer input tensor, the chosen section modulo \(p=32003\), all pivot indices and the specified nonzero minors. The input consists of the ten exact graph columns (3) and six integer columns with entries from \(-5\) to \(5\), generated by the recorded seed \(20261028\).

Write \(S=\mathbf C[x_0,\ldots,x_6]\), and use the following linear operators.

\[
\begin{aligned}
K_M:\ &\operatorname{Skew}_{16}(S_1)
       \longrightarrow\operatorname{Mat}_{3,16}(S_2),
       &&B\longmapsto MB,\\
L_{-1}:\ &\operatorname{Mat}_{3,16}(\mathbf C)
       \oplus\operatorname{Skew}_{16}(\mathbf C)
       \longrightarrow\operatorname{Mat}_{3,16}(S_1),
       &&(N,B)\longmapsto N\sigma+MB,\\
L_0:\ &\operatorname{Mat}_{3,16}(S_1)
       \oplus\operatorname{Skew}_{16}(S_1)
       \longrightarrow\operatorname{Mat}_{3,16}(S_2),
       &&(N,B)\longmapsto N\sigma+MB.
\end{aligned}
\tag{8}
\]

The gauge map is

\[
\begin{aligned}
G:\operatorname{Mat}_{16}(\mathbf C)\oplus
\operatorname{Mat}_3(\mathbf C)&\longrightarrow\ker L_0,\\
(A,D)&\longmapsto(-MA+DM,\ A\sigma+\sigma A^{\mathsf t}).
\end{aligned}
\tag{9}
\]

The seven translations are

\[
\left(\partial_{x_i}M,\partial_{x_i}\sigma\right)\in\ker L_{-1},
\qquad 0\leq i\leq6.
\tag{10}
\]

Finally, the exterior-power complex for (4) has a differential

\[
d_M:\operatorname{Mat}_{3,16}(S_2)
\longrightarrow\operatorname{Sym}^2(\mathbf C^3)\otimes S_3.
\tag{11}
\]

It is multiplication by \(M\), followed by symmetrization of the two \(\mathbf C^3\) factors. The identity \(M\sigma=0\) and skew-symmetry give

\[
L_0G=0,\qquad d_ML_0=0,\qquad
L_{-1}(\partial M,\partial\sigma)=0.
\tag{12}
\]

These are polynomial identities, independent of the finite-field calculation. The [minor certificate](primitive-tonoli-certificate/exact-minor-certificate.json) gives:

| Matrix | Shape | Certified rank | Nonzero minor modulo \(32003\) |
| --- | --- | ---: | ---: |
| Coefficient tensor of \(M\) | \(21\times16\) | \(16\) | \(13622\) |
| \(S_1^{16}\to S_2^3\) induced by \(M\) | \(84\times112\) | \(84\) | \(6661\) |
| \(K_M\) | \(1344\times840\) | \(831\) | \(24746\) |
| \(L_{-1}\) | \(336\times168\) | \(161\) | \(12049\) |
| Translation map (10) | \(168\times7\) | \(7\) | \(5\) |
| \(L_0\) | \(1344\times1176\) | \(840\) | \(19863\) |
| Gauge map \(G\) | \(1176\times265\) | \(265\) | \(12813\) |
| \(d_M\) | \(504\times1344\) | \(504\) | \(16282\) |

The second row implies that the graded cokernel of the linear matrix \(M\) vanishes in every degree at least two. Its sheafification is zero, so \(E\) in (4) is locally free. The translation row and (12) bound \(\operatorname{rank}L_{-1}\leq161\); the displayed minor gives equality. Likewise \(d_ML_0=0\) and the rank \(504\) bound \(\operatorname{rank}L_0\leq1344-504=840\); its displayed minor gives equality.

No floating-point rank decision enters the certificate. The computation uses integer arrays with reduction modulo \(32003\), row elimination and determinants of the recorded square submatrices. The scripts and data are:

* [negative_kernel.py](primitive-tonoli-certificate/negative_kernel.py) and [negative-kernel-certificate.json](primitive-tonoli-certificate/negative-kernel-certificate.json);
* [untwisted_kernel.py](primitive-tonoli-certificate/untwisted_kernel.py) and [untwisted-kernel-certificate.json](primitive-tonoli-certificate/untwisted-kernel-certificate.json);
* [minor_certificate.py](primitive-tonoli-certificate/minor_certificate.py) and [exact-minor-certificate.json](primitive-tonoli-certificate/exact-minor-certificate.json).

From that directory the computation is reproduced, in order, by:

~~~sh
uv run --with numpy python negative_kernel.py
uv run --with numpy python untwisted_kernel.py
uv run --with numpy python minor_certificate.py
~~~

## Characteristic-zero realization

Let \(T\) be the irreducible open parameter space of six additional columns used above, defined over \(\mathbf Z\). Theorem 1.1 and Example 3.6 of the primary source give generic kernel dimension nine for \(K_M\) over characteristic zero. Consequently every \(832\)-minor of the universal integer matrix \(K_M\) vanishes identically. Indeed, it vanishes on a dense characteristic-zero open of the affine parameter space, so its integer polynomial is zero.

Let \(I,J\) be the recorded row and column indices of the nonzero \(831\)-minor, and \(F\) the nine complementary column indices. At the recorded integer \(M\), put

\[
\sigma_F=(1,2,\ldots,9)^{\mathsf t},\qquad
\sigma_J=-K_M[I,J]^{-1}K_M[I,F]\sigma_F.
\tag{13}
\]

This is an actual rational section. The inverse denominator is prime to \(32003\), so (13) reduces to the recorded section modulo that prime. The vanishing \(832\)-minors ensure that all rows of \(K_M\sigma=0\) hold, not only the selected rows.

The remaining displayed minors therefore survive at this rational lift. They define a nonempty characteristic-zero open in the total space of the rank-nine kernel bundle over the locus where the \(831\)-minor is invertible. This total space is irreducible. The primary construction's nonempty smooth Calabi–Yau open intersects it and then intersects this rank open.

Choose a complex point in that intersection. It gives an actual smooth \(X\) satisfying every rank condition in the table. This argument uses the existence of the source's smooth open; it does not infer smoothness of the particular rational lift (13) or its finite-field reduction.

## Normal cohomology

Apply the primary source's Lemma 3.3 to this smooth Pfaffian threefold. If \(\mathcal N\) denotes the normal bundle, viewed as a sheaf on \(\mathbf P^6\), the resolution is

\[
0\longrightarrow E^*(-4)
\longrightarrow E(-3)\oplus\operatorname{Sym}^2E^*(-1)
\longrightarrow\operatorname{End}E
\longrightarrow\Lambda^2E(1)
\longrightarrow\mathcal N
\longrightarrow0.
\tag{14}
\]

The first two nonzero terms are acyclic, as are their twists by \(\mathcal O(-1)\). For example, the symmetric-power term has the resolution

\[
0\longrightarrow\mathcal O(-3)^3
\longrightarrow\mathcal O(-2)^{48}
\longrightarrow\mathcal O(-1)^{136}
\longrightarrow\operatorname{Sym}^2E^*(-1)
\longrightarrow0.
\tag{15}
\]

The derived global sections of the last two bundle terms in (14) are computed by

\[
R\Gamma(\operatorname{End}E)
=\left[\mathbf C^{265}\longrightarrow\mathbf C^{336}\right],
\tag{16}
\]

in degrees zero and one, and

\[
R\Gamma(\Lambda^2E(1))
=\left[\mathbf C^{840}\longrightarrow
\mathbf C^{1344}\longrightarrow\mathbf C^{504}\right],
\tag{17}
\]

in degrees zero, one and two. To see (16), represent \(E\) by
\(\left[\mathcal O^{16}\to\mathcal O(1)^3\right]\).
Its endomorphism complex is
\(\left[\mathcal O(-1)^{48}\to\mathcal O^{265}\to\mathcal O(1)^{48}\right]\);
the first term has no cohomology. The exterior-power resolution of (4) gives (17).

The map between these two complexes is the infinitesimal action on \(\sigma\). Its mapping cone in degree zero is exactly the pair complex (8)–(9): differentiating \(M\sigma=0\) gives \(N\sigma+MB=0\), and changing the two bases gives (9). Thus (14) yields

\[
H^0(\mathcal N)=\ker L_0/\operatorname{im}G.
\tag{18}
\]

This identifies the computed quotient with the full embedded normal tangent space, rather than merely the tangent space of a chosen construction format. The ranks give

\[
h^0(\mathcal N)=1176-840-265=71.
\tag{19}
\]

After twisting (14) by \(-1\), the endomorphism complex has only \(\mathbf C^{48}\) in cohomological degree one, while the exterior-power complex starts with \(\mathbf C^{120}\). The same mapping-cone argument gives

\[
H^0(\mathcal N(-1))=\ker L_{-1}.
\tag{20}
\]

There is no degree-minus-one gauge term. Consequently \(h^0(\mathcal N(-1))=7\), and these seven sections are exactly the translations (10).

For completeness, the higher negative twists require no further numerical computation. For every \(m\geq2\),

\[
H^0(\Lambda^2E(1-m))=0,\qquad
H^1(\operatorname{End}E(-m))=0.
\tag{21}
\]

The first follows from \(\Lambda^2E(1-m)\subset\mathcal O(1-m)^{120}\). The three-term endomorphism complex proves the second. The discarded left terms of (14), after twisting by \(-m\), still have zero cohomology in the degrees that could contribute to \(H^0(\mathcal N(-m))\): \(E^*(-4-m)\) has no cohomology through degree four, and \(E(-3-m)\oplus\operatorname{Sym}^2E^*(-1-m)\) has none through degree three. Higher top cohomology therefore does not affect this calculation. It follows that

\[
h^0(\mathcal N(-m))=0\qquad(m\geq2).
\tag{22}
\]

## Hodge number and primitivity

Strictness gives \(H^0(T_X)=H^{2,0}(X)=0\). The restricted Euler sequence, (6) and Kodaira vanishing give

\[
h^0(T_{\mathbf P^6}|_X)=48,\qquad
H^1(T_{\mathbf P^6}|_X)=0.
\]

The tangent-normal sequence and (19) therefore give

\[
h^{2,1}(X)=h^1(T_X)=71-48=23.
\tag{23}
\]

There is also a direct Euler-number calculation. The self-intersection formula for \(X\subset\mathbf P^6\) gives

\[
17^2=\int_Xc_3(\mathcal N)
=35\cdot17-7\cdot50-e(X),
\]

so \(e(X)=-44\), as also recorded in the primary source's Corollary 5.17. Hence

\[
2(h^{1,1}-h^{2,1})=-44
\quad\Longrightarrow\quad h^{1,1}(X)=1.
\tag{24}
\]

If \(H=rA\) in the free integral divisor lattice, then \(r^3\) divides \(H^3=17\). Thus \(r=1\). This proves primitivity modulo torsion without discarding any possible torsion subgroup.

## Passage to the full cone

The following argument does not assume projective normality. By (6), Kodaira vanishing and Serre duality,

\[
H^1(X,jH)=H^2(X,jH)=0\qquad(j\in\mathbf Z).
\tag{25}
\]

The full section ring \(R\) is normal and Cohen–Macaulay of dimension four. Its punctured spectrum \(U\) is the smooth \(\mathbf G_m\)-bundle of \(H^{-1}\) with the zero section removed.

Choose a weighted polynomial presentation \(P\twoheadrightarrow R=P/I\). On \(U\), the tangent-normal sequence is

\[
0\longrightarrow T_U
\longrightarrow\operatorname{Der}_{\mathbf C}(P,R)^{\sim}|_U
\longrightarrow\mathcal Hom((I/I^2)^{\sim}|_U,\mathcal O_U)
\longrightarrow0.
\tag{26}
\]

It is exact because \(U\) and the ambient affine space are smooth. Depth four gives \(\Gamma(U,\mathcal O_U)=R\) and \(H^1(U,\mathcal O_U)=0\). A finite presentation of \(I/I^2\) then identifies the global sections of the final term with \(\operatorname{Hom}_R(I/I^2,R)\). Taking global sections of (26) and using the usual presentation of cotangent \(T^1\) gives

\[
T^1_R\simeq H^1(U,T_U).
\tag{27}
\]

This proof computes cotangent cohomology directly; it does not replace it by an unjustified \(\operatorname{Ext}\) group of Kähler differentials. The relation with the two-term presentation of the cotangent complex is [Stacks Project, Tag 08RB](https://stacks.math.columbia.edu/tag/08RB).

For \(\pi:U\to X\), the weight-\(k\) tangent sequence of this line-bundle torsor is

\[
0\longrightarrow\mathcal O_X(kH)
\longrightarrow(\pi_*T_U)_k
\longrightarrow T_X(kH)
\longrightarrow0.
\tag{28}
\]

The morphism \(\pi\) is affine. Equations (25), (27) and (28) yield

\[
(T^1_R)_k\simeq H^1(X,T_X(kH)).
\tag{29}
\]

For \(m\geq1\), the restricted Euler sequence gives
\(H^1(T_{\mathbf P^6}|_X(-m))=0\).
For \(m=1\), its global sections are the seven translations, and (20) says they already exhaust \(H^0(\mathcal N(-1))\). For \(m\geq2\), (22) kills the latter group. The twisted tangent-normal sequence therefore gives

\[
H^1(X,T_X(-mH))=0\qquad(m\geq1),
\]

proving (2) for the full section ring.

## Negative rigidity and canonical nonextension

Vanishing (2) excludes higher-order negative deformations as well as first-order directions. Let \(A\) be a finitely generated connected positively graded base, and let \(\mathscr R\) be a flat nonnegatively graded \(A\)-algebra with marked central fiber \(R\). Induct over \(A/A_+^n\). At each square-zero step, the difference from the product deformation lies in

\[
\bigl(T^1_R\otimes(A_+^n/A_+^{n+1})\bigr)_0.
\]

Every base weight is positive, so (2) makes this group zero. Compatible graded product identifications exist to every order. They are actual algebraic identifications: in a fixed degree \(d\), the ideal \(A_+^n\mathscr R\) is zero once \(n>d\). The images of finitely many homogeneous generators, and their inverse images, therefore stabilize. Hence every such family is the product \(R\otimes A\).

The square-zero difference group is the usual cotangent deformation group; see [Stacks Project, Tag 08S5](https://stacks.math.columbia.edu/tag/08S5). In the one-parameter case \(\deg z=w>0\), the successive groups are precisely \((T^1_R)_{-nw}\). Thus this argument does not assume that a proposed extension has a nonzero first-order Kodaira–Spencer class.

The original cone is not klt. Its full-section-ring resolution is the total space of \(H^{-1}\); the zero section has discrepancy \(-1\), since \(K_X=0\). Equivalently, the normal Cohen–Macaulay cone is Gorenstein with canonical shift zero, and that resolution extracts the discrepancy-minus-one divisor.

Suppose that a canonical Gorenstein Fano fourfold \(W\) contained \(X\) as an ample anticanonical Cartier divisor with

\[
\mathcal O_W(X)|_X\simeq H.
\]

Put \(B=R(W,\mathcal O_W(X))\), and let \(z\in B_1\) cut out \(X\). Kawamata–Viehweg vanishing on the canonical Fano fourfold gives the full graded quotient

\[
B/(z)\simeq R.
\tag{30}
\]

The map \(\operatorname{Spec}B\to\mathbf A^1_z\) is an actual strictly negative-weight deformation. Flatness follows from torsion-freeness over \(\mathbf C[z]\), and its fiber at \(z=1\) is \(W\setminus X\), which is canonical and therefore klt. Negative rigidity would identify this fiber with the original non-klt cone, a contradiction.

Thus there is no such canonical cap. This direction also follows from the retained [graded extension theorem](primitive-cone-graded-extension.md), but the direct argument (30) records the full-ring and Cartier hypotheses used here.

The same conclusion holds with normal bundle \(rH\) for any integer \(r\geq1\). Apply (29) to the full ring \(R(X,rH)\): its negative tangent pieces are \(H^1(T_X(-krH))=0\) for all \(k\geq1\). The same rigidity and non-klt-cone argument then applies. This statement does not silently replace an arbitrary torsion twist of \(rH\) by \(rH\).

## Scope

The primary geometric family, the exact minor certificate, the characteristic-zero open-intersection argument and the normal-cohomology calculation together produce the actual example (1)–(2). The \(k=9\) Picard-rank assertion is a new deduction here; the primary source's Remark 5.18 stated it as an expectation, so that remark is not being cited as its proof.

The result disproves universal canonical-cap production for all smooth strict Picard-number-one threefolds with a prescribed polarization primitive modulo torsion. It does not yet address a version restricted to simply connected threefolds, and it does not exclude a capped representative elsewhere in this example's exact deformation class. Those two stronger conclusions require additional arguments.

The topology gap is not removed by the nearby construction literature. Kapustka–Kapustka, [*Bilinkage in codimension 3 and canonical surfaces of degree 18 in \(\mathbf P^5\)*, arXiv:1312.2824v3](https://arxiv.org/pdf/1312.2824v3), Proposition 4.4, allows the bilinked central threefold to be nonnormal; its discussion in §5 does not establish the required degree-seventeen unprojection transition. Kapustka, [*Projections of del Pezzo surfaces and Calabi–Yau threefolds*, arXiv:1010.3895v5](https://arxiv.org/pdf/1010.3895v5), Table 1, gives a transition example with the same numerical invariants, without identifying its deformation class with the present Tonoli family. Neither comparison supplies a simply connectedness proof for this \(X\).

The full cone might have deformations involving weight zero or positive cotangent weights. No conclusion about arbitrary mixed-weight smoothing, contact fillability or all symplectic caps follows from (2). The unrestricted deformation-finiteness problem itself remains unresolved.
