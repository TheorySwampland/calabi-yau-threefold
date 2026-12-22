# Transport from a generic birational class

Date: 2026-10-28. Status: deductions with complete arguments, awaiting independent review. The minimum-nef-big-cube deformation theorem is retained at the evidence status assigned to it in the input. No generic birational boundedness assertion is assumed without being stated.

## Result

For a smooth strict Calabi–Yau threefold over an algebraically closed characteristic-zero field, let

\[
\eta(X)=\min\{L^3:L\text{ an integral nef-big line bundle on }X\}.
\]

Let \(\operatorname{Min}(X)\) denote the ordinary isomorphism classes of smooth projective minimal models birational to \(X\), equivalently the smooth members of \(\mathcal C\) birational to \(X\). They are related to \(X\) by finite sequences of flops. Put

\[
\mathcal H(X)=\sup_{Z\in\operatorname{Min}(X)}\eta(Z)
\in\mathbf Z_{>0}\cup\{\infty\}.
\tag{1}
\]

**Specialization theorem.** Let \(\pi:\mathcal X\to S\) be a smooth projective family of strict Calabi–Yau threefolds over a smooth integral complex quasi-projective base. Write \(\mathcal X_{\bar\xi}\) for its geometric generic fiber. If

\[
\mathcal H(\mathcal X_{\bar\xi})\le V,
\tag{2}
\]

then every smooth projective minimal model of every complex fiber \(\mathcal X_s\) has \(\eta\le V\). The numerical threshold is unchanged.

The family need not be versal. The individual flop deformations can be pulled back from their full Kuranishi families to the germ of this family.

**Finite-family consequence.** Suppose finitely many such smooth families birationally cover a collection \(\mathcal A\subset\mathcal C\), and each geometric generic fiber has only finitely many smooth projective minimal models up to isomorphism. Then the union of all smooth projective minimal models of members of \(\mathcal A\) is algebraically bounded and deformation finite in the exact sense of the problem.

The conclusion does not assume a cone conjecture or a bound on the length of a flop sequence. Its extra hypothesis is the finite or bounded-height geometric generic birational class. It is not supplied by boundedness of one generic model.

## Input

