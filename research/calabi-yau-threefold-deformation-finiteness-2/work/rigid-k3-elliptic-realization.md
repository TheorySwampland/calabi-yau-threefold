# Rigidity in a K3–elliptic quotient

Date: 2026-10-28. Status: a carrier restriction with a complete Hodge-theoretic argument, awaiting independent review. Finiteness of the resulting rigid threefolds follows from the established boundedness of fibered CY3s.

## Result

Let \(S\) be a smooth projective K3 surface, let \(E\) be an elliptic curve, and let \(G\subset\operatorname{Aut}(S\times E)\) be finite. Suppose there is a projective crepant resolution

\[
f:X\longrightarrow Y=(S\times E)/G
\tag{1}
\]

with \(X\) in the [input's strict Calabi–Yau class](../input/56-calabi-yau-threefold-deformation-finiteness.md) and \(h^{2,1}(X)=0\).

**Proposition.** Every such \(X\) has a nontrivial fibration over \(\mathbf P^1\). The collection of these rigid \(X\), allowing \(S,E,G\) to vary, has finitely many complex isomorphism classes. In addition, the actual product carrier satisfies

\[
\boxed{
\rho(S)=20,\qquad
j(E)\in\{0,1728\},\qquad
\operatorname{End}_{\rm HS}(T(S)_{\mathbf Q})
\in\{\mathbf Q(\sqrt{-3}),\mathbf Q(i)\}.
}
\tag{2}
\]

Here \(T(S)=\operatorname{NS}(S)^\perp\subset H^2(S,\mathbf Z)\) is the integral transcendental lattice. Its integral Hodge endomorphism ring is the maximal order in the indicated imaginary quadratic field.

The output finiteness needs only the quotient fibration and known fibered boundedness. The extra conclusion (2) specifies which K3 and elliptic periods can occur in an actual rigid realization; it does not follow from abstract rank-two CM data alone.

## The quotient fibration

Every automorphism of \(S\times E\) splits into automorphisms of the two factors. Indeed, its action on the Albanese variety induces an automorphism of \(E\), so its restriction between K3 fibers gives a holomorphic family of automorphisms of \(S\). This family is constant because \(H^0(S,T_S)=0\) and \(\operatorname{Aut}(S)\) is discrete. Thus the projection to \(E\) is equivariant for the induced finite affine action on \(E\).

Writing \(G_E\) for its image in \(\operatorname{Aut}(E)\), the projection descends to a nonconstant morphism

\[
X\longrightarrow Y\longrightarrow E/G_E.
\tag{3}
\]

Stein factorization gives a fibration \(X\to B\) onto a smooth projective curve. The injection \(H^1(B,\mathcal O_B)\hookrightarrow H^1(X,\mathcal O_X)=0\) gives \(B\simeq\mathbf P^1\).

[Engel–Filipazzi–Greer–Mauri–Svaldi, arXiv:2507.00973v1, Corollaries 1.2 and 8.3](https://arxiv.org/html/2507.00973v1#S8), bounds all fibered Calabi–Yau threefolds in the required strict scope. A bounded smooth collection meets only finitely many smooth deformation classes, by finite stratification of a bounding family. A rigid member's smooth deformation class contains only one complex isomorphism class: Hodge numbers are constant in each allowed smooth family, and its zero-dimensional Kuranishi germ makes the isomorphism class locally constant. This is also proved in the [arithmetic realization note](rigid-arithmetic-realization.md#descent-and-the-correct-counting-problem). Hence the rigid outputs in (1) are finite.

## The invariant deformation

Put \(Z=S\times E\). The quotient and resolution give an injection of rational Hodge structures

\[
H^3(Z,\mathbf Q)^G
\simeq H^3(Y,\mathbf Q)
\hookrightarrow H^3(X,\mathbf Q).
\tag{4}
\]

The [quotient Hodge argument](rigid-abelian-realization.md#the-quotient-contributes-its-middle-hodge-structure) applies unchanged: a finite holomorphic quotient of a smooth manifold is an oriented rational homology manifold; finite-group averaging identifies its rational cohomology with the invariant part; and Poincaré duality makes pullback under a degree-one resolution injective. This argument permits positive-dimensional fixed loci.

The volume form on \(Z\) is \(G\)-invariant. Crepancy makes \(Y\) canonical, and the canonical form on \(X\) descends as a reflexive form on \(Y\). Its pullback to the smooth finite cover \(Z\) is a nonzero holomorphic three-form, hence a multiple of the nowhere-zero product form. By construction this pullback is \(G\)-invariant.

Let \(\chi\) and \(\alpha\) denote the characters on \(H^{2,0}(S)\) and \(H^{1,0}(E)\), respectively. Therefore

\[
\chi\alpha=1.
\tag{5}
\]

Contraction with the invariant product form identifies \(H^1(Z,T_Z)\) equivariantly with \(H^{2,1}(Z)\). Since \(H^{2,1}(X)=0\), (4) and the Künneth decomposition give

\[
H^1(S,T_S)^G=0,\qquad H^1(E,T_E)^G=0.
\tag{6}
\]

Here \(H^1(Z,T_Z)=H^1(S,T_S)\oplus H^1(E,T_E)\); the omitted cross terms vanish because \(H^0(S,T_S)=H^1(S,\mathcal O_S)=0\).

More explicitly,

\[
H^{2,1}(Z)
=
\bigl(H^{2,0}(S)\otimes H^{0,1}(E)\bigr)
\oplus
\bigl(H^{1,1}(S)\otimes H^{1,0}(E)\bigr).
\tag{7}
\]

The first summand has character \(\chi\alpha^{-1}=\alpha^{-2}\). It cannot be invariant. Hence the order \(n\) of the image of \(\alpha\) is neither one nor two.

The differential of a finite affine elliptic action has cyclic image of order \(1,2,3,4,\) or \(6\). Thus

\[
n\in\{3,4,6\}.
\tag{8}
\]

This elementary elliptic fact follows directly from the lattice: a linear multiplier is a root of unity in \(\operatorname{End}(E)\), whose rational algebra has degree at most two. A primitive fourth root forces a lattice homothetic to \(\mathbf Z[i]\), and a primitive third or sixth root forces one homothetic to \(\mathbf Z[\zeta_3]\); these two rings have class number one. Consequently \(j(E)=1728\) or \(0\), respectively.

The second summand of (7) has invariant part \(H^{1,1}(S)_\chi\), which therefore vanishes. Since \(\chi\ne\bar\chi\), the simultaneous character eigenspace in the full K3 cohomology is exactly

\[
H^2(S,\mathbf C)_\chi=H^{2,0}(S).
\tag{9}
\]

Pure translations on \(E\) act trivially on these Hodge spaces. They can also be quotiented out first: volume invariance makes \(\ker(G\to\operatorname{Aut}(S))\) a finite group of pure elliptic translations. Replacing \(E\) by that isogenous quotient leaves \(S\) and the calculation unchanged, and the resulting elliptic curve again has \(j=0\) or \(1728\).

## The rational transcendental plane

By (8), the character field \(K=\mathbf Q(\chi)\) is \(\mathbf Q(i)\) or \(\mathbf Q(\sqrt{-3})\). The sum of the character projectors

\[
e=\frac1{|G|}
\sum_{g\in G}
\bigl(\chi(g)^{-1}+\bar\chi(g)^{-1}\bigr)g^*
\tag{10}
\]

has rational coefficients. Its image \(W_{\mathbf Q}\subset H^2(S,\mathbf Q)\), using (9) and its conjugate, satisfies

\[
W_{\mathbf Q}\otimes\mathbf C
=H^{2,0}(S)\oplus H^{0,2}(S).
\tag{11}
\]

It is a nondegenerate rational plane for the cup-product form. Its rational orthogonal complement has dimension twenty and is entirely of type \((1,1)\). The Lefschetz \((1,1)\) theorem therefore gives

\[
\operatorname{NS}(S)_{\mathbf Q}=W_{\mathbf Q}^{\perp},
\qquad
\rho(S)=20,
\qquad
T(S)_{\mathbf Q}=W_{\mathbf Q}.
\tag{12}
\]

Choose \(g\) for which \(\chi(g)\) is a primitive \(n\)-th root. Its action on this plane generates \(K\). Every rational Hodge endomorphism preserves the two lines in (11), so it commutes with this action; the centralizer of this quadratic-field action on a two-dimensional rational space is \(K\) itself. Hence \(\operatorname{End}_{\rm HS}(T(S)_{\mathbf Q})=K\).

Moreover, \(g^*\) preserves the integral lattice \(T(S)\). Thus its integral Hodge endomorphism order contains \(\mathbf Z[\zeta_n]=\mathcal O_K\), and maximality gives equality. This rules out variation of the endomorphism conductor at the K3-carrier level. It does not, by itself, fix the integral quadratic form on that lattice.

Nothing here asserts that every rigid strict CY3 has a K3–elliptic product cover or admits (1). Nor is an arbitrary smooth model birational to the quotient automatically equipped with the morphism (3). The conclusion retains the actual projective crepant resolution and makes no classification claim for all rigid CY3s.
