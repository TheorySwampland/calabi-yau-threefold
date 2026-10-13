# Serre construction and the ampleness gap

Date: 2026-10-14.

Status: new deduction, pending review. This note proves existence of a defining bundle in codimension two and gives an explicit failure of ampleness. The counterexample has a Calabi–Yau threefold of Picard rank one but an ambient Fano fivefold of Picard rank two.

## Codimension-two existence

Let \(X\subset Y\) be a smooth connected Calabi–Yau threefold regularly embedded in a smooth complex Fano fivefold. Here \(K_X\simeq\mathcal O_X\); the existence argument does not require the additional strict Calabi–Yau conditions or an ample normal bundle.

Adjunction gives

\[
\det N_{X/Y}\simeq(-K_Y)|_X.
\]

Since \(Y\) is Fano, Kodaira vanishing gives \(H^j(Y,\mathcal O_Y)=0\) for \(j>0\). Serre duality in dimension five then gives

\[
H^1(Y,K_Y)=H^4(Y,\mathcal O_Y)^*=0,
\qquad
H^2(Y,K_Y)=H^3(Y,\mathcal O_Y)^*=0.
\]

Apply the rank-two case of the Hartshorne–Serre correspondence with \(L=-K_Y\). It produces a rank-two vector bundle \(E\), unique up to isomorphism for this determinant and zero scheme, and an exact sequence

\[
0\longrightarrow\mathcal O_Y
\xrightarrow{s}E
\longrightarrow\mathcal I_X\otimes(-K_Y)
\longrightarrow0,
\]

where \(Z(s)=X\), \(\det E=-K_Y\), and \(E|_X\simeq N_{X/Y}\).

The precise primary reference is Arrondo, *A home-made Hartshorne–Serre correspondence*, Theorem 1, [preprint page 3](https://arxiv.org/pdf/math/0610015#page=3), published in *Revista Matemática Complutense* **20** (2007), 423–443. The theorem requires \(H^2(Y,L^{-1})=0\), a trivialization of \(\det N_{X/Y}\otimes L^{-1}|_X\), and \(H^1(Y,L^{-1})=0\) for uniqueness.

Thus codimension two has no obstruction to constructing some defining vector bundle in this Fano setting. The construction does not supply ampleness.

## Explicit ampleness failure

Take a smooth complete intersection

\[
X=V(q_2,f_4)\subset\mathbb P^5
\]

of a quadric and a quartic. Adjunction gives \(K_X\simeq\mathcal O_X\); the Koszul resolution gives \(H^1(X,\mathcal O_X)=H^2(X,\mathcal O_X)=0\). Lefschetz gives \(\operatorname{Pic}(X)=\mathbb Z[\mathcal O_X(1)]\) and simple connectedness. In particular \(X\) is a strict Calabi–Yau threefold of Picard rank one.

Choose a point \(p\notin X\), and let

\[
\beta:Y=\operatorname{Bl}_p\mathbb P^5\longrightarrow\mathbb P^5,
\qquad
D=\beta^{-1}(p)\simeq\mathbb P^4,
\qquad
H=\beta^*\mathcal O_{\mathbb P^5}(1).
\]

Identify \(X\) with its strict transform. The blow-up is an isomorphism near \(X\), so

\[
N_{X/Y}\simeq\mathcal O_X(2)\oplus\mathcal O_X(4)
\]

is ample. The ambient space is still Fano:

\[
-K_Y=6H-4D=2H+4(H-D).
\]

Indeed, \(Y\) is the closure of the graph of projection from \(p\), with a closed embedding into \(\mathbb P^5\times\mathbb P^4\). The two factors pull back to \(H\) and \(H-D\). Hence \(-K_Y\) is the restriction of the ample line bundle \(\mathcal O(2,4)\). Also \(\rho(Y)=2\).

Suppose a rank-two vector bundle \(G\) on \(Y\) has a section with zero scheme exactly \(X\). Because \(D\cap X=\varnothing\), this section is nowhere zero on \(D\). It gives an exact sequence of vector bundles

\[
0\longrightarrow\mathcal O_D
\longrightarrow G|_D
\longrightarrow\det(G|_D)
\longrightarrow0.
\]

Write \(\det(G|_D)=\mathcal O_{\mathbb P^4}(a)\). Since

\[
\operatorname{Ext}^1_{\mathbb P^4}
 \bigl(\mathcal O(a),\mathcal O\bigr)
=H^1(\mathbb P^4,\mathcal O(-a))=0
\]

for every integer \(a\), the sequence splits:

\[
G|_D\simeq\mathcal O_{\mathbb P^4}\oplus
\mathcal O_{\mathbb P^4}(a).
\]

Its trivial quotient shows that \(G|_D\), and therefore \(G\), is not ample. This excludes every rank-two defining bundle, independently of its determinant.

For the distinguished Hartshorne–Serre bundle with determinant \(-K_Y\), the restriction is specifically \(\mathcal O_{\mathbb P^4}\oplus\mathcal O_{\mathbb P^4}(4)\), since \(H|_D=\mathcal O_D\) and \(D|_D=\mathcal O_D(-1)\).

## Rational-curve test

There is also a numerical test for ampleness that applies in any codimension. Suppose \(E\) is ample of rank \(r\), \(\det E=-K_Y\), and a regular section \(s\) has zero scheme \(X\). Let \(f:\mathbb P^1\to Y\) be a nonconstant morphism whose image is not contained in \(X\).

The pulled-back section has a zero divisor \(B\): locally its multiplicity is the minimum of the vanishing orders of its components. Thus \(\mathcal I_X\mathcal O_{\mathbb P^1}=\mathcal O_{\mathbb P^1}(-B)\), and \(b=\deg B\) is the length of the scheme-theoretic inverse image of \(X\). Saturating the image of the section gives

\[
0\longrightarrow\mathcal O_{\mathbb P^1}(b)
\longrightarrow f^*E
\longrightarrow Q
\longrightarrow0,
\]

where \(Q\) is a vector bundle of rank \(r-1\). The pullback \(f^*E\) is ample, so its quotient \(Q\) is ample. Its splitting on \(\mathbb P^1\) therefore has all summands of positive degree, and

\[
b\le -K_Y\cdot f_*[\mathbb P^1]-(r-1).
\]

For the rank-two Hartshorne–Serre bundle on a Fano fivefold, this specializes to

\[
\operatorname{length}(f^{-1}X)
\le -K_Y\cdot f_*[\mathbb P^1]-1.
\]

If \(-K_Y=iH\), the right side is \(i\deg f^*H-1\). A rational curve violating this inequality disproves ampleness of the defining bundle. The test does not apply to curves contained in \(X\), on which the pulled-back section is identically zero; their bundle restriction is instead the normal bundle.

## Scope

The example proves that even for a strict Calabi–Yau threefold of Picard rank one, a regular immersion into a smooth Fano variety with ample normal bundle need not be the zero locus of an ample bundle of the required rank. The failure occurs despite automatic Hartshorne–Serre existence.

This is a statement about the specified embedding. The same \(X\subset\mathbb P^5\) is the zero locus of the ample bundle \(\mathcal O(2)\oplus\mathcal O(4)\). Consequently the example does not obstruct the existence of some alternative ample-bundle presentation of the abstract threefold.

The example also does not settle the stronger version with \(\rho(Y)=1\). In that setting the codimension-two construction still applies, but the argument above supplies no reason for its resulting bundle to be ample.
