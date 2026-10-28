# Numerical data of finite quotients

Date: 2026-10-28. Status: deductions with complete arguments, awaiting independent review.

## Result

Let \(\mathcal B\) be an algebraically bounded collection of members of the class \(\mathcal C\) in the [problem](../input/56-calabi-yau-threefold-deformation-finiteness.md). Let \(\mathcal Q(\mathcal B)\) consist of all free quotients \(X=Y/G\), with \(Y\in\mathcal B\) and \(G\subset\operatorname{Aut}(Y)\) finite.

**Theorem.** Only finitely many isomorphism classes of integral numerical data

\[
\left(\Lambda_X,F_X,c_X\right),\qquad
\Lambda_X=\operatorname{Pic}(X)/\operatorname{torsion},\quad
F_X(D)=D^3,\quad c_X(D)=c_2(X)D,
\tag{1}
\]

occur in \(\mathcal Q(\mathcal B)\).

**Corollary.** The subcollection of quotients with \(\rho(X)=1\) is algebraically bounded and meets finitely many of the specified smooth projective deformation classes. The Picard number of the cover \(Y\) is unrestricted.

The corollary closes a gap explicitly left in the [first cover note](finite-cover-descent.md): a rank-one quotient can have a higher-rank universal cover. The theorem controls its primitive cubic nevertheless. In higher quotient rank, finite numerical data alone is not asserted to prove deformation finiteness.

## Fixed source data

The first cover note proves two inputs used here:

* Every free finite quotient of a member of \(\mathcal C\) is again in \(\mathcal C\), by the holomorphic Lefschetz formula.
* There is a constant \(N=N(\mathcal B)\) bounding the order of every finite subgroup of the automorphism group of every \(Y\in\mathcal B\). The proof includes torsion in \(\operatorname{Pic}(Y)\).

The bounded source families may be stratified into finitely many smooth projective families over connected smooth bases. Integral cup product and Chern classes are invariant under parallel transport. Thus only finitely many triples \((\Lambda,F,c)\) of the form (1) occur for their fibers. The cohomology vanishings identify the free numerical divisor lattice with \(H^2(Y,\mathbf Z)/\operatorname{torsion}\); there is no varying transcendental divisor part.

It is enough to prove the theorem for one such marked source triple. No globally constant marking on the entire family is required: a path to a reference fiber gives a marking, and different choices differ by an integral tensor-preserving map.

## Arithmetic finite-subgroup input

For the fixed triple define the algebraic group over \(\mathbf Q\)

\[
\mathbf H=\{g\in\operatorname{GL}(\Lambda_{\mathbf Q}):F\circ g=F, c\circ g=c\},
\]

and its full integral subgroup

\[
\Gamma=\mathbf H(\mathbf Q)\cap\operatorname{GL}(\Lambda).
\tag{2}
\]

The equations preserving the cubic and linear tensors make \(\mathbf H\) a linear algebraic group over \(\mathbf Q\). Its group (2) is arithmetic, whether or not the actual automorphism image is arithmetic.

We use Borel's finite-subgroup theorem in the form of [Platonov–Rapinchuk, *Algebraic Groups and Number Theory*, Theorem 4.3](https://uva.theopenscholar.com/files/andrei-rapinchuk/files/agnt_english.pdf): the integral points of a linear algebraic group over \(\mathbf Q\) have only finitely many conjugacy classes of finite subgroups. The same general statement, including the algebraic-group hypothesis, is stated explicitly in [Ohashi, *On the Number of Enriques Quotients of a K3 Surface*, §1, before Lemma 1.4](https://www.kurims.kyoto-u.ac.jp/~prims/pdf/43-1/43-1-10.pdf). No reductivity or geometric realization of the conjugating element is assumed here.

Choose representatives

\[
P_1,\ldots,P_s\subset\Gamma.
\tag{3}
\]

For any actual finite group \(G\) on a source, its numerical image \(P\) is a finite subgroup of \(\Gamma\). There is \(\gamma\in\Gamma\) carrying \(P\) to one of (3). Conjugating by \(\gamma\) is only a change of lattice coordinates. It is not asserted to come from an automorphism of \(Y\), to preserve its nef cone, or to identify quotient varieties. It preserves precisely the numerical data needed below.

## Integral descent

Fix a free quotient \(p:Y\to X\) of degree \(n=|G|\le N\). Pullback is injective on the free divisor lattices. Write

\[
M=p^*\Lambda_X\subset\Lambda_Y^P.
\]

The norm line bundle gives the stronger integral sandwich

\[
\boxed{n\Lambda_Y^P\subseteq M\subseteq\Lambda_Y^P.}
\tag{4}
\]

