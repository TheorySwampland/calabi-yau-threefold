# Bounded stable-head mass selects finitely many actual models

Date: 2026-10-25. Status: a finite-isomorphism theorem for global stable families of bounded mass and generically minimum deformation dimension. The new deduction awaits independent review and uses explicitly separated external moduli inputs. No uniform mass bound or coverage of all Fourier–Mukai partners is obtained.

Continuation: [semistable-head model finiteness](general-semistable-head-model-bound.md) allows globally semistable families that are stable and point-injective only generically, including contracted special loci, for smooth projective threefold sources with trivial canonical bundle. It requires bounded mass and an extension to the proper semistable moduli space; a general head-extension theorem and a uniform mass bound remain open.

The [earlier mass-sublevel theorem](general-partner-conjugacy-bound.md) counts birational partner classes for arbitrary point complexes. A global stable head supplies additional separated moduli geometry. In this branch, bounded mass already counts the actual projective models, in every Picard rank, even when the head has a divisorial excess-deformation locus and does not define an equivalence.

## Finiteness theorem

Fix a smooth projective complex variety \(X\), a numerical Bridgeland stability condition \(\sigma\) satisfying the support property for \(K_{\mathrm{num}}(X)\) and a mass–Hom bound, an integer \(d\ge0\), and \(M>0\). The mass–Hom hypothesis means that for every perfect \(G\) there is a constant \(C_G\) with

\[
\dim\operatorname{Hom}(G,E)\le C_Gm_\sigma(E)
\quad\text{for every }E\in D^b(X).
\tag{1}
\]

**Theorem.** There are only finitely many isomorphism classes of normal integral projective \(d\)-folds \(Y\) admitting a relatively perfect family \(\mathcal A\) on \(X\times Y\) such that:

* every fiber \(A_y\) is \(\sigma\)-stable;
* distinct closed points of \(Y\) give nonisomorphic fibers;
* \(m_\sigma(A_y)\le M\);
* \(\operatorname{ext}^1_X(A_y,A_y)=d\) on a nonempty open subset of \(Y\).

More precisely, each such \(Y\) is the normalization of the reduced structure on an irreducible component of one separated finite-type algebraic space depending only on \(X,\sigma,M\). No injectivity of the Kodaira–Spencer map, nowhere zero volume form, or codimension restriction on the excess-deformation locus is required for this assertion.

The source variety need not be Calabi–Yau, and the family need not be the kernel of a fully faithful functor.

## External moduli input

