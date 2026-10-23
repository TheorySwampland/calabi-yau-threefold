# Selection from an attained Chern curve ray

Date: 2026-10-23. Status: derived rational-selection criterion and a common nef-dimension alternative for the proportional-square branch; independent review remains pending. The existence of a covering null-curve family is not proved, and unrestricted deformation finiteness remains open.

The [symmetric Euler argument](general-symmetric-euler-selection.md) now reaches a fibration or an attained canonical contraction in the nonzero-Euler branch without a rational-rank bound. The [arbitrary-prime continuation](general-singular-null-prime-selection.md) supplies the same alternative from any Chern-zero prime, including a nonnormal one, without an Euler hypothesis. Such a prime and the separate [regular foliation](general-euler-zero-geometry.md) are not produced by the numerical assumptions alone.

## Result

Let \(X\) be a smooth strict projective Calabi–Yau threefold. Assume that \(c_2(X)\ne0\), that no prime divisor has negative Chern degree, and that

\[
F_X=\operatorname{Nef}(X)\cap c_2(X)^\perp
\]

contains a numerical-dimension-two class. The [full-face theorem](general-full-chern-face-selection.md#the-full-face-product-structure) then gives

\[
\beta^2=\kappa_\beta c_2(X),\qquad \kappa_\beta>0
\tag{1}
\]

for every \(\beta\in F_X\) of numerical dimension two, and \(F_X\) contains no big class.

**Theorem.** Under the accepted numerical-semiampleness input, the following conditions are equivalent.

1. The face \(F_X\) contains a nonzero rational nef class of numerical dimension two.
2. Some \(\alpha\in F_X\) of numerical dimension two has nef dimension \(n(\alpha)=2\).
3. Every \(\alpha\in F_X\) of numerical dimension two has nef dimension two.
4. The positive numerical curve ray \(\mathbb R_{>0}c_2(X)\) contains the class of a curve in an algebraic family covering \(X\).

When these conditions hold, a rational nef class on the original smooth \(X\) defines a morphism to a surface with connected elliptic general fiber. All numerical-dimension-two classes of \(F_X\) have the same general nef-reduction fibers, up to birational change of the base.

Thus this branch has a common nef-dimension alternative: either this rational surface-fibration endpoint exists, or every numerical-dimension-two class in the face has nef dimension three despite having numerical dimension two. The latter assertion does not exclude a rational numerical-dimension-one fibration class elsewhere in the face.

## Nef reduction for a real class

The nef reduction is available for real numerical divisor classes. [Cascini–Tanaka–Xu, *On base point freeness in positive characteristic*, Theorem 2.9, p. 1247](https://www.numdam.org/item/10.24033/asens.2269.pdf) explicitly states the result for a nef \(\mathbb R\)-line bundle on a normal projective variety over an uncountable algebraically closed field. Its proof observes that the argument of [Bauer et al., *A reduction map for nef line bundles*](https://arxiv.org/abs/math/0106147) applies unchanged to real coefficients.

In particular, the resulting rational map is almost holomorphic and is numerically trivial on its very general fiber. Through a very general point, its fiber contains exactly the curves on which the nef class has degree zero. The inequality \(\nu(\alpha)\le n(\alpha)\) continues to hold. For \(\nu(\alpha)=2\) on a threefold, the only possibilities are \(n(\alpha)=2\) and \(n(\alpha)=3\).

No regularity of the nef-reduction map on all of \(X\) is assumed in the construction below.

## A rational map supplies a movable null divisor

The central step uses less than a full nef reduction.

**Lemma.** Suppose \(\alpha\) is real nef on \(X\), \(\nu(\alpha)=2\), and \(\alpha^2=\kappa c_2(X)\) with \(\kappa>0\). If a dominant rational map

\[
f:X\dashrightarrow S
\tag{2}
\]

to a projective surface has connected general fiber a curve of zero \(\alpha\)-degree, then \(F_X\) contains a rational nef class of numerical dimension two.

Resolve the map and the base, obtaining

\[
\pi:Y\longrightarrow X,
\qquad
g:Y\longrightarrow S,
\tag{3}
\]

with \(Y,S\) smooth and \(g\) having connected general fiber. Choose a sufficiently ample integral divisor \(B\) on \(S\), and put

\[
M=g^*B,\qquad D=\pi_*M.
\tag{4}
\]

Here \(D\) denotes the numerical class of the pushforward linear system. Its members have no fixed prime divisor: a basepoint-free system on \(Y\) cannot have every pushforward member containing a fixed divisor on \(X\). Thus \(D\) is a nonzero integral movable class. Its associated rational map has two-dimensional image, so \(\kappa(D)\ge2\).

Set \(L=\pi^*\alpha\). For a general smooth member \(T\in|M|\), the restriction \(g|_T\) maps to the smooth curve underlying the corresponding member of \(|B|\). Its general fiber \(C\) satisfies

\[
C^2=0,
\qquad
L|_T\cdot C=0.
\tag{5}
\]

The class \(L|_T\) is nef. On the smooth projective surface \(T\), the orthogonal complement of the nonzero nef isotropic class \([C]\) is negative semidefinite, with radical \(\mathbb R[C]\). Hence nefness and (5) force \((L|_T)^2=0\). The projection formula now gives

\[
\alpha^2D=L^2M=0,
\qquad
c_2(X)D=0.
\tag{6}
\]

By [movable Chern-zero nefness](general-chern-null-boundary.md#a-movable-chern-zero-class-is-nef), the class \(D\) is nef on the original smooth \(X\). No Chern-class comparison on the resolution \(Y\) is used.

Moreover \(c_2(X)\) is nonnegative on the pseudoeffective divisor cone, because it is a positive multiple of \(\alpha^2\). Since it is nonzero, its kernel contains no big class. Thus \(D\) is not big. Together with \(\kappa(D)\ge2\), this shows \(\nu(D)=2\). Accepted numerical semiampleness produces the required morphism to a surface. This proves the lemma.

For the general fiber of the resulting morphism, generic smoothness and adjunction give trivial canonical bundle; a smooth connected projective curve with trivial canonical bundle has genus one. Thus this is a surface fibration with elliptic general fiber, without an assertion that it has a section.

## Equivalence and the common fiber

Condition 2 supplies the rational map (2), so the lemma proves condition 1.

Conversely, let \(D\in F_X\) be rational nef of numerical dimension two. After clearing denominators and using accepted semiampleness, let

\[
h:X\longrightarrow Z,
\qquad D=h^*A_Z
\tag{7}
\]

be its morphism with connected fibers, where \(Z\) is a normal projective surface and \(A_Z\) is ample rational. If \(C\) is a general fiber curve, then

\[
D^2=(A_Z^2)[C].
\tag{8}
\]

Equation (1), applied to \(D\), puts \([C]\) on \(\mathbb R_{>0}c_2(X)\). The fibers cover \(X\), proving condition 4.

For every \(\beta\in F_X\), equations (8) and \(c_2(X)\beta=0\) give \(\beta C=0\). If \(\nu(\beta)=2\), the covering family of these null curves gives \(n(\beta)\le2\), while \(\nu(\beta)\le n(\beta)\) gives equality. This proves condition 3. The same argument shows directly that condition 4 implies condition 3; condition 3 implies condition 2 because a numerical-dimension-two member exists by assumption.

Finally, a general fiber of (7) is contained in a nef-reduction fiber of every such \(\beta\). Both fibers have dimension one and are connected in the relevant open sets. Their general fibers therefore agree; the bases of the nef reductions are birational after taking the connected-fiber versions. This proves the common-fiber statement.

## Exact remaining requirement

The numerical class \(c_2(X)=\alpha^2/\kappa\) lies in the closed cone of movable curve classes: it is a limit of squares of ample classes \(\alpha+\epsilon A\), whose complete-intersection curves move to cover \(X\). Its rationality and membership in this closed cone do not themselves supply a covering family on its boundary ray.

The theorem separates that attainment issue from the construction of the rational divisor. Once a covering family on the ray is present, the movable divisor in (4) and its nefness are supplied on \(X\), even when the original nef reduction is only rational. Without such a family, the proportional-square tensor and its Lorentzian restriction do not make the foliation algebraically integrable, and no selection is claimed.

Consequently, if this branch contains no rational numerical-dimension-two nef endpoint, then \(c_2(X)\) is a rational boundary ray of the closed movable curve cone which is not represented by a covering curve family, and every numerical-dimension-two class in \(F_X\) is positive on every curve through a very general point. The statement concerns very general points; it does not say that all curves on \(X\) have positive degree.
