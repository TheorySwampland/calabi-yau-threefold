# Three marks on a fixed rational component

Date: 2026-10-28. Status: a new constant-attachment lemma and a conditional bounded algebraic marking construction, awaiting independent review. No unconditional bounded lift off the fixed parameter curve is claimed. The frozen mixed-branch and residual-specialization packets are unchanged.

## Result and remaining input

Retain the actual ideal-kernel incidence \(\mathcal Z\subset X\times Y\), with its proper flat family of connected reduced nodal original curves over \(Y\). Let \(R\subset Y\) be the fixed integral parameter curve, and normalize it. Suppose a fixed smooth rational source component \(\Gamma\simeq\mathbf P^1\) belongs to every original fiber over \(R\), and one of its attaching nodes is the fixed source point \(x\).

The full attaching divisor on \(\Gamma\) is constant over \(R\). In particular, three distinct smooth positions away from every attaching point can be chosen on the actual product

\[
\Gamma\times R\subset\mathcal Z.
\tag{M1}
\]

No labeling cover, bound on the number of attaching nodes, or source-local algebraic section is needed for this conclusion.

There is also a concrete sufficient input for a bounded algebraic lift with three marks on \(\Gamma\). The resulting positions need not be the particular constant positions selected above. Let \(\mathscr W\to Y\) be the bounded ordinary Hilbert-incidence frame. Suppose one can find an ideal \(\mathfrak J\subset\mathcal O_{\mathscr W}\), from a bounded algebraic family, such that the induced map to the normalized blowup

\[
\mathscr V=\operatorname{Nor}
\operatorname{Bl}_{\mathfrak J}\mathscr W
\tag{M2}
\]

is nonconstant on the actual \(\Gamma\) component in a common semistable comparison. Then bounded hyperplane multisections of \(\mathscr V\) produce an algebraic three-mark lift after a bounded cover, with three distinct smooth limits on \(\Gamma\).

The construction below derives that cover from bounded incidence data. It does not assume a bounded exceptional graph of \(X\dashrightarrow\mathscr W\). What remains unproved is the existence of such a bounded separating ideal in the constant-primary mixed-branch case.

## The attachment divisor is constant

Write \(f:\mathcal Z_R\to R\) for the restriction of the original nodal family to the normalized parameter curve. Since \(\Gamma\times R\) is contained in the incidence, the fixed reduced \(\Gamma\) is an irreducible component of each reduced nodal fiber.

Let \(\mathcal N_\Gamma\subset\Gamma\times R\) be the locus of nodes at which \(\Gamma\) meets its complementary components. It is proper and quasi-finite over \(R\), hence finite. The relative singular locus of a nodal curve family is unramified over the base, so \(\mathcal N_\Gamma\to R\) is unramified as well. Its geometric fibers are reduced finite point sets.

The restriction of the invertible relative dualizing sheaf to the product is a line bundle. Its degree on the \(\Gamma\)-fibers is constant. Fiberwise nodal adjunction gives

\[
\omega_{\mathcal Z_R/R}|_{\Gamma\times\{y\}}
\simeq\omega_\Gamma(N_{\Gamma,y}),
\qquad
\#N_{\Gamma,y}
=\deg(\omega_{\mathcal Z_R/R}|_{\Gamma\times\{y\}})+2.
\tag{M3}
\]

Thus the number \(n\) of attaching nodes is constant. A finite module over each discrete valuation ring of the smooth base \(R\) is a free module plus torsion. Constancy of the fiber length \(n\), equal to the generic rank, excludes the torsion summand. Hence \(\mathcal N_\Gamma\to R\) is finite flat and unramified, therefore finite étale.

The fixed node \(x\) gives an open and closed section of this finite étale scheme. Its complement defines a morphism

\[
R\longrightarrow
\operatorname{Sym}^{n-1}(\Gamma\setminus\{x\})
\simeq\operatorname{Sym}^{n-1}\mathbf A^1
\simeq\mathbf A^{n-1}.
\tag{M4}
\]

Every morphism from the integral projective curve \(R\) to an affine space is constant. Therefore the unordered attaching divisor is constant. Since the ground field is algebraically closed and every fiber divisor is reduced, it is a union of distinct constant sections:

\[
\mathcal N_\Gamma
=\{x_1,\ldots,x_n\}\times R,
\qquad x_1=x.
\tag{M5}
\]

Choose any three distinct points

\[
a_1,a_2,a_3\in
\Gamma\setminus\{x_1,\ldots,x_n\}.
\tag{M6}
\]

Then \(a_i\times R\) are three disjoint smooth sections of the actual restricted family. This is an algebraic construction on the full product, not a selection only over the function field of \(R\).

The lemma applies to a fixed smooth rational component even when its original valence is larger than two. Such a component can disappear only after adjacent unstable components are contracted. Constancy of the attachments does not bound the size of that contracted tree.

## A bounded ideal gives a bounded marking construction

