# Canonical section and primitive degree

## Status

The Picard-number-one primitive-volume problem has an exact formulation using canonical surfaces of one fixed canonical divisibility, namely \(20\). This retains the smooth extension and its normal sequence as genuine geometric data. It also gives a uniform cotangent vanishing and an exact formula for the excess first-order extension space.

No upper degree bound follows yet. On every fixed strict Calabi–Yau threefold, sufficiently positive sections have a unique extension direction, and all their small deformations remain extendable. This holds at arbitrarily large canonical degree.

The deductions below have complete arguments, subject to the cited standard inputs, and await independent review. They do not settle the unrestricted problem.

## Source

The primary sources consulted are:

* Gallego–Purnaprajna, [*Very Ampleness and Higher Syzygies for Algebraic Surfaces and Calabi–Yau Threefolds*, arXiv:alg-geom/9703036v3](https://arxiv.org/abs/alg-geom/9703036v3), 1997, Part 2, Corollaries A.1 and A.3: \(10H\) is very ample and normally generated, and \(20H\) satisfies \(N_2\). The stronger smooth-case bounds are unnecessary here.
* Brevik–Nollet, [*Moishezon's theorem and degeneration*](https://faculty.tcu.edu/snollet/research/Moishezon.pdf), Journal of Algebra 544 (2020), Theorem 1: for a tensor product \(L=A\otimes B\) of very ample bundles, \(H^0(K_X\otimes L)\ne0\) gives \(\operatorname{Pic}(X)\simeq\operatorname{Pic}(S)\) for very general \(S\in|L|\).
* Wahl, [*Hyperplane sections of Calabi–Yau varieties*, arXiv:math/0104172v1](https://arxiv.org/abs/math/0104172v1), 2001, Theorems 1.9 and 2.8 and Corollary 3.12 with Remark 3.13: extension uniqueness and universality under the stated normal-bundle and Kodaira–Spencer conditions.
* Bangere–Mukherjee, [*Extendability of projective varieties via degeneration to ribbons with applications to Calabi–Yau threefolds*, arXiv:2409.03960v3](https://arxiv.org/abs/2409.03960v3), 2026, Lemma 2.4: the general Hilbert-scheme criterion for deforming hyperplane sections. Its family classifications are not used.

The normal-bundle vanishing used below is also proved directly, so its scope does not depend on conventions concerning a quadric hypersurface.

## Fixed divisibility reduction

Let \(X\) be a smooth strict projective Calabi–Yau threefold with \(\rho(X)=1\). Let \(H\) generate the positive numerical divisor lattice and set \(d=H^3\). Then \(H\) is ample and \(\eta(X)=d\). Torsion line bundles are allowed throughout.

Put \(M=20H\), and choose a very general smooth \(S\in|M|\). The following hold:

1. \(q(S)=0\), \(K_S=M|_S\) is very ample, and the canonical embedding of \(S\) satisfies \(N_2\).
2. Restriction gives \(\operatorname{Pic}(X)\simeq\operatorname{Pic}(S)\); in particular \(\rho(S)=1\).
3. In the free numerical divisor lattice of \(S\), the divisibility of \(K_S\) is exactly \(20\).
4. \(S\) is a hyperplane section of the smooth threefold \(X\) embedded by \(M\), and

\[
K_S^2=20^3d=8000d.
\tag{1}
\]

**Proof.** The very ampleness and syzygy assertions for \(10H,20H\) follow from the cited Gallego–Purnaprajna results. Apply Brevik–Nollet with \(A=B=10H\); its section hypothesis holds because \(K_X\simeq\mathcal O_X\) and \(20H\) has sections. Adjunction gives \(K_S=M|_S\). The divisor sequence and Kodaira vanishing give \(q(S)=0\) and

\[
H^0(X,M)/\mathbf C\,s\simeq H^0(S,K_S).
\]

For every integer \(j\), \(H^1(X,jM)=H^2(X,jM)=0\), by Kodaira vanishing, Serre duality, and strictness at \(j=0\). Consequently the homogeneous coordinate ring of \(S\) is the quotient of that of \(X\) by its regular hyperplane equation. The minimal graded resolution restricts, so \(N_2\) passes to \(S\). The Picard isomorphism makes \(H|_S\) a primitive positive numerical class. Hence \(K_S=20H|_S\) has precisely divisibility \(20\). Intersecting proves (1). ∎

There is a converse that removes a separate Calabi–Yau assumption from the surface formulation.

**Lemma.** Let \(S\) be a smooth regular surface with very ample canonical bundle and \(\rho(S)=1\). Suppose its canonical embedding is a hyperplane section of a smooth connected projective threefold \(W\). Then \(W\) is a strict Calabi–Yau threefold with \(\rho(W)=1\).

**Proof.** The ample-divisor Lefschetz theorem gives an injective map \(\operatorname{Pic}(W)\to\operatorname{Pic}(S)\) with torsion-free cokernel, and identifies the first cohomology. Thus \(H^1(W,\mathcal O_W)=0\), and \(1\le\rho(W)\le\rho(S)=1\). Adjunction gives \(K_W|_S\simeq\mathcal O_S\), so Picard injectivity implies \(K_W\simeq\mathcal O_W\). Serre duality then gives \(H^2(W,\mathcal O_W)=0\). The free numerical divisor lattices have the same rank and primitive image, so their restriction map is an isomorphism. ∎

Define \(\mathscr S_{20}\) intrinsically as the class of smooth regular canonically embedded surfaces with Picard number one, numerical canonical divisibility \(20\), property \(N_2\), and an actual smooth projective threefold extension. The preceding argument proves

\[
\sup_{\rho(X)=1}\eta(X)<\infty
\quad\Longleftrightarrow\quad
\sup_{S\in\mathscr S_{20}}K_S^2<\infty.
\tag{2}
\]

The bounds differ by exactly \(8000\). For any smooth extension \(W\), its hyperplane class is numerically \(20H_W\), because restriction is primitive and \(K_S\) has divisibility \(20\). Thus \(K_S^2=8000H_W^3\).

This reformulation still has an unproved boundedness step. It fixes canonical divisibility, retains smooth extension, and represents every Picard-number-one member of the original problem.

## Normal sequence calculation

Property \(N_2\) means projective normality, quadratic ideal generation, and linear generation of the first syzygies. The following fact applies to both \(X\) and \(S\) above.

**Lemma.** Let an integral nondegenerate projective variety \(Y\subset\mathbf P^N\) have homogeneous ideal generated by at least two quadrics, with all first syzygies generated by linear syzygies. Then

\[
H^0\bigl(Y,N_{Y/\mathbf P^N}(-k)\bigr)=0
\qquad(k\ge2).
\tag{3}
\]

Here the normal sheaf is \(\mathcal Hom(I/I^2,\mathcal O_Y)\); smoothness is sufficient for its interpretation as a bundle.

**Proof.** For \(k>2\), a homomorphism sends each quadratic generator to a section of \(\mathcal O_Y(2-k)\), so it is zero. For \(k=2\), the images are constants. If a nonzero homomorphism existed, change the basis of quadratic generators to make their images \((1,0,\ldots,0)\). Every linear syzygy must then have zero first coefficient: its image is a linear form vanishing on the nondegenerate \(Y\), hence the zero polynomial. Every polynomial syzygy would have zero first coefficient because the syzygy module is generated by the linear ones. But the Koszul relation between the first and any second generator has a nonzero first coefficient. This is a contradiction. ∎

Neither a canonically embedded surface of general type nor a Calabi–Yau threefold is a quadric hypersurface. Their \(N_2\) ideals therefore have at least two generators.

Apply the normal and restricted Euler sequences to \(X\) embedded by \(M=20H\). The vanishings \(H^1(X,jM)=H^2(X,jM)=0\) imply

\[
H^1\bigl(T_{\mathbf P^N}|_X(-kM)\bigr)=0.
\]

Using (3) in the normal sequence gives

\[
H^1(X,T_X(-kM))=0\qquad(k\ge2).
\tag{4}
\]

In particular,

\[
H^2(X,\Omega_X^1(40H))=0.
\tag{5}
\]

The proof of (4)–(5) works for every smooth strict projective Calabi–Yau threefold and every ample integral \(H\); Picard number one is not needed.

For a smooth \(S=(s=0)\in|M|\), put

\[
B=T_X|_S(-M),
\qquad
\beta(S)=h^1(S,T_S\otimes K_S^{-1}).
\]

The restriction sequence

\[
0\longrightarrow T_X(-2M)
\xrightarrow{\cdot s}T_X(-M)
\longrightarrow B\longrightarrow0
\tag{6}
\]

and (4) give \(H^0(B)=0\). Indeed, multiplication by \(s\) injects \(H^0(T_X(-M))\) into \(H^0(T_X)=H^{2,0}(X)=0\). The twisted normal sequence is

\[
0\longrightarrow T_S\otimes K_S^{-1}
\longrightarrow B
\longrightarrow\mathcal O_S
\longrightarrow0.
\tag{7}
\]

Thus the connecting homomorphism \(\mathbf C\to H^1(T_S\otimes K_S^{-1})\) is injective. Its image is the actual normal-sequence extension class. Since \(H^1(\mathcal O_S)=0\), (6) and (7) give

\[
\begin{aligned}
\beta(S)-1
={}&h^1(T_X(-M))\\
&+\dim\ker\!\left[
H^2(T_X(-2M))
\xrightarrow{\cdot s}
H^2(T_X(-M))
\right].
\end{aligned}
\tag{8}
\]

Equivalently, by Serre duality,

\[
\begin{aligned}
\beta(S)-1
={}&h^2(\Omega_X^1(M))\\
&+\dim\operatorname{coker}\!\left[
H^1(\Omega_X^1(M))
\xrightarrow{\cdot s}
H^1(\Omega_X^1(2M))
\right].
\end{aligned}
\tag{9}
\]

Formula (9) identifies actual section multiplication as the remaining deformation datum. It is not replaced by a comparison of Chern numbers. No degree-sensitive control of its right-hand side is obtained here.

## Large section behavior

Fix \(X,H\), and allow \(M=mH\) with \(m\) sufficiently large. Serre duality and Serre vanishing give

\[
H^i(T_X(-jM))=0
\qquad(i=1,2;\ j=1,2).
\tag{10}
\]

The same sequences prove

\[
H^1(S,T_S\otimes K_S^{-1})\simeq\mathbf C,
\tag{11}
\]

generated by the actual extension. For \(m\ge20\), \(N_2\) is already available. Wahl's Theorem 2.8 therefore makes \(X\) a universal extension of the canonical embedding of \(S\), in his precise sense. This also agrees with his large-divisor result, Corollary 3.12 and Remark 3.13.

All small deformations of \(S\) remain extendable. Indeed

\[
0\longrightarrow T_X(-S)
\longrightarrow T_X(-\log S)
\longrightarrow T_S\longrightarrow0
\tag{12}
\]

governs restriction from deformations of the pair to deformations of the divisor. The relative tangent and obstruction groups are \(H^1(T_X(-S))\) and \(H^2(T_X(-S))\). Their vanishing in (10) makes the map of deformation germs an isomorphism. In the local lifting description, differences form a Čech class in the first group and the obstruction to gluing lies in the second.

The pair germ is smooth. Bogomolov–Tian–Todorov gives smooth deformations of \(X\); \(H^1(\mathcal O_X)=H^2(\mathcal O_X)=0\) lets its line bundle extend uniquely; and Kodaira vanishing extends its section. Hence \(S\) is unobstructed and

\[
h^1(T_S)=h^{2,1}(X)+p_g(S).
\tag{13}
\]

For \(v=M^3\) and \(c=c_2(X)\cdot M\), adjunction and Riemann–Roch give

\[
K_S^2=v,\qquad
\chi(\mathcal O_S)=\frac v6+\frac c{12},\qquad
p_g(S)=\frac v6+\frac c{12}-1.
\]

Thus \(K_S^2\) is unbounded as \(m\to\infty\), although (11) holds and the full local surface deformation space is supplied by Calabi–Yau extensions. The obstruction space is generally large:

\[
h^2(T_S)=\frac v2-\frac{3c}{4}+h^{2,1}(X)-1.
\]

Its dimension does not imply obstructed deformation; the actual obstruction maps vanish here.

For very general \(S\), Picard restriction remains an isomorphism for every \(m\ge20\), by applying Brevik–Nollet to \(10H+(m-10)H\). Thus, when \(\rho(X)=1\),

\[
\operatorname{div}(K_S)=m,
\qquad
\frac{K_S^2}{\operatorname{div}(K_S)^3}=H^3.
\tag{14}
\]

Increasing \(m\) creates no escape in primitive degree. Canonical divisibility changes at exactly the rate that cancels the cubic increase in canonical degree.

## Remaining obstacle

The fixed class \(\mathscr S_{20}\) gives a surface-theoretic route to the Picard-number-one sector: bound its canonical degree, or prove that beyond a uniform degree every projective extension allowed by the canonical normal data is singular.

The calculations explain why two simpler substitutes fail. General nonextendability of high-degree canonical surfaces cannot exclude whole local components of extendable surfaces. Likewise, bounding the dimension of the first-order extension space would not by itself bound degree: that dimension is already one for arbitrarily positive sections on each fixed threefold.

At fixed canonical divisibility \(20\), the concrete unclosed data are the multiplication defect (9) and the higher equations deciding which extension directions integrate to a smooth threefold. Property \(N_2\) supplies quadratic equations and linear first syzygies, but neither their number nor the ambient projective dimension is bounded. No bounded presentation or exclusion of the smooth extension locus has been obtained.
