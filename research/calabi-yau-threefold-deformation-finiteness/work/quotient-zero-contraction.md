# A null contraction without orthogonal divisors

Date: 2026-10-12. Status: a derived consequence of the primary \(c_2\)-contraction structure theorem and purity, with complete proof; subject to independent review.

A smooth Calabi–Yau threefold with finite fundamental group cannot have an equidimensional \(c_2\)-contraction onto a surface. Consequently, if a nef \(c_2\)-null divisor of numerical dimension two has no orthogonal prime divisor, semiampleness forces the fundamental group to be infinite. Neither a Picard-rank assumption nor an Euler-characteristic assumption is needed.

## Primary input

Let \(f:X\to S\) be a \(c_2\)-contraction onto a normal surface, where \(X\) is a smooth projective threefold with \(K_X\sim0\) and \(h^1(X,\mathcal O_X)=0\). A contraction has connected fibers.

[Oguiso–Sakurai, *Calabi–Yau threefolds of quotient type*, §3, immediately before Theorem (3.6), preprint p. 27](https://arxiv.org/pdf/math/9909175#page=27) state that \(S\) is klt, \(12K_S\sim0\), and its canonical index
\[
I=\min\{m>0:mK_S\sim0\}
\]
satisfies \(I\ge2\). The global index-one cover
\[
\pi:T\longrightarrow S
\tag{1}
\]
is finite cyclic of degree \(I\), connected and étale in codimension one. Moreover, \(T\) is a normal K3 surface or an abelian surface. The detailed alternatives in Theorems (3.6)–(3.7) will not be needed.

Published reference: [*Asian Journal of Mathematics* 5 (2001), 43–77, DOI 10.4310/ajm.2001.v5.n1.a5](https://doi.org/10.4310/ajm.2001.v5.n1.a5).

## Equidimensionality forces an étale cover

**Theorem.** In the preceding setting, if \(f\) is equidimensional, then \(\pi_1(X)\) is infinite.

**Proof.** Take the normalization of the component of the fiber product dominating \(X\):
\[
Y=\operatorname{Norm}\bigl((X\times_S T)_{\mathrm{dom}}\bigr),\qquad
p:Y\longrightarrow X,\qquad
f_T:Y\longrightarrow T.
\tag{2}
\]
This dominating component is unique, and its projection \(p\) is finite of degree \(I\). Indeed, connected fibers and normality give that \(\mathbb C(S)\) is algebraically closed in \(\mathbb C(X)\). It is therefore linearly disjoint from the finite Galois extension \(\mathbb C(T)/\mathbb C(S)\), so the generic fiber product is integral.

There is a finite set \(Z\subset S\) such that \(\pi\) is étale over \(S\setminus Z\). Since \(f\) is equidimensional of relative dimension one,
\[
\operatorname{codim}_X f^{-1}(Z)\ge2.
\]
Over its complement, the fiber product is finite étale over the smooth variety \(X\), so normalization does not change it. Hence \(p\) is étale outside a subset of codimension at least two in \(X\).

Because \(Y\) is normal and \(X\) is smooth, purity of the branch locus makes \(p\) étale everywhere; see [Zariski–Nagata purity, Stacks Project, Lemma 58.21.4](https://stacks.math.columbia.edu/tag/0BMB). Thus \(Y\) is smooth and projective, and
\[
K_Y=p^*K_X\sim0.
\tag{3}
\]
Already \(I\ge2\) contradicts simple connectivity of \(X\).

For the stronger assertion about finiteness of the fundamental group, the surface \(T\) has a nonzero holomorphic two-form on its regular locus. Pull this form back by \(f_T\). The result is nonzero on the smooth generic locus because \(f_T\) is dominant in characteristic zero. The fibers of \(f_T\) still have dimension one: their finite images under \(p\) lie in fibers of \(f\). Consequently \(f_T^{-1}(T_{\mathrm{sing}})\) has codimension at least two in \(Y\).

The pulled-back form therefore extends to a nonzero global section of \(\Omega_Y^2\), since \(Y\) is smooth and sections of this locally free sheaf extend across codimension at least two. Hodge symmetry, (3), and Serre duality give
\[
0<h^{2,0}(Y)=h^{0,2}(Y)=h^2(Y,\mathcal O_Y)
=h^1(Y,\mathcal O_Y).
\tag{4}
\]
Hence \(b_1(Y)>0\), so \(\pi_1(Y)\) is infinite. Its finite-index inclusion in \(\pi_1(X)\) proves the theorem. \(\square\)

The argument uses the canonical cover of the base before any birational modification. Thus no assertion that a crepant resolution is small, or that exceptional divisors survive arbitrary flops, is required.

## A nef-divisor formulation

**Corollary.** Let \(X\) be smooth projective with \(K_X\sim0\), \(h^1(X,\mathcal O_X)=0\), and finite fundamental group. Suppose \(L\) is a nonzero nef divisor with
\[
\nu(L)=2,\qquad c_2(X)\cdot L=0.
\tag{5}
\]
If \(L\) is semiample, there is a prime divisor \(E\subset X\) with \(L|_E\equiv0\).

**Proof.** Semiampleness defines a contraction \(f:X\to S\), with \(S\) a normal projective surface and a positive multiple of \(L\) equal to \(f^*A\) for an ample divisor \(A\) on \(S\). This is a \(c_2\)-contraction by (5).

If a fiber has a two-dimensional component, that component is a prime divisor \(E\) and \(L|_E\equiv0\). Conversely, ampleness of \(A\) implies that every orthogonal prime divisor is mapped to a point. Thus absence of such primes makes every fiber one-dimensional. The theorem would then force \(\pi_1(X)\) to be infinite, a contradiction. \(\square\)

When \(c_2(X)\ne0\), the infinite-fundamental-group alternative is of type K: a finite étale quotient of a K3 surface times an elliptic curve. This follows from the infinite-fundamental-group classification recalled in [Oguiso–Sakurai, §0 and §2](https://arxiv.org/pdf/math/9909175#page=3); the type-A alternative has \(c_2=0\).

## Consequence for the Lorentz residual

Retain the rank-four setting of [quotient-lorentz-fibration.md](quotient-lorentz-fibration.md):
\[
F=cQ,\qquad W=\ker c,\qquad
Q|_W\text{ has signature }(1,2),
\]
and assume the actual nef null face \(K=\operatorname{Nef}(X)\cap W\) spans \(W\).

The full-null-face proposition there supplies integral relative-interior classes \(L\) satisfying (5) and proves that they have no orthogonal prime divisors. The present corollary therefore shows:

* If \(X\) is simply connected, every such \(L\) is **not semiample**.
* If \(e(X)\ne0\), the Liu–Svaldi theorem makes \(L\) semiample, a contradiction. Hence this full-null-face case cannot occur on a simply connected \(X\) with nonzero Euler characteristic.
* If a simply connected example with \(e(X)=0\) and this full null face exists, its relative-interior integral classes give counterexamples to the nef semiampleness conjecture. Conversely, that conjecture excludes the example.

This is a conditional exclusion, not a construction of a non-semiample divisor or a proof that the Euler-zero residual is empty. It sharpens the remaining question from finding an unavailable semiampleness criterion to deciding whether the hypothetical geometry itself can exist.

## Consequence for the generic cone group

Let \(\Gamma=\Gamma(C,F,c)\) be the integral stabilizer of the full very-general nef cone of a fixed simply connected rank-four covering deformation class in the Lorentz case. The previously established group dichotomy and full-null-face transport in [quotient-lorentz-group.md](quotient-lorentz-group.md) and [quotient-lorentz-transfer.md](quotient-lorentz-transfer.md) say that if \(\Gamma\) is not virtually cyclic, every member has an actual null face spanning \(W\).

Consequently:

1. If \(e(X)\ne0\), then \(\Gamma\) must be virtually cyclic. Otherwise the preceding argument supplies a semiample null divisor without orthogonal primes, contradicting simple connectivity. Its finite subgroups therefore have finitely many conjugacy classes, and [the chamber criterion](quotient-cone-criterion.md#the-criterion-supplied-by-chamber-folding) bounds all finite free strict quotients of the covering class.
2. If \(e(X)=0\) and \(\Gamma\) is not virtually cyclic, then for every member \(X\) and every integral class \(D\) in the relative interior of its actual null face,
    \[
    H^0(X,\mathcal O_X(mD))=0\qquad\text{for every }m>0.
    \tag{6}
    \]
    Indeed, an effective positive multiple of a nef divisor on a smooth Calabi–Yau threefold is semiample by three-dimensional log abundance: apply it to the klt pair \((X,\epsilon E)\), where \(E\in|mD|\) and \(0<\epsilon\ll1\). This would contradict the no-orthogonal-prime corollary. The effective-nef implication is also recalled in [Liu–Svaldi, §2.2](https://arxiv.org/html/2010.12233#S2.SS2).
3. Thus a weak nonvanishing input suffices for the remaining quotient reduction: for each hypothetical non-virtually-cyclic Euler-zero covering class, it is enough to produce **one** member and **one** integral relative-interior null class with a nonzero section in some positive multiple. This rules out the non-virtually-cyclic case, after which the same chamber criterion gives boundedness of all its finite free strict quotients.

Statement (6) is conditional on the existence of the residual covering class. It neither supplies an example violating semiampleness nor asserts the proposed weak nonvanishing input.
