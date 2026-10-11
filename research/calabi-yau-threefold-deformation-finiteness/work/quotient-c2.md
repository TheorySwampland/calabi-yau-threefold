# The second Chern class and finite quotient

Later continuation: [generic-cone folding](quotient-cone-action.md) removes the strict Chern-positivity hypothesis for boundedness of one deformation class itself. Its quotient extension uses a finite-conjugacy condition, with [concrete cone criteria](quotient-cone-criterion.md) and [additional null-face tests](quotient-null-face.md).

Date: 2026-10-12. Status: derived results with complete arguments below, subject to independent review. This note supplies geometric cases of the remaining higher-rank quotient problem in [quotient-family.md](quotient-family.md).

## Result

Use the strict Calabi–Yau convention of the input. The following two mechanisms give algebraic boundedness of finite free quotients in every Picard rank.

1. If the covering threefold has a nonzero semiample numerical class annihilated by its second Chern class, the quotient also has such a class. All resulting finite-fundamental-group quotients are bounded, without a boundedness hypothesis on the covers.
2. Fix finitely many simply connected smooth deformation classes. If the second Chern class is strictly positive on the nonzero classes in each class's very-general nef cone, all covering threefolds in these classes, and all their finite free strict Calabi–Yau quotients, are algebraically bounded.

The second hypothesis concerns the very-general nef cone of a full Kuranishi deformation, not merely the nef cone of one special representative. Neither assertion assumes the cone conjecture.

## Descent of a null class

**Proposition.** Let \(q:Y\to X=Y/G\) be a finite étale quotient of smooth projective threefolds with trivial canonical bundles. Suppose a line bundle \(L\) on \(Y\) is semiample, numerically nonzero, and satisfies
\[
c_2(Y)\cdot c_1(L)=0.
\tag{1}
\]
Then \(X\) has a numerically nonzero semiample line bundle \(A\) with \(c_2(X)\cdot c_1(A)=0\).

**Proof.** Form the norm line bundle
\[
B=\bigotimes_{g\in G}g^*L.
\tag{2}
\]
Its permutation linearization is canonical, so it descends to a line bundle \(A\) on the free quotient, with \(q^*A\simeq B\). All factors in (2) are semiample. Taking a common basepoint-free power shows that \(B\) is semiample.

Semiampleness descends here directly. For a point \(x\in X\), choose a section of a basepoint-free power \(B^k\) which is nonzero at every point of the finite set \(q^{-1}(x)\); such a section exists over \(\mathbb C\). The product of its \(G\)-translates is invariant and nowhere zero on that set, so descends to a section of \(A^{k|G|}\) nonzero at \(x\). Hence \(A^{k|G|}\) is basepoint-free.

Since \(L\) is nef and numerically nonzero, its intersection with the square of an ample divisor is positive. Thus the sum of its nef translates is numerically nonzero, and so is \(A\). Finally, with \(m=|G|\), étaleness gives
\[
m\,c_2(X)\cdot A
=c_2(Y)\cdot B
=\sum_{g\in G}c_2(Y)\cdot g^*L=0.
\tag{3}
\]
This proves the proposition. \(\square\)

**Corollary.** The finite-fundamental-group strict Calabi–Yau threefolds which admit a nontrivial \(c_2\)-contraction form a bounded collection. The same holds for all finite free strict quotients of simply connected covers admitting such a contraction.

