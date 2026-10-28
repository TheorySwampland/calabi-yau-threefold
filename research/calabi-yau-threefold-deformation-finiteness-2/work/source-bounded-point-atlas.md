# A bounded point-sheaf atlas retains the node branches

Date: 2026-10-28. Status: a new atlas and finite-cover transfer theorem, awaiting independent review. The input is uniform boundedness of the actual rank-one point sheaves away from finitely many source points. No boundedness of the source or of its exceptional graph is assumed.

## Result and input

Retain the actual Fourier–Mukai equivalence and the proper flat original nodal family \(\mathcal Z\to Y\), with \((Y,H)\) bounded. Assume there is an open

\[
X^\circ=X\setminus F,\qquad \dim F=0,
\tag{A1}
\]

such that the actual simple rank-one sheaves

\[
M_x=\Theta(\mathcal O_x),\qquad x\in X^\circ,
\tag{A2}
\]

form a uniformly bounded family in the original parameter frame. The omitted set may include the common points, whose transforms need not be rank-one sheaves. Its cardinality need not be bounded for the argument below.

Then there are bounded projective targets, bounded algebraic presentations of finite covers of the generic original curves, and constants \(D,B_{\mathrm{at}}\) with the following property. If an original node is tested along the generic transverse DVR at a bounded reduced parameter curve \(R\subset Y\), and its smoothing equation has order \(k\), then

\[
\boxed{k\le D B_{\mathrm{at}}.}
\tag{A3}
\]

Only the generic points of the two original branch components need belong to \(X^\circ\). Under (A1), that holds for every positive-dimensional branch component.

The boundedness input (A2) is supplied in the proposed bootstrap by ordinary ideal sheaves together with the separately proved generic-\(\Sigma\) bound. This note proves the atlas interface. It does not reprove that input.

The essential device is the Galois closure of an étale atlas, retaining all conjugate atlas coordinates. A single chart can miss one branch; the completed cover with all coordinates cannot lose either branch generically.

## A rigidified étale atlas

Choose one sufficiently large regularity integer for the bounded sheaves in (A2), allowing a finite list of Hilbert polynomials over the bounded parameter family. The corresponding regular simple Quot loci are of finite type. Scalar rigidification gives a finite-type open algebraic space \(\mathfrak M\) of simple sheaves.

