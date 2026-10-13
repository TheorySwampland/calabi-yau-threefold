# An invariant support and compatible geometric null plaque

Date: 2026-10-13. Status: new derived construction and local incidence constraint. No full-support theorem or holomorphic-web extension is obtained.

Continuation: [quotient-null-transversality.md](quotient-null-transversality.md) supplies almost-everywhere transverse-pair coverage and laminar assembly, producing a unique equivariant measurable tangent line for the orbit-square trace measure. Finite analytic continuation and full transverse support remain unresolved; the new result does not establish a coherent holomorphic line field.

The residual Green collection can be encoded by one Hölder current whose null-disk condition is invariant under a finitely generated non-elementary group of actual automorphisms. Its square is a nonzero woven curve current with invariant support. Separately, the vanishing of every Green triple wedge forces any supported hypersurface plaque meeting a transverse pair's intersection curve to contain that curve as a germ. The resulting geometric curve plaques are therefore compatible wherever they meet. These are actual support and incidence consequences; they do not establish a coherent line field.

## Input

Retain the residual setting and the accepted construction in [quotient-null-lamination.md](quotient-null-lamination.md). Thus
\[
W=\ker(c_2(X)\cdot-),\qquad \dim W=3,
\]
and every triple product of classes in \(W\) is zero. The restriction of the quadratic form to \(W\) has signature \((1,2)\). Choose a finitely generated non-elementary subgroup
\[
G\subset\operatorname{Aut}(X)
\]
and a finite symmetric generating set. Its image on \(W\) is assumed non-elementary; such a subgroup can be chosen from the established non-elementary actual action. Write \(|h|\) for word length.

