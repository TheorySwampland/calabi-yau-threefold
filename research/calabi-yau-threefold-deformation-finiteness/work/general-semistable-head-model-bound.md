# Bounded mass with semistable degeneration and contracted parameter loci

Date: 2026-10-25. Status: an extension of actual-model finiteness from everywhere stable, point-injective families to globally semistable families which are stable and injective only generically. The new deduction awaits independent review. The proof uses external stability-moduli and relative Mori-dream inputs, stated separately below. No uniform mass bound or extension theorem for an arbitrary generic HN head is proved.

The [stable-family theorem](general-stable-head-model-bound.md) identifies a proper point-injective parameter space with the normalization of a moduli component. The new step allows positive-dimensional fibers of the classifying map. Triviality of the source canonical bundle makes the resulting birational morphism crepant, and relative finiteness over a fixed target controls the contracted models.

Follow-up: [absolute minimum mass and regularity](general-optimized-mass-regularity-obstruction.md) uses a nontrivial projective flop of smooth Calabi–Yau threefolds and the stated external geometric-stability input to construct a Fourier–Mukai point family at absolute minimum mass whose generic stable-object classifying map does not extend on the original model. Mass minimization, minimum self-Ext, and a nowhere zero trace three-form therefore do not supply this theorem's regularity hypothesis; existence of another regular minimizing presentation remains unresolved.

Continuation: [point-minimum selection obstruction](general-point-minimum-selection-obstruction.md) rules out every regular minimizing presentation for an explicit nonisomorphic projective flop, under the stated external 2026 stability inputs. Thus this coverage theorem's regularity hypothesis cannot always be obtained while preserving minimum mass. A continuation seeking bounded regular coverage must allow increased mass, whose existence and uniform cost remain unproved.

## Coverage theorem

Fix a smooth projective complex variety \(X\), a numerical stability condition \(\sigma\) with the full numerical support property and a mass–Hom bound, and \(M>0\).

**Theorem.** Only finitely many isomorphism classes of smooth connected projective threefolds \(Y\) with \(\omega_Y\simeq\mathcal O_Y\) admit a relatively perfect family \(\mathcal A\) on \(X\times Y\) satisfying the following conditions:

* every fiber is \(\sigma\)-semistable of one common phase;
* the common mass is at most \(M\);
* on a dense open subset, the fibers are stable, pairwise nonisomorphic, and satisfy \(\operatorname{ext}^1(A_y,A_y)=3\).

Special fibers may be strictly semistable, and different special points may give the same S-equivalence class. No pointwise injectivity or Kodaira–Spencer condition is imposed on that locus. The theorem holds in every Picard rank and does not require the family to define an equivalence.

More generally, it is enough to have the specified stable family on a dense open subset \(Y^\circ\subset Y\), provided that its classifying map extends to a morphism from the original \(Y\) to the proper fixed-class semistable good-moduli space. A global semistable family supplies this extension, but a universal family at the boundary is unnecessary.

## External input

