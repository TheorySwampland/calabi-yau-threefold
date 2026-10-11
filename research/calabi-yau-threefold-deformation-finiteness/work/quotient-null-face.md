# A null face and a finite quotient

Date: 2026-10-12. Status: derived sufficient criteria, with proofs below; subject to independent review. This note extends the actual semiample-class mechanism in [quotient-c2.md](quotient-c2.md). No general nef semiampleness statement is assumed.

## Result

Let \(Y\) be a simply connected smooth strict Calabi–Yau threefold. Write
\[
\Lambda=\operatorname{Pic}(Y),\qquad V=\Lambda_{\mathbb R},\qquad
F(v)=v^3,\qquad c(v)=c_2(Y)\cdot v,
\]
and let
\[
q_v(u,w)=vuw,\qquad H(v)=\det(q_v).
\tag{1}
\]
The zero locus of \(H\) is independent of the integral basis used in (1). For rank three it is the Hessian curve of the ternary cubic, up to a nonzero scalar. The form \(c\) is nonzero, since \(Y\) has finite fundamental group.

Three sufficient criteria follow.

1. If the full very-general nef cone of a smooth deformation class contains a rational class \(b\) with \(c(b)=0\) and \(F(b)>0\), every member of that class has an actual big semiample \(c_2\)-null line bundle. All its finite free strict Calabi–Yau quotients are bounded. One concrete sufficient condition is that the generic null face has codimension one and \(c\) does not divide \(F\).
2. If \(e(Y)\ne0\) and \(Y\) has a nonzero rational nef class \(l\) with \(F(l)=c(l)=0\) and \(H(l)\ne0\), that class is semiample. All finite free strict Calabi–Yau quotients of all such \(Y\) are bounded, without fixing the deformation class of the cover.
3. In Picard rank three, suppose \(e(Y)\ne0\), the actual nef \(c_2\)-null face is nonzero, \(F|_{\ker c}\not\equiv0\), and there is no nonzero real \(v\) satisfying
   \[
   F(v)=c(v)=H(v)=0.
   \tag{2}
   \]
   If some finite group of automorphisms of \(Y\) has nontrivial image on \(H^2(Y,\mathbb Z)\), then \(Y\) has a nonzero semiample \(c_2\)-null line bundle. Consequently all finite free strict Calabi–Yau quotients of all such covers are bounded. A convenient sufficient numerical hypothesis for (2) and \(F|_{\ker c}\not\equiv0\) is that the ternary cubic is smooth and the line \(c=0\) avoids its real inflexion points.

