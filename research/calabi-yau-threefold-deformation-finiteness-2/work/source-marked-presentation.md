# A bounded stabilized presentation of the actual incidence

Date: 2026-10-28. Status: new actual-sector genus and stabilized-discriminant bounds, awaiting independent review. The full marked ideal-kernel presentation is not bounded by this note. Earlier files remain unchanged.

## Result

Retain the actual common-point ideal-kernel equivalence and the bounded parameter family \((Y,H)\). Write
\[
e:\mathcal Z\longrightarrow Y,\qquad p:\mathcal Z\longrightarrow X
\tag{P1}
\]
for the original proper flat nodal curve family and its transposed projection. The original fibers \(C_y\subset X\) are connected and reduced, and are smooth in general. They all contain the fixed common point \(x_0\). The ordinary transposed curves have one of finitely many Hilbert polynomials \(dn-b\), with \(d\le K\) and \(1\le b\le49\).

The actual ordinary Hilbert map identifies \(U=X\setminus\Sigma\), where \(\dim\Sigma\le1\), with an open in a bounded Hilbert component. Its closure will be denoted by \(Z\); write
\[
\mathscr W\subset Z\times Y
\tag{P2}
\]
for the restricted universal curve. These are bounded finite-type data.

**Theorem.** In this retained actual sector:

1. The common genus \(g=p_a(C_y)\) satisfies \(2\le g\le G\) for one uniform \(G\).
2. The coarse classifying morphisms of the stabilized original families
   \[
   f:Y\longrightarrow\overline M_g
   \tag{P3}
   \]
   form a bounded family of morphisms.
3. There is one uniform bound for the \(H\)-degree of a fixed Cartier multiple of the total stabilized discriminant.
4. Let \(R\subset Y\) be an integral curve along which an original node is specified, such as the fixed source node on a tangent component. If that node remains after iteratively removing rational tails from the general fiber over \(R\), its generic symbolic normal discriminant order is uniformly bounded.

Rational bridges create no exception to the fourth statement: their smoothing parameters multiply under stabilization. The exception consists of nodes deleted during rational-tail pruning. A side-tail attached to a bridge may eventually map to a stable node, so final image alone is not the criterion.

