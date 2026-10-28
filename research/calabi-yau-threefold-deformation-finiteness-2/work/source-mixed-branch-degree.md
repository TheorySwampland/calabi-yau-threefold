# A bounded point atlas retains the missing branch

Date: 2026-10-28. Status: new global bootstrap in the actual ideal-kernel sector, awaiting independent review. The frozen branch, residual-specialization, and active-support packets remain unchanged.

## Result and proof structure

Retain the actual common-point ideal-kernel equivalence, the bounded parameter pairs \((Y,H)\), and the proper flat nodal original family

\[
e:\mathcal Z\longrightarrow Y,
\qquad p:\mathcal Z\longrightarrow X.
\tag{M1}
\]

Its general curve \(C_y\) is smooth and integral, with bounded genus at least two. The ordinary source locus is \(U=X\setminus\Sigma\), with \(\dim\Sigma\le1\); the common-point locus \(F\) is finite.

The new mechanism has two stages.

1. The actual point sheaves are uniformly bounded on an open \(X^\circ\subset X\) whose complement is finite. This uses the original node-locus dimension and full divisor preservation at general points of \(\Sigma\), rather than an assumed bound for the whole source.
2. A finite-type étale atlas of these bounded simple sheaves, together with a bounded Galois closure, supplies projective targets and bounded finite covers of the original generic curves. Every actual node branch meets \(X^\circ\), so its lifted component has positive map degree in that target. The whole node path is retained after a finite cover.

The first stage is proved in [source-generic-nonflat-bound.md](source-generic-nonflat-bound.md). The second is the [bounded point-atlas theorem](source-bounded-point-atlas.md). Together they give a uniform bound for the original node smoothing order along bounded embedded parameter curves. Applied to the exact mixed-branch line from [source-two-branch-local.md](source-two-branch-local.md), this bounds the previously missing tangent degree \(j_R\).

The atlas theorem is the substantive new compactification input. It does not assume that the simple-sheaf space is separated, that the unknown rational graph of \(X\) is bounded, or that three local source marks extend with bounded complexity.

## Passive surfaces occur at only finitely many source points

Let \(\mathcal N\subset\mathcal Z\) be the relative node locus of the original family. It is finite over \(Y\). The general original curve is smooth, so its image lies in a proper closed subset of \(Y\), and

\[
\dim\mathcal N\le2.
\tag{M2}
\]

If a reduced support prime \(P\subset\mathcal Z_x\) is passive, every actual source tangent determinant vanishes there. The original nodal geometry then makes \(x\) a node of every \(C_y\) over \(P\). Consequently \(\{x\}\times P\subset\mathcal N\).

A two-dimensional fiber of \(\mathcal N\to X\) contains a two-dimensional irreducible component of \(\mathcal N\). There are only finitely many such components. Hence passive surface primes occur over only finitely many source points for each actual kernel.

In particular, at a general point of every source curve \(\Gamma\subset\Sigma\), the actual tangent system is nonzero on every reduced support component. A general section is regular on the full Cartier support, retaining every multiplicity. No movability or nefness of a varying prime is used in this argument.

## The full divisor is preserved along a general nonflat source arc

Shrink to a dense smooth open of \(\Gamma\), away from common points and intersections with other components of \(\Sigma\). In the regular scheme \(\Gamma\times Y\), close the full generic divisorial part of the restricted incidence. It is a horizontal Cartier divisor. Divide the two incidence equations by this divisor and shrink again until the residual complete intersection is flat of relative dimension one.

Every fiber on that open now has exactly this full divisorial factor. There is no additional residual gcd at its points. Thus, when a source arc stays in this open curve, its horizontal divisor specializes to the entire support, with all coefficients.

Consider a fixed tangent prime \(R\) at such a source point, outside the residual curve. If a node branch lies in \(\Sigma\), it is the unique local branch of \(\Gamma\). Full divisor preservation retains the residual unit along \(R\). The actual degree-zero dualizing transport therefore gives