Here is the precise sufficient criterion used in the result.

Assume that the ordinary Hilbert-incidence data and the ideal \(\mathfrak J\) vary in finite-type algebraic families, that \(\mathfrak J\) does not vanish identically on the generic curve fiber, and that the normalization in (M2) is taken after the usual finite stratification of these families. The resulting \(\mathscr V\to Y\), its projective embedding, and the generic normalized curve maps to its fibers are then bounded algebraic data.

Indeed, on the smooth normalization of a generic original curve, the nonzero pullback of \(\mathfrak J\) is an invertible ideal. The map to \(\mathscr W\) lifts uniquely to its blowup. Its graph and normalization are obtained from the bounded pair \((\mathscr W,\mathfrak J)\) by finite-type constructions. Choose one sufficiently ample line \(\mathcal L\) in this bounded presentation. The generic total degree satisfies

\[
1\le
\deg(\mathcal L|_{\widetilde W_y})
\le D_{\mathfrak J},
\tag{M7}
\]

for a uniform integer \(D_{\mathfrak J}\). The generic genus is bounded by the retained ordinary-incidence normalization theorem.

Fix the divisorial valuation used to compare the original node with the bounded Hilbert frame. After the standard finite extension of its DVR, take a common semistable refinement. The additional hypothesis is that the strict transform of \(\Gamma\) maps nonconstantly to the special fiber of \(\mathscr V\). Its positive \(\mathcal L\)-degree is at most the total degree in (M7).

Choose three general hyperplane divisors in the bounded projective presentation of \(\mathscr V\). On the image of \(\Gamma\), each cuts a nonempty finite divisor. The hyperplanes can be chosen so that their inverse-image points on \(\Gamma\) are distinct and avoid the finite attaching divisor and the ramification locus. Thus the specialization of their combined generic intersection contains at least three distinct smooth points of the actual \(\Gamma\).

These hyperplanes define algebraic multisections of the bounded generic curve family. Their total degree is at most \(3D_{\mathfrak J}\). Forming their fiber products and normalizations, and then choosing three of the labeled points, is a finite-type construction with a uniform bound on the cover degree. For example, a full ordering cover has degree at most

\[
(3D_{\mathfrak J})!.
\tag{M8}
\]

More importantly, the branch data and embedded graphs are bounded as well: the covers are normalizations of multisections cut out in the bounded incidence family by the specified bounded hyperplanes. The conclusion is not merely a bound on the degree of an arbitrary extension of function fields.

The pointed generic maps therefore belong to a bounded algebraic presentation. Their proper stable-map compactification supplies the desired three-mark lift. The three limiting marks retain \(\Gamma\), even if its map to the original unmodified Hilbert frame was constant. Equivalently, the nonconstant map to \(\mathscr V\) already retains it before those marks are added.

This construction uses the same finite-type graph and stable-map compactification mechanism as [source-stable-map-presentation.md](source-stable-map-presentation.md), with the new bounded target modification (M2). It does not identify the actual source threefold with that modification.

## What the separating ideal must accomplish

If the original ordinary Hilbert-frame map contracts \(\Gamma\), a generic hyperplane of that frame avoids its image. A hyperplane through the image instead vanishes on the whole contracted component; it does not select distinct smooth positions there.

The ideal \(\mathfrak J\) in (M2) remedies exactly this failure. Its leading ratios on the actual component must be nonconstant. This is a bounded residue-separation condition. It can be verified by a bounded ideal without controlling every exceptional component or every birational model of the source.

The bounded residual schemes at several generic source points of \(\Gamma\) are possible candidates for constructing such an ideal. Their available scope must be retained. For a reduced full support with a regular tangent section at the original point, [generic activity](source-reducible-conormal.md#regularity-persists-on-the-generic-divisor) gives regular tangent sections at generic transported source points. The mixed-residual theorem then bounds their complete embedded residual schemes. For arbitrary nonreduced full support, the universal residual-cycle degree bound alone does not supply that Hilbert boundedness.

No canonical bounded ideal separating three positions has yet been extracted from those residual schemes when all their relevant transverse primary data are constant. The [residual-specialization identity](source-residual-specialization.md) still retains the degree \(j\) in its order-one elementary-transform quotient; the first residual jet does not bound it.

## Boundary of the conclusion

The constant-attachment lemma supplies three actual algebraic marks over \(R\). It supplies no extension of them to a neighborhood of \(R\) in \(Y\), and no bound for such an extension.

A bounded function-field extension degree would also be insufficient. It would not bound the branch locus, the marked classifying graph, or the contact of that graph with the pointed boundary. These are precisely the quantities needed when the three marks are used to retain the formerly invisible component.

The bounded-ideal criterion gives one concrete way to obtain all those bounds simultaneously. Its separating-ideal hypothesis remains a genuine additional input. Thus this note advances the global selection and formulation of the marking problem, but it does not close the one-\(\Sigma\)-branch mixed case.
