# Canonical cap index and boundary topology

Author: Lacia. Date: 2026-10-28. Status: index-one recovery for an ample Cartier Calabi–Yau boundary, simple connectivity in the isolated-lci sector, and an exact deformation-class consequence; new deductions await independent review.

## Result

All varieties are over \(\mathbf C\).

**Index theorem.** Let \(W\) be a normal projective klt fourfold, smooth near a smooth connected ample effective Cartier divisor \(X\). If \(\omega_X\simeq\mathcal O_X\), then

\[
\boxed{
\omega_W\simeq\mathcal O_W(-X),\qquad
W\text{ is canonical Gorenstein Fano},\qquad
H^1(X,\mathcal O_X)=H^2(X,\mathcal O_X)=0.
}
\tag{1}
\]

In particular, strictness of the boundary follows rather than needing to be assumed. The Gorenstein conclusion is proved through the full section ring; it is not inferred directly from \(K_W+X\sim_{\mathbf Q}0\).

**Topology theorem.** Under the same hypotheses, suppose in addition that \(W\) is locally a complete intersection. Then

\[
\boxed{
\pi_1^{\mathrm{top}}(X)=\pi_1^{\mathrm{\acute et}}(X)=1,
\qquad \operatorname{Pic}(X)\text{ is torsion-free}.
}
\tag{2}
\]

The singular locus is automatically finite, because it is proper and disjoint from the ample divisor. The topology statement needs no assumption on \(b_3(W)\).

Combining (1)–(2) with the frozen [singular local-deformation theorem](canonical-cap-local-deformation.md) gives the following class-level consequence:

**Corollary.** No member of the exact unpolarized smooth projective deformation class of the frozen [Tonoli threefold](primitive-tonoli-canonical-test.md) can occur as a smooth ample Cartier divisor in a projective klt lci fourfold \(W\) with \(b_3(W)=0\).

This upgrades the marked-polarization conclusion in the frozen local-deformation note in precisely the isolated-lci sector. Simple connectivity of the Tonoli class is used only as a consequence of a hypothetical such cap; no independent computation of the Tonoli fundamental group is supplied.

## Picard injectivity before index one

Set \(H=\mathcal O_X(X)\), an ample line bundle on the smooth threefold. For every \(n>0\), Kodaira vanishing and Serre duality on \(X\) give

\[
H^1(X,\mathcal O_X(-nH))
\simeq H^2(X,\mathcal O_X(nH))^\vee=0.
\tag{3}
\]

Let \(L\in\operatorname{Pic}(W)\) restrict trivially to \(X\). In the sequence of infinitesimal neighborhoods \(nX\), the kernel of the successive unit-sheaf map is \(\mathcal O_X(-nH)\). Equation (3) makes

\[
\operatorname{Pic}((n+1)X)\longrightarrow\operatorname{Pic}(nX)
\]

injective. Induction therefore makes \(L\) trivial on every \(nX\).

The klt fourfold is Cohen–Macaulay, although its dualizing sheaf has not yet been proved invertible. Proper duality still gives

\[
H^1(W,L(-nX))
\simeq
H^3(W,\omega_W\otimes L^{-1}(nX))^\vee=0
\qquad(n\gg0),
\tag{4}
\]

