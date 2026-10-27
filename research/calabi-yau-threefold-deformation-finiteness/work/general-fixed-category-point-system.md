# Geometric point systems in a fixed Calabi–Yau category

Date: 2026-10-27. Status: an unrestricted rigidity and descent reduction for actual Fourier–Mukai partners, together with a birational contraction forced by the common-point alternative for nodal curve ideals. The supporting deductions await independent mathematical review. No unrestricted fixed-source partner finiteness theorem, upper incidence bound, or bounded collection of categorical seeds is proved.

## The unrestricted reduction

Fix a smooth connected projective strict Calabi–Yau threefold \(X/\mathbf C\). An equipped geometric point system means a smooth projective partner \(Y\) and an actual perfect kernel

\[
P\in\operatorname{Perf}(X\times Y),\qquad
\Phi_P:D^b(Y)\xrightarrow{\sim}D^b(X).
\tag{1}
\]

Its point objects are \(P_y=\Phi_P(\mathcal O_y)\). The kernel, its inverse, and their convolution identities are part of the data. An arbitrary collection of objects satisfying some pointlike numerical conditions is not assumed to reconstruct (1).

The [fixed-source rigidity theorem](general-point-system-boundary-defect.md#the-statement-for-a-fixed-source) gives the following conclusions, with no sheaf, support, rank, or stability hypothesis on \(P\).

**Family statement.** If \(S\) is a connected scheme of finite type over \(\mathbf C\), and \((\mathcal Y/S,P_S)\) gives an actual relative equivalence to the constant source \(X\times S\), then

\[
\mathcal Y\simeq Y_0\times S,
\qquad
P_S\simeq P_0\boxtimes L
\tag{2}
\]

for a complex equipped partner \((Y_0,P_0)\) and a line bundle \(L\) on \(S\).

**Field statement.** For every field extension \(K/\mathbf C\), every actual smooth projective partner \((Y_K,P_K)\) of \(X_K\) is the base change of a complex equipped partner, after a \(K\)-isomorphism of the target:

\[
Y_K\simeq(Y_0)_K,
\qquad P_K\simeq(P_0)_K.
\tag{3}
\]

No extension of \(K\) is required. In particular, passage from \(\mathbf C\) to a larger field introduces no new ordinary isomorphism classes of actual untwisted partners.

These statements distinguish fixed-category finiteness from a good-reduction problem. Every already geometric point system over the fraction field of a DVR containing \(\mathbf C\) has a constant smooth projective extension over that DVR. There is no essential valuative boundary to remove in this fixed-source situation.

## Why the actual kernel removes gluing

The geometric input is [Stacks Project, Lemma 57.16.5](https://stacks.math.columbia.edu/tag/0G0S): an actual relative equivalence to a fixed smooth proper variety makes the target family Zariski locally a product.

Once the target is locally fixed, convolution with an inverse kernel identifies

\[
\operatorname{Ext}^i(P_0,P_0)=HH^i(X).
\tag{4}
\]

Strictness gives

\[
HH^1(X)=H^1(X,\mathcal O_X)\oplus H^0(X,T_X)=0,
\quad HH^0(X)=\mathbf C,
\quad HH^{<0}(X)=0.
\tag{5}
\]

Here a volume form identifies \(T_X\) with \(\Omega_X^2\). Thus an equivalence kernel on a fixed product is an isolated reduced point of the simple-object moduli space. A family in this point differs from the constant kernel only by a base line bundle; the precise moduli inputs and deformation argument are in the [companion proof](general-point-system-boundary-defect.md#the-two-local-inputs).

The local product descriptions in fact glue globally. If an overlap uses an automorphism \(g\) of the target, compatibility of the actual kernel gives

\[
(\mathrm{id}_X\times g)^*P_0\simeq P_0\otimes L_{ij}.
\tag{6}
\]

Convolving with the inverse yields an isomorphism between the graph kernel of \(g\) and the diagonal kernel, up to a base line bundle. Their scheme-theoretic supports agree, so \(g=\mathrm{id}\). The remaining scalar transitions are exactly the line bundle in (2).

For (3), spread the target, kernel, inverse, and convolution identities over an integral finitely generated \(\mathbf C\)-subalgebra of \(K\). Descent of the actual equivalence is [Stacks Project, Lemma 57.15.4](https://stacks.math.columbia.edu/tag/0G0L). Apply (2) and return to \(\operatorname{Spec}K\), where a line bundle is trivial. This does not require choosing a finite extension or a new geometric point over \(K\).

## The resulting moduli distinction

At the level of classical families, the equipped geometric systems in (1) have only scalar automorphisms and base-line variation. On each connected base their geometric and kernel classes are constant. Thus their family behavior is that of isolated indices, each carrying the groupoid of line bundles on the base. This statement concerns actual reconstructed partners; it is not a claim that all simple pointlike objects form such a space.

Different equivalences to the same \(Y\) do not represent different target geometries. If \(\Phi_1,\Phi_2:D^b(Y)\to D^b(X)\), then

\[
\Phi_2\Phi_1^{-1}\in\operatorname{Aut}(D^b(X))
\tag{7}
\]

identifies their point systems. The remaining geometric index is therefore the set of equipped systems modulo source autoequivalences and target isomorphisms. This quotient counts ordinary partners, rather than chosen presentations of one partner.

The missing property is a bound on the number of these discrete indices. Neither rigidity nor DVR extension implies it: an infinite disjoint union of complex points has constant connected families and the existence and uniqueness parts of valuative extension, while failing quasi-compactness. This elementary example identifies the logical gap; it is not an infinite family of Calabi–Yau partners.

The Euler-one witness \(G=\Phi_P\mathcal O_Y\), with \(\chi(G,P_y)=1\), neutralizes the universal-object gerbe as proved [previously](general-categorical-boundary-extension.md#the-universal-object-gerbe-is-neutral). In the fixed-source situation, (3) also makes this witness constant along each actual family. It does not bound the different witnesses or different geometric indices.

## The prescribed Hilbert closure has no fixed-source defect

Suppose the generic kernel over a DVR fraction field is a flat curve-ideal family \(I_{\mathcal Z_K}\). Choose a polarization on the fixed \(X\). The [Hilbert-closure proposition](general-point-system-boundary-defect.md#valuative-extension-and-the-curve-ideal-closure) strengthens mere existence of a good extension:

\[
\overline{\operatorname{im}(Y_K\to\operatorname{Hilb}^p(X)_K)}
=j(Y_0)\times\operatorname{Spec}R.
\tag{8}
\]

Its proof descends the ideal from its trivial reflexive hull after (3). Full faithfulness makes \(j:Y_0\to\operatorname{Hilb}^p(X)\) a closed immersion. The right side of (8) is flat and has schematically dense generic fiber, so it is the specified closure.

Consequently its special points satisfy

\[
\dim\operatorname{Ext}^1(I_C,I_C)=3,
\qquad
R\operatorname{Hom}(I_C,I_D)=0\quad(C\ne D).
\tag{9}
\]

The boundary Ext criterion from the preceding batch therefore has no defect to eliminate in this fixed Hilbert scheme. A varying source \(\mathcal X/R\) is different: the category itself can vary, and neither (2) nor (8) applies. The earlier varying-source criterion remains useful there.

## A common point forces a birational contraction

There is a separate positive geometric deduction for an actual ideal kernel whose defects are connected nodal curves with smooth general member. It addresses an alternative left open by the [incidence calculation](general-singular-curve-kernel-orthogonality.md#the-common-point-alternative).

Assume every curve \(C_y\subset X\) contains the same point \(x\). Let \(s:Y\to\mathcal Z\) be this section and set

\[
L=s^*\omega_{\mathcal Z/Y},
\qquad
B_x=\{y:x\text{ is a node of }C_y\}_{\mathrm{red}}.
\tag{10}
\]

The [common-point theorem](general-curve-kernel-common-point.md) proves that \(B_x\ne\varnothing\), that \(L\) is nef, big and semiample but not ample, and that

\[
L^{\otimes2}|_{B_x}\simeq\mathcal O_{B_x}.
\tag{11}
\]

Its semiample morphism, after Stein factorization, is a nontrivial birational contraction

\[
c:Y\longrightarrow Y'
\tag{12}
\]

that sends \(B_x\) to finitely many points. No classification of this contraction is asserted.

The mechanism uses actual embedded geometry. Restrict the conormal sequence to \(s\). Its relative gradient is a rank-two to rank-three bundle map, and its maximal minors are three sections of \(L\). Their common zero locus is \(B_x\). At a node, the nondegenerate quadratic term gives (11). The minor sections make \(L\) nonnegative on curves outside \(B_x\), while (11) gives degree zero on curves inside it. Hence \(L\) is nef and effective, and threefold log abundance makes it semiample.

Its image cannot have dimension at most two. A general positive-dimensional fiber would avoid \(B_x\), have constant tangent direction at \(x\), and hence constant jets of the embedded curve: the coefficients of each finite jet are regular functions on a proper connected fiber. A general integral curve is determined by its formal branch. Such a fiber would therefore parametrize the same curve, contradicting full faithfulness. This forces bigness and gives (12).

When \(\rho(Y)=1\), a nef big line bundle is ample, contradicting the conclusion above. Thus no common point exists. General members are then disjoint, so the actual determinant incidence divisor representing \(\lambda\) is available without the former common-point exception.

This result does not bound the degree of those incidence divisors. For higher Picard rank it produces an actual birational contraction, but does not show that contraction yields a bounded collection of targets. Nonnodal defects, higher-rank sheaves, and general perfect kernels remain outside this particular geometric argument.

## Remaining route to finiteness

The unrestricted result removes fixed-source degeneration of an actual partner as an essential obstruction. A further argument must control how many isolated geometric point systems occur in \(\operatorname{Perf}(X)\), after identifying presentations of the same target. The [finite generator-sublevel theorem](general-generator-amplitude-finiteness.md) still gives finiteness under a uniform optimized complexity bound, but no such bound follows from (2)–(9).

For the curve-ideal route, common points now either disappear in Picard rank one or force the contraction (12). The surviving incidence class and its Hodge volume still lack an upper bound. Even a proof of fixed-source partner finiteness would leave the separate global requirement of covering all strict Calabi–Yau deformation classes by partners of a bounded collection of seeds. Neither requirement is resolved in this batch.

Continuation on 2026-10-27: [the partner-multiplicity comparison](general-fixed-source-partner-multiplicity.md) separates genuine infinite rational partners from infinitely many marked CY models and excludes the natural canonical-cancelling cyclic-cover conversion of the rational example. The [common-point polarization bound](general-common-point-polarization-bound.md) gives a conditional bounded sector but not a bound on all discrete point-system components or on source coverage.
