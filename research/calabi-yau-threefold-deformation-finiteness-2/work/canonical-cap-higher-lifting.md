# Higher lifting for a canonical cap

Author: Lacia. Date: 2026-10-28. Status: a reduction to ambient unobstructedness, an actual higher-lifting criterion from local deformation functors, and a finite-cover criterion; new deductions await independent review.

## Result

Let \(W\) be a projective canonical Gorenstein Fano fourfold, smooth near a smooth anticanonical Calabi–Yau divisor \(X\). Its singular locus \(\Sigma\) is finite. Put \(N=(-K_W)|_X\), and suppose

\[
b_3(W)=0.
\]

The frozen [non-lci defect note](canonical-cap-nonlci-defect.md) proves surjectivity of the first-order boundary map. This note promotes it to arbitrary formal lifting under either of two additional hypotheses:

* The actual local deformation functor of every germ \((W,p)\), \(p\in\Sigma\), is unobstructed.
* Each singular point has an algebraic neighborhood with a finite surjective cover by a fourfold having only isolated lci singularities. A neighborhood in the étale topology also suffices.

Under either hypothesis,

\[
\boxed{
\operatorname{Def}(W,X)\longrightarrow\operatorname{Def}(X,N)
\text{ is formally smooth and has an actual open image.}
}
\tag{1}
\]

The first statement requires neither vanishing of the local \(T^2\) spaces nor surjectivity of the global-to-local tangent map. It uses the local deformation **functors**, so its hypothesis concerns actual lifting, not just tangent-space dimensions. The finite-cover statement applies to all deformations of the cap; their lifts are not required to preserve the covers.

There is also an exact reduction:

\[
\boxed{
\text{formal smoothness in (1)}
\iff\operatorname{Def}(W)\text{ is unobstructed},
\qquad b_3(W)=0.
}
\tag{2}
\]

No theorem establishing either side of (2) for every such canonical non-lci cap is proved. No cap with non-open boundary image is constructed. The unrestricted question is narrowed below to explicit local higher-lifting values in globally occurring deformation directions.

## The ambient reduction

Write

\[
\mathcal P=\operatorname{Def}(W,X),\qquad
\mathcal G=\operatorname{Def}(W),\qquad
\mathcal B=\operatorname{Def}(X,N).
\]

Because \(N\) is ample on the smooth Calabi–Yau boundary, Kodaira vanishing gives

\[
H^1(X,N)=0.
\tag{3}
\]

Hence the forgetful morphism

\[
q:\mathcal P\longrightarrow\mathcal G
\tag{4}
\]