The stability hypotheses give proper good moduli for each fixed numerical class and phase by [Li–Liu–Liu–Macrì–Perry–Stellari–Zhao, arXiv:2607.28411v1, Theorem 8.23](https://arxiv.org/pdf/2607.28411v1#page=56). At a stable point the tangent space is \(\operatorname{Ext}^1(A,A)\), as used in the preceding stable-family note. These remain external categorical inputs, separate from the unit's accepted papers. Their proofs are not re-audited here.

The additional birational input is the relative log-Fano-to-Mori-dream theorem: [Birkar–Cascini–Hacon–McKernan, arXiv:math/0610203v2, Corollary 1.3.1](https://arxiv.org/pdf/math/0610203v2#page=9). This cited version numbers the assertion 1.3.1. It applies to a projective morphism to a normal affine variety with a \(\mathbb Q\)-factorial dlt source pair and relatively ample negative log canonical divisor. The finiteness of all projective small \(\mathbb Q\)-factorial modifications is stated explicitly in [Ohta, Corollary 4.3](https://arxiv.org/pdf/2012.10894v2#page=10).

## Finiteness over a fixed crepant target

**Lemma.** Let \(Z\) be a normal separated finite-type complex algebraic space. If it admits a projective smooth crepant resolution with trivial canonical bundle, then only finitely many projective smooth crepant resolutions exist up to isomorphism over \(Z\).

First suppose \(Z=U\) is affine. Fix one such resolution

\[
f_0:Y_0\longrightarrow U
\tag{1}
\]

and an \(f_0\)-ample Cartier divisor \(H\). Birationality implies that the coherent sheaf \((f_0)_*\mathcal O_{Y_0}(-H)\) is nonzero. Since \(U\) is affine, it has a nonzero global section. Hence there is an effective divisor

\[
D\sim-H.
\tag{2}
\]

Choose a sufficiently small rational \(\epsilon>0\) so that \((Y_0,\epsilon D)\) is klt. As \(K_{Y_0}=0\),

\[
-(K_{Y_0}+\epsilon D)\sim_{\mathbf Q}\epsilon H
\tag{3}
\]

is ample over \(U\). Thus \(Y_0/U\) is a relative Mori dream space by the cited BCHM theorem. It has only finitely many projective small \(\mathbb Q\)-factorial modifications over \(U\).

Every other projective smooth crepant resolution \(Y_1\to U\) is one of those modifications. Indeed, a prime divisor on \(Y_0\) exceptional over \(U\) has discrepancy zero over \(U\). If it were exceptional over \(Y_1\), terminality of the smooth \(Y_1\) would give positive discrepancy; crepancy makes this impossible. The same argument with the indices reversed shows that the two resolutions contain exactly the same divisorial valuations. Their birational map is therefore an isomorphism in codimension one. Ohta's finite-SQM assertion now applies.

For a general algebraic space \(Z\), take a finite collection of affine étale maps

\[
U_i\longrightarrow Z
\tag{4}
\]

whose images cover \(Z\). Each base-changed resolution is a smooth scheme projective and birational over \(U_i\); after separating connected components, the affine argument gives a finite list on each \(U_i\).

These finite local lists give a finite global list. If two resolutions have isomorphic restrictions over every \(U_i\), each such isomorphism is unique: over a common dense open subset it is the identity over the base, and separatedness extends equality from that dense subset. The same uniqueness on overlaps forces the cocycle condition, so the local isomorphisms descend. There are only finitely many tuples of local isomorphism classes. This proves the lemma without assuming that \(Z\) is a scheme or is projective.

The finiteness is relative to one fixed target. It says nothing about all smooth models in a birational class which do not retain a morphism to that target.

## The classifying image

Normalize the common phase by an integral shift to lie in \((0,1]\). By the support property, only finitely many numerical classes can occur at mass at most \(M\). Let

\[
\mathcal M_M=
\coprod_{v\in\mathcal V_M}
M_\sigma^{\mathrm{ss}}(v,a(v))
\tag{5}
\]

be the corresponding finite union of proper semistable good-moduli spaces. Here \(\mathcal V_M\) is the finite normalized class set from the preceding stable-family theorem.

The given semistable family defines a morphism

\[
g:Y\longrightarrow\mathcal M_M.
\tag{6}
\]

For the more general statement, (6) is precisely the required extension of the classifying map on \(Y^\circ\).

The morphism is projective. In fact the graph of any morphism from a projective variety to a separated algebraic space is closed in \(Y\times\mathcal M_M\), and a fixed projective embedding of \(Y\) embeds that graph into \(\mathbf P^N\times\mathcal M_M\).

Let \(C\) be the reduced image. Generic injectivity makes \(\dim C=3\) and makes \(Y\to C\) generically of degree one. Choose \(y\in Y^\circ\) with stable fiber and minimum self-Ext dimension, and put \(x=g(y)\). At a stable point the good-moduli space agrees with scalar-rigidified stable moduli, so

\[
3=\dim_x C
\le\dim_x\mathcal M_M
\le\dim T_x\mathcal M_M
=\operatorname{ext}^1(A_y,A_y)
=3.
\tag{7}
\]

Thus \(\mathcal M_M\) is regular of dimension three at \(x\), and \(C\) is the reduced structure on an entire irreducible component. Only finitely many possibilities for \(C\) occur.

Let \(Z=C^\nu\) be its normalization. Normality of \(Y\) lifts the dominant morphism through the normalization, giving

\[
f:Y\longrightarrow Z.
\tag{8}
\]

This is projective by the same graph argument and birational by generic injectivity. It can have positive-dimensional fibers; no quasi-finiteness is used.

## Crepancy and the finite list

Choose a nowhere zero volume form on \(Y\) and regard it as a rational top form in the common function field of \(Y\) and \(Z\). A proper birational morphism to a normal target is an isomorphism at the generic point of every target prime divisor. Pushing forward the canonical divisor of this form therefore gives

\[
K_Z=f_*K_Y=0
\tag{9}
\]

as a Weil divisor. In particular \(K_Z\) is Cartier, and

\[
K_Y=f^*K_Z=0.
\tag{10}
\]

The morphism (8) is a smooth crepant resolution. Discrepancies computed on any higher resolution are nonnegative, so \(Z\) is canonical; in particular it is rational and Gorenstein.

For each of the finitely many possible components \(C\), its normalization \(Z\) is fixed. If it occurs at all, the fixed-target lemma gives only finitely many smooth projective crepant sources over it. Taking the finite union over \(C\) proves the coverage theorem.

This is an actual isomorphism count, not only a count of birational classes. The exceptional loci and their possible flop choices are included in the relative finite list.

## Consequence for HN selection

Suppose a partner's point-image family has a generic stable head of mass at most \(M\), with pairwise distinct generic fibers and generic self-Ext dimension three. The preceding result now applies whenever its classifying map extends to the original partner \(Y\). It is sufficient for a relatively perfect extension of the head family to be semistable at every point; stable reduction at every special point and injectivity on the boundary are no longer required.

This enlarges the covered branch beyond the previous everywhere stable, all-point injective formulation. It does not prove that every generic HN head extends semistably, or even that its rational map to good moduli is regular.

For an actual Fourier–Mukai point family \(P_y=\Phi(\mathcal O_y)\), generic injectivity and \(\operatorname{ext}^1(P_y,P_y)=3\) are automatic. Thus bounded mass, generic stability, and extension of its classifying map already imply finite actual partner models. Global semistability of the point family is one sufficient extension condition; no passage to a proper HN head is needed in that case.

Properness of the moduli target alone does not remove indeterminacy in codimension two. For example, on a projective Calabi–Yau threefold a general pencil in a sufficiently ample linear system has a base curve and gives a rational map to the proper target \(\mathbf P^1\). Its class cannot be a pullback fiber class, since its cube is positive. This illustrates the extension issue; it is not a moduli-family counterexample to the theorem.

Replacing \(Y\) by a blowup resolving a rational map does not preserve the trivial-canonical hypothesis used in (9)–(10). Replacing it by a different flop model which admits the map only counts models retaining that new morphism; it does not bound all original models in the birational class.

A uniform optimized-mass bound, generic minimum head deformation dimension in every relevant family, and regularity of the generic classifying map remain unproved. The new conclusion is that strictly semistable boundary fibers and contractions of parameter loci are compatible with finite actual models once the mass bound and regular moduli map are available.