\[
SR\le0,\qquad AR=-SR\ge0.
\tag{M3}
\]

This is the full-equality part of source transport; it needs no irreducibility or reducedness of \(S\). If both branches are ordinary, the previously established ordinary stable-map argument bounds the symbolic node order. Fixed primes contained in the residual curve have the mixed-dualizing-line estimate.

The regular-section function-algebra budget, residual bound, moving-cycle positivity, and uniform nef shift then give one uniform support-degree bound on these dense opens of all \(\Sigma\) curves. The full-support completion theorem bounds their actual point sheaves. The constants depend only on the original bounded frame, not on the chosen curve or on the number of points removed.

Together with ordinary ideal sheaves, these objects cover an open \(X^\circ\) with finite complement. Common points may be left out because their transforms need not be sheaves. No uniform bound for the number of omitted points is needed.

## The bounded moduli atlas and its actual incidence

Choose one bounded family containing all sheaves just obtained, including the ordinary ideal sheaves. They are simple, with the actual point deformation space of dimension three. A finite union of regular simple-sheaf loci in bounded Quot presentations gives a finite-type scalar-rigidified algebraic space \(\mathscr M\). Choose a quasi-compact étale scheme atlas carrying universal sheaves after the usual local trivialization of the scalar gerbe.

The actual map

\[
X^\circ\longrightarrow\mathscr M_Y
\tag{M4}
\]

is an open immersion: full faithfulness gives universal injectivity, and the actual Kodaira–Spencer isomorphism gives the smooth three-dimensional local moduli chart. The space \(\mathscr M_Y\) need not be separated. A framed smooth Quot atlas alone would not suffice for what follows; the étale atlas has bounded finite generic degree.

The universal rank-one sheaf on the atlas recovers the incidence by its first Fitting ideal. At an actual noncommon point its local presentation is

\[
M_x=\operatorname{coker}
\left[\mathcal O_Y\xrightarrow{(-hb,ha)}
\mathcal O_Y^{\oplus2}\right],
\qquad
\operatorname{Fitt}_1(M_x)=(ha,hb).
\tag{M5}
\]

Thus the universal Fitting incidence is finite-type data over the already bounded \(Y\). This reconstructs the actual incidence on the good open without bounding the graph of \(X\).

## All conjugate charts prevent loss of an endpoint

One chart can miss a particular branch in a nonseparated moduli space. The atlas construction therefore retains all conjugates.

If the generic atlas degree on the relevant actual component is \(n\), form the scheme of ordered \(n\)-tuples of distinct atlas points representing the same sheaf. It is built from the bounded étale groupoid. Its generic components give Galois closures of degree

\[
D\le n!.
\tag{M6}
\]

Compactify with all coordinate maps to the projective chart completions. Zariski's Main Theorem and Galois conjugation imply the key property: every lifted curve lying over a source curve whose generic point belongs to \(X^\circ\) has at least one coordinate defined in the atlas and nonconstant along that curve.

The construction only uses a normalization of the individual \(X\) for comparison. Its bounded projective target is the all-coordinate closure of the finite-type groupoid construction. No boundedness of that source normalization is assumed.

Pull back the universal Fitting incidence. All tuple coordinates represent the same sheaf, so their Fitting incidences agree. After taking projective closures, its generic evaluation-curve components form a bounded family. Their normalizations have bounded genus and bounded total degree in the projective target. For the actual component they give finite covers of the full smooth original \(C_y\), of degree at most \(D\). Omitting finitely many source points, including common points, does not change that conclusion after projective normalization.

The resulting generic stable maps therefore have the same type of bounded presentation and bounded normalized total node valuation as in the retained stable-map presentation theorem. The atlas companion records the finite-type and base-change details needed here.

## A finite cover retains the whole original node length

Let \(R\subset Y\) belong to a bounded embedded family and carry a specified original node. Pull the original family to the valuation DVR at the generic exceptional divisor of \(\operatorname{Bl}_RY\). Write its local equation as