The passage from (1) to relative stability and finite-type moduli uses [Li–Liu–Liu–Macrì–Perry–Stellari–Zhao, Theorem 8.23](https://arxiv.org/pdf/2607.28411v1#page=56). For a smooth projective variety, a numerical stability condition with mass–Hom is a stability condition over the ground field; in characteristic zero the fixed-class, fixed-phase semistable stack has a proper good moduli space. Lemmas 8.21–8.22 provide semicontinuity of phase endpoints and openness of stability. These are external 2026 preprint inputs, separate from the unit's accepted paper inputs; their proofs are not independently audited here.

We use the stable locus and remove scalar automorphisms. This produces a separated finite-type algebraic space

\[
S_\sigma^{\mathrm{st}}(v,a)
\tag{2}
\]

for fixed numerical class \(v\) and phase \(a\). It can be viewed as the stable open part of the good moduli space. Finite type and the stable separatedness argument are also recorded in [Bayer–Lahoz–Macrì–Nuer–Perry–Stellari, Theorem 21.24 and its proof](https://www.numdam.org/item/10.1007/s10240-021-00124-6.pdf). No assertion that all semistable objects of class \(v\) are stable is needed.

The stable stack is a \(\mathbf G_m\)-gerbe over (2), and its tangent space at the class of \(A\) is \(\operatorname{Ext}^1(A,A)\). These are the scalar-rigidification and deformation statements in [Lieblich, Corollary 4.3.3 and Theorem 3.1.1](https://arxiv.org/pdf/math/0502198v2). A fine universal family on (2) is unnecessary: the given family already defines a classifying map to the stack and then to (2).

## One finite target

The numerical class of a relatively perfect family is locally constant, hence constant on integral \(Y\). Its central charge is therefore constant. As all fibers are stable, their phases lie in one discrete translate of \(2\mathbf Z\). Semicontinuity of both phase endpoints makes this phase locally constant, so all fibers have one common phase \(a\).

Shift the entire family by one integer so that

\[
a\in(0,1].
\tag{3}
\]

This changes neither the parameter variety nor the hypotheses involving mass, self-Ext, and distinctness.

Choose a norm on the numerical lattice. The support property supplies \(c_\sigma>0\) such that every nonzero semistable object satisfies

\[
|Z_\sigma(E)|\ge c_\sigma\|[E]\|.
\tag{4}
\]

Consequently the class of each normalized fiber belongs to the finite set

\[
\mathcal V_M=
\{v\in K_{\mathrm{num}}(X):\|v\|\le M/c_\sigma,\quad
Z_\sigma(v)\in\mathbf R_{>0}e^{i\pi a(v)},\quad a(v)\in(0,1]\}.
\tag{5}
\]

For each class in this set the normalized phase \(a(v)\) is unique. Form the finite disjoint union

\[
S_M=\coprod_{v\in\mathcal V_M}
S_\sigma^{\mathrm{st}}(v,a(v)).
\tag{6}
\]

It is separated and of finite type. Every family in the theorem, after (3), defines a morphism

\[
f:Y\longrightarrow S_M.
\tag{7}
\]

## Recovery of the parameter variety

Because \(Y\) is proper and \(S_M\) is separated over \(\mathbf C\), the graph argument makes \(f\) proper. Distinctness of the fibers makes it injective on closed points. Thus every closed-point fiber has dimension zero. The complement of the quasi-finite locus, if nonempty, would contain a closed point, so \(f\) is quasi-finite everywhere. Properness now makes it finite.

Let \(C\subset S_M\) be the reduced image. Then \(C\) is integral and has dimension \(d\). Choose a closed point \(y\) in the minimum-deformation open subset, and write \(x=f(y)\). The tangent-space identification gives

\[
d=\dim_x C
\le\dim_x S_M
\le\dim T_xS_M
=\operatorname{ext}^1(A_y,A_y)
=d.
\tag{8}
\]

Thus \(S_M\) is regular of dimension \(d\) at \(x\). The closed integral image \(C\) has that same dimension. It contains the unique component through \(x\) locally, and hence is the reduced structure on that entire irreducible component globally.

The finite dominant morphism \(Y\to C\) has generic degree one. In characteristic zero, a larger generic degree would give a finite étale morphism of that degree after shrinking \(C\). A closed complex point in that open subset would then have several preimages, contradicting injectivity.

Therefore \(Y\to C\) is finite birational. Normality of \(Y\) identifies it with the normalization of \(C\). There are only finitely many irreducible components of the finite-type algebraic space \(S_M\), and each reduced integral component has a unique normalization. In particular,

\[
\#\{Y\text{ satisfying the theorem}\}
\le
\#\{\text{\(d\)-dimensional irreducible components of }S_M\}
<\infty.
\tag{9}
\]

This proves the theorem. It also gives non-effective bounded projective presentations: the finite list of projective varieties admits a finite list of very ample Hilbert polynomials. No polarization on the varying \(Y\) was part of the hypothesis.

## Application to the global head

Return to a fixed strict Calabi–Yau threefold \(X\) with \(\sigma\) as above. Suppose a Fourier–Mukai equivalence from a smooth projective threefold \(Y\) has a global common-heart two-stable-factor HN family

\[
A\longrightarrow P\longrightarrow B\boxtimes L,
\qquad
\phi_\sigma(A_y)=a>\phi_\sigma(B)=\beta,
\tag{10}
\]

where \(P_y\) is the image of \(\mathcal O_y\), \(B\) is fixed, and \(L\) is a line bundle on \(Y\). The [global fixed-tail theorem](general-global-factor-determinant.md#rigidity-at-every-point) supplies pairwise distinct heads and an injective Kodaira–Spencer map at every point. Assume also

\[
\operatorname{ext}^1(A_y,A_y)=3
\quad\text{generically}.
\tag{11}
\]

The masses are constant in this global family and satisfy

\[
m_\sigma(A_y)=m_\sigma(P_y)-m_\sigma(B)
<m_\sigma(P_y).
\tag{12}
\]

If \(m_\sigma(P_y)\le M\), the theorem applies to \(A\). Hence only finitely many actual isomorphism classes of \(Y\) occur in this branch, in every Picard rank. Sphericality of \(B\), simplicity or bounded rank of the inverse-tail bundle, vanishing of its excess divisor, and a bound on the separate tail class are unnecessary for this conclusion.

There is a stronger identification in (10). The injective Kodaira–Spencer map makes the finite classifying morphism unramified. It is also universally injective: if its fiber product had a point off the diagonal, the off-diagonal locus would contain a closed complex point, contradicting the all-point distinctness. A proper unramified universally injective morphism is a closed immersion. Thus in the global HN setup

\[
Y\simeq C_{\mathrm{red}}
\tag{13}
\]

for one irreducible component \(C\) of \(S_M\); its reduced structure is already smooth. The ambient stable moduli space can still have nilpotent structure or other components producing excess tangent directions along a divisor. Equation (13) does not assert that this excess vanishes or that the head functor is an equivalence.

## Remaining selection problem

The conclusion strengthens bounded-mass birational finiteness to bounded-mass isomorphism finiteness for the global generically minimal stable-head branch. It applies directly to any such presentation whose optimized point mass is at most \(M\), without changing that presentation or finding a mass-decreasing twist.

Three hypotheses remain substantive. The head must extend stably over the entire proper parameter space; distinctness must hold at every point; and its generic deformation dimension must equal \(\dim Y\). A family defined only on an open subset gives no proper classifying map. Generic injectivity alone can leave contracted exceptional loci. If the head has excess deformation dimension generically, its image can be a proper subvariety of a larger moduli component, and the finite-component count no longer applies.

No uniform upper bound on optimized point mass has been obtained, and no argument here places every partner in (10)–(11). The general deformation-finiteness problem therefore remains unresolved. Within the stated branch, however, the projective-model ambiguity has been removed: an infinite sequence of pairwise nonisomorphic models must have unbounded stable-head mass, and hence unbounded point-image mass in any such global presentations.