**Proof.** A basepoint-free power of \(A\), followed by Stein factorization, gives a contraction \(f:X\to Z\) with \(\dim Z>0\). If \(\dim Z=1\) or \(2\), apply [Engel–Filipazzi–Greer–Mauri–Svaldi, Corollary 8.3](https://arxiv.org/html/2507.00973v1#S8): fibered Calabi–Yau threefolds are bounded.

If \(\dim Z=3\), then \(f\) is birational. It cannot be an isomorphism: an ample \(c_2\)-null class would force \(c_2\) to vanish identically, and then \(X\) would admit a finite étale abelian cover, contrary to finite fundamental group. [Oguiso–Sakurai, Theorem (3.4), preprint pp. 26–27](https://arxiv.org/pdf/math/9909175) classifies the non-isomorphic birational \(c_2\)-contractions by the Klein and Calabi examples \(X_7,X_3\) and the two additional quotient types \(X_{3,1},X_{3,2}\). Their convention includes smooth strict threefolds with nontrivial finite fundamental group.

This is a finite collection of sources up to isomorphism, or, more conservatively, a finite collection from the explicit fixed abelian-threefold constructions in that theorem. The latter also suffices: the linear representations are fixed, and the translation parts lie in the finite kernel of \(1-g_3\), since they commute with the scalar order-three automorphism \(g_3\). There is therefore no unrestricted continuous translation parameter. Combining this finite birational case with the bounded fibered case proves the first assertion; (2)–(3) give the quotient assertion. \(\square\)

The argument requires an actual semiample class. Existence of a nonzero real nef \(c_2\)-null class does not supply it. [Oguiso's 2024 report, Question 0.9 and Conjecture 0.10](https://arxiv.org/html/2407.17297v1) explicitly separates rationality of a null nef direction from semiampleness of an integral nef divisor. These are not silently assumed here.

## A compact slice of the generic nef cone

Let \(\Lambda\) be the free part of the Picard lattice of a strict Calabi–Yau threefold, \(F(v)=v^3\), and \(c(v)=c_2\cdot v\). The following elementary observation is the quantitative ingredient.

**Lemma.** If \(C\subset\Lambda_{\mathbb R}\) is a closed cone with nonempty interior and
\[
c(v)>0\quad\text{for every }v\in C\setminus\{0\},
\tag{4}
\]
then \(K=C\cap\{c=1\}\) is compact. Consequently:

* For each \(a>0\), \(C\cap\Lambda\cap\{c\le a\}\) is finite.
* The group
  \[
  \Gamma(C,c)=\{\gamma\in\operatorname{GL}(\Lambda):\gamma C=C,\ c\circ\gamma=c\}
  \tag{5}
  \]
  is finite.
* There is a finite constant \(M\) such that
  \[
  F(v)\le M\,c(v)^3\qquad(v\in C).
  \tag{6}
  \]

**Proof.** An unbounded sequence in \(K\), normalized to norm one, would have a subsequence converging to a nonzero point of \(C\cap\ker c\), contradicting (4). The first assertion follows from compactness. For the second, choose a real basis consisting of integral vectors in the interior of \(C\); each basis vector has only finitely many possible images under (5), by the first assertion. For the third take the maximum of \(F\) on \(K\) and use homogeneity. \(\square\)

The compactness observation is also [Oguiso–Peternell, *Calabi–Yau threefolds with positive second Chern class*, Lemma (1.3)](https://intlpress.com/api/bgcloud-front/resource/pdf/volume/1805786902546571265-1805786902546571265-5fe215890b0ca28d8e9b8695af478bbd.pdf). The explicit norm estimate below is the additional quotient application.

## Transport within a deformation class

For a full Kuranishi neighborhood of a strict Calabi–Yau threefold, Picard classes identify by parallel transport. There is a common nef cone away from a countable union of proper closed analytic subsets. Denote this very-general cone by \(C\).

These local generic cones transport consistently through a chain of overlapping Kuranishi neighborhoods. Indeed, after shrinking, the Kuranishi family at one point is again a Kuranishi family at each neighboring fiber by openness of versality. On the overlap of two such neighborhoods one can choose a point outside both countable exceptional unions, so the two generic cones identify there. Iterating along a deformation chain gives one cone \(C\) in a fixed lattice, with possible ambiguity only from parallel-transport monodromy preserving \(C\). This argument does not assert that every special fiber has nef cone \(C\).

The needed local results are recorded in [Lutz, Proposition 3.1, Lemma 3.3, Proposition 3.10, and Corollary 4.14](https://arxiv.org/html/2410.05949v3#S3). They give
\[
\operatorname{Nef}(Y)
=C\cap\bigcap_{E\in\Delta_Y^{\mathrm{sm}}}
\{v:v\cdot\ell_E\ge0\},
\tag{7}
\]
where each associated integral reflection
\[
\sigma_E(v)=v+(v\cdot\ell_E)[E]
\tag{8}
\]
preserves \(C\). These are the small Wilson reflections from elliptic quasi-ruled surfaces. Their monodromy realization in [Lutz, §4.5](https://arxiv.org/html/2410.05949v3#S4.SS5) shows that they also preserve \(c\) and \(F\).

**Proposition.** If (4) holds for the very-general cone of one simply connected strict Calabi–Yau deformation class, all threefolds in that class form an algebraically bounded collection.

**Proof.** After the preceding transport, every reflection (8) belongs to the finite group (5). Its fixed hyperplane is \(\ell_E^\perp\). There are therefore only finitely many possible hyperplanes in (7), and only two choices of closed half-space for each one. In particular, (7) gives finitely many possible nef cones under these markings.

For a stronger polarization statement, choose one integral class \(a\in\operatorname{int}C\) outside the fixed hyperplanes of every reflection in \(\Gamma(C,c)\). This is possible because there are only finitely many such hyperplanes. [Lutz, Theorem 1.4(1)](https://arxiv.org/html/2410.05949v3#S1) supplies, for each threefold \(Y\), an element \(w\in W_Y^{\mathrm{sm}}\) with \(w(a)\in\operatorname{Nef}(Y)\cap\operatorname{Big}(Y)\). The class \(w(a)\) still lies in \(\operatorname{int}C\) and avoids all the reflection hyperplanes: the collection of reflections in \(\Gamma(C,c)\) is invariant under conjugation. Formula (7) consequently makes \(w(a)\) ample. Here strict inequalities imply interior because the possible hyperplanes form a finite set.

Write \(H_Y\) for an actual line bundle of class \(w(a)\). Such a line bundle exists by \(\operatorname{Pic}(Y)\simeq H^2(Y,\mathbb Z)\); the free lattice has no torsion in the simply connected case. Since small Wilson elements are monodromy operators, they preserve the cubic and \(c_2\) form. Thus the single pair
\[
(H_Y^3,c_2(Y)\cdot H_Y)=(F(a),c(a))
\tag{9}
\]
works throughout the deformation class. The possible marked classes \(w(a)\) lie in the finite orbit \(\Gamma(C,c)a\).

Riemann–Roch gives one Hilbert polynomial for these polarizations. Taking \(10H_Y\), which is very ample by the uniform Calabi–Yau threefold very-ampleness result already sourced in [finite-quotient.md](finite-quotient.md), places all threefolds in one Hilbert scheme. This proves algebraic boundedness. \(\square\)

Only the small Wilson group is used. The big Wilson group involves actual flops and need not preserve the cubic or second Chern form; replacing the small group by the big group in this proof would be unjustified.

## Bounding the quotient polarization

**Proposition.** Under the hypotheses of the preceding proposition, all finite free strict Calabi–Yau quotients of members of that deformation class are algebraically bounded.

**Proof.** The established order theorem in [finite-quotient.md](finite-quotient.md) supplies \(m=|G|\le B\), with \(B\) depending only on the covering lattice and its cubic and \(c_2\) form. Choose the ample line bundle \(H_Y\) from (9), and norm it:
\[
q^*A=B_G=\bigotimes_{g\in G}g^*H_Y.
\tag{10}
\]
The bundle \(A\) is ample. Its covering class \(b_G=c_1(B_G)\) lies in \(\operatorname{Nef}(Y)\subset C\), so (6) gives
\[
\begin{aligned}
c_2(X)\cdot A&=c(a),\\
A^3&=\frac{F(b_G)}m
\le\frac{M\,c(b_G)^3}m
=M\,m^2c(a)^3
\le M B^2c(a)^3.
\end{aligned}
\tag{11}
\]
The two integers determining the quotient's Hilbert polynomial are bounded. The same uniform very-ampleness argument supplies finitely many Hilbert schemes, proving the claim. \(\square\)

There is also a version requiring less global deformation theory. For a given smooth projective finite-type source family with relative ample bundle \(H\), assume that the second Chern class is positive on the geometric generic nef cone of each irreducible base component. Parallel transport has finite image on \(H^2\): it fixes \(H\), preserves the form \(u,v\mapsto u v H\), and acts on the negative-definite orthogonal complement of \(H\). After marking by a finite cover, each special nef cone lies inside the generic cone by specialization of curves. Compactness and (11) then bound all quotients directly, without the finite-hyperplane argument.

## Remaining case

These conclusions do not show that the second Chern class is positive on every generic nef cone, and do not convert a real null nef direction into a semiample divisor. A residual higher-rank action problem can therefore occur only outside the two established mechanisms: its covering deformation class has a nontrivial generic nef \(c_2\)-null face, while the particular cover has no known nonzero semiample \(c_2\)-null class that can be normed.

In particular, the null-class route is stable under finite free quotient even when the original fibration is not \(G\)-equivariant. The norm may increase its Iitaka dimension, but the birational \(c_2\)-contraction classification handles that case.