\[
uv=\pi^k\cdot\text{unit}.
\tag{M7}
\]

After the finite base changes needed for the curve cover and semistable comparison, let \(e\) be the total ramification index. The corresponding original edge has length \(ek\).

A finite cover of degree at most \(D\) has, above that edge, a lifted path with length at least \(ek/D\). This is the finite-cover version of the retained semistable metric-graph comparison: a covering annulus of degree \(d\le D\) has length \(ek/d\).

Both original node branches are curves. Their generic points lie in \(X^\circ\), because its complement is finite. By the all-conjugate atlas property, the components at both lifted endpoints have positive map degree in the bounded target. Neither endpoint can be pruned in stable-map stabilization. Contracting intermediate degree-zero bridges adds edge lengths. Hence the total stable-map node thickness is at least \(ek/D\).

If \(B_{\mathrm{atlas}}\) is the normalized total-node valuation bound for the bounded atlas presentation, then

\[
\frac{ek}{D}\le e B_{\mathrm{atlas}},
\qquad
\boxed{k\le D B_{\mathrm{atlas}}.}
\tag{M8}
\]

The source node itself need not belong to \(X^\circ\). Ramification cancels only after the bounded atlas presentation has supplied the right side. A bounded integral divisorial center is covered as well: choose a general hyperplane curve whose generic point is regular on the divisor and lies outside the other discriminant components. There the order in the curve ideal equals the divisorial order of the discriminant. These hyperplane curves form a bounded embedded family, so (M8) bounds that order too.

## The mixed tangent degree and the regular-sector consequence

For the mixed node curve outside the original residual, the exact smoothing line is \(\mathcal A|_R(-D_R)\). Its first nonzero symbolic jet and (M8) give one uniform \(a\) with

\[
\deg\mathcal A|_R\ge\operatorname{length}D_R-aHR.
\tag{M9}
\]

The exact mixed-branch identity \(j_R=\operatorname{length}D_R-\deg\mathcal A|_R\) consequently yields

\[
\boxed{j_R\le aHR.}
\tag{M10}
\]

This uses the bounded atlas to retain the formerly erased branch. It does not construct a nonzero section in the wrong residual-jet quotient, nor assume a bound on the elementary-transform degree.

When a regular actual tangent section exists on the full support, contained-residual primes have their existing dualizing-line bound. Equation (M9) handles all exterior fixed primes. The direct Cartier moving-cycle inequality gives \(A^2\ge-cK\), and the nonreduced residual budget and nef shift give

\[
H^2S\le18K^2
\bigl(2b+cK+2(B_0+B_1+1)+qK\bigr).
\tag{M11}
\]

The full-support completion criterion then bounds the actual point objects in the entire regular-section sector. The bounded-center node-order statement is also the input needed for the separate divided active/passive route; this note does not replace its corrected dualizing identities by the regular-section formulas.

## The two earlier global approaches remain recorded at their scope

The parallel [cohomology note](source-node-kernel-cohomology.md) proves that \(h^0(I_A(S))=1\) and that the full derived Hom from \(\mathcal O_Y(-S)\) to the bounded \(I_A\) has uniformly bounded dimensions. It also identifies \(-A^2=h^0(\omega_S)+O(1)\). Endpoint self-extension dimensions alone do not bound the rank of the support-deformation obstruction differential, so they did not supply (M10).

The parallel [three-mark note](source-three-mark-bound.md) proves that all attachments on a fixed rational branch are constant over the normalized parameter curve, so three smooth marks can be selected globally on that product without an ordering cover. It isolates a bounded separating-ideal criterion for extending them. The atlas construction supplies a different bounded target and does not assume that these particular source marks extend over \(Y\).

The new proof is confined to the retained actual common-point ideal-kernel sector and its bounded parameter frame. The known structural obstruction to universal production of that presentation remains unchanged. No unrestricted Calabi–Yau deformation-finiteness conclusion is inferred here.
