# The residual Lorentz stabilizer

Date: 2026-10-12. Status: proved group dichotomy and numerical-geometric consequence; the semiampleness step stated at the end is separate and is not asserted here.

The residual rank-four case in [quotient-rank-four-group.md](quotient-rank-four-group.md) has a useful dichotomy. Either its generic-cone stabilizer is virtually cyclic, which already closes the finite-quotient reduction, or its second-Chern-null face spans the whole Chern hyperplane and contains integral nef divisors of numerical dimension two in its relative interior. The latter assertion uses symmetries of the generic nef cone; it does not require those symmetries to come from biregular automorphisms. Among finite cohomological images, only an order-two reflection remains beyond the existing kernel and rank-two quotient results.

## Setup

Let \(\Lambda\) be a rank-four lattice, \(V=\Lambda_{\mathbb Q}\), and suppose the intersection cubic and nonzero Chern linear form satisfy
\[
F=cQ,\qquad W=\ker c,\qquad
\operatorname{signature}(q)=(1,2),\quad q=Q|_W.
\tag{1}
\]
Completing the square over \(\mathbb Q\) gives coordinates
\[
V=\mathbb Qe\oplus W,\qquad t=c,\qquad
F(t,w)=t\bigl(q(w)+\delta t^2\bigr).
\tag{2}
\]
Every rational linear transformation preserving \(F,c\) fixes \(e\) and acts orthogonally on \(W\). This is the calculation in [quotient-rank-four-group.md](quotient-rank-four-group.md#the-nondegenerate-quadratic-case).

Let \(C\) be the very-general nef cone of the covering deformation class and write
\[
\Gamma=\{g\in\operatorname{GL}(\Lambda):
gC=C,\ F\circ g=F,\ c\circ g=c\}.
\tag{3}
\]
Restriction to \(W\) embeds \(\Gamma\) in \(O(q)(\mathbb R)\) as a discrete subgroup. Indeed, (2) determines the full transformation from its restriction, and integral matrices form a discrete set in \(\operatorname{End}(V_{\mathbb R})\).

## The group dichotomy

**Lemma.** Let \(\Gamma\) be any integral subgroup as in (2), and put \(\Gamma_0=\Gamma\cap SO^+(q)\). If \(\Gamma_0\) contains no hyperbolic element, then \(\Gamma\) is virtually cyclic. No finite-generation hypothesis is needed.

Here \(SO^+(1,2)\simeq PSL_2(\mathbb R)\); “hyperbolic” means an element with real eigenvalues \(1,\lambda,\lambda^{-1}\) on \(W\), where \(\lambda>1\). The subgroup \(\Gamma_0\) has index at most four in \(\Gamma\).

**Proof.** Identify \(\Gamma_0\) with a discrete subgroup of \(PSL_2(\mathbb R)\).

Suppose first that \(\Gamma_0\) contains a nonidentity parabolic element. Conjugate its fixed point to infinity and write a representative as
\[
U=\begin{pmatrix}1&s\\0&1\end{pmatrix},\qquad s\ne0.
\]
If some \(g=\left(\begin{smallmatrix}a&b\\d&e\end{smallmatrix}\right)\) moves infinity, then \(d\ne0\). Put \(V=gUg^{-1}\). A direct calculation gives
\[
\operatorname{tr}(U^nV^n)=2-n^2s^2d^2.
\tag{4}
\]
For sufficiently large \(n\), the absolute value of this trace exceeds two, producing a hyperbolic element of \(\Gamma_0\), a contradiction. Thus every element fixes infinity. An upper triangular matrix with unequal absolute diagonal entries is hyperbolic. The absence of such elements means that every element of \(\Gamma_0\) is a translation in the upper half-plane. A discrete additive subgroup of \(\mathbb R\) is cyclic, so \(\Gamma_0\simeq\mathbb Z\).

Suppose next that \(\Gamma_0\) has no nonidentity parabolic element either. Every nonidentity element is then elliptic. An infinite-order elliptic element has powers accumulating at the identity in its compact rotation subgroup, which contradicts discreteness. Hence every element of \(\Gamma_0\) has finite order.

The level-three congruence kernel in \(\operatorname{GL}(\Lambda)\) is torsion-free. To recall the elementary argument, a nontrivial torsion element would have a nontrivial power of prime order \(p\), say \(A=I+3^sB\), with \(s\ge1\) and \(B\not\equiv0\pmod3\). The expansion of \(A^p=I\), reduced after division by \(3^s\) when \(p\ne3\), gives \(pB\equiv0\pmod3\). When \(p=3\), division by \(3^{s+1}\) gives \(B\equiv0\pmod3\). Both are contradictions. Reduction modulo three therefore embeds the torsion group \(\Gamma_0\) into the finite group \(\operatorname{GL}(\Lambda/3\Lambda)\). Thus \(\Gamma_0\) is finite. In either case \(\Gamma\) is virtually cyclic. \(\square\)

In particular, the no-hyperbolic case has finitely many conjugacy classes of finite subgroups, by the virtually-polycyclic argument proved in [quotient-solvable.md](quotient-solvable.md). The chamber-folding theorem of [quotient-cone-action.md](quotient-cone-action.md#result) therefore makes all finite free strict quotients of the covering deformation class algebraically bounded in this case.

## A hyperbolic symmetry produces a rational null divisor

**Proposition.** Suppose \(\Gamma\) in (3) contains a hyperbolic element after passage to \(\Gamma_0\). Then a very-general member \(Y\) of the covering deformation class has a nonzero integral nef class \(L\) satisfying
\[
c_2(Y)\cdot L=0,\qquad L^3=0,\qquad L^2\cdot H>0
\tag{5}
\]
for every ample \(H\). Consequently \(\nu(L)=2\).

**Proof.** Let \(g\in\Gamma_0\) be hyperbolic. Its action on \(W_{\mathbb R}\) has eigenvalues \(\lambda,1,\lambda^{-1}\), with \(\lambda>1\), and the rational plane
\[
U=\operatorname{im}(g-I)|_W
\tag{6}
\]
is the sum of the expanding and contracting eigenlines. The restriction \(q|_U\) is nondegenerate of signature \((1,1)\). Denote the two real eigenlines by \(\mathbb Rr_+,\mathbb Rr_-\).

Choose \(H\in\operatorname{int}C\) whose projections to both eigenlines are nonzero; the complement of the two forbidden linear hyperplanes meets the open cone. Because \(g\) and \(g^{-1}\) preserve \(C\), the limits
\[
\lim_{n\to\infty}\lambda^{-n}g^nH,\qquad
\lim_{n\to\infty}\lambda^{-n}g^{-n}H
\tag{7}
\]
are nonzero elements of \(C\cap W\) on the respective eigenlines. Choose \(r_+,r_-\) to be these limits. Both satisfy \(q(r_\pm)=0\), since a nonunit eigenvalue of an orthogonal transformation has isotropic eigenvectors.

For any \(v\in C\cap W\) and ample \(H_0\), polarization of (2) gives
\[
3v^2\cdot H_0=c(H_0)q(v).
\tag{8}
\]
The left side is nonnegative by nefness and \(c(H_0)>0\). Thus \(q\ge0\) on \(C\cap W\). Applying this to \(r_++r_-\), and using that the two distinct isotropic lines of the nondegenerate Lorentz plane \(U\) pair nontrivially, gives
\[
q(r_++r_-)>0.
\tag{9}
\]
Every point in the relative interior of the sector \(\mathbb R_{\ge0}r_++\mathbb R_{\ge0}r_-\) likewise has positive \(q\).

The plane \(U\) is rational by (6), so rational points are dense in it. Its open sector therefore contains a nonzero rational class \(L\); multiply by a positive integer to make \(L\in\Lambda\). The sector is contained in \(C\cap W\), so \(L\) is nef on a very-general representative, has \(c(L)=0\), and satisfies \(q(L)>0\). Equations (2) and (8) give (5). For a strict Calabi–Yau threefold, integral degree-two classes are first Chern classes of line bundles, so the class is an actual nef divisor class. \(\square\)

The argument requires preservation of the whole common generic cone, not a choice of polarization fixed by \(g\). It also avoids any claim that a rational eigenvector exists: the two eigenlines can be irrational, while their sum \(U\) is rational and contains the required rational interior points.

## A nonelementary action fills the null hyperplane

Write \(K=C\cap W\). Equation (8) shows that \(q\ge0\) on \(K\). If a hyperbolic element exists, the preceding construction gives a timelike point of \(K\). Convexity then forces all nonzero points of \(K\) into one component of the closed Lorentz cone: a timelike point and a null or timelike point in the opposite component would have a spacelike positive linear combination, contradicting \(q\ge0\). Call that component the future cone.

**Theorem.** If \(\Gamma\) is not virtually cyclic, then
\[
\operatorname{span}_{\mathbb R}(C\cap\ker c)=\ker c.
\tag{10}
\]
Moreover, \(\operatorname{relint}K\) contains a rational timelike point, which can be scaled to an integral nef divisor \(L\) with \(c_2L=L^3=0\) and \(\nu(L)=2\).

**Proof.** By the group lemma, \(\Gamma_0\) contains a hyperbolic element \(g\). Let \(r_+,r_-\in K\) be its two future isotropic rays, as constructed in (7). If \(\Gamma\) preserves their unordered pair, its subgroup fixing both rays has finite index and is conjugate into the one-parameter diagonal group, up to the finite action on the orthogonal spacelike line. Discreteness makes the parameter subgroup cyclic. Then \(\Gamma\) would be virtually cyclic, contrary to hypothesis.

Consequently the \(\Gamma\)-orbit of this pair contains at least three distinct isotropic rays in \(K\). Any three distinct isotropic rays in a three-dimensional Lorentz space are linearly independent: the nondegenerate projective conic \(q=0\) meets a projective line in at most two points. Thus \(K\) spans \(W\).

The positive hull of three such rays has nonempty interior in \(W\), lies in \(K\), and has timelike interior. As \(W\) is rational, this open set contains rational points. Scaling one gives the asserted integral \(L\). Equations (2) and (8) again give its numerical properties. \(\square\)

Equivalently, a null face that does not span the Chern hyperplane forces \(\Gamma\) to be virtually cyclic. A single hyperbolic element alone gives only the rational two-plane construction; the full-dimensional conclusion uses the failure of virtual cyclicity.

## The finite cohomological image

Assume now that \(\Gamma\) is not virtually cyclic, so the preceding theorem applies. Every finite subgroup \(P\subseteq\Gamma\) preserves the future Lorentz cone in \(W\). Averaging a future timelike vector over \(P\) gives a future timelike fixed vector \(u\). The negative-definite plane \(u^\perp\) is \(P\)-invariant, and restriction embeds \(P\) in its orthogonal group \(O(2)\). The fixed line \(\mathbb Qe\) in (2) is present for every \(P\).

This gives the complete dimension classification:

| Image \(P\) | Action on the negative plane | \(\dim V^P\) |
| --- | --- | --- |
| Trivial | Identity | \(4\) |
| One reflection, \(P\simeq C_2\) | Eigenvalues \(1,-1\) | \(3\) |
| Every other nontrivial finite image | Contains a nonidentity rotation | \(2\) |

Indeed, the rotation subgroup of a finite subgroup of \(O(2)\) is cyclic. If it is nontrivial, it has no nonzero fixed vector in the plane. If it is trivial, two distinct reflections cannot occur, since their product is a nonidentity rotation. Thus only the trivial group and a single reflection remain. This proof includes all cyclic and dihedral possibilities without an assumption that the deck action is faithful on \(H^2\).

For a free strict Calabi–Yau quotient \(Y\to X=Y/G\), let \(P\) be the image of \(G\) on \(H^2(Y,\mathbb Q)\). Transfer gives
\[
\rho(X)=\dim H^2(Y,\mathbb Q)^G=\dim V^P.
\tag{11}
\]
Consequently:

* The trivial-image case is algebraically bounded by the cohomological-kernel result in [quotient-cone-action.md](quotient-cone-action.md#the-cohomologically-trivial-kernel).
* Every nontrivial image other than a single reflection gives \(\rho(X)=2\). The fixed-cover rank-two quotient theorem in [quotient-family.md](quotient-family.md#rank-two-quotient-consequence) gives finitely many deformation classes. The generic-cone folding theorem then makes that finite collection algebraically bounded.
* The only remaining image is \(P\simeq C_2\), acting on \(V\) with eigenvalues \((1,1,1,-1)\), and the quotient has Picard number three. This assertion concerns the cohomological image: the actual deck group need not have order two, and its extension by the cohomological kernel need not split.

No Euler-characteristic assumption enters this classification. In particular, zero Euler characteristic does not exclude the reflection image by a parity argument.

## What remains

This note proves the following alternative for the residual rank-four case:
\[
\begin{aligned}
&\Gamma\text{ is virtually cyclic and the finite-quotient reduction closes};\quad\text{or}\\
&\operatorname{span}(C\cap\ker c)=\ker c,
\text{ with rational timelike nef classes in its relative interior}.
\end{aligned}
\tag{12}
\]

If a class in the second case is semiample, it defines a second-Chern-null fibration. The boundedness and descent consequences of such a fibration are recorded in [quotient-c2.md](quotient-c2.md). Semiampleness is not automatic from nefness and numerical dimension alone. A separate geometric argument must verify a semiampleness theorem's hypotheses, including any condition needed to carry the class to special covering members, or supply finite-subgroup conjugacy finiteness without passing through a fibration. For the quotient reduction, the finite-image classification narrows the outstanding action to a cohomological reflection.

Finite generation of \(\Gamma\) would itself suffice: a finitely generated Fuchsian group has only finitely many conjugacy classes of maximal finite subgroups, each cyclic, and therefore only finitely many conjugacy classes of finite subgroups. One primary source is [Bridson–Conder–Reid, *Determining Fuchsian groups by their finite quotients*, §5, proof of Theorem 5.1, and §6](https://people.maths.ox.ac.uk/bridson/papers/BCR/BCR2013.pdf), where the finite cyclic factors and orbifold periods are identified with these maximal-finite conjugacy classes. Such groups are word-hyperbolic: the compact case is a compact hyperbolic orbifold group, and the noncompact finitely generated case is a finite free product of cyclic groups and a finitely generated free group. A finite extension remains word-hyperbolic and has finitely many finite-subgroup conjugacy classes. Thus the finite-index passage from \(\Gamma_0\) to \(\Gamma\) also causes no problem here. No finite-generation result for the present \(\Gamma\) is proved here.

The arithmeticity of the full integral group does not replace this missing input. For example, an index-three subgroup of \(PSL_2(\mathbb Z)\simeq C_2*C_3\) is \(C_2*C_2*C_2\). The kernel of the homomorphism to \(C_2*C_2\) that kills the third factor is the free product of infinitely many conjugates of that factor, indexed by \(C_2*C_2\). The involutions in its distinct factors are pairwise nonconjugate. Through the adjoint action on integral trace-zero matrices, this gives a discrete integral Lorentz subgroup with infinitely many conjugacy classes of finite subgroups. This example establishes the limitation of an arbitrary-subgroup argument; it is not claimed to be the generic-cone stabilizer of a Calabi–Yau threefold.