In particular the order bound applies if the general original \(C_y\), for \(y\in R\), is integral. Combined with [the symbolic-jet theorem](source-pencil-discriminant.md#result), this bounds the corresponding normal pencil branch whenever its fixed components are not contained in the residual curve and the remaining residual intersection term is controlled.

This is a bounded stabilized presentation extracted from the actual Hilbert incidence. It does not assume source boundedness, a bounded inverse generator, or finiteness of all birational models of \(X\).

## The common point forces original genus at least two

Let \(C=C_y\) be a general smooth original curve. The Hilbert map from the smooth threefold \(Y\) is injective on geometric points by full faithfulness. In characteristic zero its general differential has rank three.

On the other hand, the ideal sequence gives an injection
\[
H^0(C,N_{C/X})
=\operatorname{Hom}(I_C,\mathcal O_C)
\hookrightarrow\operatorname{Ext}^1(I_C,I_C).
\]
Indeed \(\operatorname{Hom}(I_C,I_C)\to\operatorname{Hom}(I_C,\mathcal O_X)\) is the isomorphism between the two scalar spaces, so the next connecting map is injective. The actual equivalence makes the last Ext space three-dimensional. Thus
\[
h^0(C,N_{C/X})=3.
\tag{P4}
\]

Every family member contains the fixed \(x_0\). The complete three-dimensional normal-section space in (P4) therefore vanishes at \(x_0\). Adjunction gives
\[
\det N_{C/X}\simeq\omega_C.
\]
The wedge of any two such sections is a canonical section vanishing at least twice at \(x_0\). If \(g\le1\), then \(H^0(\omega_C(-2x_0))=0\), so every wedge is zero.

The image of all global normal sections consequently has generic rank one. Saturate it to a line subbundle \(L\subset N_{C/X}\). Every global section of \(N_{C/X}\) factors through \(L\), so \(h^0(L)=3\), and all sections of \(L\) vanish at \(x_0\). This is impossible on \(\mathbf P^1\) or on a smooth genus-one curve: a line bundle with at least three sections is basepoint-free. On \(\mathbf P^1\) this follows from the degree formula; in genus one, Riemann–Roch gives degree at least three and \(h^0(L(-x_0))=h^0(L)-1\).

Therefore \(g\ge2\). This uses the actual common point and full point-object tangent dimension, rather than an assertion about an arbitrary covering curve family.

## The bounded Hilbert incidence bounds the original genus

The birational identification \(X\dashrightarrow Z\) identifies \(\mathcal Z\) and \(\mathscr W\) over a dense open, compatibly with their maps to \(Y\). Thus they are birational over \(Y\).

For general \(y\), the smooth integral \(C_y\) is birational to the generic one-dimensional fiber \(\mathscr W_y\). That fiber is integral: \(\mathscr W\) is the integral closure of the ordinary universal incidence, and localization at the generic point of \(Y\) preserves integrality. Its smooth projective normalization is \(C_y\).

The projective morphisms \(\mathscr W\to Y\) belong to finite-type families. Flattening their structure sheaves gives finitely many fiber Hilbert polynomials. The arithmetic genera of the integral curve fibers are therefore bounded above. Their normalization genera are no larger, giving \(g\le G\).

There is also a finite-type smooth-curve presentation on dense opens of the parameter fibers. Normalize the generic curves of \(\mathscr W\to Y\), spread their normalizations, and shrink to the locus where the resulting proper family is smooth. Generic flatness, finite normalization in characteristic zero, and Noetherian induction over the parameter base produce finitely many such families
\[
\mathscr C^\circ\longrightarrow Y^\circ,
\tag{P5}
\]
with \(Y^\circ\) dense in every relevant \(Y\). These families give the same generic smooth curves as the actual \(e\). Their coarse genus-\(g\) moduli maps are consequently bounded finite-presentation rational maps.

The construction does not resolve every birational source completion. It only normalizes a bounded family of generic curves over the already bounded \(Y\).

## Stabilization and bounded extension of its coarse map

Every proper prestable family of genus at least two has a unique stabilization, compatible with arbitrary base change. This is [Stacks, Lemmas 109.23.4 and 109.23.5][stabilization], and yields
\[
\mathcal Z\longrightarrow\mathcal Z^{\mathrm{st}}\longrightarrow Y.
\tag{P6}
\]
The fibers are obtained by contracting rational tails and then rational bridges. The generic original curve is unchanged.

The coarse moduli space \(\overline M_g\) is projective; see [Knudsen's projectivity theorem][knudsen]. The actual coarse map (P3) extends the bounded rational map determined by (P5).

The following elementary extension lemma is the point at which bounded generic data become bounded morphisms.

**Graph-extension lemma.** Let \(\mathscr Y\to T\) be a projective finite-type family with geometrically integral fibers, let \(\mathscr V\subset\mathscr Y\) be open and dense in every fiber, and let \(\mu:\mathscr V\to Q\) be a fixed finite-presentation morphism to a projective scheme. The fiber morphisms \(\mu_t\) that extend to all of \(Y_t\) have bounded graphs and bounded pullbacks of any fixed line bundle and section on \(Q\).

**Proof.** Over an integral stratum of \(T\), take the closure of the graph of \(\mu\) in \(\mathscr Y\times Q\). Shrink the stratum so the graph fibers are flat and geometrically integral, contain the prescribed open graph densely, and have the correct dimension. Then each fiber is exactly the closure of the graph of \(\mu_t\).

If \(\mu_t\) extends, that closure is its graph and its projection to \(Y_t\) is an isomorphism. The isomorphism locus of this proper finite-presentation projection can be isolated by further stratification: first remove positive-dimensional fibers, then use the coherent kernel and cokernel of the finite algebra map. Thus these graphs and their morphisms occur in finite-type families. Repeat over the smaller-dimensional complement. Noetherian induction finishes. Pulling the fixed line bundle and section to these finitely many graph families gives the last assertion. \(\square\)

Apply this lemma to the finitely many maps in (P5), separately for \(2\le g\le G\). The actual stabilization supplies the existence of the extension on every relevant fiber. This proves statement 2 of the theorem.

The lemma does not assert that arbitrary morphisms from bounded \(Y\)'s to \(\overline M_g\) are bounded. Their restrictions here are the specified finite-type rational maps coming from (P2).

## A bounded total stable discriminant

Let \(\overline{\mathcal M}_g\) be the stable-curve stack, and let \(\delta_g\) be its total boundary divisor. Étale locally on this smooth Deligne–Mumford stack, the boundary section is the product of the smoothing parameters of the nodes.

A fixed positive power of the pair
\[
\bigl(\mathcal O(\delta_g),s_{\delta_g}\bigr)
\]
descends to a line bundle and section \((L_g,s_g)\) on the coarse \(\overline M_g\). Here is the relevant finiteness point. The finite inertia of the proper finite-type stack has bounded stabilizer orders. Choose a power killing all their characters on the boundary line. Descent then follows from the vector-bundle descent criterion, [Alper, Theorem 10.3][descent], applied to the tame coarse moduli map. The invariant canonical section descends as well.

There are only finitely many \(g\)'s, so one exponent \(m>0\) can be used for all of them. Pulling back along (P3) gives an effective Cartier divisor
\[
\Delta_Y=\operatorname{div}(f^*s_g)
=m\Delta_{\mathrm{st}}
\tag{P7}
\]
on \(Y\), where \(\Delta_{\mathrm{st}}\) denotes the total stable discriminant with its smoothing multiplicities. The section is not identically zero, since the original and stabilized generic curve is smooth.

By the graph-extension lemma, these line bundles and sections form bounded families. Therefore
\[
\boxed{H^2\Delta_Y\le D_0}
\tag{P8}
\]
for one uniform integer \(D_0\), enlarged to at least two. No boundedness of every lift of the coarse map to the moduli stack is needed for this conclusion.

An effective divisor of bounded projective degree has bounded multiplicity at every point. In particular, its generic symbolic order along any integral curve is at most its degree. At a general smooth point of that curve, take a general complete-intersection curve of two hyperplanes through the point. Its local intersection multiplicity bounds the normal order and is no larger than the total degree \(H^2\Delta_Y\).

## Bridge contraction retains node orders

Fix an integral parameter curve \(R\subset Y\), and work at its generic point. Resolve the normal valuation by blowing up \(R\). The local ring at the generic exceptional divisor is a DVR; the valuation of a function is its generic symbolic normal order along \(R\).

Pull the actual nodal family and its stabilization to this DVR. Base change preserves stabilization. After an unramified residue-field extension if needed, all relevant branches and rational components can be split.

Delete rational tails iteratively in the special fiber. The remaining nodes either survive stabilization directly or lie on chains of rational bridges. For a bridge with smoothing parameters \(t_1,t_2\), its contraction has smoothing parameter
\[
s=u\,t_1t_2
\tag{P9}
\]
for a unit \(u\). One sees the product in the local plumbing description: the two bridge coordinates are inverse, and multiplying the two node equations eliminates them. Iterating along a chain gives the product of all its node parameters, up to a unit. Equivalently, over a DVR the thickness of the contracted node is the sum of the thicknesses along the bridge chain.

Consequently, if an original node with parameter \(t\) remains after rational-tail pruning, its valuation is a summand in a stabilized node's valuation. From (P7)–(P8),
\[
\boxed{\operatorname{ord}_R(t)
\le \operatorname{ord}_R(\Delta_{\mathrm{st}})
\le D_0.}
\tag{P10}
\]

The harmless factor \(m\) could improve the last bound; the stated integral bound suffices. The same calculation bounds the sum of the positive node thicknesses on all retained bridge chains.

This is stronger than merely bounding the number of stable nodes. It controls ramification of the actual smoothing parameters in the original target \(Y\).

If the general original curve over \(R\) is integral, there is no rational tail to prune. Since its arithmetic genus is at least two, the node is detected by stabilization, and (P10) applies immediately.

## Consequence for the marked pencil problem

The discriminant in [source-pencil-discriminant.md](source-pencil-discriminant.md) is the intrinsic smoothing parameter of the specified original node \(x\), viewed in normal parameter directions to the fixed tangent curve \(R\). Thus (P10) is exactly a bound on the symbolic order used there, provided the node survives rational-tail pruning.

For a normal integral support with proper residual intersection, suppose every reduced fixed tangent component is not contained in \(C\), and its general specified node survives that pruning. The symbolic-jet theorem with \(k_0=D_0\) then gives
\[
A^2\ge-a(D_0)K.
\tag{P11}
\]
The residual-length bound and the normal nef shift \(S+3H\) convert this into the already stated uniform support-degree bound. This permits the difficult zero-quadratic-jet case: its first nonzero higher jet is bounded by the stabilized discriminant.

In particular, general integrality of the original fibers over these fixed components is sufficient for this conclusion. It is not necessary to assume that every original fiber over all of \(Y\) is integral.

## The exact unbounded-presentation gap

Stabilization deletes a rational tree attached to the retained curve at one point. It also deletes side-tails attached to a bridge before that bridge is contracted. Their node parameters do not appear in the product (P9).

Therefore the unresolved actual nodes are those erased during rational-tail pruning. Saying only that their final image under stabilization is a node is insufficient: an erased side-tail may map to a stable node without contributing to its smoothing parameter.

The bounded coarse stable presentation does not bound the original contraction
\[
\mathcal Z\longrightarrow\mathcal Z^{\mathrm{st}},
\]
its unstable expansion data, or the embedding \(p:\mathcal Z\to X\). Those are precisely additional marks needed to recover the actual mixed evaluation module. The present argument supplies no bound for them from full orthogonality alone.

Likewise, the graph of \(X\dashrightarrow Z\) is not bounded merely because \(Z\) is. Flattening or stable reduction applied only to the bounded universal incidence gives a bounded chosen model; identifying it with every actual nodal source completion would require controlling these unstable contractions and embeddings. No finite collection of all birational models has been inserted into the argument.

The concrete next target is now smaller: control actual rational-tail expansions at the remaining specified nodes, or prove those nodes are not erased by stabilization. A uniform such bound would supply the missing finite marked presentation and, through (P10)–(P11), the required discriminant-order bound. The full original kernel and the source are not asserted bounded here.

[stabilization]: https://stacks.math.columbia.edu/tag/0E8A
[knudsen]: https://journals.msp.org/mscand/article/view/1623
[descent]: https://www.numdam.org/item/10.5802/aif.2833.pdf