is formally smooth. A precise singular-Cartier-pair statement is [Corti–Hacking–Petracci, Proposition B.14(ii), printed pp. 41–42](https://arxiv.org/pdf/2412.06500v1#page=41).

It follows directly that \(\mathcal P\) is unobstructed if and only if \(\mathcal G\) is unobstructed. In one direction, first extend the ambient deformation and then lift its Cartier divisor using (4). In the other, any ambient deformation over an Artin base can acquire a boundary by repeated application of (4); an unobstructed pair extension then extends the ambient.

The target \(\mathcal B\) is unobstructed by BTT. The line bundle \(N\) extends uniquely locally because \(H^1(\mathcal O_X)=H^2(\mathcal O_X)=0\). The frozen first-order result gives a surjection

\[
T\mathcal P\longrightarrow T\mathcal B.
\tag{5}
\]

If \(\mathcal P\) is unobstructed, a map between its smooth formal versal base and the smooth boundary base with differential (5) is formally smooth, by the formal inverse-function criterion. This can equally be applied on the framed algebraic deformation presentations. Conversely, formal smoothness over the unobstructed \(\mathcal B\) makes \(\mathcal P\) unobstructed. Combining this with (4) proves (2).

Thus a universal formal boundary theorem would, in this setting, include a universal ambient unobstructedness theorem. An open boundary image is a weaker assertion; the equivalence (2) does not apply to openness alone.

## The higher obstruction theorem that applies

There is now a primary singular log-Calabi–Yau theorem directly applicable to the cap. [Friedman, *Unobstructed deformations for singular Calabi–Yau varieties*, Theorem 3.15, v3, printed pp. 15–16](https://arxiv.org/pdf/2506.09857v3#page=15), proves generalized \(T^1\)-lifting for a log pair with isolated Gorenstein Du Bois singularities away from its SNC boundary, provided \(H^1(\mathcal O_W)=0\) and the required resolutions satisfy the \(\partial\bar\partial\)-lemma.

These hypotheses hold here: canonical singularities are rational and Du Bois; the ambient and a resolution are projective; the single boundary component is smooth projective; Fano vanishing gives \(H^1(\mathcal O_W)=0\). A smooth boundary has the same local deformation problem as its single-component log boundary. Relative Gorensteinness and this \(H^1\)-vanishing preserve \(\omega_{W_A/A}(X_A)\simeq\mathcal O_{W_A}\) over Artin deformations, as in the theorem's proof, so its log-pair functor is the Cartier-pair problem used here.

The content needed from the theorem is the following precise injectivity. For

\[
A_k=\mathbf C[t]/(t^{k+1}),\qquad k\ge1,
\]

fix a pair deformation \(\xi_k\) over \(A_k\), and let \(\xi_{k-1}\) be its reduction. The \(T^1\)-reduction sequence has a connecting map

\[
T^1(\xi_k/A_k)\longrightarrow
T^1(\xi_{k-1}/A_{k-1})
\xrightarrow{\delta_k}T^2_{\mathcal P}.
\tag{6}
\]

Let

\[
\ell:T^2_{\mathcal P}\longrightarrow
\bigoplus_{p\in\Sigma}T^2_{W,p}
\tag{7}
\]

be localization at the singularities. Friedman's generalized lifting property says

\[
\ell|_{\operatorname{Im}\delta_k}\text{ is injective}
\quad\text{for every }k\text{ and every }\xi_k.
\tag{8}
\]

Here \(T^2_{\mathcal P}\) is the absolute pair obstruction space used in his Definition 3.13 and Proposition 3.12, with local spaces at the germs. It is not silently identified with the relative cap-to-boundary space \(\operatorname{Ext}^2_W(L_W,\omega_W)\).

If every \(\delta_k\) vanishes, ordinary log \(T^1\)-lifting holds, and \(\mathcal P\) is unobstructed. This is the ordinary lifting criterion in Definition 3.13(i). The theorem supplies (8), not the unconditional vanishing of (6).

## Why unobstructed local functors suffice

Assume that each actual local singularity deformation functor is unobstructed: every marked flat deformation of the germ lifts across every small extension of Artin \(\mathbf C\)-algebras.

For the fixed \(\xi_k\), let \(\xi_{p,k}\) denote its restriction at \(p\). We claim that

\[
T^1(\xi_{p,k}/A_k)
\longrightarrow T^1(\xi_{p,k-1}/A_{k-1})
\quad\text{is surjective}.
\tag{9}
\]

This implication involves a lifting problem, rather than a comparison of dimensions. Put

\[
B_k=A_k[\epsilon]/(\epsilon^2),\qquad
R_k=A_k\times_{A_{k-1}}B_{k-1}.
\tag{10}
\]

There is a natural identification

\[
R_k=B_k/(\epsilon t^k),\qquad
\ker(B_k\to R_k)=\mathbf C\,\epsilon t^k.
\tag{11}
\]

The kernel is killed by the maximal ideal, so this is a small extension.

Represent a class on the right of (9) by its marked first-order deformation over \(B_{k-1}\). It and the prescribed \(A_k\)-deformation agree over \(A_{k-1}\). Glue their flat deformation algebras by the fiber product over that specified identification. The result is a flat marked deformation over \(R_k\); flatness and the two recovered base changes follow from [Stacks Project, Lemma 15.7.7, tag 08KQ](https://stacks.math.columbia.edu/tag/08KQ).

Local unobstructedness lifts this object across \(B_k\to R_k\). The lifted object restricts to the prescribed \(A_k\)-deformation and to the specified \(B_{k-1}\)-class, so it proves (9). This construction retains the marking; it does not require lifting an arbitrary automorphism or assuming that the local functor is prorepresentable.

Let \(\delta_{p,k}\) be the local version of the connecting map in (6). Equation (9) gives \(\delta_{p,k}=0\). By naturality,

\[
\ell\circ\delta_k
=\bigl(\delta_{p,k}\circ\operatorname{res}_p\bigr)_{p\in\Sigma}
=0.
\tag{12}
\]

Injectivity (8) now forces \(\delta_k=0\). This works for every pair deformation and every \(k\). Therefore ordinary log \(T^1\)-lifting holds, \(\mathcal P\) is unobstructed, and the ambient reduction proves formal smoothness of the boundary map.

This proves the first sufficient condition in (1). There is no assumption that the global-to-local first-order map is onto. That assumption occurs in Friedman's separate theorem describing smoothness over the local singularity deformation bases, and is unnecessary for the argument (9)–(12).

## The remaining local value

The argument also identifies a weaker sufficient condition. For every \(\xi_k\), every \(p\), and every global first-order class \(a\in T^1(\xi_{k-1}/A_{k-1})\), it is enough that

\[
\boxed{
\delta_{p,k}(\operatorname{res}_p a)=0.
}
\tag{13}
\]

In fact, by (8) and naturality, the vanishing of \(\delta_k\) is equivalent to (13) for that deformation. Full local unobstructedness is a convenient sufficient hypothesis ensuring all these values vanish. An obstructed local direction that is never induced by a global deformation is not itself a failure of (13).

The frozen Du Bois argument at \(b_3(W)=0\) proves only the first-order boundary statement (5). It does not prove (13) at every order. Likewise, nonzero local \(T^2\), or the 17-dimensional relative obstruction space in the frozen cone example, does not exhibit a nonzero value in (13). These distinctions are essential to the unrestricted question.

## Finite covers remove the relative defect

There is an independent sufficient condition that kills the entire relative obstruction space. Suppose each singular point has a Zariski neighborhood \(U\) and a finite surjective morphism

\[
f:\widetilde U\longrightarrow U,
\tag{14}
\]

where \(\widetilde U\) is a fourfold with only isolated lci singularities. The target \(U\) is normal. No Galois or quasi-étale hypothesis is imposed. The same argument works after an étale neighborhood, using étale locality of the Du Bois cohomology sheaves.

[Kim, *Trace for the Du Bois complex*, Corollary 1.3, p. 2](https://arxiv.org/pdf/2507.07350v2#page=2), supplies a splitting in the coherent derived category:

\[
\underline\Omega_U^1
\longrightarrow Rf_*\underline\Omega_{\widetilde U}^1
\longrightarrow\underline\Omega_U^1,
\tag{15}
\]

whose composition is an isomorphism. The theorem applies to finite surjective algebraic morphisms with normal target; it does not require normality of the source.

Because \(f\) is finite, pushforward of coherent sheaves is exact. Consequently

\[
\mathcal H^1(\underline\Omega_U^1)
\text{ is a direct summand of }
f_*\mathcal H^1(\underline\Omega_{\widetilde U}^1).
\tag{16}
\]

The latter sheaf vanishes by the isolated-lci fourfold calculation in the frozen [local-deformation note](canonical-cap-local-deformation.md#the-isolated-lci-hodge-injection). Hence the relative Du Bois defect \(\mathcal V\) vanishes everywhere on \(W\). The frozen global bridge and \(b_3(W)=0\) give

\[
\operatorname{Ext}^2_W(L_W,\omega_W)
\simeq H^0(W,\mathcal V)^\vee=0.
\tag{17}
\]

The actual relative cotangent obstruction theory therefore proves (1) for arbitrary deformations of \((W,X)\). It is not a deformation theorem only for pairs equipped with the chosen covers, and no simultaneous resolution is required.

The proof also works with a different finite source whenever its degree-one Du Bois cohomology vanishes. For instance, the source may have isolated klt singularities satisfying \(\operatorname{depth}\Omega^{[1]}\ge3\), by the retained depth criterion.

## A terminal non-lci application and a cover obstruction

The existing [\(\mathbf P^4/C_5\) cap](canonical-cap-index-topology.md#a-non-lci-scope-witness) lies in the finite-cover sector: every singularity has the algebraic smooth cover \(\mathbf A^4\to\mathbf A^4/C_5\). Thus its boundary map is now known to be formally smooth, not merely surjective to first order.

Its local weights are \(\frac15(1,2,3,4)\). The determinant is one, and for every nonidentity group element the sum of the fractional weights is

\[
\operatorname{age}(g^j)=2>1,
\qquad j=1,2,3,4.
\tag{18}
\]

The quotient is therefore terminal Gorenstein by [Morrison–Stevens, *Terminal quotient singularities in dimensions three and four*, Theorem 2.3(i),(iii), printed p. 18](https://webhomes.maths.ed.ac.uk/cheltsov/quotient/pdf/MS.pdf#page=5). Its non-lci property and the boundary fundamental group \(C_5\) were already established in the frozen note. Formal boundary production in this sector therefore does not remove the separate topology and torsion issue.

No assertion that every terminal Gorenstein fourfold satisfies the finite-cover or depth hypothesis is made, and terminality is not being identified with the 1-Du Bois condition.

Conversely, the vertex of the frozen [17-dimensional defect cone](canonical-cap-nonlci-defect.md#the-exact-local-weight-calculation) cannot have a finite surjective algebraic neighborhood cover by a fourfold with only isolated lci singularities: (16) would force its explicitly nonzero defect to vanish. That cone still has open boundary production through its supplied crepant resolution. Thus finite covers and crepant-resolution families provide different sufficient mechanisms.

## Actual production and remaining scope

Once formal smoothness in (1) is proved, finite-type polarized pair presentations give an actual local open image. The Gorenstein, anticanonical, Fano, canonical, and smooth-near-boundary properties persist exactly as established in the frozen [cap algebraization argument](canonical-cap-local-deformation.md#from-formal-lifting-to-an-actual-cap). This final passage is used only after an actual higher-lifting criterion has been supplied.

The universal case remains unresolved. The available higher theorem detects the pair's lifting values at the singular germs; the missing step is a general proof of (13), or a different construction of an actual open boundary family. No nonzero value of (13) on an actual cap, and no non-open boundary example, has been constructed here.

The criterion based on local unobstructedness proves higher lifting without killing every obstruction-space vector. The finite-cover criterion proves it by killing the relative defect. Neither proves that all canonical Gorenstein non-lci caps satisfy its hypothesis. Even a future universal openness result at \(b_3(W)=0\) would leave the separate polarization-torsion transport requirement for an unrestricted whole-class Tonoli exclusion. The original deformation-finiteness problem remains open.