The deformation input is [Lutz, *The Morrison cone conjecture under deformation*, arXiv:2410.05949v3](https://arxiv.org/html/2410.05949v3), Lemma 3.4 and Proposition 5.4, invoking Kollár–Mori, *Classification of three-dimensional flips* (1992), Theorem 11.10 and §12.6.2. A finite flop sequence between smooth CY threefolds extends over their full Kuranishi germs, whose bases are identified. Proposition 5.5 records the compatible third-cohomology transport. The cited assertions are statements about germs; they do not promise a common analytic neighborhood for infinitely many sequences.

The numerical input is the pinned [deformation-nef-spectrum theorem](https://github.com/TheorySwampland/research-atlas-cache/blob/3849a09b2b61bb6bf30c028093dedc8b27f6e213/problem/0056-calabi-yau-threefold-deformation-finiteness/attempt/20261027-contraction-and-flop-inertia/deformation-nef-spectrum.md), Theorem A, at commit `3849a09`. It makes \(\eta\) invariant under the problem's smooth projective deformation relation. The arguments below do not independently audit that theorem.

The [period-selection note](birational-period-selection.md) supplies the separate bounded-degree period and model count, and the construction of bounded smooth birational representatives. The theorem here is the specialization step needed after a bound on all geometric generic models is available.

## Algebraically closed extension

**Lemma 1.** Let \(k\subset K\) be algebraically closed fields of characteristic zero, and let \(X/k\) be smooth projective with \(H^1(X,\mathcal O_X)=0\). Then

\[
\operatorname{Pic}(X)\xrightarrow{\sim}\operatorname{Pic}(X_K).
\tag{3}
\]

If \(X\) is a strict CY3, both \(\eta\) and \(\mathcal H\) are unchanged by this field extension.

**Proof.** The Picard scheme is locally of finite type. In characteristic zero it is smooth, and its tangent space at the identity is \(H^1(X,\mathcal O_X)=0\). Thus it is an étale discrete group scheme. Over an algebraically closed field every component is a point, and extension of algebraically closed fields adds no points. The usual Picard-functor comparison over algebraically closed fields yields (3).

Nefness is preserved and detected by an algebraically closed extension: any curve witnessing a negative degree after extension spreads over a finite-type parameter space and specializes to such a curve over the original algebraically closed field. Cubic intersections are unchanged. For a nef divisor on a threefold, bigness is equivalent to positive cube. These observations prove the assertion for \(\eta\).

For the assertion about minimal models, let \(Z\) be a smooth projective minimal model of \(X_K\), and choose an ample Cartier divisor on \(Z\). Its strict transform is a Cartier divisor \(D_K\) on the smooth \(X_K\). The birational map is an isomorphism in codimension one, and hence

\[
Z\simeq\operatorname{Proj}\bigoplus_{m\ge0}H^0(X_K,mD_K).
\tag{4}
\]

By (3), \(D_K\) descends to a line bundle \(D\) on \(X\). Sections commute with field extension. Finite generation of the graded ring in (4) descends faithfully flatly: if degrees at most \(a\) generate after tensoring with \(K\), their multiplication cokernels already vanish over \(k\). Thus its Proj descends to a projective model \(Z_0/k\).

Smoothness, geometric connectedness, and the strict CY conditions descend, as does birationality to \(X\). Conversely every such model over \(k\) remains one over \(K\). Two descended models that become isomorphic over \(K\) are already isomorphic over \(k\): the corresponding isomorphism scheme is locally of finite type, and a nonempty finite-type piece over algebraically closed \(k\) has a \(k\)-point. The resulting bijection of ordinary minimal-model classes and invariance of \(\eta\) prove invariance of \(\mathcal H\). ∎

This lemma is necessary when comparing a completed local generic fiber with the geometric generic fiber of an algebraic moduli component. Mere agreement of their ground-field characteristics would not justify that comparison.

## A formal-family selector specializes

**Lemma 2.** Let \(R\) be a complete local integral complex algebra with residue field \(\mathbf C\), and let \(\mathcal Z\to\operatorname{Spec}R\) be smooth and projective with strict CY3 closed fiber \(Z\). Write \(K=\operatorname{Frac}R\). If the geometric generic fiber has an integral nef-big class of cube \(v\), then

\[
\eta(Z)\le v.
\tag{5}
\]

**Proof.** Choose a relative projective embedding of \(\mathcal Z\). It determines a map to a projective Hilbert scheme. This map factors through the open locus \(U\) of smooth connected fibers: the inverse image of its complement is closed, and a nonempty closed subset of the spectrum of a local ring contains its closed point.

Let \(T\) be the reduced closure of the image inside \(U\). It is an integral complex quasi-projective variety. Its universal smooth projective family has a fiber isomorphic to \(Z\), and its generic fiber becomes \(\mathcal Z_K\) under the field embedding

\[
\mathbf C(T)\hookrightarrow K.
\tag{6}
\]

By Lemma 1, a nef-big class with the same cube \(v\) exists on the geometric generic fiber over \(\overline{\mathbf C(T)}\). Descend its line bundle to a finite extension of \(\mathbf C(T)\). A sufficiently divisible positive multiple is generated by global sections, by the usual nef-big basepoint-free theorem for a smooth \(K\)-trivial variety. Spread the line bundle and a finite generating section set over a nonempty open subset of the normalization of \(T\) in this finite extension. After shrinking, generation holds on every fiber; the cube is constantly \(v>0\). A closed complex point therefore supplies a fiber \(Z_t\) with an integral nef-big line bundle of cube \(v\).

To compare this fiber with \(Z\), resolve \(T\). The resolution is a connected smooth complex quasi-projective base, and the pullback universal family is still smooth and projective. Both relevant complex points lift because the resolution is proper and surjective. Its fibers all belong to \(\mathcal C\): Hodge numbers and the relative canonical Chern class are constant, while the closed fiber has \(h^1=h^2=0\), \(h^0(K)=1\), and trivial canonical class. A nonzero canonical section on any fiber has no zero divisor, since a nonzero effective divisor has positive intersection with an ample square.

Consequently \(Z\sim_{\mathrm{def}}Z_t\) under exactly the relation in the problem. The retained deformation invariance gives \(\eta(Z)=\eta(Z_t)\le v\), proving (5). ∎

The use of the smooth Hilbert open keeps the underlying family smooth at the special fiber. An arbitrary coefficient spread followed by a shrinking that loses that fiber would not suffice.

## Proof of the specialization theorem

Fix \(s\in S(\mathbf C)\) and \(Z\in\operatorname{Min}(\mathcal X_s)\). A birational map from \(\mathcal X_s\) to \(Z\) is a finite sequence of threefold flops. By the stated deformation theorem it extends to a birational map between their Kuranishi families. Pull back along the classifying germ of \(\mathcal X\to S\) at \(s\).

Complete at \(s\). Since \(S\) is smooth and integral,

\[
R=\widehat{\mathcal O}_{S,s}\simeq
\mathbf C[[t_1,\ldots,t_m]]
\]

is a domain. The completed target family is projective: an ample line bundle on \(Z\) extends, since \(H^2(Z,\mathcal O_Z)=0\), and a positive power gives a formal projective embedding. Formal existence algebraizes this projective formal family over \(R\). Smoothness follows from smoothness along the closed fiber and properness over the local base. We obtain a smooth projective \(\mathcal Z_R\) with closed fiber \(Z\).

The generic flop sequence makes \(\mathcal Z_{\bar K}\) a smooth projective minimal model of \(\mathcal X_{\bar K}\), where \(\bar K\) is an algebraic closure of \(\operatorname{Frac}R\). The inclusion of the local ring into its completion gives

\[
\mathbf C(S)\hookrightarrow K.
\tag{7}
\]

Therefore \(\mathcal X_{\bar K}\) is an algebraically closed base extension of \(\mathcal X_{\bar\xi}\), after choosing compatible algebraic closures. Lemma 1 transports (2), so

\[
\eta(\mathcal Z_{\bar K})\le V.
\]

Apply Lemma 2 to \(\mathcal Z_R\). It gives \(\eta(Z)\le V\), as required.

Each flop sequence may require a different analytic shrinking. This causes no loss: its completed base is always the same \(R\), and the bound concerns every model of the common geometric generic source \(\mathcal X_{\bar K}\). No intersection of infinitely many shrinking analytic neighborhoods is taken. ∎

## Finite-component consequence

Suppose \(\mathcal X_j\to S_j\), \(1\le j\le q\), are finitely many smooth projective strict-CY families whose fibers birationally cover \(\mathcal A\). Assume each geometric generic fiber has finitely many smooth projective minimal models. Choose one ample integral divisor on each of this finite list of generic models, and let \(V_j\) be the maximum of their cubes. Then \(\mathcal H(\mathcal X_{j,\bar\xi_j})\le V_j\).

For every \(X\in\mathcal A\), any smooth projective minimal model birational to \(X\) is also birational to a fiber of some \(\mathcal X_j\). The specialization theorem supplies

\[
\eta(Z)\le\max_j V_j
\tag{8}
\]

for the entire union of those birational classes. Martinelli–Schreieder–Tasin boundedness for an integral nef-big volume bound now applies. Finite smooth stratification gives the required deformation finiteness.

The same argument works if the generic classes are merely supplied with bounds \(V_j\) on \(\eta\), without first counting their models.

There is a converse at the level of boundedness. Suppose the union of smooth projective minimal models of all complex fibers is algebraically bounded. Its bounding families supply a common ample cube bound \(C\). Given any geometric-generic minimal model, descend its finite presentation and birational map to a finite extension of the function field and spread them over a nonempty open subset of a finite base cover. Shrink to a smooth base and a smooth projective strict-CY family of models. Choose a closed complex fiber and one of its ample line bundles of cube at most \(C\). Since \(H^2(\mathcal O)=0\), that line bundle extends after an étale localization of the base; ampleness is open. It therefore gives the same cube bound on the geometric generic model. This argument applies separately to every generic minimal model, so their \(\eta\) values are uniformly bounded by \(C\).

Consequently the generic bounded-selector condition is equivalent to algebraic boundedness of the full smooth birational saturation of these finitely many families. The reverse implication may change the supplied threshold; the specialization theorem preserves it exactly.

Full polarized moduli charts are one application, because \(H^2(\mathcal O)=0\) allows every small deformation to carry a chosen polarization. Their versality is useful when organizing a bounded collection; it is not an additional hypothesis in the specialization theorem.

## Remaining gap

This result moves the entire special-fiber chamber problem to the geometric generic birational classes of finitely many smooth representative families. It does not establish boundedness of those generic classes. A bounded terminal presentation or a bounded movable section ring supplies one representative; it does not supply condition (2) for all models of that representative.

No reverse specialization assertion is used. In particular, the note does not claim that every generic minimal model extends to a special model, that the nef cone is constant, or that all small modifications lie over one fixed contraction. The generic-to-special implication is enough for the stated finite-component bridge, once its explicit generic hypothesis is proved.
