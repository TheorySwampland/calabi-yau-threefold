# A bounded-genus pencil on one ample surface

Date: 2026-10-23. Status: a derived volume-or-fibration theorem using a published extension theorem. Independent review remains pending. The unrestricted deformation-finiteness question remains unresolved.

Subsequent update: for a numerically primitive divisor in Picard rank one, the [stable-kernel argument](general-primitive-pencil-bound.md) gives the stronger bound \(H^3\le8(g-1)\). Combined with the [ambient conductor calculation](general-conductor-volume-selection.md), it also gives \(H^3\le72(g-1)+21\) for a genus-\(g\) pencil on the resolution of a general primitive section whose complete image is three-dimensional, allowing a nonfree system and a nonnormal section. The theorem below retains its separate advantage of applying in every Picard rank.

Let \(X\) belong to the smooth strict projective Calabi–Yau threefold class of the [input](../input/56-calabi-yau-threefold-deformation-finiteness.md). Let \(D\subset X\) be a smooth connected ample divisor, and write \(d=D^3\).

A rational pencil of genus \(g\) on \(D\) means a dominant rational map to a curve whose general fiber is geometrically connected and has genus \(g\) after resolving the map. Neither global generation of \(\mathcal O_X(D)\), primitivity, nor Picard number one is assumed.

## Volume or fibration

**Theorem.** Suppose \(D\) has a rational pencil of genus \(g\). Then \(g\ge2\), and at least one of the following holds:

* \(X\) admits a morphism to \(\mathbb P^1\) with connected fibers, whose general fiber is a K3 or an abelian surface;
* \(D^3\le4g(g-1)\).

More precisely, if

\[
D^3\ge(2g-1)^2,
\tag{1}
\]

the rational pencil on \(D\) has no base point and extends to a morphism on \(X\).

This requires a pencil on just one smooth ample divisor. There is no very-general-member hypothesis or requirement to spread the pencil through the entire linear system.

**Corollary.** For every fixed \(G\ge2\), the collection of \(X\in\mathcal C\) admitting some smooth ample divisor with a rational pencil of genus at most \(G\) is algebraically bounded.

