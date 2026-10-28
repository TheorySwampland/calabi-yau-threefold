# A bounded stable-map presentation of the generic incidence

Date: 2026-10-28. Status: new degree, coarse-graph, and valuation bounds in the retained actual ideal-kernel sector, awaiting independent review. The comparison with every original unstable nodal domain is not automatic. Earlier files remain unchanged.

## Result and scope

Retain the bounded ordinary Hilbert presentation
\[
\mathscr W\subset Z\times Y,
\qquad \varphi:X\dashrightarrow Z,
\tag{M1}
\]
where \(\varphi\) is an isomorphism on the ordinary source open \(U=X\setminus\Sigma\). Give \(Z\) a very ample bundle \(A_Z\) from its fixed Hilbert embedding. The pairs \((Z,A_Z)\), the pairs \((Y,H)\), and the incidence (M1) belong to finite-type families.

For general \(y\), the smooth original curve \(C_y\) is the normalization of \(\mathscr W_y\), and has a canonical map
\[
f_y:C_y\longrightarrow Z.
\tag{M2}
\]
The [actual genus lemma](source-marked-presentation.md#the-common-point-forces-original-genus-at-least-two) gives \(2\le g(C_y)\le G\).

**Theorem.**

* The total map degrees \(\deg f_y^*A_Z\) are uniformly bounded.
* These generic maps define finite-type rational classifying maps from \(Y\) to proper projective coarse stable-map moduli. Their graph closures, and chosen resolutions of those graph closures, are bounded.
* A fixed power of the total domain-node line and section descends from the stable-map stack to its coarse moduli space. On the bounded graph resolutions it yields a bounded effective divisor.
* For an integral curve \(R\subset Y\) in a bounded embedded family, there is a uniform bound on the total normalized node thickness in the stable-map limit over the valuation of the generic exceptional divisor of \(\operatorname{Bl}_RY\). This does not require a global classifying morphism on \(Y\).
* An original node has a uniformly bounded symbolic normal order if its full thickness is retained in the comparison with this stable-map limit. A precise sufficient subcase is stated below.

The graph bounded here is the graph of the generic stable-map classifying map on the already bounded \(Y\). It is not the graph of \(\varphi:X\dashrightarrow Z\). No extension of \(\varphi\), source bound, inverse-generator bound, or finite collection of all source birational models is assumed.

## Uniform total map degree

The generic original smooth curve and the generic fiber of \(\mathscr W\to Y\) are birational over the parameter function field. Their normalization map is finite and birational. Projection formula gives
\[
\deg f_y^*A_Z=A_Z[\mathscr W_y].
\tag{M3}
\]

The projective morphisms \(\mathscr W\to Y\), with the polarization pulled from \(A_Z\), are bounded. Flattening their structure sheaves yields finitely many Hilbert polynomials for the one-dimensional fibers. Their leading coefficients therefore give a uniform integer \(D\) such that
\[
\boxed{1\le\deg f_y^*A_Z\le D.}
\tag{M4}
\]

This is the total degree of the map, including every component degree in a stable-map specialization. It is not merely a bound on the degree of the image after discarding map multiplicities.

The finite-type generic normalization construction from [source-marked-presentation.md](source-marked-presentation.md#the-bounded-hilbert-incidence-bounds-the-original-genus) retains the map to \(Z\). It provides finitely many smooth proper curve families with morphisms to the corresponding \(Z\)'s over dense opens \(Y^\circ\subset Y\). Since their genus is at least two, they are stable maps. Thus their classifying maps are actual finite-presentation data from the bounded Hilbert incidence, rather than arbitrary maps to a moduli space.

## A proper finite-type stable-map target

Embed the bounded \(Z\)'s in one projective space after finite stratification. For the finitely many genera and degrees in (M4), use the stable-map stacks to that projective space. The condition that the map factor through \(Z\) is closed, giving the relative stable-map stack
\[
\mathfrak Q=\overline{\mathcal M}_{g,0}(Z,\deg_{A_Z}=d_Z),
\qquad 2\le g\le G,\quad 1\le d_Z\le D.
\tag{M5}
\]
It is proper and of finite type over the bounded target base, has finite inertia in characteristic zero, and has projective coarse moduli \(Q\).

The target \(Z\) need not be smooth. [Fulton–Pandharipande, Theorem 1 and Sections 2–5][stablemaps] construct projective coarse moduli for projective algebraic targets; alternatively the closed maps-to-\(Z\) condition inside maps to projective space gives exactly the case needed here. Fixing the projective degree rather than a separate curve class is legitimate through this construction.

The generic normalization maps give
\[
\mu:Y^\circ\longrightarrow\mathfrak Q,
\qquad
\bar\mu:Y\dashrightarrow Q.
\tag{M6}
\]
There are finitely many finite-type families of these rational maps.

## The total domain boundary is a line with a section

Forget the map but retain its prestable domain. The prestable-curve stack has a normal-crossings boundary: locally the node smoothing parameters are independent deformation coordinates, and the total boundary section is their product. A primary formulation of this normal-crossings structure appears in [Holmes–Schwarz, Section 4.1][prestable].

Pull that line and section to \(\mathfrak Q\). Denote the resulting pair by
\[
(\mathscr L_{\mathrm{node}},s_{\mathrm{node}}).
\tag{M7}
\]
This records every node of the stable-map domain, including nodes on rational components with positive map degree. It differs from pulling back the boundary of the unpointed stabilized curve.

The stable-map stack can be singular, and its domain-node locus need not be an effective Cartier divisor on every component. Some components may have nodal domains generically. What is used is the pulled-back line and section (M7), not an unsupported Cartier-boundary claim for the whole stable-map space.

Finite inertia in a finite-type proper family has uniformly bounded stabilizer orders. A fixed power kills all their characters on \(\mathscr L_{\mathrm{node}}\). The tame descent criterion [Alper, Theorem 10.3][descent] therefore gives one exponent \(m>0\) and a pair \((L_Q,s_Q)\) on \(Q\) satisfying
\[
(L_Q,s_Q)|_{\mathfrak Q}
\simeq(\mathscr L_{\mathrm{node}}^{\otimes m},
s_{\mathrm{node}}^{\,m}).
\tag{M8}
\]
The section is nonzero on the generic classifying image, since the generic domain \(C_y\) is smooth.

## What properness supplies over the original base

If the coarse rational map \(\bar\mu\) extends to a morphism on \(Y\), the graph-extension lemma from [the stabilized-presentation note](source-marked-presentation.md#stabilization-and-bounded-extension-of-its-coarse-map) bounds its graph and the pullback pair
\[
(\bar\mu^*L_Q,\bar\mu^*s_Q).
\tag{M9}
\]
Its effective zero divisor then has uniformly bounded \(H\)-degree on the original \(Y\).

Such an extension is not automatic. Properness gives limits over DVRs; it does not remove an indeterminacy locus of a rational map from a threefold. In particular, the actual family \(e:\mathcal Z\to Y\) is not already a family of maps to \(Z\): \(\varphi\) may be undefined on parts of its fibers.

There is nevertheless a bounded substitute. Take the closure of the graph of (M6) in \(Y\times Q\). Over each integral parameter stratum, shrink so its fibers are integral closures of the prescribed open graphs, then repeat on the complement. Resolve these graph fibers by the geometric-generic resolution, spreading, and Noetherian-induction construction. This produces bounded projective smooth models
\[
a:Y'\longrightarrow Y,\qquad
\mu':Y'\longrightarrow Q,
\tag{M10}
\]
with \(a\) birational and \(\mu'\) extending the same generic coarse map.

Only one chosen resolution is needed on each stratum. No claim about all resolutions, or about the exceptional graph of \(X\dashrightarrow Z\), enters (M10).

The pullback of (M8) to \(Y'\) has a nonzero section and hence an effective Cartier zero divisor. Both line and section are bounded. Thus stable-map domain-boundary orders can be controlled on this bounded modification even when (M9) is unavailable.

A coarse extension does not itself furnish a universal stable-map family on \(Y'\). A stack lift may require a finite cover. The valuation argument next uses properness over a DVR and cancels the ramification factor; it does not assume a global lift.

## A uniform valuation bound at a bounded curve

Let \(R\subset Y\) belong to a bounded family of integral embedded curves. In the intended application it is a reduced fixed tangent component with \(HR\le K\). Such curves are bounded because their arithmetic genera are between zero and the plane-projection degree bound.

The blowups \(\operatorname{Bl}_RY\) can be placed in finitely many families. One concrete construction chooses a uniform \(q\) generating the bounded ideals \(I_R(qH)\), takes the graph of the resulting rational map into a fixed projective space, and applies the same generic-fiber graph stratification. The graph is the blowup of the ideal. This avoids assuming that arbitrary specialization commutes with every power of a Rees algebra.

Take the component dominating \(Y\) of the fiber product of this blowup with (M10), normalize, and choose a common resolution by spreading a generic resolution and repeating on the complement. All these data are bounded:
\[
\begin{array}{ccc}
W&\longrightarrow&Y'\\
\downarrow&&\downarrow\\
\operatorname{Bl}_RY&\longrightarrow&Y.
\end{array}
\tag{M11}
\]
The prime divisor over the generic exceptional divisor of \(\operatorname{Bl}_RY\) represents the valuation \(v_R\), the generic symbolic normal order along \(R\). Call its strict transform \(E_R\subset W\).

Pull the pair \((L_Q,s_Q)\) to \(W\), and let \(D_W\) be its effective Cartier zero divisor. Choose a common relatively very ample polarization \(J\) on the finitely many \(W\)-families. Boundedness gives
\[
J^2D_W\le B_{\mathrm{map}}
\tag{M12}
\]
uniformly. Since \(J^2E_R\) is a positive integer,
\[
\boxed{v_R(s_Q)=\operatorname{ord}_{E_R}(D_W)
\le B_{\mathrm{map}}.}
\tag{M13}
\]
The notation uses the local frame of the pulled-back line at the valuation. No original-source polarization is involved.

Now take a stable-map limit of the generic map over a finite extension of this DVR, with ramification index \(e\). Properness of \(\mathfrak Q\) supplies such a limit. Its coarse map agrees with \(\mu'\) on the DVR by separatedness of \(Q\). If its domain node parameters are \(\tau_j\), (M8) gives
\[
m\sum_j\operatorname{ord}(\tau_j)
=e\,v_R(s_Q).
\]
Consequently
\[
\boxed{\frac1e\sum_j\operatorname{ord}(\tau_j)
\le B_{\mathrm{map}}.}
\tag{M14}
\]
A sharper division by \(m\) is available but unnecessary. The bound is independent of the degree or ramification of the auxiliary extension. It is a bound on total normalized node thickness in the stable-map limit, not yet on every node of an unrelated prestable domain.

## A precise comparison criterion

Pull the actual original nodal family to the valuation DVR, and compare it with the stable-map limit after a common finite extension. Their generic smooth curves and generic maps agree. One may use a common semistable refinement to compare their dual graphs.

An original node of thickness \(k\) becomes a path whose total thickness is \(ek\) after ramification and subdivision. If that entire path is retained between vertices not contracted in map stabilization, its pieces occur in the stable-map domain's node paths. Contracting degree-zero two-pointed rational bridges multiplies their smoothing parameters, so it adds these lengths. In that case
\[
ek\le\sum_j\operatorname{ord}(\tau_j),
\qquad
\boxed{k\le B_{\mathrm{map}}.}
\tag{M15}
\]
This is the required comparison hypothesis. Keeping only one piece of the path would not suffice.

A direct actual subcase requires no common-refinement ambiguity: suppose the rational normalization map extends, over this DVR after finite base change, to a morphism
\[
\mathcal Z_{\mathrm{DVR}}\longrightarrow Z
\tag{M16}
\]
on the original prestable family itself. Stabilize this map. If the specified original node is not deleted when degree-zero rational tails are pruned, then any bridge contractions give the product rule and (M15) applies. Positive-degree rational components are retained by map stability even when they would disappear under unpointed curve stabilization.

Condition (M16) is a condition on the incidence family over the DVR. It is weaker than extending \(\varphi\) over all of \(X\), but it is not implied merely by the properness of \(Z\).

The companion branch-limit argument may verify the path criterion in further actual cases. The present theorem supplies the bounded target, finite-type graph, and numerical thickness bound once that verification is made.

## Branch limits, bubbles, and what is not automatic

On a smooth irreducible component of an original fiber that meets \(U\), the rational map \(\varphi\) extends to the normalization of that component because \(Z\) is proper. At a node, however, the two branch limits may be different. They then do not define a map from the original nodal curve to \(Z\).

A stable-map limit can insert rational components connecting such branch limits. These are changes of the domain, not a proof that the original map extends. Positive-degree inserted components consume the bounded total degree (M4); there are at most \(D\) of them. Their number alone does not control arbitrary smoothing lengths.

A component wholly contained in \(\Sigma\) presents an additional issue: \(\varphi\) is not defined at its generic point, so no component map is obtained by the preceding normalization argument. Stable reduction can supply new data there, but does not canonically identify those data with the original component.

The bounded base modification (M10) resolves the generic coarse classifying map. It does not resolve the actual map \(p:\mathcal Z\to X\) or identify every original unstable domain with the universal stable-map domain. Distinguishing these two graph constructions is essential.

Finally, finite base changes multiply all node lengths by their ramification index. Formula (M14) divides by exactly that index. No unproved uniform ramification bound is used.

## Consequence and remaining target

The actual generic incidence gives a uniform total map degree and a finite-type stable-map presentation. Properness yields bounded domain-boundary valuations on a bounded graph modification, even where no coarse map on \(Y\) has been proved to exist.

What remains is the actual comparison of a specified original node with the stable-map limit. When the full node path is retained, (M15) gives the bounded discriminant order needed by [source-pencil-discriminant.md](source-pencil-discriminant.md). When an original rational tail is contracted away, or a component inside \(\Sigma\) has no identified limit map, the degree bound does not by itself recover its smoothing parameter.

Thus the missing step is a retention or compatible-extension statement for the actual incidence, rather than a new bound for stable-map targets or their generic map degree. No claim that every prestable original family canonically becomes a stable-map family is made.

[stablemaps]: https://people.math.ethz.ch/~rahul/sm.pdf
[prestable]: https://content.algebraicgeometry.nl/2022-5/2022-5-017.pdf
[descent]: https://www.numdam.org/item/10.5802/aif.2833.pdf
