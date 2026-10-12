# Global lattice restriction for an Enriques involution

## Result

Let \(X\) be a smooth projective strict Calabi–Yau threefold with \(\rho(X)=2\), and let \(f:X\to\mathbb P^1\) be a K3 fibration with connected fibers. Suppose that its ordinary generic fiber \(S=X_K\), where \(K=\mathbb C(\mathbb P^1)\), has a fixed-point-free Enriques involution \(\theta\) defined over \(K\).

There is a primitive ample line bundle \(h\) over \(K\) such that

\[
\operatorname{Pic}(S)=\mathbb Z h,
\qquad
\boxed{h^2\in\{4,8,12,20,24,36,40,60,84\}.}
\tag{1}
\]

This is an exact restriction on the ordinary generic Picard lattice. It has no unspecified descent index. It is deduced from the finite monodromy on the Enriques invariant lattice and the finite parabolic subgroups of the hyperbolic \(E_{10}\) reflection group.

If \(h^2=4\), then \(|h|\) is hyperelliptic. Its deck involution is non-symplectic, nonfree, and defined over \(K\). The theorem of [nonfree-involution.md](nonfree-involution.md#result) therefore applies: \(X\) is a Mori dream space, its entire absolute smooth birational orbit is finite, and the full alternating deformation/birational closure of this degree-four source class is bounded and deformation-finite.

Now impose the residual hypothesis that the original Enriques involution extends with no fixed divisor, hence with precisely sixteen isolated fixed points. Then

\[
\boxed{h^{2,1}(X)=2p+4,\qquad c_3(X)=-4(p+1)<0}
\quad\text{for some }p\geq0.
\tag{2}
\]

If \(X\) is additionally simply connected, every nef line bundle on the original fibered model is semiample. This uses the rank-two semiampleness theorem of Lazić–Oguiso–Peternell with its simple-connectedness hypothesis retained.

The remaining degrees are

\[
\{8,12,20,24,36,40,60,84\}.
\tag{3}
\]

No general bound on their absolute flop chains follows here. In particular, semiampleness of nef integral classes does not establish rationality of an unattained boundary ray.

## Ordinary generic Picard group

The restriction map

\[
\operatorname{Pic}(X)\longrightarrow\operatorname{Pic}(S)
\]

is surjective. A divisor representing a generic line bundle extends by closure to a Weil divisor on \(X\), and smoothness makes that closure Cartier.

Strictness gives \(\operatorname{Pic}^0(X)=0\), so \(\operatorname{Pic}(X)\) has rank two. Its restriction kernel contains the nonzero fiber class. The image has positive rank because it contains the restriction of an ample line bundle. Thus \(\operatorname{Pic}(S)\) has rank one. It is torsion-free, since it injects into the torsion-free Picard group of a geometric K3 surface.

Let \(\overline S=S_{\overline K}\), and let \(G_K\) be the absolute Galois group of \(K\). Tsen's theorem gives \(\operatorname{Br}(K)=0\). The Picard descent sequence therefore identifies

\[
\operatorname{Pic}(S)
=\operatorname{Pic}(\overline S)^{G_K}.
\tag{4}
\]

Choose the positive primitive generator \(h\). Its positive multiple is the restriction of an ample divisor on \(X\), so \(h\) itself is ample. The generic involution preserves this generator: it preserves ampleness and the positive square, so it cannot act by minus one.

The line bundle \(h\) also extends to a relatively ample line bundle on \(X\). Indeed an extension is numerically a positive multiple of a fixed ample divisor modulo the fiber ray. Since the relative numerical divisor space has dimension one, it is positive on the relative curve ray and hence relatively ample. No conclusion that this extension is globally ample is required.

## Finite lattice monodromy

The invariant lattice of a free involution on a geometric K3 surface is

\[
M=\operatorname{Pic}(\overline S)^\theta
\cong E_{10}(2),
\qquad E_{10}=U\oplus E_8(-1).
\tag{5}
\]

One can see the factor of two directly from the Enriques quotient \(\overline S\to T\). Its numerical lattice is \(\operatorname{Num}(T)\cong E_{10}\), and pullback doubles the intersection form. Every invariant line bundle on the geometric K3 is linearizable and descends through this free action; the only kernel of pullback from \(\operatorname{Pic}(T)\) is its canonical two-torsion. This gives (5). The numerical Enriques lattice and its reflection group are treated in [Cossec–Dolgachev–Liedtke, Enriques Surfaces I](https://sites.lsa.umich.edu/idolga/wp-content/uploads/sites/1334/2024/08/EnriquesOne.pdf).

Because \(\theta\) is defined over \(K\), Galois acts on \(M\). Let \(G\subset O(M)\) be its image. It fixes the positive vector \(h\). The orthogonal complement \(h^\perp\) is negative definite, so the integral stabilizer of \(h\) is finite. Consequently \(G\) is finite.

Equations (4)–(5) give

\[
M^G=\mathbb Z h.
\tag{6}
\]

This rank-one lattice is saturated in \(M\): it is a common kernel of integral maps \(g-1\). Thus \(h\) is primitive in \(M\), not merely a positive multiple of a primitive geometric invariant vector. This is the point that removes a possible descent index from (1).

## Coxeter calculation

Scale the form on \(M\) by one half, and work in the even unimodular lattice \(E_{10}\). Since \(G\) fixes a positive vector, it preserves the corresponding positive-cone component. The positive orthogonal group is the hyperbolic reflection group:

\[
O^+(E_{10})=W(E_{10}).
\tag{7}
\]

See [Enriques Surfaces I, formula (1.5.4), printed page 240](https://sites.lsa.umich.edu/idolga/wp-content/uploads/sites/1334/2024/08/EnriquesOne.pdf#page=255).

Every finite subgroup of a Coxeter group is conjugate into a finite standard parabolic subgroup; the precise statement used here is [Enriques Surfaces II, Lemma 6.4.8, printed page 43](https://sites.lsa.umich.edu/idolga/wp-content/uploads/sites/1334/2024/08/EnriquesTwo.pdf#page=56). Suppose the containing parabolic is generated by \(r\) simple reflections. Its fixed subspace has dimension \(10-r\), and is contained in the one-dimensional fixed subspace of \(G\). Therefore \(r=9\). The associated rank-nine parabolic is finite, so its perpendicular line is positive; the affine deletion, whose fixed line is isotropic, cannot occur.

Thus the fixed line is one of the nine finite vertices of the \(E_{10}\) fundamental chamber. The corresponding primitive fundamental weights have the following squares.

| Finite parabolic type | Primitive \(E_{10}\) square | K3 square \(h^2\) |
|---|---:|---:|
| \(E_8+A_1\) | 2 | 4 |
| \(D_9\) | 4 | 8 |
| \(E_7+A_2\) | 6 | 12 |
| \(A_9\) | 10 | 20 |
| \(E_6+A_3\) | 12 | 24 |
| \(A_8+A_1\) | 18 | 36 |
| \(D_5+A_4\) | 20 | 40 |
| \(A_5+A_4\) | 30 | 60 |
| \(A_6+A_2+A_1\) | 42 | 84 |

The finite parabolics and their determinants are listed in [Enriques Surfaces II, Example 6.4.9 and (6.4.5), printed page 44](https://sites.lsa.umich.edu/idolga/wp-content/uploads/sites/1334/2024/08/EnriquesTwo.pdf#page=57). The primitive fundamental weights and their squares are given in [Enriques Surfaces I, Proposition 1.5.3, printed page 241](https://sites.lsa.umich.edu/idolga/wp-content/uploads/sites/1334/2024/08/EnriquesOne.pdf#page=256). Restoring the factor of two in (5) gives precisely (1).

This calculation concerns finite Galois monodromy. It does not assume that the geometric Enriques surface has finite automorphism group, or identify monodromy with fiber automorphisms.

## The degree-four absolute consequence

Suppose \(h^2=4\). Riemann–Roch and ampleness give \(h^0(S,h)=4\).

The complete system \(|h|\) has no fixed divisor. Its fixed and moving parts are both defined over \(K\); if the fixed part were nonzero, these two nonzero effective classes would be positive integral multiples of the primitive generator \(h\), and their sum could not be \(h\). The moving part is nonzero because the system has four independent sections.

The standard K3 linear-system theorem now makes \(|h|\) basepoint-free. The degree-four projective-model alternatives are a quartic embedding or a double cover of a quadric, as used in [nonfree-involution.md](nonfree-involution.md#genus-three-application).

A quartic embedding is impossible. The free involution \(\theta\) preserves \(h\), so it extends to a projective involution of the ambient \(\mathbb P^3\). After geometric base change, a nontrivial projective involution has a positive-dimensional fixed linear subspace. Every such subspace meets a quartic surface, producing a fixed point on \(\overline S\). A scalar projective action would instead act identically on the embedded surface, also impossible.

Therefore \(|h|\) is a double cover of a quadric. Its deck involution \(\delta\) is defined over \(K\), because the degree-two morphism and its function-field extension are defined there. It is non-symplectic and has a nonempty branch curve. This is an additional involution; it need not equal the original free \(\theta\).

The full theorem in [nonfree-involution.md](nonfree-involution.md#result) applies to \(\delta\). It gives finitely many absolute marked chambers and the Mori dream property on \(X\), without conditions on all fibers or a prescribed global double-cover model. Its class-level consequence gives boundedness and deformation finiteness of the full alternating closure of the degree-four subcollection.

## Euler number and semiampleness

Assume now that the regular extension \(\iota\) of the original free generic involution has no fixed divisor. Its fixed locus consists of sixteen isolated points, and its action on \(N^1(X)\) is the identity; see [enriques-involution.md](enriques-involution.md#the-zero-divisor-case-is-real).

Strictness and \(\rho=2\) identify \(H^2(X,\mathbb C)\) with the complexified numerical divisor space. By duality, the traces on \(H^0,H^2,H^4,H^6\) are respectively \(1,2,2,1\). The topological Lefschetz formula gives

\[
16=6-\operatorname{Tr}(\iota\mid H^3(X,\mathbb C)),
\qquad
\operatorname{Tr}(\iota\mid H^3)=-10.
\tag{8}
\]

The traces on \(H^{3,0}\) and \(H^{0,3}\) are both \(-1\). Hence the trace on \(H^{2,1}\) is \(-4\). If its positive eigenspace has dimension \(p\), its negative eigenspace has dimension \(p+4\). This proves (2), using

\[
c_3(X)=2(h^{1,1}-h^{2,1}).
\]

The same computation applies on every smooth marked flop model: the conjugated involution is regular, still numerically trivial, and still has precisely sixteen isolated fixed points.

When \(X\) is simply connected, [Lazić–Oguiso–Peternell, Theorem 1.3](https://arxiv.org/html/1601.01273v3#S1) applies: on a simply connected Calabi–Yau threefold with \(\rho=2\) and \(c_3\ne0\), a nef line bundle \(L\) with \(L^2\ne0\) is semiample.

For the original fibered model, the remaining square-zero classes are also controlled. Let \(F=f^*(p)\). If nonzero nef \(L\) satisfies \(L^2=0\) and is independent of \(F\), then \(L,F\) are a basis and

\[
F^3=F^2L=FL^2=L^3=0.
\]

The entire cubic would vanish, contradicting the positive cube of an ample divisor. Thus \(L\) lies on the fiber ray. Since \(\operatorname{Pic}^0(X)=0\), a suitable positive multiple of \(L\) is linearly equivalent to a positive multiple of \(F\), and is semiample. This proves the claim for every nef line bundle on the original simply connected seed.

No simple-connectedness hypothesis is inferred from the existence of an Enriques involution. The Lazić–Oguiso–Peternell input is not being applied to the general non-simply-connected class. Nor does the square-zero argument assert that the transformed original fiber remains square-zero or nef after an arbitrary absolute flop.

## Remaining absolute obstruction

The degree set (1) controls a genuine global invariant of the source fibration, and degree four supplies an actual absolute finiteness result. It does not produce an increasing quantity along the remaining absolute chamber chains.

Already the first small extremal flop from the original seed is horizontal over \(\mathbb P^1\). The relative curve cone has dimension one, and its vertical ray contracts the K3 fibers; it cannot also be a small contraction. Hence a flopping curve has \(FC>0\). After that flop, the strict transform of \(F\) need not remain nef, and the old fibration can become a rational map with a base locus. Finiteness of models over the original base therefore does not count the full absolute orbit.

Likewise, a theorem saying that every nef integral class is semiample does not make an irrational boundary ray rational. The only possible infinite tail identified in [rank-two-fibration.md](rank-two-fibration.md#relative-geometry-does-not-control-the-other-end) approaches the other irrational non-big movable boundary. Neither (1) nor (2) excludes that tail in the eight degrees (3).

The local even-width pagodas of [isolated-involution-flop.md](isolated-involution-flop.md) show why the sixteen-point basket and its line characters cannot supply the missing monotonicity. The present global lattice restriction reduces the possible generic polarization degrees sharply, but a general bound for the remaining absolute orbit still requires a further global argument.
