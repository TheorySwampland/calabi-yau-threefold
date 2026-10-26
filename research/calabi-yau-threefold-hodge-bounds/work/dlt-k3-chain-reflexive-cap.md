# Dlt K3 chain and reflexive cap bound

Date: 2026-10-27. Status: a new derived extension to actual projective crepant dlt degenerations, pending separate mathematical review. The earlier [smooth-interface propagation note](k3-interface-propagation.md) is unchanged. The results below extend K3 propagation, the section-transport argument, and the Bini–Favale parameter obstruction to singular components and non-Cartier interfaces. A bound on all smoothing Hodge pairs in this larger singular-component class is not established.

## Geometric hypothesis

Let

\[
f:\mathcal X\longrightarrow (C,0)
\tag{1}
\]

be a projective flat morphism to a smooth complex algebraic curve, after shrinking around \(0\). Assume:

* The total space is normal and \(\mathbb Q\)-factorial.
* The scheme fiber \(F=f^{-1}(0)=\sum_iV_i\) is reduced and connected, and \((\mathcal X,F)\) is dlt.
* The smooth fibers away from \(0\) are strict projective Calabi–Yau threefolds as in the input problem.
* \(K_{\mathcal X}+F\sim_{\mathbb Q,C}0\).
* One irreducible double stratum is a smooth K3 surface. More generally, a normal surface with only Du Val singularities and K3 minimal resolution suffices.

These are hypotheses on an actual degeneration. In particular, no existence of a smoothing is deduced from a formal list of components or normal sheaves. A projective crepant dlt replacement that is an isomorphism over the punctured base and has reduced central fiber satisfies the same setup whenever its relative log canonical class is trivial. Reduction of the central fiber and preservation of the distinguished K3 interface must be checked on that replacement.

## Result

Under (1):

1. After shrinking the base, \(K_{\mathcal X}\sim0\) as an integral Cartier divisor; the relative \(\mathbb Q\)-triviality upgrades to index one.
2. Every double stratum is a Du Val K3 surface. All their minimal resolutions are isomorphic smooth K3 surfaces. There are no triple strata, and the dual graph is a path.
3. On each component, its full double boundary \(B_i\) has coefficient one and no fractional different occurs:
   \[
   K_{V_i}+B_i\sim0.
   \]
   The pair is plt and canonical in the exceptional-discrepancy sense; \(V_i\) itself has canonical singularities. Every double boundary is \(\mathbb Q\)-Cartier on its adjacent components.
4. The total space is smooth, with ordinary semistable crossing, along the smooth locus of every double K3. Non-Cartier normal behavior is confined to Du Val points of that K3.
5. The two adjacent rank-one reflexive normal sheaves on a double K3 are dual. Section transport through an internal component remains valid for these reflexive sheaves and on the common smooth K3 resolution.

Consequently, if one end is a Bini–Favale pair with its original K3 boundary, or its allowed smooth boundary-curve blowup, then

\[
\boxed{n\le17.}
\tag{2}
\]

Thus singular dlt components and non-Cartier K3 interfaces do not restore the unbounded parameter in this construction. The opposite cap lies in a bounded class of canonical threefolds, as proved below.

## Index one on the actual total space

Work over the function field \(K=\mathbb C(C)\). The generic fiber is geometrically connected and has genuinely trivial canonical bundle, so it has a rational relative volume form whose divisor on the generic fiber is zero. Combine it with a rational differential on the base to choose a canonical Weil divisor of the total space supported on the central fiber:

\[
K_{\mathcal X}=\sum_i a_iV_i,\qquad a_i\in\mathbb Z.
\]

Other vertical components can be removed by shrinking \(C\). The relative \(\mathbb Q\)-linear triviality and the fact that \(F\) is principal near \(0\) give

\[
mK_{\mathcal X}=\operatorname{div}(g)
\]

for some positive integer \(m\) and rational function \(g\). Its restriction to the projective geometrically integral generic fiber has no zero or pole, hence lies in \(K^*\). Thus \(g\) comes from the base. Reducedness gives

