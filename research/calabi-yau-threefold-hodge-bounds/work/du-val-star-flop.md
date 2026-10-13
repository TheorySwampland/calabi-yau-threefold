# Du Val surface under a star flop

Date: 2026-10-14. Status: new deduction, pending independent review.

## Scope

This note supplies the normality argument needed to remove the smooth-prime hypothesis from [small-ray-star-reduction.md](small-ray-star-reduction.md). The full numerical and contraction argument is recorded separately in [normal-star-reduction.md](normal-star-reduction.md). The lemma here does not require the flop to be an ordinary \((-1,-1)\) flop, and does not require the exceptional surface to be smooth along its contracted curves.

## Normality lemma

**Lemma.** Let \(X\dashrightarrow X^+\) be the flop of a small extremal contraction of a smooth projective \(K\)-trivial threefold, with \(X^+\) smooth. Let \(E\subset X\) be a normal prime with at most Du Val singularities, and assume \(E\cdot S<0\) on the contracted ray. Then its strict transform \(E^+\subset X^+\) is normal with at most Du Val singularities.

**Proof.** Adjunction identifies \(K_E=(K_X+E)|_E\). Since the normal Du Val surface \(E\) is klt, inversion of adjunction makes \((X,E)\) purely log terminal near \(E\); away from \(E\), the pair is smooth with zero boundary.

The given flop is also the \((K_X+E)\)-flip. Indeed, \(K_X\) is numerically trivial and \(-E\) is relatively ample on the original extremal contraction. The transformed class \(E^+\) is relatively ample on the flopped contraction, whose ray is the opposite relative numerical ray. Since \(K_{X^+}\) is numerically trivial, these are precisely the defining signs for the log flip.

The flip preserves the dlt property. Its reduced boundary is the single prime \(E^+\), so the resulting pair \((X^+,E^+)\) is purely log terminal and \(E^+\) is normal. Adjunction then makes \(E^+\) klt. As a Cartier divisor in the smooth \(X^+\), it is Gorenstein. Its surface discrepancies are therefore integers; being greater than \(-1\), they are nonnegative. Thus \(E^+\) is a canonical surface, equivalently a surface with at most Du Val singularities. ∎

The exact inputs are [Kollár–Mori, *Birational Geometry of Algebraic Varieties*](https://doi.org/10.1017/CBO9780511662560):

* Theorem 5.50(1), pp. 174–175: inversion of adjunction between klt surface pairs and plt ambient pairs.
* Corollary 3.44, p. 105: dlt preservation under a log flip.
* Proposition 5.51 and Corollary 5.52, p. 175: normality of the reduced boundary and the plt criterion for a dlt pair whose boundary components are disjoint.

In particular, Corollary 3.44 is used in its stated dlt form; plt is recovered from the irreducible reduced boundary.

## Actual surface contraction

Suppose, in addition, that the numerical argument has established that \(-K_{E^+}\) is ample. Then the rational restriction \(E\dashrightarrow E^+\) is an actual birational morphism, even though the flop need not admit the ordinary quadric blowup diagram used in the earlier smooth-prime proof.

Let \(X\to Z\leftarrow X^+\) be the small contractions and \(B\subset Z\) the common surface image. No curve of the flopped exceptional locus can lie in \(E^+\): relative ampleness of \(E^+\) would give it positive intersection with \(E^+\), whereas adjunction and ampleness of \(-K_{E^+}\) would give negative intersection. Thus \(E^+\to B\) is proper and quasi-finite, hence finite. It is birational and \(E^+\) is normal, so it is the normalization of \(B\).

The morphism \(E\to B\) factors through that normalization because \(E\) is normal. This gives the desired morphism \(E\to E^+\), contracting precisely the curves of \(S\) lying on \(E\). This conclusion uses no assumed local analytic classification of the small contraction.

## Virtual curve count

For the star configuration, write the general flop correction as

\[
\lambda=\sum_{j\geq1}j^3n_j,
\qquad n_j\in\mathbf Z_{\geq0}.
\]

Here \(n_j\) counts the local generic deformation curves of numerical class \(j\eta\); \(\eta\) is primitive because an incident integral divisor pairs with it as \(-1\). This is the interpretation accompanying [Wilson, Proposition 2.1 and formula (2.1.1), pp. 3–4](https://arxiv.org/pdf/alg-geom/9707008#page=4).

Once the companion argument gives \(\lambda=m\leq4\), positivity immediately implies

\[
n_j=0\quad(j\geq2),
\qquad n_1=m.
\]

This controls the local deformation count, not the number of irreducible curves of the original exceptional locus. In particular, it does not justify replacing the actual flop by a disjoint union of ordinary \((-1,-1)\) flops: a nontrivial scheme structure or higher width can persist before deformation. No additional length or pagoda classification is assumed here.
