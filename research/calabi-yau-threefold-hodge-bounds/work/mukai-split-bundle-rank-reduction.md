# Mukai split bundle reduction to a Fano fourfold

Date: 2026-10-13.

Status: derived argument, pending independent review. This establishes algebraic boundedness for the zero loci of the split bundle specified below; it does not address arbitrary Calabi–Yau threefolds.

## Statement

Let \(Y\) be a smooth complex projective variety of dimension \(n\geq 4\), with

\[
\operatorname{Pic}(Y)=\mathbb Z[M],\qquad M\text{ ample},\qquad -K_Y=(n-2)M.
\]

Put

\[
E=M^{\otimes 2}\oplus M^{\oplus(n-4)}.
\]

The smooth threefolds \(X=Z(s)\) cut out by regular sections of \(E\), allowing \(n\), \(Y\), and \(s\) to vary, form an algebraically bounded class. More precisely, put \(M_X=M|_X\), and let \(V_4\) be a uniform upper bound on the anticanonical volume of a smooth Fano fourfold. Then

\[
M_X^3\leq \frac{V_4}{8},\qquad
8M_X\text{ is very ample},\qquad
(8M_X)^3\leq64V_4.
\]

Each \(X\) also has the same Hodge numbers as a smooth anticanonical divisor in a smooth Fano fourfold. In particular, only finitely many Hodge vectors occur in the stated class.

The application motivating this note has \(n\geq 11\), but that restriction is unnecessary for this reduction.

## Source chain for the fundamental polarization

There are two distinct assertions in the source chain.

* Mella, *Existence of good divisors on Mukai varieties*, [arXiv:alg-geom/9705012](https://arxiv.org/pdf/alg-geom/9705012), Theorem 2.5, printed page 7, states that every smooth Mukai variety has good divisors. By the paper's definition of a good divisor, this gives a smooth member of the fundamental linear system when the ambient variety is smooth. It supplies Mukai's smooth fundamental divisor assumption, denoted (ES).
* Mukai, *Biregular classification of Fano 3-folds and Fano manifolds of coindex 3*, [PNAS 86 (1989), 3000–3002](https://www.math.stonybrook.edu/~mmovshev/BOOKS/PNAS-1989-Mukai-3000-2.pdf), Proposition 1, printed page 3001, states that a coindex-three Fano manifold with \(B_2=1\) has a base point free fundamental linear system under assumption (ES).

Here \(Y\) is a coindex-three Fano manifold, and \(B_2(Y)=1\): Kodaira vanishing gives \(H^1(Y,\mathcal O_Y)=H^2(Y,\mathcal O_Y)=0\), and the exponential sequence identifies the rank of the Picard group with the second Betti number. Thus these two results imply that \(M\) is globally generated.

The smooth-member assertion and the global-generation assertion are not interchangeable. The first source supplies the hypothesis needed by the second. This note uses Mella's 1997 paper rather than relying on the earlier preprint arXiv:alg-geom/9611024.

## Deformation to a fourfold section

Let

\[
V=H^0(Y,M^{\otimes 2})\oplus H^0(Y,M)^{\oplus(n-4)}.
\]

Write a section as \(s=(t,u_1,\ldots,u_{n-4})\). Since \(M\) is globally generated, Bertini's theorem gives a nonempty Zariski open subset \(A\subseteq V\) on which

\[
W=Z(u_1,\ldots,u_{n-4})\subseteq Y
\]

is a smooth fourfold. For \(n=4\), take \(W=Y\) and \(A=V\).

Let \(U\subseteq V\) be the open subset parametrizing sections whose zero locus is a smooth threefold of the expected codimension. It contains the section defining the given \(X\). One may equivalently remove the image of the locus where the section vanishes and its derivative fails to have rank \(n-3\); this image is closed because \(Y\) is projective. No section of \(E\) is nowhere vanishing, since

\[
c_{n-3}(E)=2c_1(M)^{n-3}\neq 0.
\]

The universal zero locus over \(U\) is a smooth proper family. The nonempty open set \(U\) is irreducible, and hence connected. Its fibers therefore have constant Hodge numbers. Since \(V\) is irreducible and both \(A\) and \(U\) are nonempty open subsets, \(A\cap U\neq\varnothing\).

Choose \(s'=(t',u'_1,\ldots,u'_{n-4})\in A\cap U\), and write \(X'=Z(s')\). Adjunction on the resulting smooth fourfold \(W\) gives

\[
K_W=\bigl(K_Y+(n-4)M\bigr)|_W=-2M|_W.
\]

Thus \(W\) is Fano, and