Indeed, the fibered members belong to the [bounded fibered collection](https://arxiv.org/html/2507.00973v1). Every other member has an ample integral class of cube at most \(4G(G-1)\), so the [bounded-volume lemma](numerical-route.md#bounded-volume-lemma) applies. The ample divisor may vary with \(X\).

For Picard number one, the fibered alternative is impossible. Thus the numerical bound holds for every such pencil, even if \(D\) is not a primitive divisor.

## The base curve and base-point calculation

Adjunction gives

\[
K_D=D|_D,\qquad K_D^2=d,
\tag{2}
\]

so \(K_D\) is ample. The divisor sequence, Kodaira vanishing and Serre duality give

\[
H^1(D,\mathcal O_D)=0.
\tag{3}
\]

Resolving a rational map does not change this irregularity. A connected-fiber map from the resolution to a smooth curve therefore has base \(\mathbb P^1\).

Remove fixed components of the pencil and let \(P\) denote its general member on \(D\). Resolve its base points, including infinitely near ones:

\[
\pi:\widetilde D\longrightarrow D,
\qquad
f:\widetilde D\longrightarrow\mathbb P^1.
\]

Use total transforms of the successive exceptional curves, denoted \(E_i\), and let \(m_i>0\) be the corresponding base multiplicities. For a general smooth fiber \(F\),

\[
F=\pi^*P-\sum_i m_iE_i,
\qquad
K_{\widetilde D}=\pi^*K_D+\sum_iE_i.
\]

The total-transform exceptional classes are orthogonal with square \(-1\). Consequently

\[
P^2=\sum_i m_i^2,
\qquad
K_DP=2g-2-\sum_i m_i.
\tag{4}
\]

Since \(K_D\) is ample and \(P\) is a nonzero effective divisor, the second expression is positive. In particular \(g\ge2\).

If there is a base point, \(P^2\ge1\). Hodge index on \(D\) now yields

\[
dP^2\le(K_DP)^2\le(2g-2)^2,
\]

and hence

\[
\boxed{\text{a nonfree pencil implies }D^3\le(2g-2)^2.}
\tag{5}
\]

This is why rational pencils can be used in the theorem. The fiber-square-zero identity is applied on the resolution, while its positive self-intersection downstairs gives the required bound. It is not legitimate simply to treat a rational pencil as a fibration on \(D\).

## Extension above the numerical threshold

We use [Paoletti, *Free pencils on divisors*, arXiv:alg-geom/9303005v2, Theorem 3.1](https://arxiv.org/pdf/alg-geom/9303005v2#page=9), also stated as Theorem 1.4. In dimension three it says that a morphism from a reduced irreducible ample divisor \(D\) to \(\mathbb P^1\), with fiber class \(F\), extends to the smooth ambient variety if

\[
DF<\sqrt{D^3}-1.
\tag{6}
\]

At equality, provided \(D^3\ne4\), either it extends or an effective integral divisor \(E\) on the ambient variety satisfies

\[
(ED^2)^2=(E^2D)D^3,
\qquad
ED^2=\sqrt{D^3}.
\tag{7}
\]

The theorem does not require \(D\) to be very ample or a bound on its number of sections.

If \(d>(2g-1)^2\), equation (5) first removes every base point. The fiber on \(D\) then has

\[
DF=K_DF=2g-2<\sqrt d-1,
\]

so (6) applies.

The equality in (1) also gives an extension. Again the pencil is free, and \(DF=\sqrt d-1\). Here \(d=(2g-1)^2\ge9\), so Paoletti's equality alternative is available. Suppose the exceptional divisor \(E\) in (7) existed. Equality in the Hodge index inequality for the ample intersection form \(q_D(u,v)=Duv\) implies

\[
E\equiv\frac1{\sqrt d}D.
\]

It follows that

\[
E^3=\frac1{\sqrt d}.
\tag{8}
\]

The left side is an integer, since \(X\) is smooth and \(E\) is an integral divisor. The right side is strictly between zero and one. This is impossible. Thus the pencil extends at equality as well.

The resulting morphism \(X\to\mathbb P^1\) has connected fibers. Otherwise its Stein factorization would have a nontrivial finite curve map; ampleness of \(D\) makes it meet every surface fiber, and restriction would make the general fiber of the pencil on \(D\) disconnected. A general surface fiber has trivial canonical bundle by adjunction and is therefore K3 or abelian.

If no such fibration on \(X\) exists, then

\[
d<(2g-1)^2,
\]

which, by integrality, is precisely \(d\le4g(g-1)\). This proves the theorem.

## Consequence for a quasi-étale double map

Consider the [complete quasi-étale double-map setting](general-quasietale-complete-map.md):

\[
f:X\longrightarrow Y,\qquad H=f^*A.
\]

Let \(T\in|A|\) be a general surface and \(D=f^{-1}(T)\in|H|\) its smooth inverse image. The canonical target has transversal quotient singularities along the branch curves, and \(T\) meets them at finitely many points. Suppose \(T\) admits a rational pencil of genus at most \(h\) that is regular at every singular point of \(T\). Equivalently, one may assume a pencil on a resolution for which all exceptional curves above those singular points are vertical.

A general curve of this pencil avoids the finitely many singular points. Resolve any remaining base points in the smooth locus and their inverse images in \(D\). The resulting general fibers form an étale cover of degree two. A connected inverse image has genus \(2h-1\); if disconnected, the Stein-factorized pencil has general fiber of genus at most \(h\). In either case \(D\) has a rational pencil of genus at most \(2h-1\).

If \(\rho(X)=1\), the theorem therefore gives

\[
\boxed{H^3\le4(2h-1)(2h-2).}
\tag{9}
\]

For example, a genus-three pencil satisfying this verticality condition would give \(H^3\le80\). The condition is needed for this particular unbranched estimate: a horizontal exceptional curve can add ramification. The later [Ulrich genus-transfer theorem](general-ulrich-volume-selection.md#genus-transfer) controls that contribution and proves the general bound \(g_{\mathrm{up}}\le6h-5\), with no verticality assumption. Consequently \(H^3\le4(6h-5)(6h-6)\) in rank one for any such rational pencil on the resolved quotient section.

This implication requires an actual rational pencil on the target section. Numerical proximity to Castelnuovo's genus bound alone has not been shown to supply one. In particular, the older discussion in [Reid, *Problems on pencils of small genus*, §4](https://mreid.warwick.ac.uk/surf/more/atoms.pdf#page=14) presents broad low-slope pencil assertions as conjectural expectations, not a theorem that can be invoked for every remaining section.

## Remaining global requirement

The theorem applies in every Picard rank and converts a uniform genus bound on an appropriate ample surface section into the required global boundedness. It does not construct such a pencil with uniformly bounded genus on every \(X\).

A general pencil cut by the same ample class always exists after choosing a smooth sufficiently positive section, but its genus grows with the cube of that class. That construction supplies no uniform bound. The useful next step is therefore geometric: produce low-genus pencils on ample sections in the remaining primitive-map or Chern-null branches, rather than assume that a numerically bounded genus deficit already gives such a pencil.