\[
ma_i=\operatorname{ord}_0(g)
\]

for every \(i\). All \(a_i\) are the same integer, so \(K_{\mathcal X}=aF\) is principal near \(F\). This proves index one. With multiplicities in the central fiber this argument would only compare \(a_i\) to those multiplicities; reducedness is substantive.

A resulting logarithmic four-form has divisor \(-F\). Its residue on \(V_i\) is a rational three-form with divisor precisely the negative of the reduced double boundary. At a codimension-one point of \(V_i\) off the double boundary, \(V_i=F\) is Cartier and regular, so the total space is regular there. At a generic double point, the dlt pair is SNC. These two local calculations account for every prime divisor on \(V_i\), proving

\[
K_{V_i}+B_i=0
\tag{3}
\]

for compatible actual canonical divisors, with no fractional boundary.

## Propagation through a dlt component

The [connectedness theorem of Filipazzi–Svaldi, arXiv:2010.08018v3, Theorem 1.1](https://arxiv.org/html/2010.08018v3) includes both the plt conclusion and birational standard \(\mathbb P^1\)-link structure when the non-klt locus is disconnected. Dlt adjunction and the identification of lc centers with boundary strata are used in their stated ordinary-pair case, with zero moduli part. Standard adjunction and rationality facts can also be found in [Kollár's author manuscript, Chapter 2, Sections 4–6](https://web.math.princeton.edu/~kollar/book/chap2.pdf).

Let \(S\) be the known Du Val K3 boundary on a component \(V\). Adjunction gives

\[
(K_V+B)|_S\sim_{\mathbb Q}K_S+\operatorname{Diff}_S(B-S)\sim_{\mathbb Q}0.
\]

The different is effective and \(K_S\sim0\), so it is zero. It contains the intersections with every other coefficient-one boundary. Dlt strata have the expected codimension and are normal; hence no other boundary meets \(S\).

If there is another boundary, the non-klt locus is disconnected. The connectedness theorem makes the pair plt with exactly two irreducible disjoint boundaries \(S,S'\), and makes \(S'\) birational to \(S\). Adjunction on \(S'\) gives a klt pair

\[
K_{S'}+\Delta_{S'}\sim_{\mathbb Q}0,\qquad\Delta_{S'}\ge0.
\]

Since a resolution of \(S'\) is birational to a K3, and klt singularities are rational, \(h^2(S',\mathcal O_{S'})=1\). Serre duality supplies a nonzero canonical section. Its effective canonical divisor \(G\) satisfies \(G+\Delta_{S'}\sim_{\mathbb Q}0\). An effective \(\mathbb Q\)-linearly trivial divisor on a projective surface is zero. Thus

\[
G=\Delta_{S'}=0,\qquad K_{S'}\sim0.
\]

In particular \(K_{S'}\) is Cartier. A Gorenstein klt surface is canonical, hence Du Val; its minimal resolution is a K3. The minimal resolutions of \(S\) and \(S'\) are birational smooth K3s and therefore isomorphic.

Propagation across the connected fiber now gives only one-boundary or two-boundary components, with no triple stratum. The incidence graph is a path or cycle. Each double boundary is \(\mathbb Q\)-Cartier on its component: it is locally the restriction of a suitable multiple of the other total-space component, which is \(\mathbb Q\)-Cartier by hypothesis. Disconnected components of such a restriction are disjoint and individually \(\mathbb Q\)-Cartier. Consequently \(K_V=-B\) is \(\mathbb Q\)-Cartier.

The dlt component pair with disjoint reduced boundary is plt. Its log canonical divisor (3) is Cartier, so every exceptional discrepancy is an integer greater than \(-1\), hence is nonnegative. The underlying variety is canonical as well, since removing the effective \(\mathbb Q\)-Cartier boundary increases discrepancies.

## Graph and irregularity in the smoothing

The central fiber is demi-normal and has the normalization-conductor exact sequence

\[
0\longrightarrow\mathcal O_F
\longrightarrow\bigoplus_i\mathcal O_{V_i}
\longrightarrow\bigoplus_e\mathcal O_{S_e}
\longrightarrow0.
\tag{4}
\]

Here the reduced conductors are the normal double strata, and there are no triple strata. Each \(S_e\) is a Du Val K3, so \(H^1(S_e,\mathcal O)=0\). Taking cohomology gives

\[
h^1(F,\mathcal O_F)
=b_1(\Gamma)+\sum_i h^1(V_i,\mathcal O_{V_i}).
\tag{5}
\]

The dlt central fiber is semi-log-canonical and Du Bois. Proper flat Du Bois cohomology and base change, in the same scope used in [the earlier chain note](multicomponent-link.md), identify the left side with \(h^1(X_t,\mathcal O_{X_t})=0\). Thus the graph is a path and every component has irregularity zero. A distinguished one-boundary Bini–Favale component already excludes a cycle, independently of this cohomology argument.

## Smooth locus of an interface

The following local observation also justifies normal matching without assuming a smooth total space.

Near a double K3 \(S=V\cap W\), there are no other components, and \(V+W=F\) is Cartier. Take the local finite cyclic cover making the \(\mathbb Q\)-Cartier divisor \(V\) Cartier. It is quasi-étale, and the pullback of \(W\) is Cartier as well. Finite crepant adjunction on the lifted double stratum gives a finite map to \(S\) with zero different. Over \(S_{\rm reg}\), Riemann–Hurwitz and effectivity of the lifted different exclude divisorial ramification; purity then makes this surface map étale.

The lifted double stratum is smooth there. It is the intersection of two Cartier divisors in the normal covering total space. Locally its regular local ring is obtained by quotienting by their two equations. The embedding-dimension criterion therefore makes the covering total space regular. The cyclic stabilizer at any point of the lifted stratum is trivial because the surface cover is étale, so the original total space is regular too. The two central components meet transversely, with local equation \(uv=t\) after a unit change.

Hence the usual inverse-normal identity holds over \(S_{\rm reg}\). Both normal sheaves extend reflexively across the finitely many Du Val points, so it holds globally as an identity of rank-one reflexive sheaves:

\[
\mathcal N_{S/V}\simeq\mathcal N_{S/W}^{\vee}.
\tag{6}
\]

This conclusion does not produce a smooth crepant resolution of the fourfold at the Du Val points.

## Reflexive normal and exact restriction

For a boundary \(S\subset V\), define

\[
\mathcal N_{S/V}:=\mathcal O_V(S)/\mathcal O_V.
\tag{7}
\]

It is the normal line bundle on the smooth Cartier locus, and is a rank-one reflexive sheaf on the normal surface \(S\). To see the latter assertion, locally near \(S\) the relation (3) gives \(S\sim-K_V\). Every sheaf \(\mathcal O_V(mK_V)\) is Cohen–Macaulay: use the local index-one cover, which is klt and hence Cohen–Macaulay, and take its character summands. The depth lemma applied to (7) makes the quotient Cohen–Macaulay of dimension two. It has generic rank one and agrees with a line bundle in codimension one on \(S\), so it is reflexive. The same argument works for quotients of successive powers. The index-cover construction and the relevant Cohen–Macaulay properties are recalled in [Kollár, Chapter 2, Example 51 and Section 4](https://web.math.princeton.edu/~kollar/book/chap2.pdf).

For an internal component with boundaries \(S_0,S_\infty\), write \(\mathcal N_i=\mathcal N_{S_i/V}\). Disjointness and the preceding depth argument give exact sequences

\[
0\to\mathcal O_V(-S_\infty)
\to\mathcal O_V(S_0-S_\infty)
\to\mathcal N_0\to0,
\tag{8}
\]

\[
0\to\mathcal O_V(S_0-2S_\infty)
\to\mathcal O_V(S_0-S_\infty)
\to\mathcal N_\infty^{\vee}\to0.
\tag{9}
\]

The quotient in (9) is the reflexive conormal, rather than an unqualified tensor inverse of a noninvertible sheaf.

Since \(q(V)=0\) and constants restrict isomorphically to \(S_\infty\),

\[
H^1(V,\mathcal O_V(-S_\infty))=0.
\]

On the generic \(\mathbb P^1\) ruling, \(S_0-S_\infty\) has degree zero and \(S_0-2S_\infty\) has degree minus one. Exceptional divisors of a resolution of the klt threefold are uniruled and cannot dominate the K3 base; this uses [Hacon–McKernan, *On Shokurov's rational connectedness conjecture*](https://math.mit.edu/~mckernan/Papers/new.pdf). Thus the generic degree computation is valid on a resolved ruling and gives

\[
H^0(V,S_0-2S_\infty)=0.
\]

Equations (8)–(9) provide an injection

\[
T:H^0(S_0,\mathcal N_0)
\hookrightarrow H^0(S_\infty,\mathcal N_\infty^{\vee})
\tag{10}
\]

preserving ratios of nonzero sections in the common K3 function field.

## Transport on the smooth K3 resolution

Let \(\pi_i:\widetilde S\to S_i\) be the minimal resolutions, identified through the common smooth K3. For a rank-one reflexive sheaf \(\mathcal M\) on \(S_i\), set

\[
L(\mathcal M):=(\pi_i^*\mathcal M)^{\vee\vee}.
\]

This is a line bundle and

\[
\pi_{i*}L(\mathcal M)=\mathcal M,
\qquad
H^0(\widetilde S,L(\mathcal M))=H^0(S_i,\mathcal M).
\tag{11}
\]

Indeed a section on the resolution restricts over the smooth locus and extends uniquely in the reflexive sheaf; the reverse inclusion comes from pullback. This avoids replacing \(L(\mathcal M^{\vee})\) by \(L(\mathcal M)^{-1}\), which need not be valid at a Du Val point.

Suppose

\[
L(\mathcal N_0)=A+E,
\qquad A\text{ globally generated},\quad E\ge0.
\]

Transport the subsystem \(s_EH^0(\widetilde S,A)\) through (10). Ratio preservation identifies the image with \(qH^0(A)\) for a rational section \(q\) of \(L(\mathcal N_\infty^{\vee})-A\). Global generation of \(A\) forces \(q\) to be regular everywhere. Therefore

\[
L(\mathcal N_\infty^{\vee})=A+E',\qquad E'\ge0.
\tag{12}
\]

Across the next interface, (6) identifies the actual reflexive sheaf in (12) with the next incoming normal. The same fixed globally generated class \(A\) thus reaches the final cap. No Cartier multiple, index-dependent loss, or unproved cancellation of exceptional root divisors is used.

## Singular cap lemma

Let \(Z\) be a normal projective canonical threefold, and let \(S\subset Z\) be a prime \(\mathbb Q\)-Cartier Du Val K3 divisor. Assume

\[
K_Z+S\sim0,
\quad (Z,S)\text{ is plt and canonical},
\quad H^1(Z,\mathcal O_Z)=0.
\]

On its K3 minimal resolution suppose

\[
L(\mathcal N_{S/Z})=A+E,
\qquad A\text{ ample and globally generated},\quad E\ge0.
\tag{13}
\]

Then

\[
\boxed{A^2\le\operatorname{vol}_Z(-K_Z)\le72.}
\tag{14}
\]

Moreover these cap varieties form a bounded family.

The reflexive restriction sequence gives

\[
H^0(Z,\mathcal O_Z(S))\twoheadrightarrow H^0(S,\mathcal N_{S/Z}).
\]

Lift the subsystem \(s_EH^0(A)\) and adjoin the canonical section of the effective Weil divisor \(S\). Resolve this linear system. On a smooth resolution \(p:W\to Z\), its moving part is a globally generated integral divisor \(L\), and

\[
p^*S\ge L,
\qquad
L\sim\widetilde S+G,quad G\ge0,
\qquad
L|_{\widetilde S}=r^*A
\]

after resolving the induced map \(r:\widetilde S\to\widetilde S_{\min}\). The first inequality is valid for a \(\mathbb Q\)-Cartier Weil linear system: a local section of \(\mathcal O_Z(S)\), raised to a Cartier-index power, is a section of the corresponding Cartier power. Its pullback therefore has no pole beyond \(p^*S\). Principalizing the selected evaluation ideal only subtracts an effective fixed part.

As in the smooth cap proof,

\[
\operatorname{vol}_Z(S)\ge L^3
=L^2\widetilde S+L^2G\ge A^2>0.
\tag{15}
\]

The selected system is consequently generically finite. A general distinct divisor \(S_1\in|S|\) gives another canonical pair \((Z,S_1)\): on a resolution of the system and of \(S\), its exceptional orders are no greater than those of the member \(S\), while its strict transform is a general smooth member. Thus

\[
\Delta=\tfrac12(S+S_1)
\]

is \(1/2\)-lc, \(K_Z+\Delta\sim_{\mathbb Q}0\), and \(\Delta\) is big. The same application of [Birkar, *Singularities of linear systems and boundedness of Fano varieties*, Corollary 1.4](https://api.repository.cam.ac.uk/server/api/core/bitstreams/d9a01fe9-f588-4ed8-974c-a93ed02f56d2/content#page=3) as in [cap boundedness](cap-boundedness.md) therefore bounds the original singular cap varieties.

For the numerical bound, the klt big log Calabi–Yau boundary makes \(Z\) of Fano type. After a small \(\mathbb Q\)-factorialization, an anticanonical MMP gives a weak Fano model \(Z'\). The rational log volume form with divisor \(-S\) identifies the log canonical divisors throughout. The pair remains canonical: every newly exceptional valuation either was exceptional over \(Z\), with nonnegative discrepancy, or is a contracted original prime other than \(S\), with discrepancy zero. The big prime \(S\) survives. Removing its effective \(\mathbb Q\)-Cartier transform shows that \(Z'\) has canonical singularities. The volume estimate of [Jiang–Zhang–Zou, arXiv:2510.06856v1, Theorem 1.1](https://arxiv.org/html/2510.06856v1) gives

\[
\operatorname{vol}_Z(-K_Z)\le(-K_{Z'})^3\le72.
\]

This proves (14). Smoothness of the cap and Cartierness of its boundary were not assumed.

## Application to the unbounded log pair

Take the distinguished Bini–Favale end with boundary normal \(L_n^{-1}\), where

\[
L_n^2=4n+2,
\qquad L_n\text{ is ample and globally generated}.
\]

A smooth blowup along a boundary curve changes the normal to \(L_n^{-1}(-C)\), with \(C\ge0\), so it retains the same globally generated summand on the inverse normal. Normal matching (6), followed by reflexive transport (12), gives at the opposite cap

\[
L(\mathcal N_{S/Z})=L_n+E_{\rm end},\qquad E_{\rm end}\ge0.
\]

The actual smoothing supplies \(q(Z)=0\) by (5), and the component argument supplies all singularity and index hypotheses of the cap lemma. Hence

\[
4n+2\le72,
\]

which is (2). This is a necessary-condition obstruction, not a smoothing construction for the remaining values of \(n\).

## Remaining Hodge issue

The path and the cap estimate are established in the displayed dlt scope. They do not by themselves bound the Hodge numbers of every smoothing with \(1\le n\le17\). The previous arbitrary-link topology proof uses smooth Białynicki–Birula strata, smooth-component cohomology, and a semistable weight spectral sequence. Those steps have not been transferred here to canonical singular internal components and a singular fourfold total space.

A projective crepant refinement that is genuinely smooth and semistable, retains the distinguished end, and has the same generic fiber would place the family back in the earlier bounded class. The dlt assumptions alone are not a proof that such a refinement exists. Conversely, no actual growing family of singular links with projective smooth strict Calabi–Yau smoothing has been constructed. Uncontrolled local numerical data are not being asserted to be realizable.

The remaining singular-component mechanism would have to create unbounded surviving topology at bounded \(n\), despite canonical index-one component pairs, Du Val K3 interfaces, reflexive normal transport, and a bounded final cap. Increasing the original Bini–Favale parameter or adjoining a non-K3 branching network is no longer such a mechanism.