Choose a hyperbolic element and its two Hölder Green currents \(T_+,T_-\), and put
\[
T_0=T_++T_-.
\]
The class of \(T_0\) is timelike and belongs to \(K=\operatorname{Nef}(X)\cap W\). Its \(G\)-orbit spans \(W\), by the invariant-span argument in [quotient-null-foliation.md](quotient-null-foliation.md#an-integral-relative-interior-class).

## One current for the group orbit

**Proposition.** For a sufficiently large real number \(s>0\), the series
\[
P=\sum_{h\in G}e^{-s|h|}h^*T_0
\tag{1}
\]
defines a positive closed current with Hölder potentials. It satisfies
\[
[P]\in\operatorname{relint}K,\qquad
P^2\ne0,\qquad P^3=0,
\tag{2}
\]
and, for every \(a\in G\),
\[
e^{-s|a|}P\ \le\ a^*P\ \le\ e^{s|a|}P.
\tag{3}
\]

**Proof.** Fix a Hölder exponent \(0<\alpha<1\) valid for \(T_0\). Choose a linear smooth representative \(\theta_v\) for every \(v\in H^{1,1}(X,\mathbb R)\). Currents with an \(\alpha\)-Hölder global potential can be written
\[
\theta_v+dd^cu,\qquad
(v,u)\in H^{1,1}(X,\mathbb R)\oplus C^\alpha(X)/\mathbb R.
\]
For each fixed automorphism \(a\), the pullback is a bounded linear operator on this Banach space: composition \(u\mapsto u\circ a\) is bounded on \(C^\alpha\), and the correction from \(a^*\theta_v\) to \(\theta_{a^*v}\) is \(dd^c\) of a smooth function depending linearly on the finite-dimensional vector \(v\). With the finite generating set, there is one number \(M\ge1\) bounding the operator norms of all generator pullbacks. A word of length \(n\) consequently has norm at most \(M^n\).

The number of group elements of length \(n\) has an exponential upper bound \(A^n\). Choosing \(e^s>AM\) gives absolute convergence of (1) in this Banach space. In particular the potentials converge in \(C^\alpha\), after the fixed smooth cohomological splitting. Every summand is positive, so the limit is positive and closed.

Three orbit classes of \([T_0]\) are linearly independent and occur with positive coefficients in (1). Their positive sum is in \(\operatorname{relint}K\); adding the nef class of the remaining tail stays in this relative interior. This proves the first assertion of (2). Since \(P\ge T_0\),
\[
P^2\ge T_0^2=2T_+\wedge T_-\ne0.
\]
The positive measure \(P^3\) has total mass \([P]^3=0\), so it vanishes.

Finally, reindex the pullback series using \(a^*h^*=(ha)^*\). The triangle inequality for word length gives
\[
\bigl||ka^{-1}|-|k|\bigr|\le |a|.
\]
The coefficient of each \(k^*T_0\) in \(a^*P\) is therefore between \(e^{-s|a|}\) and \(e^{s|a|}\) times its coefficient in \(P\). Positivity proves (3). \(\square\)

The construction provides one current, rather than an invariant cohomology class. The coefficients and the current depend on the generating set and \(s\).

## The resulting support

Let
\[
J_1=\operatorname{supp}P,\qquad J_2=\operatorname{supp}P^2.
\tag{4}
\]
The order relation (3), and its square, imply that both closed sets are \(G\)-invariant. Uniform convergence of the local potentials also gives the positive wedge expansion
\[
P^2=\sum_{h,k\in G}e^{-s(|h|+|k|)}
                  h^*T_0\wedge k^*T_0.
\tag{5}
\]
Hence
\[
J_2=
\overline{\bigcup_{h,k\in G}
\operatorname{supp}(h^*T_0\wedge k^*T_0)}.
\tag{6}
\]
This closed set is independent of \(s\) and of the choice of finite generators, once the group and seed are fixed.

For every immersed holomorphic disk \(\iota:\Delta\to X\), all restrictions below are defined because the potentials are continuous, and positivity gives
\[
\iota^*P=0
\quad\Longleftrightarrow\quad
\iota^*(h^*T_\pm)=0
\quad\text{for every }h\in G.
\tag{7}
\]
One can also obtain the equivalence by pulling back the uniformly convergent local potentials in (1). Equation (3) shows directly that the family of disks satisfying (7) is \(G\)-invariant.

The open complement \(X\setminus J_2\) is invariant, and every pairwise product in (5) vanishes there. This does not say that the individual currents vanish there: \(P^2=0\) is weaker than \(P=0\). It also does not prove equicontinuity of the group action on that open set or identify it with a Fatou domain.

The trace of \(P^2\) charges no proper analytic subset. Thus \(J_2\) is not contained in any proper analytic subset. This analytic density still falls short of \(J_2=X\), exactly the distinction isolated in [quotient-null-web.md](quotient-null-web.md#why-analytic-closure-alone-is-insufficient).

## Woven structure of the square

**Proposition.** Every pairwise product of currents in \(\{h^*T_+,h^*T_-:h\in G\}\) is woven. Consequently \(P^2\) is woven.

**Proof.** Each orbit current is a Green current for a conjugate of the chosen hyperbolic automorphism or its inverse. Its expanding eigenvalue is the same number \(\lambda>1\). The construction in the lamination note therefore gives smooth Kähler forms
\[
\alpha_n=\lambda^{-n}(f^n)^*\theta_A\longrightarrow U,\qquad
\beta_n=\lambda^{-n}(g^n)^*\theta_B\longrightarrow V
\tag{8}
\]
with uniformly convergent local potentials, where \(U,V\) are the two chosen orbit currents and \(\theta_A,\theta_B\) come from very ample divisors.

If \(U\wedge V=0\), there is nothing to prove. Otherwise its class is a positive multiple of \(c_2(X)\). The random-hyperplane argument already proved in the lamination note applies to two independent hyperplanes from these two very ample systems. For almost every fixed choice, all their pullback intersections \(C_n\) are smooth and
\[
\lambda^{-2n}[C_n]\longrightarrow U\wedge V.
\tag{9}
\]
The argument uses only the summable \(O(\lambda^{-n})\) potential error for each hyperplane family and independence of the two choices; it does not require \(g=f^{-1}\).

Write the two divisor classes as \(A_n=(f^n)^*A\), \(B_n=(g^n)^*B\). Their \(H^2\) norms are \(O(\lambda^n)\), and the \(H^4\) norms of \(A_n^2=(f^n)^*(A^2)\) and \(B_n^2=(g^n)^*(B^2)\) are also \(O(\lambda^n)\), by the same total-cohomology bound as in the original construction. Therefore
\[
\deg K_{C_n}=A_n^2B_n+A_nB_n^2=O(\lambda^{2n}).
\tag{10}
\]
The nonzero limiting class in (9) gives \(\operatorname{vol}(C_n)\asymp\lambda^{2n}\). Equations (9)–(10) supply the tangent-lift volume bound, so the already cited tangent-lift criterion makes \(U\wedge V\) woven.

Finally, (5) is a convergent countable positive sum of these woven currents, after expanding \(T_0=T_++T_-\). Their local plaque measures can be placed on the disjoint union of their parameter spaces. The finite total mass of the sum makes this a woven representation of \(P^2\). \(\square\)

Since \(P^3=0\), the bounded-potential restriction argument from the lamination note now produces \(P\)-null plaques from this one woven square. By (7) they are simultaneously null for the entire selected group orbit.

## A proper supported intersection is impossible

Use any local uniformly laminar hypersurface subcurrents of the individual orbit Green currents. “Supported plaque” means a plaque whose parameter belongs to the support of its transverse measure; the local graph families have their usual compact-open topology.

**Lemma.** Let \(D_1,D_2\) be supported hypersurface plaques meeting transversely at a point \(x\), and let \(C=D_1\cap D_2\) denote their smooth curve germ there. Any other supported hypersurface plaque \(D_3\) through \(x\) contains the germ \(C\).

**Proof.** If \(D_3\) did not contain \(C\), a local defining function for \(D_3\) would restrict to a holomorphic function on \(C\) with an isolated zero of some multiplicity \(m\ge1\) at \(x\). Choose a small disk in \(C\) whose boundary avoids \(D_3\). By the holomorphic implicit-function theorem, nearby choices of the first two plaques have intersection curves given by nearby holomorphic graphs over this disk. Their graph parametrizations and defining functions for nearby third plaques vary continuously on compact subsets. Rouché's theorem therefore preserves the number \(m\) of intersection points, counted with multiplicity, for every triple from sufficiently small parameter neighborhoods. The points remain in a fixed relatively compact tubular neighborhood. Each chosen parameter neighborhood has positive transverse measure because its initial plaque was supported.

Let \(S_1,S_2,S_3\) be the currents obtained by these restrictions. They are positive closed on the chosen ball, and each is dominated by its original Green current \(U_i\). They have locally bounded potentials: if \(S_i\le U_i\), local psh potentials for \(S_i\) and \(U_i-S_i\) sum, up to a pluriharmonic function, to a bounded potential for \(U_i\). Local upper bounds for the two psh functions consequently give local lower bounds as well.

On this graph box, the first two currents intersect geometrically in the family of their transverse curve intersections. Restricting the third current to these curves and applying Poincaré–Lelong gives the intersection point masses with their positive multiplicities. These identities follow by using logarithmic defining functions for the graph hypersurfaces and Fubini; the bounded averaged potentials justify the products and restrictions. The triple product thus has mass at least \(m\) times the product of the three positive parameter masses in the selected tubular neighborhood, so
\[
S_1\wedge S_2\wedge S_3\ne0.
\]
On the other hand, monotonicity of bounded-potential products gives
\[
0\le S_1\wedge S_2\wedge S_3
\le U_1\wedge U_2\wedge U_3=0.
\]
The last equality is the residual triple-wedge identity. This contradiction proves the lemma. \(\square\)

The third intersection may be tangent: conservation of its positive multiplicity is precisely why tangency does not evade the argument. Only the first two plaques need to be transverse. The proof does not assert that the full products of arbitrary laminar currents are geometric. The distinction is substantive: in dimension two, [Dujardin, *Sur l'intersection des courants laminaires*](https://arxiv.org/abs/math/0303289) treats geometric intersections of uniformly laminar currents and introduces an additional strong-approximation hypothesis for broader geometric wedge statements. That source does not give the missing geometric-exhaustion theorem for the residual threefold.

**Corollary.** Any two curve germs obtained by intersecting transverse supported hypersurface plaques from the orbit collection coincide wherever they meet. In particular, at a point admitting one such curve germ, all supported plaque conormals through the point span its two-dimensional conormal space.

**Proof.** Write the two curve germs as \(C=D_1\cap D_2\) and \(C'=D_3\cap D_4\), with both pairs transverse at the common point. The lemma makes both \(D_3\) and \(D_4\) contain \(C\). Their smooth one-dimensional intersection germ \(C'\) must therefore equal \(C\). For the conormal assertion, the lemma makes every supported hypersurface through the point contain \(C\), while the first two conormals are independent. \(\square\)

Thus the supported transverse pair intersections form a compatible local family of holomorphic curve plaques, rather than merely a set of uniquely specified tangent lines. This is a statement on their geometric carrier. It neither asserts that this carrier accounts for all of \(P^2\), nor proves holomorphic dependence of the plaques on a transverse parameter, nor supplies a finite analytic web extension.

## Compatibility with the actual woven plaque

The same argument also applies to the woven plaques of \(P^2\), without first expressing \(P^2\) as geometric intersections of the Green hypersurface laminations.

**Proposition.** Let
\[
S=\int[\Gamma_a]\,d\nu(a)\le P^2|_U
\tag{11}
\]
be a positive closed local woven graph subcurrent. Choose its graph family on a smaller box so that the graphs extend across the closure and their parametrizations vary continuously in the compact-open topology. Let \(\Gamma\) be a supported curve plaque from this family, and let \(H\) be a supported hypersurface plaque of a local uniformly laminar subcurrent of an orbit Green current \(U_0\). If \(\Gamma\) and \(H\) meet at an interior point \(x\), then \(H\) contains the curve germ \(\Gamma\) at \(x\).

**Proof.** Every orbit Green current occurs in \(P\) with a positive coefficient. Consequently \(U_0\wedge P^2=0\), either by domination and \(P^3=0\), or by expanding the triple wedges. Since \(S\le P^2\) and \(U_0\) has locally bounded potentials,
\[
0\le U_0\wedge S\le U_0\wedge P^2=0.
\tag{12}
\]
Suppose that \(H\) met \(\Gamma\) properly at \(x\). Its defining function restricted to the smooth curve plaque would have an isolated zero of multiplicity \(m\ge1\). Choose a small disk on \(\Gamma\) with no zero on its boundary. As in the preceding lemma, nearby curve graphs and nearby hypersurface graphs retain \(m\) zeros in that disk by Rouché's theorem. The parameter neighborhoods have positive \(\nu\)-measure and positive hypersurface transverse measure because both original plaques are supported.

Restrict the two graph families to these neighborhoods, obtaining \(S'\le S\) and a positive closed uniformly laminar hypersurface current \(V\le U_0\). The current \(V\) has locally bounded potentials by the domination argument above. Fubini and distributional differentiation give
\[
V\wedge S'
=\int(\iota_a)_*
   dd^c\bigl(v|_{\Gamma_a}\bigr)\,d\nu(a),
\tag{13}
\]
where \(v\) is a bounded local psh potential of \(V\). Expressing \(v\), up to a pluriharmonic function, as the integral of logarithmic defining functions for its hypersurface plaques, Poincaré–Lelong identifies the right side with their proper curve–hypersurface intersection measures. Its mass in the chosen compact tube is at least \(m\) times the product of the two positive parameter masses. Thus \(V\wedge S'\ne0\), contradicting
\[
0\le V\wedge S'\le U_0\wedge S=0.
\]
This proves the proposition. \(\square\)

**Corollary.** If two supported Green hypersurface plaques pass transversely through a point of a supported woven curve plaque in (11), that curve plaque equals their intersection as a germ. In particular, any two supported woven plaques meeting at such a point coincide as germs.

**Proof.** Both hypersurface plaques contain the woven curve germ by the proposition. Their transverse intersection is smooth and one-dimensional, so it equals that germ. Apply the same reasoning to any other supported woven plaque through the point. \(\square\)

This establishes compatibility for actual woven plaques wherever the transverse hypersurface carrier is present. It does not show that almost every woven point lies on two supported transverse Green hypersurface plaques. A point may belong to the support of a Bedford–Taylor product without the existing laminar decomposition yet supplying such a pair through that point.

## Exact continuation problem

The construction now supplies an invariant, analytically dense closed support \(J_2\), a woven current on it, an invariant common-null disk condition, and compatible curve germs on the part represented by transverse intersections of supported Green plaques. The preceding proposition connects the actual supported woven plaques to these germs wherever the transverse carrier is present.

To apply the web-collapse theorem, three further properties remain unproved: two supported transverse hypersurface plaques must pass through almost every relevant woven point; the resulting germ assignment must extend to a finite analytic web; and the measured support in every resulting sheet must be full in its transverse flowbox. The first asks for geometric coverage and does not require assuming an entire wedge-product formula in advance. None follows from (1)–(7) or the incidence lemmas. In particular, neither \(J_2=X\) nor invariance of \(J_2\) alone provides holomorphic dependence of the germ assignment.