\[
X'=Z(t'|_W)\in |2(M|_W)|=|-K_W|
\]

is a smooth anticanonical divisor. The given \(X\) and this \(X'\) belong to the same smooth proper family, so their Hodge numbers agree. In particular, the argument does not require the particular \(M\)-components of the original section to cut out a smooth fourfold.

## Volume bound for the original zero locus

Smooth Fano fourfolds form a bounded family. For a modern theorem with sufficient scope, apply Birkar, *Singularities of linear systems and boundedness of Fano varieties*, [arXiv:1609.05543](https://arxiv.org/pdf/1609.05543), Theorem 1.1, with dimension \(4\), boundary \(0\), and \(\epsilon=1\).

This supplies a constant \(V_4\) with \((-K_W)^4\leq V_4\). The polarization \(M|_{X_s}\) extends over the smooth proper family above, so its cube is constant. For the anticanonical representative \(X'\subset W\),

\[
M_X^3=(M|_{X'})^3=2(M|_W)^4
=\frac{(-K_W)^4}{8}\leq\frac{V_4}{8}.
\]

Equivalently, this identity follows directly from \([X]=c_{n-3}(E)=2M^{n-3}\) and \([W]=M^{n-4}\): both \(M_X^3\) and \(2(M|_W)^4\) equal \(2M^n\). Thus the volume estimate applies to every original \(X\), even when its particular \(M\)-components do not define a smooth fourfold.

## Algebraic boundedness

The original zero loci are strict Calabi–Yau threefolds. Indeed, adjunction gives \(K_X\simeq\mathcal O_X\). Since \(E\) is ample and the zero locus is regular of dimension three, the ample-bundle Lefschetz theorem gives \(H^j(Y,\mathbb Z)\simeq H^j(X,\mathbb Z)\) for \(j<3\), compatibly with Hodge structures. Kodaira vanishing on the Fano manifold \(Y\) therefore gives \(H^1(X,\mathcal O_X)=H^2(X,\mathcal O_X)=0\); the degree-zero statement also gives connectedness.

Apply the bounded-volume criterion already established in [ample-bundle-zero-locus-bound.md](ample-bundle-zero-locus-bound.md). Its very-ampleness input, recorded in [rank-one-energy.md](rank-one-energy.md), says that \(8L\) is very ample for an ample Cartier bundle \(L\) on a smooth strict Calabi–Yau threefold. The strict Calabi–Yau hypothesis has just been verified; the multiplier is not being asserted for arbitrary varieties with trivial canonical bundle.

For clarity, put

\[
H=8M_X,\qquad d=H^3\leq64V_4,\qquad c=c_2(X)\cdot H.
\]

The first-jet inequality in [polarized-bound.md](polarized-bound.md) gives \(c\leq10d\). Kodaira vanishing and Riemann–Roch give

\[
h^0(X,H)=\frac d6+\frac c{12}\geq0,
\qquad c\geq-2d.
\]

Both \(d\) and \(c\) are integers. Their bounds leave finitely many Hilbert polynomials

\[
\chi(X,\mathcal O_X(mH))=\frac d6m^3+\frac c{12}m
\]

and finitely many embedding dimensions \(h^0(X,H)-1\). The corresponding finite union of Hilbert schemes contains every original \(X\) embedded by \(H\). This proves actual algebraic boundedness, rather than merely the existence of bounded representatives with the same Hodge numbers.

In particular, the elementary estimate in [polarized-bound.md](polarized-bound.md) gives the coarse symbolic bound

\[
h^{1,1}(X)+h^{2,1}(X)\leq38d\leq2432V_4.
\]

No classification of high-dimensional Mukai manifolds and no numerical genus bound is needed.

## Scope

The preserved volume and the uniform very-ampleness multiplier upgrade the deformation argument to algebraic boundedness of all original threefolds, with uniformly bounded embeddings given by \(8M_X\). No numerical value of the Fano fourfold volume bound \(V_4\) is extracted here.

There is also a direct route to the nonemptiness of \(A\) using only Mella's smooth-divisor theorem: successively take smooth fundamental divisors down to dimension four. Adjunction preserves coindex three, and Grothendieck–Lefschetz preserves the Picard group at every step. Sections on successive divisors lift through the exact sequence \(0\to\mathcal O_{Y_d}\to M_d\to M_d|_{Y_{d-1}}\to0\), because \(H^1(Y_d,\mathcal O_{Y_d})=0\). Thus a smooth ladder can be realized by sections of the original \(M\). The two-source global-generation chain above gives a shorter standard Bertini formulation.
