# Rigidity and realization by an abelian quotient

Date: 2026-10-28. Status: a general finiteness mechanism for one arithmetic realization route, with proof recorded below; awaiting independent review. It does not establish boundedness of arbitrary rigid Calabi–Yau threefolds.

## Result

**Theorem.** Only finitely many complex isomorphism classes of rigid strict projective Calabi–Yau threefolds occur as projective crepant resolutions

\[
X\longrightarrow A/G,
\tag{1}
\]

where \(A\) is an arbitrary complex abelian threefold and \(G\subset\operatorname{Aut}(A)\) is an arbitrary finite group.

There is no prescribed polarization, degree, group order, CM field, or isogeny class in the statement. The action may have a nontrivial translation subgroup or positive-dimensional fixed loci. Rigidity means \(h^{2,1}(X)=0\), and is not a Picard-number-one hypothesis.

The proof uses finite integral representation types and isolated invariant complex structures, followed by finite group cohomology and the retained projective crepant model theorem. It does not enumerate quotient constructions. In particular, varying CM conductors or isogenies cannot produce an infinite complex counterexample while retaining every hypothesis of (1).

This should be read as a mechanism and a realization obstruction, not a claim that the isolated torus-quotient sector was previously unclassified. Gleißner–Kotonski [arXiv:2409.01050v1](https://arxiv.org/pdf/2409.01050v1), introduction and Proposition 2.10, discuss and classify rigid torus quotients with isolated fixed loci. No such isolation hypothesis or classification list is used here.

## Remove pure translations

Every holomorphic automorphism of a complex torus is affine. On its universal cover it has the form

\[
z\longmapsto L_gz+a_g,
\qquad L_g\Lambda=\Lambda,
\]

where \(A=V/\Lambda\), \(\dim_{\mathbf R}V=6\). The linear part gives a homomorphism to \(\operatorname{GL}(\Lambda)\). Its kernel \(T\) consists of translations by a finite subgroup of \(A\). Quotienting this kernel first gives

\[
A/G\simeq(A/T)/(G/T).
\tag{2}
\]

The torus \(A/T\) is again an abelian threefold. The induced linear representation of \(G/T\) is faithful. Indeed, if an endomorphism \(L_g\) induces the identity after the finite isogeny \(A\to A/T\), the connected image of \(L_g-1\) lies in the finite subgroup \(T\), hence is zero. Thus \(g\) was already a translation.

It therefore suffices to consider finite affine actions with faithful integral linear part

\[
G\hookrightarrow\operatorname{GL}_6(\mathbf Z).
\tag{3}
\]

This step is essential: orders of pure translation groups on a fixed abelian variety are unbounded, but they do not evade (2).

## The quotient contributes its middle Hodge structure

Put \(Y=A/G\). A finite holomorphic quotient of a complex manifold is an oriented rational homology manifold. Locally, finite-group averaging identifies the rational cohomology of the quotient link with the invariant cohomology of a sphere, and holomorphic linear actions preserve its orientation. Globally,

\[
H^3(Y,\mathbf Q)\simeq H^3(A,\mathbf Q)^G.
\tag{4}
\]

The identification is one of Hodge structures, since pullback under the finite algebraic quotient map is a morphism of mixed Hodge structures and its image is the invariant part of the pure structure on \(A\).

For a resolution \(f:X\to Y\), ordinary pullback is injective on rational cohomology. There is an elementary degree-one proof: if \(0\ne\alpha\in H^k(Y,\mathbf Q)\), Poincaré duality on the compact rational homology manifold supplies \(\beta\) with \(\langle\alpha\beta,[Y]\rangle\ne0\); then

\[
\langle f^*\alpha\,f^*\beta,[X]\rangle
=\langle\alpha\beta,f_*[X]\rangle
=\langle\alpha\beta,[Y]\rangle\ne0.
\]

Thus the morphism of Hodge structures

\[
H^3(A,\mathbf Q)^G\simeq H^3(Y,\mathbf Q)
\hookrightarrow H^3(X,\mathbf Q)
\tag{5}
\]

is injective. This familiar quotient and resolution fact is also explained in Cheeger–Goresky–MacPherson, [*L²-cohomology and intersection homology of singular algebraic varieties*, §6.2, printed p. 332](https://www.math.ias.edu/~goresky/pdf/CGM.pdf). It does not require isolated quotient singularities.

The volume form on \(A\) is \(G\)-invariant. To see this without adding an assumption, crepancy and smoothness of \(X\) imply that \(Y\) is canonical. Its canonical form is the form from \(X\); pulling it to \(A\) gives a nonzero holomorphic three-form. All such forms on \(A\) are translation-invariant and nowhere zero, and this pullback is fixed by \(G\). Equivalently, the analytic linear representation has trivial determinant character.

Contraction with that form gives a \(G\)-equivariant isomorphism

\[
H^1(A,T_A)\simeq H^1(A,\Omega_A^2)=H^{2,1}(A).
\]

Rigidity of \(X\), together with (5), therefore implies

\[
\boxed{H^1(A,T_A)^G=0.}
\tag{6}
\]

This is the actual geometric constraint on the abelian realization. A compatible abstract rank-two Hodge structure alone does not imply (6).

## Finite invariant complex structure

There are only finitely many conjugacy classes of finite subgroups of \(\operatorname{GL}_6(\mathbf Z)\). This is the special case of Borel's integral finite-subgroup theorem recorded in [Platonov–Rapinchuk, Theorem 4.3](https://uva.theopenscholar.com/files/andrei-rapinchuk/files/agnt_english.pdf), already used in [quotient numerical data](quotient-numerical-data.md#arithmetic-finite-subgroup-input).

Fix one representative \(G\) acting on \(V=\Lambda\otimes\mathbf R\). The possible invariant complex structures are real matrices in

\[
\mathscr J_G=\{J\in\operatorname{End}_{\mathbf R}(V):J^2=-1,
\ Jg=gJ\text{ for every }g\in G\}.
\tag{7}
\]

This is a real algebraic set. The Zariski tangent space at \(J\) consists of real matrices \(B\) satisfying

\[
JB+BJ=0,\qquad Bg=gB.
\tag{8}
\]

Equivalently, it is the realification of

\[
\operatorname{Hom}_{\mathbf C,G}(V^{0,1},V^{1,0})
\simeq H^1(A,T_A)^G.
\tag{9}
\]

By (6), every complex structure arising from a rigid resolution is an isolated point of (7). A real algebraic set has finitely many connected components and hence finitely many isolated points. Consequently, for this integral representation there are only finitely many possible complex tori, even before imposing projectivity. Taking the union over the finite list of integral representations proves finiteness of the underlying torus-with-linear-action choices.

No polarization compactness is hidden here. The matrix set (7) may be noncompact and may have positive-dimensional components; actual rigid resolutions select only its isolated points. The linear argument itself works in every fixed torus dimension, with \(6\) replaced by twice that dimension.

## Finite affine action

Fix one torus and one faithful linear action from the preceding step. Affine actions with that linear part are described by cocycles \(a_g\in A\), with

\[
a_{gh}=a_g+g a_h.
\]

Conjugating by a translation changes the cocycle by a coboundary. Thus their classes are contained in \(H^1(G,A)\). The sequence of additive \(G\)-modules

\[
0\longrightarrow\Lambda\longrightarrow V\longrightarrow A\longrightarrow0
\]

gives

\[
H^1(G,A)\simeq H^2(G,\Lambda).
\tag{10}
\]

Indeed, averaging makes every positive-degree cohomology group of the real vector-space module \(V\) vanish. The right side of (10) is finitely generated and annihilated by \(|G|\), so it is finite. Translation conjugacy gives isomorphic quotient varieties. There are therefore only finitely many quotient targets \(Y=A/G\) up to complex isomorphism.

This is finiteness of complex targets. It does not bound the number of arithmetic models, twists, or fields of definition of any one target.

## Finite crepant resolution

For each fixed projective target \(Y\), use a finite affine open cover \(\{U_a\}\). By [projective crepant models of a fixed germ](crepant-germ-finiteness.md), in its fixed-affine-target form, each \(U_a\) has only finitely many projective rationally factorial terminal crepant models up to isomorphism over \(U_a\). A smooth projective crepant resolution of \(Y\) restricts to one of these models on every \(U_a\).

A tuple of those finitely many local model classes determines at most one global model over \(Y\). An isomorphism between two birational models over an open subset of the target is unique: it is the identity over a dense smooth open subset, and separatedness extends equality everywhere. Hence local isomorphisms for the same tuple agree on overlaps and glue.

There are consequently only finitely many projective smooth crepant resolutions of each target \(Y\), up to isomorphism over \(Y\), and therefore finitely many ordinary isomorphism classes. This final step retains the evidence level and the exact BCHM hypotheses stated in the fixed-target note. Projectivity and an actual crepant morphism to \(Y\) are retained.

Combining this with the preceding finite target list proves the theorem.

## Meaning for the rigid problem

For a rigid strict CY3, its equivalence class under the problem's smooth projective deformation relation consists of one complex isomorphism class. Hodge numbers remain constant in every allowed family, and the zero-dimensional Kuranishi germ makes the family locally isotrivial. A connected base and a finite chain preserve the same isomorphism class. Thus an actual infinite list of pairwise nonisomorphic rigid CY3s would directly refute the target.

The theorem excludes one broad route to such a list. An infinite sequence obtained by varying abelian varieties, finite groups, translation data, or CM isogenies cannot remain both rigid and an actual projective crepant resolution of the corresponding quotient. Some required geometric condition must fail or the complex varieties must repeat.

The conclusion does not include every smooth minimal model merely birational to one of these quotients. A flop leaving the supplied contraction need not admit a crepant morphism back to that same target. Controlling all such models remains the general birational-selection problem, even though each would remain rigid.

Nor does this prove that arbitrary rigid CY3s arise from abelian quotients, that their intermediate Jacobians have CM, or that all weight-four modular forms admit geometric realizations. The [arithmetic realization note](rigid-arithmetic-realization.md) records the distinct integral-period and twisting obstruction. A universal boundedness result for rigid CY3s still needs a mechanism beyond the quotient construction treated here.