where the last step is ordinary Serre vanishing. The relevant duality statement is [Stacks Project, Lemma 48.27.5](https://stacks.math.columbia.edu/tag/0FVZ).

Take \(n\) large enough that (4) holds for both \(L\) and \(L^{-1}\). Lift a trivialization of \(L|_{nX}\) and its inverse to global sections of \(L\) and \(L^{-1}\). Their product is a global regular function on the connected projective variety \(W\), and restricts to one on \(nX\); it is therefore the constant one. The sections are inverse trivializations. Thus

\[
\operatorname{Pic}(W)\longrightarrow\operatorname{Pic}(X)
\quad\text{is injective}.
\tag{5}
\]

This proves exactly the restriction statement needed here without assuming a smooth ambient Lefschetz theorem.

Choose \(r>0\) such that \(rK_W\) is Cartier. Adjunction on the smooth neighborhood of \(X\) gives

\[
\mathcal O_W(r(K_W+X))|_X
\simeq\omega_X^{\otimes r}
\simeq\mathcal O_X.
\]

Applying (5) yields

\[
K_W+X\sim_{\mathbf Q}0.
\tag{6}
\]

At this stage the conclusion is only \(\mathbf Q\)-linear. Since \(X\) is ample, (6) does show that \(-K_W\) is ample, so \(W\) is a klt \(\mathbf Q\)-Fano variety.

## Strictness and the full quotient ring

Kawamata–Viehweg vanishing on the now \(\mathbf Q\)-Fano ambient gives

\[
H^j(W,\mathcal O_W)=0\qquad(j>0).
\]

The general Kodaira vanishing theorem for a klt variety and the ample Cartier divisor \(X\) gives

\[
H^j(W,\mathcal O_W(-X))=0\qquad(j<4).
\tag{7}
\]

For exact statements including the potentially non-Gorenstein ambient, see [Fujino, *On general Kodaira vanishing theorem*, Theorems 1.1 and 1.2](https://www.math.kyoto-u.ac.jp/~fujino/memo-on-kv2.pdf#page=1). The divisor sequence then forces \(H^1(\mathcal O_X)=H^2(\mathcal O_X)=0\). This establishes the strictness assertion in (1) before the Gorenstein-lifting step.

Use the full original section ring

\[
B=R(W,X)=\bigoplus_{m\ge0}H^0(W,\mathcal O_W(mX)),
\qquad z\in B_1,
\tag{8}
\]

where \(z\) cuts out \(X\). It is a finitely generated normal positively graded domain with \(B_0=\mathbf C\). For every \(m\ge1\),

\[
(m-1)X-K_W\sim_{\mathbf Q}mX
\]

is ample. The same vanishing theorem therefore gives \(H^1(W,\mathcal O_W((m-1)X))=0\). Restriction is surjective in every nonnegative degree, with degree zero handled by constants, and hence

\[
\boxed{B/(z)\simeq R(X,H).}
\tag{9}
\]

Neither a projectively normal embedding nor generation in degree one is needed for (9).

For \(i=1,2\), the strictness just proved, Kodaira vanishing, and Serre duality give

\[
H^i(X,\mathcal O_X(mH))=0\qquad(m\in\mathbf Z).
\tag{10}
\]

Thus \(R(X,H)\) is Cohen–Macaulay. Its graded canonical module is

\[
\bigoplus_{m\in\mathbf Z}
H^0(X,\omega_X\otimes\mathcal O_X(mH))
\simeq R(X,H),
\tag{11}
\]

so it is Gorenstein. The precise full-section-ring interfaces are [Watanabe, *Some remarks concerning Demazure's construction of normal graded rings*, Corollary (2.4), printed p. 207, and Theorem (2.8), printed p. 208](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/31997484DFE30EA9AAF713B13B25301F/S0027763000019498a.pdf/some-remarks-concerning-demazure-s-construction-of-normal-graded-rings.pdf#page=5). The divisor here is integral Cartier, so the fractional-divisor correction in the general formula is zero.

## Recovery of the actual canonical line

The element \(z\) is a nonzerodivisor in \(B\). Localize (9) at the vertex \(B_+\). A noetherian local ring is Gorenstein if its quotient by a regular element is Gorenstein; see [Stacks Project, Lemma 47.21.7, tag 0BJJ](https://stacks.math.columbia.edu/tag/0BJJ). Therefore \(B\) is Gorenstein at the vertex.

The non-Gorenstein locus of \(\operatorname{Spec}B\) is closed and invariant under the grading action. Every \(\mathbf G_m\)-orbit closure contains the vertex: the action extends at parameter zero by sending every positive-degree function to zero. If the non-Gorenstein locus were nonempty, a closed point in it would therefore specialize to the vertex, a contradiction. Thus the whole affine cone is Gorenstein.

For an ample Cartier divisor the punctured **full** section cone is the actual torsor

\[
\operatorname{Spec}B\setminus\{B_+\}
\simeq
\operatorname{Spec}_W
\left(\bigoplus_{m\in\mathbf Z}\mathcal O_W(mX)\right)
\longrightarrow W
\tag{12}
\]

under \(\mathbf G_m\). This is [Watanabe, Notation (1.1), printed p. 204](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/31997484DFE30EA9AAF713B13B25301F/S0027763000019498a.pdf/some-remarks-concerning-demazure-s-construction-of-normal-graded-rings.pdf#page=2). Its torsor description uses Cartierness; it is not replaced by a quotient with unrecorded stabilizers.

Gorensteinness descends along this torsor. Concretely, over an open set on which \(\mathcal O_W(X)\) is trivial, its total space is \(U\times\mathbf G_m\); the regular quotient \(t-1\) recovers \(U\). Hence \(W\) is Gorenstein and \(K_W\) is now Cartier.

Apply (5) once more, this time to the actual line bundle \(\mathcal O_W(K_W+X)\). Adjunction gives

\[
\omega_W\otimes\mathcal O_W(X)\simeq\mathcal O_W.
\tag{13}
\]

Finally, the discrepancies of a Gorenstein variety are integers. They are greater than \(-1\) by klt, hence nonnegative. Thus \(W\) is canonical, and (13) identifies its ample anticanonical bundle with \(\mathcal O_W(X)\). This proves the index theorem in full.

## Étale Lefschetz in the lci sector

Assume now that \(W\) is lci. Its closed local rings have dimension and depth four. The needed original SGA 2 interfaces are:

* [Exposé X, Théorème 3.4(ii)](https://arxiv.org/pdf/math/0511279v1#page=102), recomposed p. 94, original p. 118: complete-intersection local rings of dimension at least three satisfy purity for finite étale covers.
* [Exposé XII, Corollaire 3.5](https://arxiv.org/pdf/math/0511279v1#page=128), recomposed p. 120, original p. 152: an effective ample Cartier divisor induces an isomorphism of étale fundamental groups when the ambient depth is at least two at closed points, at least three along the divisor, and the closed local rings outside it are pure.

All these hypotheses hold for \((W,X)\). The theorem applies to this supplied ample Cartier divisor, without assuming very ampleness or a general member. Hence

\[
\pi_1^{\mathrm{\acute et}}(X)
\xrightarrow{\sim}\pi_1^{\mathrm{\acute et}}(W).
\tag{14}
\]

The Fano ambient itself is topologically simply connected. One precise primary statement covering it is [Fujino–Liu, *Simple connectedness of Fano log pairs with semi-log canonical singularities*, Corollary 0.3, p. 2](https://arxiv.org/pdf/1712.03417v1#page=2). Their convention on the same page is the ordinary topological fundamental group over \(\mathbf C\). Apply the result to the canonical, hence klt and log canonical, pair \((W,0)\). It follows that

\[
\pi_1^{\mathrm{top}}(W)=1,
\qquad \pi_1^{\mathrm{\acute et}}(X)=1.
\tag{15}
\]

Equation (14) is an étale statement. It is not being relabeled as an isomorphism of arbitrary topological fundamental groups.

## Topological simple connectivity and Picard torsion

For a complex algebraic variety, finite analytic coverings algebraize to finite étale coverings; the étale group is the profinite completion of the topological group. The exact comparison is [SGA 1, Exposé XII, Théorème 5.1 and Corollaire 5.2](https://arxiv.org/pdf/math/0206203v2#page=267), recomposed pp. 251–253, original pp. 333–337.

The triviality of a profinite completion alone does not make an arbitrary group trivial. Here the smooth compact Kähler boundary supplies the extra structure. By [Beauville, *Variétés kählériennes compactes avec \(c_1=0\)*, Théorème 1, printed pp. 184–185](https://www.numdam.org/item/AST_1985__126__181_0.pdf#page=5), it has a connected finite étale analytic cover that is a product of a complex torus and simply connected factors. By (15) and the comparison theorem, this cover has degree one. The already established \(H^1(X,\mathcal O_X)=0\) eliminates the torus. The boundary itself is therefore simply connected:

\[
\pi_1^{\mathrm{top}}(X)=1.
\tag{16}
\]

Picard torsion already vanishes from the étale conclusion. For every \(n>0\), the Kummer sequence and surjectivity of \(\mathbf C^\times\xrightarrow{(\cdot)^n}\mathbf C^\times\) give

\[
\operatorname{Pic}(X)[n]
\simeq H^1_{\mathrm{\acute et}}(X,\mu_n)
\simeq
\operatorname{Hom}_{\mathrm{cont}}
\left(\pi_1^{\mathrm{\acute et}}(X),\mu_n\right)=0.
\tag{17}
\]

Also \(H^1(\mathcal O_X)=H^2(\mathcal O_X)=0\) makes the first Chern class identify \(\operatorname{Pic}(X)\) with \(H^2(X,\mathbf Z)\). This proves (2).

The local link statement is compatible with this argument but does not replace (14). An isolated lci fourfold has a 2-connected link; see [Steenbrink, *Du Bois invariants of isolated complete intersection singularities*, §4, opening paragraph, printed p. 1372](https://www.numdam.org/item/AIF_1997__47_5_1367_0.pdf#page=7). Conical neighborhoods and van Kampen consequently identify \(\pi_1(W_{\mathrm{reg}})\) with \(\pi_1(W)\). The comparison with the actual ample boundary is supplied above by étale Lefschetz and the separate Beauville argument.

## A non-lci scope witness

The lci hypothesis in the topology theorem cannot simply be omitted, even with \(b_3(W)=0\). Let \(\zeta\) be a primitive fifth root of unity and let \(G\simeq\mathbf Z/5\) act on \(\mathbf P^4\) by

\[
[x_0:x_1:x_2:x_3:x_4]
\longmapsto
[x_0:\zeta x_1:\zeta^2x_2:\zeta^3x_3:\zeta^4x_4].
\tag{18}
\]

Every nonidentity element has exactly the five coordinate points as its fixed locus. The smooth Fermat quintic

\[
\widetilde X=\{x_0^5+x_1^5+x_2^5+x_3^5+x_4^5=0\}
\subset\mathbf P^4
\]

avoids them, so \(G\) acts freely on \(\widetilde X\). Put

\[
W=\mathbf P^4/G,\qquad X=\widetilde X/G.
\tag{19}
\]

The ambient is projective with klt quotient singularities, and is smooth near \(X\). The image divisor is Cartier: on the free quotient this follows by étale descent, and near each quotient singularity it is absent. Its pullback is the ample quintic divisor, so it is ample. The action on the residue volume form of \(\widetilde X\) is trivial, because the determinant character is \(\zeta^{0+1+2+3+4}=1\) and the defining polynomial is invariant. Hence \(K_X\simeq\mathcal O_X\), and (1) makes \(W\) canonical Gorenstein Fano with boundary \(X\).

Smooth quintics are simply connected by the classical Lefschetz theorem. Therefore the actual free covering gives

\[
\pi_1^{\mathrm{top}}(X)=G\simeq\mathbf Z/5.
\tag{20}
\]

At each ambient fixed point the tangent weights are a permutation of \((1,2,3,4)\) modulo five. Its link is \(S^7/G\), with fundamental group \(G\), so it is not an lci singularity by the link-connectivity statement above. Finally, finite-quotient averaging identifies \(H^*(W,\mathbf Q)\) with \(H^*(\mathbf P^4,\mathbf Q)^G\), giving \(b_3(W)=0\). This is an actual cap with non-simply-connected boundary, not merely local candidate data.

Thus the index theorem applies beyond the lci sector, while the topology conclusion requires its stated additional input. No corresponding conclusion is inferred merely from the existence of an arbitrary crepant resolution.

## Transport to the exact Tonoli deformation class

Let \((X_0,H_0)\) be the frozen Tonoli representative, and suppose that a member \(Y\) of its exact unpolarized smooth projective deformation class admits the cap in the corollary. The index theorem first makes this an actual canonical Gorenstein anticanonical cap. The topology theorem then gives

\[
\pi_1(Y)=1,\qquad\operatorname{Pic}(Y)\text{ torsion-free}.
\tag{21}
\]

Smooth proper transport along the finite defining deformation chain propagates simple connectivity to \(X_0\) and every intermediate representative. Strictness and the integral exponential sequence then make every relevant Picard group torsion-free. As their common Picard number is one, their Picard groups have a unique primitive ample generator. The cap normal bundle therefore has the form

\[
N_{Y/W}=rH_Y,\qquad r\in\mathbf Z_{>0},
\tag{22}
\]

with no residual torsion twist.

The primitive generators transport locally uniquely because \(H^1(\mathcal O)=H^2(\mathcal O)=0\); their ample sign fixes the monodromy choice. Consequently \((Y,H_Y)\) and \((X_0,H_0)\) lie in the same marked polarized moduli component used in the frozen [class-level cap exclusion](primitive-cap-deformation-class.md). This is precisely the hypothetical-cap transport mechanism already established there.

The frozen Tonoli input has

\[
H^1(X_0,T_{X_0}(-mH_0))=0\qquad(m\ge1).
\tag{23}
\]

Thus the full negative-cohomology jump locus is a proper closed locus on that irreducible marked component. Every compatible canonical cap with normal a positive multiple of the marked generator lies in that locus. But the supplied cap is lci and has \(b_3(W)=0\), so the frozen [local-deformation theorem](canonical-cap-local-deformation.md#the-isolated-lci-hodge-injection) makes its boundary map formally smooth and supplies an open neighborhood of capped boundaries with normal \(rH\). A proper closed locus cannot contain this neighborhood. This contradiction proves the corollary.

The conclusion is an exclusion of the entire exact unpolarized Tonoli class from the stated \(b_3=0\) lci cap sector. It is not a standalone proof that Tonoli is simply connected: simple connectivity was deduced under the hypothesis that is then contradicted. Lci caps with nonzero relevant third cohomology, and general non-lci caps at special representatives or on other torsion branches, remain outside this exclusion. The universal deformation-finiteness problem remains unresolved.