Indeed, if \(u\in\Lambda_Y^P\), choose an actual line bundle \(A\) representing it. It need not be invariant as a line bundle: its transforms may differ by torsion. Nevertheless

\[
p^*\operatorname{Nm}_p(A)\simeq\bigotimes_{g\in G}g^*A
\]

has free numerical class \(nu\). This proves the first inclusion in (4). The second follows from invariance of a pullback. It also proves that the invariant lattice has the same rank as \(\Lambda_X\), without assuming integral descent of every invariant class or an equivariant linearization of \(A\).

Under the identification of \(\Lambda_X\) with \(M\), étaleness and the projection formula give

\[
F_X=\frac1nF_Y|_M,
\qquad
c_X=\frac1nc_Y|_M.
\tag{5}
\]

For the Chern formula, use \(p^*c_2(X)=c_2(Y)\). Both forms in (5) are integral on the actual sublattice \(M\); no assumption that they are integral on the entire invariant lattice is made.

## Finiteness proof

After applying \(\gamma\) from (3), the fixed lattice is one of the finitely many lattices \(\Lambda^{P_i}\). For each \(i\) and \(1\le n\le N\), the intermediate lattices in

\[
n\Lambda^{P_i}\subseteq M\subseteq\Lambda^{P_i}
\tag{6}
\]

are in bijection with subgroups of the finite abelian group \(\Lambda^{P_i}/n\Lambda^{P_i}\). In particular, there are only finitely many possibilities. Restricting \(F/n\) and \(c/n\) to these lattices gives a finite list of candidate triples (1). Actual quotients supply an integral sublist of these candidates.

Taking the union over the finitely many source triples proves the theorem. The numerical kernel of \(G\) is harmless: it affects the bounded integer \(n\), while its finite image \(P\) determines the fixed lattice. The argument never substitutes \(|P|\) for the covering degree.

## Rank-one quotient

Suppose \(\rho(X)=1\). For the relevant representative \(P_i\), write

\[
\Lambda^{P_i}=\mathbf Zv_i,
\qquad M=k\mathbf Zv_i.
\]

Equation (6) gives \(k\mid n\), hence \(1\le k\le n\). Choose the sign of \(v_i\) so that its actual transported ray is ample. This is possible because the invariant line contains the pullback of an ample class on \(X\). In particular \(F(v_i)>0\) for every realized rank-one candidate. If \(H_X\) is a primitive positive generator, equations (5) become

\[
H_X^3=\frac{k^3}{n}F(v_i),
\qquad c_2(X)H_X=\frac{k}{n}c(v_i).
\tag{7}
\]

The line bundle \(H_X\) is ample, since its numerical class is a positive multiple of an ample class. Thus \(\eta(X)=H_X^3\). If \(C\) is the maximum of the finitely many positive values \(F(v_i)\), equation (7) gives

\[
\boxed{\eta(X)\le N^2C.}
\tag{8}
\]

The constants depend on the bounded source collection, which is sufficient. The bounded-volume theorem of Martinelli–Schreieder–Tasin, Corollary 10, now gives algebraic boundedness. As in the preceding notes, finite smooth stratification yields the exact smooth projective deformation relation in the problem. This proves the corollary.

No simply-connectedness assumption on the source was used. In particular, if simply connected covers are known to lie in a bounded collection, all their rank-one free quotients are bounded, even when the covers have higher Picard number.

## Relation to the geometric selector

The [cubic-stabilizer argument](equivariant-cubic-selection.md) controls all quotient ranks when the full source stabilizer is finite, including every source of Picard rank at most two. The present theorem instead permits an infinite arithmetic source stabilizer and controls every quotient's integral cubic and Chern data. Rank one converts those data into an ample selector without any information about the nef cone.

For higher quotient rank, this last conversion is the remaining issue. The finite list in (5) does not mark which cone is nef. It therefore does not produce a uniformly small nef-big class or finitely many smooth deformation types. Nor does arithmetic conjugacy of the images in (3) establish conjugacy of the actual finite actions.

Wilson's fixed-cubic-and-Chern theorem in Picard rank two is stated for simply connected Calabi–Yau threefolds. A nontrivial free quotient is not simply connected, so that theorem is not applied here without a separate extension of its hypotheses. Likewise, the finite numerical list is not promoted to a finite list of diffeomorphism types of nonsimply-connected six-manifolds.

The theorem leaves a more restricted equivariant problem: for quotients of a bounded source collection, only finitely many integral numerical tensors remain, and the unresolved escape must occur through their geometric nef or movable cones. It does not bound arbitrary simply connected covers in the first place.
