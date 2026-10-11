# Disconnected K3 boundary and birational linking

## Scope

Let \(X_0=\bigcup_{v\in V}Y_v\) be a connected simple normal crossing threefold over \(\mathbb C\), with smooth projective components, trivial dualizing sheaf, and no triple locus. Assume every connected component of its double locus is a smooth K3 surface. Give its dual graph \(\Gamma\) one edge for each connected double surface, including separate edges for disconnected intersections of the same two components.

The conclusions below are proved:

* Every vertex of \(\Gamma\) has degree at most two.
* If \(X_0\) admits a proper analytic semistable smoothing to a strict projective Calabi–Yau threefold, then \(\Gamma\) is a path, allowing a single vertex.
* The two K3 boundaries of every internal component are isomorphic, so all edge K3 surfaces in a nontrivial path are isomorphic.
* A globally generated line bundle contained in the incoming normal bundle up to an effective divisor remains contained in the inverse outgoing normal bundle up to an effective divisor. This supplies the transport statement needed for the Bini–Favale chain obstruction.

Birational linking alone does **not** identify their normal bundles as inverses. The final section gives an explicit counterexample to that inference.

## Connectedness theorem

The ordinary-pair specialization of [Filipazzi–Svaldi, Theorem 1.1](https://arxiv.org/html/2010.08018#S1) applies to a projective morphism \(f:(Y,B)\to T\) with \(K_Y+B\sim_{\mathbb Q,f}0\). If \(f^{-1}(t)\) is connected but its intersection with \(\operatorname{Nklt}(Y,B)\) is disconnected, that intersection has exactly two connected components. On a dlt model, the pair is plt near the fibre and becomes birational to a standard \(\mathbb P^1\)-link after an étale base change \((t'\in T')\to(t\in T)\) with \(k(t')=k(t)\). The theorem itself is stated more generally for generalized pairs.

Their Definition 2.21 specifies two distinguished prime divisors mapping isomorphically onto the link base; the pair is plt, log-canonically trivial over that base, and every reduced fibre is \(\mathbb P^1\). Definition 2.24 and its following observation give birational identifications between linked boundary centres.

Apply this over \(T=\operatorname{Spec}\mathbb C\) to

\[
D_v=\sum_{e\ni v}S_{v,e},\qquad K_{Y_v}+D_v\sim0.
\]

This relation follows by restricting \(\omega_{X_0}\) to \(Y_v\). The surfaces \(S_{v,e}\) are disjoint because there is no triple locus. The pair is already smooth and plt, so the identity is a dlt model. Its non-klt locus is exactly \(D_v\). The theorem therefore says that a disconnected nonempty \(D_v\) has exactly two components; no \(D_v\) can have three.

There is no nontrivial étale-cover issue over the complex point: an étale scheme over \(\operatorname{Spec}\mathbb C\) is a disjoint union of complex points, and one selects the specified point. This statement concerns the theorem's base change in \(T\); it does not claim that the resulting link is an ordinary product or an untwisted bundle over its own surface base.

For two boundary components, the induced birational map \(S_{v,1}\dashrightarrow S_{v,2}\) is an isomorphism because both are smooth minimal K3 surfaces. Thus the boundary surfaces themselves can be identified. The ambient birational map need not be an isomorphism near them.

[Moraga, Theorem 1.4](https://arxiv.org/html/2405.18516#S1), further characterizes a standard link as the projectivization of a split rank-two \(\mathbb Q\)-vector bundle. This is a description of the standard model, not an assertion that the original \(Y_v\) is such a projectivization.

## Cycle exclusion

For an algebraic proper flat smoothing, there is a particularly direct coherent-cohomology proof. Every fibre near the SNC fibre is Du Bois. [Du Bois, Théorème 4.6 and Example 4.7, printed p.69](https://www.numdam.org/article/BSMF_1981__109__41_0.pdf), give local freeness and base change for \(R^if_*\mathcal O_{\mathcal X}\) in this situation; Example 4.7 includes smooth and normal crossing fibres. Consequently

\[
h^1(X_0,\mathcal O_{X_0})=h^1(X_t,\mathcal O_{X_t})=0.
\]

Since there are no triple intersections, the normalization sequence is

\[
0\longrightarrow\mathcal O_{X_0}
\longrightarrow\bigoplus_v\mathcal O_{Y_v}
\longrightarrow\bigoplus_e\mathcal O_{S_e}
\longrightarrow0.
\]

The components and double surfaces are connected, and \(H^1(S_e,\mathcal O_{S_e})=0\). Taking cohomology gives

\[
0\longrightarrow\mathbb C
\longrightarrow\mathbb C^{V}
\longrightarrow\mathbb C^{E}
\longrightarrow H^1(X_0,\mathcal O_{X_0})
\longrightarrow\bigoplus_v H^1(Y_v,\mathcal O_{Y_v})
\longrightarrow0,
\]

where the map between powers of \(\mathbb C\) is the graph incidence map. Hence

\[
h^1(X_0,\mathcal O_{X_0})=b_1(\Gamma)+\sum_vq(Y_v).
\]

Both terms vanish. The connected graph is a tree, and its maximum degree is at most two, so it is a path. In particular, two parallel edges are already excluded. Upper semicontinuity by itself would not justify this argument: it allows the special fibre's \(h^1\) to be larger.

For a proper analytic semistable smoothing, an alternative avoids assuming algebraicity or projectivity of the total space. The Clemens contraction \(c_t:X_t\to X_0\) has point fibres off the double locus and circle fibres on it; see [Hashimoto–Sano, Theorem 2.9](https://arxiv.org/html/1902.01027#S2). All fibres are connected, so proper base change gives \((c_t)_*\mathbb Q=\mathbb Q_{X_0}\), and the Leray spectral sequence injects

\[
H^1(X_0,\mathbb Q)\hookrightarrow H^1(X_t,\mathbb Q).
\]

The constant-sheaf normalization sequence likewise injects \(H^1(\Gamma,\mathbb Q)\) into \(H^1(X_0,\mathbb Q)\). Since a strict projective Calabi–Yau has \(b_1(X_t)=0\), cycles are impossible. This proves the path conclusion under the analytic semistable hypothesis stated above.

## Normal-bundle failure

Take a projective K3 surface \(S\) and a line bundle \(L\). Let

\[
P=\mathbb P_S(\mathcal O_S\oplus L)
\]

with its two disjoint sections \(S_+\) and \(S_-\), chosen so that

\[
N_{S_+/P}\simeq L,\qquad N_{S_-/P}\simeq L^{-1},\qquad
K_P+S_++S_-=0.
\]

Choose any nonempty smooth curve \(C\subset S_+\), and blow it up:
\(b:V=\operatorname{Bl}_C(P)\to P\), with exceptional divisor \(E\). If \(D_\pm\) denote strict transforms, then

\[
K_V=b^*K_P+E,\qquad D_+=b^*S_+-E,\qquad D_-=b^*S_-,
\]

so \(K_V+D_++D_-=0\). Both \(D_\pm\) are still isomorphic to \(S\), and the pair is smooth, projective, and plt. It is crepant birational to the standard link. Nevertheless,

\[
N_{D_+/V}\simeq L(-C),\qquad
N_{D_-/V}\simeq L^{-1},\qquad
N_{D_+/V}\otimes N_{D_-/V}\simeq\mathcal O_S(-C)\ne\mathcal O_S.
\]

Thus the two surfaces are identified perfectly while their normal bundles fail to be inverses. This also changes their self-intersection squares in general. No issue about singular standard models or finite covers is needed for the failure.

Under a specified sequence of boundary-curve blowups from an actual split bundle, the transported normal sum is the negative of the effective sum of centres. In that restricted setting, any ample test class \(H\) gives a one-sided numerical inequality. For an arbitrary internal component only known to be birationally linked, the cited theorem does not provide a factorization with a controlled sign, nor does it supply the corresponding normal-bundle inequality.

Exact inverse-normal transport is therefore unavailable. The following weaker statement suffices, and holds for every smooth projective internal component under consideration.

## Section transport

**Lemma.** Let \(V\) be a smooth projective threefold with disjoint smooth K3 divisors \(D_0,D_\infty\) and \(K_V+D_0+D_\infty\sim0\). Identify \(D_0\) and \(D_\infty\) through the K3 isomorphism \(\phi\) induced by a birational standard link, and write \(N_i=N_{D_i/V}\).

There is an injective linear map

\[
T:H^0(D_0,N_0)\hookrightarrow H^0(D_\infty,N_\infty^{-1})
\]

which preserves ratios of nonzero sections under \(\phi\). In particular, if

\[
N_0\simeq A\otimes\mathcal O_{D_0}(E)
\]

with \(A\) globally generated and \(E\) effective, then

\[
\phi^*N_\infty^{-1}\simeq A\otimes\mathcal O_{D_0}(E')
\]

for an effective integral divisor \(E'\) on \(D_0\).

**Proof of the generic ruling fact.** Birational linking identifies the function field of \(V\) with \(K(S)(t)\), where \(S=D_0\), and identifies the two boundary divisors with the two rational points of the generic \(\mathbb P^1\). Choose a smooth projective common resolution

\[
p:W\to V,\qquad r:W\to S
\]

of this rational ruling. It can be chosen with \(p\) a composition of blowups in smooth centres and with smooth exceptional divisors. Every \(p\)-exceptional prime divisor is birational to a ruled surface over a curve or to a rational surface. Consequently it cannot dominate the K3 surface \(S\): a generically finite morphism to \(S\) would pull its nonzero holomorphic two-form back to such a surface, contradicting the vanishing of its geometric genus.

All \(p\)-exceptional divisors are therefore vertical over \(S\). On the generic fibre \(F\simeq\mathbb P^1_{K(S)}\), the pullback of each \(D_i\) has degree one. It follows that

\[
H^0(V,\mathcal O_V(D_0-2D_\infty))=0.
\tag{2}
\]

Indeed, a nonzero section would restrict to a nonzero section of a degree-minus-one line bundle on \(F\). Similarly, \(\mathcal O_V(D_0-D_\infty)|_F\) has degree zero. Ratios of two nonzero sections of \(\mathcal O_V(D_0-D_\infty)\) are thus constant on \(F\), so belong to \(K(S)\).

This argument uses the non-uniruled K3 base. Exceptional divisors of an arbitrary resolved rational map need not be vertical; no such general assertion is being made.

**Proof of the linear injection.** The variety \(V\) is birational to \(S\times\mathbb P^1\), so \(H^1(V,\mathcal O_V)=0\). The exact sequence

\[
0\to\mathcal O_V(-D_\infty)\to\mathcal O_V
\to\mathcal O_{D_\infty}\to0
\]

gives \(H^1(V,\mathcal O_V(-D_\infty))=0\), since the map between global constants is an isomorphism. Restriction to \(D_0\), using disjointness, now gives an isomorphism

\[
H^0(V,\mathcal O_V(D_0-D_\infty))
\xrightarrow{\ \sim\ }H^0(D_0,N_0).
\tag{3}
\]

Restriction to \(D_\infty\) and (2) give an injection

\[
H^0(V,\mathcal O_V(D_0-D_\infty))
\hookrightarrow H^0(D_\infty,N_\infty^{-1}).
\tag{4}
\]

Compose the inverse of (3) with (4). The generic ruling fact proves ratio preservation, because both restrictions evaluate the same rational functions from \(K(S)\) on the two sections.

**Proof of integral effective transport.** Multiplication by the canonical section of \(E\) includes \(H^0(S,A)\) in \(H^0(S,N_0)\). Transport this subspace using \(T\), and identify the target with \(S\) by \(\phi\). Ratio preservation means that its image is

\[
q\,H^0(S,A)
\]

for one nonzero rational section

\[
q\in\operatorname{Rat}\bigl(\phi^*N_\infty^{-1}\otimes A^{-1}\bigr).
\]

For every point of \(S\), global generation supplies a section of \(A\) nonvanishing there. Its product with \(q\) is a global regular target section. Thus \(q\) has no pole anywhere, and its zero divisor is an effective integral divisor \(E'\). This proves the assertion.

## Consequence for a chain

The lemma applies repeatedly along a path. The normal-bundle equality at each double surface converts the inverse outgoing normal bundle of one internal component into the incoming normal bundle of the next. The initial globally generated class \(A\) is transported by the successive K3 isomorphisms and remains contained in every incoming normal bundle up to an effective divisor.

For the Bini–Favale boundary, its inverse normal bundle

\[
A=p^*\mathcal O_{\mathbb F_1}(\gamma+(n+1)f)
\]

is globally generated and ample for \(n\ge1\). At the far endpoint, its boundary normal bundle therefore has the form \(A(E)\), with \(E\) an effective integral divisor after identifying the boundary K3 surfaces. The original ample subsystem survives throughout the chain, and its section ratios remain unchanged. This is the precise contribution needed for the endpoint argument in [multicomponent-gluing.md](multicomponent-gluing.md); no claim that the two normal bundles of each internal component are exact inverses is used.