In each occurrence, “bounded” means algebraically bounded, using the established norm argument, fibered boundedness, and birational \(c_2\)-contraction classification in [quotient-c2.md](quotient-c2.md#descent-of-a-null-class). The third criterion only needs the existence of a finite action with nontrivial cohomological image; once it produces the line bundle, any finite free strict quotient is covered by the same norm argument.

## A big class on the generic face

Let \(C\subset V\) be the full very-general nef cone of a simply connected smooth deformation class, marked and transported as in [quotient-c2.md](quotient-c2.md#transport-within-a-deformation-class). Put \(K=C\cap\ker c\).

**Lemma.** Suppose \(W=\operatorname{span}_{\mathbb R}K\) is a rational subspace and \(F|_W\not\equiv0\). Then \(K\) contains a rational class \(b\) with \(F(b)>0\).

**Proof.** The convex cone \(K\) has nonempty relative interior in \(W\), and \(F\ge0\) on \(K\) because its classes are nef on a very-general fiber. A polynomial that is not identically zero on \(W\) cannot vanish on this relative interior. Thus some relatively open subset of \(K\) has \(F>0\). Rational points are dense in \(W\), giving the required \(b\). \(\square\)

If \(\dim K=\dim V-1\), then \(W=\ker c\) is rational. In this case \(F|_W\not\equiv0\) is equivalent to the linear polynomial \(c\) not dividing \(F\). For example, an irreducible cubic has no such factor. This establishes the stated facet criterion.

**Proposition.** Any rational \(b\in C\) with \(c(b)=0\) and \(F(b)>0\) gives an actual big semiample null class on every member \(Y\) of the deformation class.

**Proof.** Apply [Lutz, Theorem 1.4(1)](https://arxiv.org/html/2410.05949v3#S1): the actual nef-and-big cone is a fundamental domain for the small Wilson group \(W_Y^{\mathrm{sm}}\) acting on the very-general nef-and-big cone. Hence some \(w\in W_Y^{\mathrm{sm}}\) sends \(b\) to an actual nef-and-big class on \(Y\). The small Wilson transformations are integral monodromy transformations, by [Lutz, §4.5](https://arxiv.org/html/2410.05949v3#S4.SS5), and preserve \(F\) and \(c\). After clearing denominators, \(w(b)\) is the class of a big nef line bundle \(L\) with \(c_2(Y)\cdot L=0\). The basepoint-free theorem makes \(L\) semiample. The null-class quotient proposition from [quotient-c2.md](quotient-c2.md#descent-of-a-null-class) now applies. \(\square\)

This uses the big part of Lutz's theorem exactly as stated. It does not transport a class of numerical dimension one or two from the generic nef cone to a special fiber, and it does not replace the small Wilson group by the big Wilson group.

## A nonbig class with nondegenerate cup product

The precise published input is [Liu–Svaldi, *Rational curves and strictly nef divisors on Calabi–Yau threefolds*, Theorem 1.3 (= Theorem 4.2), p. 1582](https://ems.press/content/serial-article-files/26684). For a simply connected Calabi–Yau threefold and a nef divisor \(L\) of numerical dimension two, let \(S_1,\ldots,S_r\) be the prime divisors with \(L|_{S_j}\equiv0\), and let \(g_j\) be the irregularity of a resolution of \(S_j\). The theorem makes \(L\) semiample when
\[
\frac{e(Y)}2\ne\sum_{j=1}^r(1-g_j).
\tag{3}
\]
The convention is simply connected, which is satisfied by the cover \(Y\); no extension of this theorem to its quotient is needed. In particular, if \(e(Y)\ne0\) and there are no such prime divisors, the conclusion holds. The published theorem removes the extra logarithmic-bundle positivity hypotheses of the earlier Lazić–Oguiso–Peternell result.

**Proposition.** Suppose \(e(Y)\ne0\), and \(l\in\Lambda_{\mathbb Q}\setminus\{0\}\) is nef with
\[
F(l)=c(l)=0,\qquad H(l)\ne0.
\tag{4}
\]
Then a line bundle of a positive integral multiple of \(l\) is semiample.

**Proof.** Clear denominators and write \(L\) for the resulting line bundle. The linear map
\[
V\longrightarrow V^*,\qquad u\longmapsto q_l(u,-)
\tag{5}
\]
is injective. If \(l^2\equiv0\), then \(q_l(l,-)=0\), so (5) would imply \(l=0\). Therefore \(l^2\not\equiv0\); together with \(F(l)=0\) this gives \(\nu(L)=2\).

Now suppose \(S\) were a prime divisor with \(L|_S\equiv0\). For every divisor class \(u\), restriction to \(S\) gives
\[
q_l([S],u)=l[S]u=0.
\]
Injectivity of (5) would give \([S]=0\) in \(V\). This contradicts \(S\cdot A^2>0\) for an ample divisor \(A\). Thus no such prime divisor exists. Apply (3) with \(r=0\). \(\square\)

The test \(H(l)\ne0\) is sufficient, not necessary. If \(H(l)=0\), the full criterion (3) can still apply after determining the orthogonal prime divisors. Conversely, \(e(Y)\ne0\) and \(\nu(L)=2\) alone are not being substituted for (3).

## Rationality forced by a finite action

**Lemma.** Let \(V_{\mathbb Q}\) have dimension three, let \(0\ne c\in V_{\mathbb Q}^*\), and let \(C\subset V_{\mathbb R}\) be a pointed closed convex cone. Suppose \(C\cap\ker c\) is a nonzero ray. If a finite subgroup of \(\operatorname{GL}(V_{\mathbb Q})\) preserves \(C\) and \(c\) and has nontrivial image, that ray is rational.

**Proof.** Suppose instead that the ray is irrational, and choose its nonzero generator \(v\). Each finite-order element \(g\) preserves the ray, so \(g(v)=\lambda v\) with \(\lambda>0\). Finite order forces \(\lambda=1\).

Set \(W=\ker c\). The rational subspace \(\ker(g-I)\cap W\) contains \(v\). Since \(W\) has rational dimension two and \(v\) is not on a rational line, this subspace is all of \(W\). Thus \(g\) fixes \(W\) pointwise. Preservation of \(c\) means that \(g\) also acts trivially on \(V/W\). Consequently \(g=I+N\) with \(N(V)\subset W\), \(N(W)=0\), and \(N^2=0\). If \(g\) has order \(m\), then \(I=g^m=I+mN\), so \(N=0\). Every \(g\) would be trivial, a contradiction. \(\square\)

The rank-three assumption matters: an irrational ray inside a rational hyperplane of larger dimension need not have that whole hyperplane as its smallest rational envelope.

There is also a general invariant-rank observation. For any finite group preserving the nef cone and \(c\), averaging a nonzero nef null class gives a nonzero invariant nef null class; positivity against the square of an invariant ample class prevents cancellation. An invariant ample class has positive \(c\)-degree. Hence a nonzero actual null face forces
\[
\dim V^G\ge2.
\tag{6}
\]
For a rank-three cover with nontrivial cohomological action this gives \(\dim V^G=2\). For a free action, transfer identifies this dimension with \(\rho(Y/G)\). Although quotient rank two was already treated with fixed covering forms in [quotient-family.md](quotient-family.md), the semiampleness argument below yields boundedness without fixing those forms.

## The rank-three action criterion

**Theorem.** Let \(Y\) have Picard rank three and \(e(Y)\ne0\). Assume its actual null face
\[
K_Y=\operatorname{Nef}(Y)\cap\ker c
\]
is nonzero, \(F|_{\ker c}\not\equiv0\), and (2) holds. If a finite automorphism group has nontrivial image on \(H^2(Y,\mathbb Z)\), then \(Y\) possesses a nonzero semiample \(c_2\)-null line bundle.

**Proof.** Since \(c\ne0\), the nonzero face \(K_Y\) has dimension one or two.

If its dimension is two, it spans the rational plane \(\ker c\). The relative-interior argument from the first lemma, applied to the actual nef cone, produces a rational \(b\in K_Y\) with \(F(b)>0\). A positive integral multiple is big and nef, hence semiample.

If its dimension is one, the finite-action lemma makes it rational. Choose a nonzero rational generator \(l\). If \(F(l)>0\), use the big-and-nef case again. Otherwise \(F(l)=0\), since \(l\) is nef. Assumption (2) gives \(H(l)\ne0\), and (4) applies. \(\square\)

For a smooth ternary cubic, the common points of the cubic and its Hessian are precisely the inflexion points; see the real normal form and Hessian calculation in [Wilson, §1](https://arxiv.org/html/2011.12876v3#S1). Thus smoothness of \(F=0\) and avoidance of its real inflexion points by \(c=0\) imply (2). Smoothness also makes the cubic irreducible, so \(F|_{\ker c}\not\equiv0\). These supply the stated convenient special case, but the theorem also permits singular cubics whose bad locus misses the line \(c=0\).

**Corollary.** All finite free strict Calabi–Yau quotients of covers satisfying this theorem are algebraically bounded.

**Proof.** Norm the semiample null line bundle across the desired finite group. The result descends as a nonzero semiample null line bundle on the quotient, so the bounded null-contraction result of [quotient-c2.md](quotient-c2.md#descent-of-a-null-class) applies. \(\square\)

## Limit

The big-class criterion concerns the full generic nef cone and therefore covers every member of a deformation class. The nonbig criterion and the finite-action theorem concern the actual nef cone of the cover under consideration. They do not establish that a nonbig generic null direction is nef on every special cover.

An irrational null ray in rank three forces finite cohomological actions to be trivial, but does not by itself produce a line bundle. In higher rank it only forces such actions to fix the rational envelope of that ray. The residual cases also include \(e(Y)=0\), intersection with the Hessian at a nonbig null class, and numerical-dimension-one null classes when the cubic is singular.

The original Lazić–Oguiso–Peternell theorem is explicitly restricted to Picard rank two and to nonzero square; see [Theorem 1.3 and Corollary 1.5](https://arxiv.org/html/1601.01273v3#S1). It does not justify semiampleness of a null class of numerical dimension one. The rational-curve conclusion for that case is likewise insufficient to run the norm argument. No general semiampleness claim beyond the cited criteria is used here.
