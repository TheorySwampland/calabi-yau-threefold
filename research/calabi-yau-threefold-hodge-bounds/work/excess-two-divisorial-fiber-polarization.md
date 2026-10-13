# Polarization of the remaining excess-two divisorial fiber

Date: 2026-10-14.

Status: new deduction, pending review. Conditional only on the explicitly listed fiber vanishing and dualizing identity already established in the divisorial route. Normality of the fiber is not assumed in the argument.

## Setup

Let \(n=r+3\ge11\), and let \(Y\) be smooth with \(\operatorname{Pic}(Y)=\mathbb ZH\), \(-K_Y=(r+2)H/2\). Let \(E\) be ample of rank \(r\) and determinant \(-K_Y\). Set \(Z=\mathbb P_Y(E)\), with quotient convention, projection \(\pi\), and tautological line bundle \(\xi\). Thus \(-K_Z=r\xi\).

Suppose the second elementary contraction \(\varphi:Z\to T\) is divisorial with exceptional divisor

\[
A\sim\xi-\pi^*H,\qquad A|_F\sim-\xi|_F.
\]

For a general exceptional fiber \(F\), put \(L=\xi|_F\) and \(m=\dim F\). The established comparison gives

\[
(\pi|_F)^*H\simeq2L,
\]

and \(\pi|_F\) is finite onto its image. The dimension \(m=r+2\) is excluded in [the section-zero-locus argument](excess-two-zero-locus-fiber-bound.md). We consider \(m=r\) and \(m=r+1\).

The inputs concerning \(F\) used below are:

* \(F\) is reduced, connected, projective, and pure of dimension \(m\).
* \(F\) is Gorenstein with \(\omega_F\simeq L^{-(r+1)}\).
* \(H^q(F,L^t)=0\) for \(q>0\) and every integer \(t\ge-r\).

In particular \(h^0(F,\mathcal O_F)=1\). These assumptions allow \(F\) to be singular and, for the argument below, reducible.

## Relative generation

Andreatta–Wiśniewski, *A note on non-vanishing and applications*, Theorem 5.1, proves relative generation of an ample Cartier polarization \(P\) for a birational adjoint contraction supported by \(K_Z+rP\), along a fiber of dimension at most \(r+1\). The ambient variety may have log terminal singularities; here it is smooth. The theorem places no normality or smoothness hypothesis on the fiber. See [the primary statement and Section 5](https://arxiv.org/pdf/alg-geom/9302001#page=13).

To apply the global statement without treating \(K_Z+r\xi=0\) as a supporting divisor for just one ray, choose an ample line bundle \(B\) on \(T\) and set \(P=\xi+\varphi^*B\). Then \(P\) is ample and

\[
K_Z+rP=r\varphi^*B
\]

supports \(\varphi\). As \(P|_F\simeq L\), the theorem shows that \(L\) is globally generated for both remaining values of \(m\).

## Hilbert polynomial

Write \(P_F(t)=\chi(F,L^t)\). Ampleness and reducedness give \(H^0(F,L^{-j})=0\) for \(j>0\). The stated vanishing therefore gives

\[
P_F(-1)=\cdots=P_F(-r)=0,\qquad P_F(0)=1.
\]

If \(m=r\), this degree-\(m\) polynomial is forced to be

\[
P_F(t)=\frac1{m!}\prod_{j=1}^{m}(t+j)=\binom{t+m}{m}.
\]

Consequently

\[
L^m=1,\qquad h^0(F,L)=m+1.
\]

If \(m=r+1\), Gorenstein Serre duality yields

\[
P_F(t)=(-1)^mP_F(-t-m).
\]

The known roots \(-1,\ldots,-(m-1)\) and this symmetry force the remaining linear factor to be proportional to \(2t+m\). The value at zero fixes the constant:

\[
P_F(t)=\frac{2t+m}{m!}\prod_{j=1}^{m-1}(t+j).
\]

Thus

\[
L^m=2,\qquad h^0(F,L)=m+2.
\]

This is exactly the Hilbert polynomial of a quadric hypersurface of dimension \(m\), including a reduced reducible quadric.

## Geometric identification

The complete linear system \(|L|\) defines a morphism

\[
\psi:F\longrightarrow\mathbb P^{h^0(F,L)-1}.
\]

It is finite onto its image: a positive-dimensional fiber would contain a curve on which the ample line bundle \(L=\psi^*\mathcal O(1)\) has degree zero. Its image is nondegenerate because the linear system is complete.

For \(m=r\), the degree-one equality permits only one irreducible component and makes \(\psi\) a finite birational map onto \(\mathbb P^m\). Thus

\[
(F,L)\simeq(\mathbb P^r,\mathcal O_{\mathbb P^r}(1)).
\]

For \(m=r+1\), pushforward of the fundamental cycle has degree two in \(\mathbb P^{m+1}\). Nondegeneracy excludes twice a hyperplane. Therefore the reduced scheme-theoretic image \(Q\) is either an integral quadric or the union of two distinct hyperplanes, and \(\psi:F\to Q\) is birational on each irreducible component.

One can conclude without assuming \(Q\) normal. Since \(\psi\) is finite, there is an exact sequence

\[
0\longrightarrow\mathcal O_Q
\longrightarrow\psi_*\mathcal O_F
\longrightarrow\mathcal R
\longrightarrow0.
\]

The Hilbert polynomial of \(Q\) is the polynomial calculated above for \(F\). Projection formula gives \(\chi(Q,\mathcal R(t))=0\) for every sufficiently large \(t\). A nonzero coherent sheaf on projective space has a nonzero Hilbert polynomial, so \(\mathcal R=0\). Hence \(\psi\) is an isomorphism:

\[
(F,L)\simeq(Q^{r+1},\mathcal O_Q(1)),
\]

with \(Q\) a reduced quadric. If the separate normality argument for the general fiber is used, this quadric is integral and normal; it need not be smooth.

In the reducible alternative, its two irreducible components are each \(\mathbb P^{r+1}\) with polarization \(\mathcal O(1)\). Thus an obstruction to a finite map from such a polarized projective-space component to \(Y\) rules out that alternative componentwise.

## Consequence and limit

The remaining finite maps to \(Y\) have one of the precise polarized forms

\[
\mathbb P^r\longrightarrow Y,\qquad H\longmapsto\mathcal O(2),
\]

or

\[
Q^{r+1}\longrightarrow Y,\qquad H\longmapsto\mathcal O_Q(2).
\]

The universal quotient restricts to a surjection from the pullback of \(E\) onto the displayed hyperplane line bundle. This restriction uses the given projective bundle and does not extend a quotient over the zero locus of the section defining \(A\).

No general classification of singular del Pezzo varieties is needed. In particular the argument does not replace Gorenstein by klt, and it does not assert that the quadric is smooth. Excluding the finite polarized projective-space or quadric maps is a separate step.