The existence of the simple-object space and its \(\mathbf G_m\)-gerbe follows from [Lieblich, Corollary 4.3.3](https://arxiv.org/pdf/math/0502198). The finite-type assertion here also uses the specified regularity and Quot presentation; it is not an assertion that all simple sheaves of a fixed Hilbert polynomial are bounded.

Choose a quasi-compact étale scheme atlas

\[
\pi:V\longrightarrow\mathfrak M,
\tag{A4}
\]

with \(V\) a finite disjoint union of quasi-projective schemes. After étale refinement it carries universal sheaves: equivalently, locally trivialize the scalar gerbe or the projective framing torsor of the regular Quot presentation. Fitting ideals are unchanged by tensoring with a line from the base, so their incidence descends across any remaining scalar choices.

The bounded moduli open is quasi-separated. On the chosen sheaf atlas, its isomorphism relation is of finite type, as follows from the relative Hom presentation and the open isomorphism condition modulo scalars. Thus its finite étale groupoid and all finite iterated fiber products used below are finite-type algebraic data.

The atlas is quasi-finite with uniformly bounded fibers:

\[
\#V_{\bar m}\le N.
\tag{A5}
\]

This follows from quasi-compactness and quasi-finiteness, using [Stacks, Lemma 29.58.9](https://stacks.math.columbia.edu/tag/03JA) after an étale base change. A smooth framed Quot atlas would not give (A5); it is the rigidified étale atlas that is used.

The actual family induces an open immersion

\[
X^\circ\hookrightarrow\mathfrak M.
\tag{A6}
\]

Indeed, the equivalence identifies the deformation functor of \(M_x\) with that of \(\mathcal O_x\), whose complete local deformation space is the smooth source \(X\). This gives formal étaleness. Orthogonality distinguishes geometric source points. The resulting étale universally injective morphism is an open immersion. This uses the full actual equivalence, not merely equality of tangent dimensions.

Neither (A4) nor (A6) requires the whole space \(\mathfrak M\) to be separated.

## The Fitting incidence is the actual incidence

Let \(\mathcal U\) be a universal sheaf on \(V\times Y\). Define

\[
\mathscr W_V
=V\bigl(\operatorname{Fitt}_1(\mathcal U)\bigr)
\subset V\times Y.
\tag{A7}
\]

Fitting ideals commute with base change. Their invariance under a line twist makes (A7) compatible with the atlas groupoid.

At an actual noncommon source point, the local lci presentation of the kernel restricts to

\[
M_x=
\operatorname{coker}\!\left(
\mathcal O_Y\xrightarrow{(-hb,\,ha)}
\mathcal O_Y^{\oplus2}\right),
\qquad
I_{\mathcal Z_x}=(ha,hb).
\tag{A8}
\]

Consequently

\[
\operatorname{Fitt}_1(M_x)=(ha,hb)=I_{\mathcal Z_x}.
\tag{A9}
\]

This retains the full divisor and residual scheme. Therefore over \(V\times_{\mathfrak M}X^\circ\), (A7) is precisely the étale pullback of the original incidence.

The total Fitting incidence may have additional components over other moduli points. In the construction below retain only the components meeting the actual open densely and dominating its atlas component. This is a choice among components of finite-type algebraic families, not an unknown graph involving \(X\).

## The cover with all atlas coordinates

Consider an irreducible moduli component whose dense open contains the actual \(X^\circ\). Over a dense open \(U\) of that component, the relevant atlas is finite étale of some degree \(n\le N\). Its generic étale algebra is a product of separable field extensions of total degree \(n\).

Over \(U\), form the ordered full-fiber cover

\[
\mathscr P_n
=\{(v_1,\ldots,v_n)\in V^n:
\pi(v_1)=\cdots=\pi(v_n),\
v_i\ne v_j\text{ for }i\ne j\}.
\tag{A10}
\]

Its generic fiber orders the complete atlas fiber. Every connected component has a Galois function field over the moduli function field, with

\[
d\le n!\le N! =:D.
\tag{A11}
\]

More explicitly, it is the splitting field of the generic étale algebra, with a choice of ordering. Include every possible \(n\le N\) and the finitely many component choices needed in the bounded family.

The relation in (A10) is formed using the bounded groupoid \(V\times_{\mathfrak M}V\). Its map to \(V^n\) is a quasi-finite separated monomorphism. Zariski's Main Theorem therefore provides a quasi-projective scheme presentation. For the actual generic component, take the closure of its image in

\[
\overline V^{\,n},
\tag{A12}
\]

where \(\overline V\) is a fixed projective compactification of the atlas, and normalize that closure. Denote the resulting bounded projective target by \(T\). The permutations belonging to the Galois group preserve the chosen component and act on the all-coordinate closure.

All constructions are made in finite-type families, with the necessary flattening and normalization stratification. The unknown open boundary of \(X^\circ\) is not compactified separately. Its generic atlas component is dense in one of the components just constructed.

## Every lift of a good source curve is visible

For comparison only, let \(L/K(X)\) be the Galois field from (A10), and let

\[
\widehat X\longrightarrow X
\tag{A13}
\]

be the normalization of the actual smooth projective source in \(L\). This is a finite cover of degree \(d\le D\). It is not asserted to be bounded, and it is not used to construct the bounded target \(T\).

Let \(\Gamma\subset X\) be an integral curve whose generic point belongs to \(X^\circ\). Choose an atlas point above that generic point. The corresponding normal atlas component over \(X^\circ\) is separated and quasi-finite over \(X^\circ\). Zariski's Main Theorem embeds it as an open in the finite normalization of \(X\) in its function field.

At least one point of \(\widehat X\) over \(\eta_\Gamma\) therefore has one coordinate landing in that atlas open. Since \(L/K(X)\) is Galois, the Galois group acts transitively on the points of \(\widehat X\) above \(\eta_\Gamma\). Permuting all atlas coordinates shows that the same property holds for every point above \(\eta_\Gamma\).

It follows that every curve of \(\widehat X\) dominating \(\Gamma\) has a coordinate whose generic value lies in \(V\), and that coordinate is nonconstant: its composition with the quasi-finite atlas map dominates \(\Gamma\). Thus, on any resolution of the rational map to \(T\),

\[
\boxed{
\text{every component dominating a good source curve
maps nonconstantly to }T.
}
\tag{A14}
\]

Other coordinates may tend to the boundary of \(\overline V\), and the bad point \(x\) itself may have no atlas representative. Neither fact affects (A14).

This is why one must retain the full ordered atlas fiber. A single chart or a single non-Galois coordinate need not be defined at the generic point of every lifted endpoint.

## Bounded curve covers from the atlas incidence

Pull the Fitting incidence to (A10). The \(n\) coordinates represent the same sheaf, so their Fitting incidences agree. Close the resulting incidence in \(T\times Y\), retaining the components specified after (A9).

For general \(y\), this gives an open finite cover of the original smooth curve \(C_y\cap X^\circ\). Its projective normalization is consequently a finite cover of the full \(C_y\), of degree at most \(D\). Missing common points are filled by this normalization; no atlas object at those points is needed.

The total incidence is a finite-type projective family built from (A7) and (A10). After stratification, normalization of its generic curve fibers gives bounded genus and bounded total degree in one fixed polarization of \(T\):

\[
\sum_\alpha \deg(\widetilde C_{y,\alpha}\to C_y)\le D,
\qquad
g(\widetilde C_{y,\alpha})\le G_{\mathrm{at}},
\qquad
\sum_\alpha \deg_T\widetilde C_{y,\alpha}\le\Delta_{\mathrm{at}}.
\tag{A15}
\]

The cover can be disconnected. Use the unordered collection of its connected components; finite products and finite permutation quotients of the relevant stable-map spaces remain proper and of finite type. No unbounded component-labeling cover is required.

The generic maps in (A15), and their classifying maps from a dense open of \(Y\), belong to a bounded algebraic presentation. The [bounded stable-map presentation theorem](source-stable-map-presentation.md#a-uniform-valuation-bound-at-a-bounded-curve) therefore gives one constant \(B_{\mathrm{at}}\) for the normalized total domain-node valuation at the generic exceptional divisor of the blowup of any bounded reduced curve \(R\subset Y\).

Concretely, after an extension of the transverse DVR of ramification degree \(e\), if the stable covering domains have node thicknesses \(q_i\), then

\[
\frac1e\sum_i q_i\le B_{\mathrm{at}}.
\tag{A16}
\]

The finite-type graph of the generic classifying map, the bounded blowup of \(R\), and the total-node line supply this estimate. No extension of that classifying map across \(R\) on the original \(Y\) is assumed. Any descent power used for the node line on a coarse moduli space is absorbed in \(B_{\mathrm{at}}\).

## A finite harmonic cover retains enough length

Take the transverse DVR at \(R\), and let the actual node have equation

\[
uv=\tau^k.
\tag{A17}
\]

After extension of ramification degree \(e\), its edge has length \(ek\). The finite generic curve cover from (A15) has degree at most \(D\).

Compatible semistable skeleta can be chosen to dominate both the actual original curve model and the stable covering-map domain. This uses [Amini–Baker–Brugallé–Rabinoff, Corollaries 4.18 and 4.28 and Proposition 5.21](https://www.math.ens.psl.eu/~amini/Publications/hmmcI.pdf): finite curve morphisms give finite harmonic maps after compatible refinement, with integer expansion factors. The refinements may include the original edge.

Every expansion factor is at most the degree \(D\). By harmonicity, a lift entering a subdivision vertex of the target edge can be continued in the forward direction. Hence there is a lifted path from a vertex above one original endpoint to a vertex above the other endpoint, and

\[
\operatorname{length}(\text{lifted path})
\ge\frac{ek}{D}.
\tag{A18}
\]

Both endpoint components dominate original branch curves. Their generic points lie in \(X^\circ\), so (A14) makes both maps to \(T\) nonconstant. They are retained in stable-map stabilization.

Thus the path in (A18) cannot be removed by pruning an unstable tail. Contracting unstable rational bridges along it adds their lengths to the resulting node thickness. Extra positive-degree bubbles, or different coordinate limits at the missing bad point, do not remove the path. Consequently

\[
\sum_i q_i\ge\frac{ek}{D}.
\tag{A19}
\]

Combining (A16) and (A19) and canceling \(e\) proves

\[
k\le D B_{\mathrm{at}},
\]

which is (A3). No bound on the ramification degree \(e\) is needed.

## Consequence and exact scope

The input is boundedness of actual point sheaves on a source open whose complement is finite. Once that input is available, the atlas construction bounds node order on every bounded fixed parameter curve, including the mixed branch whose \(\Sigma\)-component was contracted by the ordinary Hilbert frame.

The retained symbolic-jet estimate can then convert (A3) into the required lower bound for the actual tangent-line degree on a fixed prime outside the old residual scheme. Contained residual primes use their established dualizing-line comparison. The numerical support completion remains in the main argument.

The construction does not assert that the whole simple-sheaf space is separated, that a framed Quot atlas has finite fibers, that one chart contains the bad point, or that an unbounded birational graph becomes bounded automatically. Its finite-type data are the rigidified étale atlas, its groupoid, the Fitting incidence, and their ordered-coordinate closures.
