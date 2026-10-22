# Ulrich positivity and bounded-genus transfer

Date: 2026-10-23. Status: a general genus-transfer theorem and its volume-or-fibration consequence. Independent review remains pending. The unrestricted deformation-finiteness question remains unresolved.

Subsequent update: the [stable primitive kernel](general-primitive-pencil-bound.md) improves the rank-one primitive consequence to \(H^3\le48(G-1)\) for a genus-\(G\) quotient-section pencil. The [geometric selection note](general-quasietale-geometric-selection.md) additionally bounds finite étale covers of the quotient section and resolution when \(c_2H>0\), and expresses each finite projection's Jacobian by a nondegenerate quadratic form in anti-invariant sections. These results do not yet produce the pencil.

The [anti-invariant Ulrich sheaf](general-quasietale-deficit.md#ulrich-sheaf-from-the-cover) supplies enough positivity to control the ramification of every pencil on a resolved quotient hyperplane. No verticality condition on the exceptional curves is needed. A uniform existence theorem for low-genus pencils is still missing.

## Setting

Let

\[
f:X\longrightarrow Y=X/\langle\sigma\rangle,
\qquad H=f^*A,
\qquad H^0(Y,A)=H^0(X,H)
\tag{1}
\]

be a complete quasi-étale double map, with \(X\) a smooth strict projective Calabi–Yau threefold and \(H\) ample and globally generated. Neither Picard number one nor primitivity is assumed initially. Write \(d=H^3\).

The [complete-map theorem](general-quasietale-complete-map.md) shows that \(\sigma\) is symplectic and has a nonempty disjoint union of smooth fixed curves \(C\). Blowing up these curves gives a smooth double-cover diagram

\[
W=\operatorname{Bl}_C X\xrightarrow{p}Y'
\xrightarrow{q}Y,
\qquad b:W\longrightarrow X,
\]

where \(q\) is crepant and \(K_{Y'}\sim0\). Let

\[
L=q^*A,\qquad
p_*\mathcal O_W=\mathcal O_{Y'}\oplus\mathcal O_{Y'}(-B),
\qquad 2B\sim E=\sum_iE_i.
\tag{2}
\]

Here \(B\) is a Cartier divisor determined by the eigensheaf and \(E\) is the actual reduced branch divisor. In particular, the notation does not identify a literal half of \(E\) with an integral divisor.

The Ulrich argument proves that

\[
N=2L-B
\tag{3}
\]

is globally generated and defines a birational morphism. For the genus-transfer theorem, only its nefness is needed.

Choose a general \(T\in|A|\), and set

\[
D=f^{-1}(T)\in|H|,\qquad
S=q^{-1}(T)\in|L|.
\]

The surface \(D\) is smooth and intersects \(C\) transversely. The surface \(T\) has ordinary double points at the images of \(D\cap C\), and \(S\) is its smooth minimal resolution. The inverse image \(\widehat D=p^{-1}(S)\) is the blowup of \(D\) at these points. Thus

\[
\pi:\widehat D\longrightarrow S
\tag{4}
\]

is a smooth finite flat double cover, branched along the disjoint exceptional \((-2)\)-curves \(E_S=E|_S\).

Adjunction and (3) give

\[
K_S=L|_S,\qquad
N|_S=2K_S-B|_S\text{ is nef},\qquad
E_S\sim2B|_S.
\tag{5}
\]

In particular \(K_S\) is nef and big. Also \(q(S)=0\): trace injects \(H^1(S,\mathcal O_S)\) into \(H^1(\widehat D,\mathcal O_{\widehat D})=H^1(D,\mathcal O_D)=0\).

## Genus transfer

**Theorem.** Suppose \(S\) has a rational pencil whose general geometrically connected fiber has genus \(g\) after resolving its base points. Then \(g\ge2\), and the smooth ample surface \(D\subset X\) has a rational pencil of genus at most

\[
6g-5.
\tag{6}
\]

This holds even when some exceptional curves of \(S\to T\) are horizontal for the pencil.

**Proof.** Since \(q(S)=0\), the base curve of the pencil is \(\mathbb P^1\). Remove its fixed components, and let \(F\) denote its general moving member on \(S\). Resolve all base points, including infinitely near ones, with multiplicities \(m_j\). Adjunction on the resolved surface gives

\[
K_SF=2g-2-\sum_jm_j\le2g-2.
\tag{7}
\]

The left side is positive. Otherwise Hodge index, using \(K_S^2>0\), would give \(F^2<0\), whereas the moving members have \(F^2\ge0\). This also proves \(g\ge2\).

Nefness in (5) now supplies the branch-degree estimate

\[
0\le E_SF=2(B|_S)F
\le4K_SF
\le8g-8.
\tag{8}
\]

The first inequality holds because a general \(F\) is not a component of the fixed effective divisor \(E_S\).

Normalize a general \(F\) and pull back the double cover (4). If the resulting curve is connected, its branch points are exactly those at which the pullback of the branch section has odd vanishing order. Their number \(r\) therefore satisfies

\[
r\le\deg(E_S|_{F^\nu})=E_SF.
\tag{9}
\]

This inequality includes base points on \(E_S\), singularities of \(F\) at those base points, and tangencies to \(E_S\). Passing to the normalization counts the local intersection orders along each branch; replacing an order by its parity can only reduce their sum. Thus no hypothesis about exceptional verticality or transverse intersection with \(E_S\) is used.

Riemann–Hurwitz and (8) give the genus \(\widetilde g\) of the normalized inverse image:

\[
2\widetilde g-2=2(2g-2)+r,
\qquad
\widetilde g=2g-1+r/2\le6g-5.
\tag{10}
\]

If the general pullback is disconnected, it has two components, each birational to \(F\), so the connected fibers of the Stein factorization have genus \(g\). The Stein base is again \(\mathbb P^1\), because a resolution of \(\widehat D\) has irregularity zero. Finally, blowing down \(\widehat D\to D\) gives a rational pencil with the same general normalization genus. This proves (6). \(\square\)

When every branch curve is vertical, \(E_SF=0\) and the stronger old estimate \(\widetilde g\le2g-1\) remains valid. The new statement bounds the additional ramification when that condition fails.

## Volume or fibration

Apply the [ample-surface pencil theorem](general-section-fibration-bound.md#volume-or-fibration) to \(D\in|H|\). The preceding theorem gives the following consequence.

**Corollary.** If the resolved quotient hyperplane \(S\) has a rational pencil of genus at most \(G\), then at least one of the following holds:

* \(X\) admits a morphism to \(\mathbb P^1\) with connected fibers, whose general fiber is a K3 or an abelian surface;
* \(H^3\le4(6G-5)(6G-6)\).

For \(\rho(X)=1\), the first alternative is impossible, so

\[
\boxed{H^3\le4(6G-5)(6G-6).}
\tag{11}
\]

For example, a genus-two pencil on \(S\) gives \(H^3\le168\) in Picard rank one, while a genus-three pencil gives \(H^3\le624\).

For each fixed \(G\), the entire collection in the corollary is algebraically bounded: the fibered alternative uses the established boundedness of fibered members, and the remaining alternative uses the ample [bounded-volume lemma](numerical-route.md#bounded-volume-lemma). If \(\rho(X)=1\) and \(H\) is numerically primitive, the same boundedness holds for the entire smooth projective deformation saturation by invariance of the primitive cubic.

## The acyclic difference lies outside the big movable cone

The other natural candidate is

\[
D_0=L-B=N-L.
\tag{12}
\]

Its [established identities](general-quasietale-complete-map.md#algebra-on-the-crepant-resolution) are

\[
H^i(Y',D_0)=0\quad\text{for every }i,
\qquad
D_0^3=\gamma-\frac{d+c}{2},
\qquad
c_2(Y')D_0=-2D_0^3,
\qquad
LD_0^2=\frac{d-c}{6},
\tag{13}
\]

where \(c=c_2(X)H\) and \(\gamma=\sum_i(g(C_i)-1)\).

**Proposition.** The class of \(D_0\) cannot be both big and in the closed movable cone.

**Proof.** Suppose otherwise. The big cone lies in the effective cone, so [Kawamata, *On the cone of divisors of Calabi–Yau fiber spaces*, Definition 1.1 and Theorem 2.3](https://arxiv.org/pdf/alg-geom/9701006#page=7) apply: a finite sequence of \(D_0\)-flops makes its strict transform \(D_0^+\) nef and big. These models stay smooth. Indeed, [Kollár, *Flops*, Theorem 2.4, printed p. 17](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/935429C246CD9BA763F639D42166A39D/S0027763000001240a.pdf/div-class-title-flops-div.pdf#page=3) proves that a Cartier-divisor flop of a terminal threefold preserves its analytic singularities. The transformed divisor is consequently Cartier at every step.

Sections are unchanged by these small birational maps. On the final smooth Calabi–Yau model, Kawamata–Viehweg vanishing, Riemann–Roch and nonnegativity of \(c_2\) on nef divisors give

\[
h^0(D_0)=h^0(D_0^+)
=\frac{(D_0^+)^3}{6}+\frac{c_2D_0^+}{12}>0.
\]

This contradicts (13). \(\square\)

Thus a proposed movability theorem for \(D_0\) would have to place it on the non-big boundary. Its cube on the original model is not, by itself, its movable volume: flops change the cubic form.

There is also an unconditional bound on its nef threshold. Define

\[
\varepsilon=\sup\{t\ge0:L-tB\text{ is nef}\}.
\]

Then

\[
\frac12\le\varepsilon\le1.
\tag{14}
\]

The lower bound is (3). If \(L-tB\) were nef for some \(t>1\), then

\[
D_0=\left(1-\frac1t\right)L+\frac1t(L-tB)
\]

would be nef and big, contradicting the same vanishing and Riemann–Roch argument. If \(\varepsilon=1\), closedness of the nef cone makes \(D_0\) nef. Equation (13), together with \(D_0^3\ge0\) and \(c_2D_0\ge0\), then forces

\[
D_0^3=c_2D_0=0,
\qquad \gamma=\frac{d+c}{2}.
\tag{15}
\]

If also \(d>c\), then \(LD_0^2>0\), so \(\nu(D_0)=2\). No argument here forces \(\varepsilon=1\), or even puts \(D_0\) in the closed movable cone. The actual double-quintic example in the preceding note already excludes an unconditional movability assertion.

## Remaining geometric input

The [uniform hull theorem](general-small-degree-hull.md#application-to-the-double-cover-residual) also bounds the \(c_2(X)H=28\) branch, so the residual primitive complete double-map branch now has \(0\le c_2(X)H\le24\). Its quotient canonical surfaces lie a bounded distance from Castelnuovo's line. The result above replaces the earlier exceptional-verticality requirement by a uniform quantitative estimate. It requires only a low-genus rational pencil on one resolved general quotient hyperplane.

No theorem established here supplies such a pencil with uniformly bounded genus throughout that residual branch. A pencil obtained by intersecting with the polarization has genus growing with \(H^3\); it cannot be substituted for the required uniform input. Likewise, global generation and birationality of \(N\) do not themselves bound \(N^3\), whose expression still contains the genera of the fixed curves. The remaining step is the existence of low-genus pencils, rather than control of the ramification after a pencil is found.
