# Terminal selection through a projective nodal deformation

Date: 2026-10-23. Status: extension of the nodal selector to isolated Gorenstein terminal targets by a projective deformation and specialization argument. The new deduction awaits independent review. It does not settle unrestricted deformation finiteness.

Continuation: the [normalized Grassmannian theorem](general-nodal-grassmann-selection.md) removes the negative-sign restriction. With the same geometric hypotheses, its new nodal input and the deformation proof below give a rational nef span whenever the virtual Euler number is nonzero, of either sign, or the original target is not smoothable. A nonempty nodal target is detected directly even at virtual Euler number zero. The theorem below records the original negative-Euler argument; its transport and specialization steps apply unchanged to the stronger input.

Further continuation: [adjoint singular selection](general-adjoint-singular-selection.md) gives a direct proof for isolated hypersurface targets with either nonzero virtual Euler sign. Its negative-sign theorem also covers locally complete intersection targets of local embedding codimension at most two, allowing singular curves and crepant exceptional divisors. The ample-section hypothesis remains required.

## Result

Let \(Y\) be a projective Gorenstein terminal threefold with \(K_Y\simeq\mathcal O_Y\), and suppose it has a smooth strict projective Calabi–Yau small crepant resolution \(f:X\to Y\). Its singularities are isolated cDV hypersurface singularities. Define

\[
c_Y(D)=c_2(X)f^*D,
\qquad
\eta_{\rm vir}(Y)=\int_Yc_3^{\rm vir}(Y).
\tag{1}
\]

Let \(\beta\ne0\) be nef of numerical dimension two with \(c_Y(\beta)=0\), and let \(W\) be its minimal rational linear envelope. Assume that \(\beta\) restricts amply to a general sufficiently ample Cartier surface \(S\subset Y\), avoiding its finite singular set.

**Theorem.** If

\[
\eta_{\rm vir}(Y)<0,
\tag{2}
\]

then rational nef Chern-zero classes span \(W\), annihilating every \(\beta\)-null curve and preserving all constraints from preceding null flops. If \(\beta^2W=0\), a selected nonzero rational class gives a fibration under the accepted numerical-semiampleness input, with transport through the entire preceding smooth null-flop history.

In particular, if \(c_3(X)=0\) and \(Y\) is singular, the sign condition is automatic. The theorem does not require a quotient singularity, a cubic-zero envelope, or log-canonical singularities of \(\mathbb P(\Omega_Y^1)\) on the original target.

The main input beyond the [nodal cotangent theorem](general-nodal-cotangent-selection.md) is an actual projective deformation to a target on which that theorem applies. Rational nefness is not simply assumed to specialize: the proof first specializes pseudoeffectivity and then uses the established smooth selection mechanism.

## The virtual sign

For \(p\in\operatorname{Sing}Y\), let \(\mu_p>0\) be its hypersurface Milnor number and \(F_p=f^{-1}(p)\). The local Milnor and resolution-fiber defects proved in the nodal note give

\[
\eta_{\rm vir}(Y)
=c_3(X)-\sum_p\bigl(\mu_p+e(F_p)-1\bigr),
\qquad
c_2^{\rm vir}(Y)=f_*c_2(X).
\tag{3}
\]

The exceptional fiber of a small resolution of an isolated cDV point is a connected tree of rational curves. If it has \(r_p\ge1\) irreducible components, then \(e(F_p)=r_p+1\). This local fact is recalled at the start of [Namikawa, *Stratified local moduli of Calabi–Yau 3-folds*](https://archive.mpim-bonn.mpg.de/id/eprint/3412/1/preprint_1995_6.pdf#page=3). Therefore

\[
\eta_{\rm vir}(Y)=c_3(X)-\sum_p(\mu_p+r_p).
\tag{4}
\]

For a nonempty singular set and \(c_3(X)=0\), this is strictly negative. A global smoothing of \(Y\) is not assumed in deriving the sign.

## A projective target with only nodes

Namikawa's [Theorems 2.5 and 2.7](https://archive.mpim-bonn.mpg.de/id/eprint/3412/1/preprint_1995_6.pdf#page=12) supply the following alternatives.

* If \(Y\) is maximal in his deformation stratification, it is smoothable. A general nearby target is smooth.
* Otherwise there is a maximal **projective** small partial resolution \(Z\to Y\) with \(\operatorname{Def}(Z)\simeq\operatorname{Def}(Y)\). A projective birational morphism of the corresponding families has, at a general parameter \(t\), a nodal target \(Y_t\) and a smooth small resolution \(Z_t\to Y_t\).

The smoothness in the second alternative follows because maximal \(Z\) is smoothable by Theorem 2.5. Theorem 2.7 explicitly makes the morphism of families projective. This does not use the possibly nonprojective partial resolution appearing in the node-relation criterion.

Choose an irreducible curve through the original point in the appropriate deformation base, with general point in this locus, and make a finite base change if needed. Work with a projective family \(\mathcal Y\to\Delta\), \(Y_0=Y\), and the indicated smooth small resolutions on its general locus. An ample bundle on \(Y\) extends and remains ample after shrinking, as detailed below. The general smooth resolution is strict: its central partial resolution has vanishing first and second structure-sheaf cohomology by rationality of the birational morphisms, and semicontinuity preserves that vanishing. Triviality of the canonical bundle is part of the Calabi–Yau deformation setup.

This construction allows old singularities to disappear or change. No assertion that every original node is held fixed is needed.

## Transport of the divisor data

The low-degree specialization map identifies the rational Cartier lattices

\[
N^1(Y)_{\mathbb Q}\simeq N^1(Y_t)_{\mathbb Q}.
\tag{5}
\]

Indeed, isolated complex threefold hypersurface Milnor fibers have reduced cohomology only in degree three. The specialization sequence preserves \(H^2\); the same low-degree statement for a partial deformation follows by comparison with a further local smoothing. Since \(H^1(\mathcal O)=H^2(\mathcal O)=0\), the exponential sequence identifies the Picard lattice with \(H^2\), and line bundles extend after shrinking the base. Namikawa explicitly uses this vanishing-cycle and Picard invariance in the [proof of Proposition 2.3, printed pp. 9–10](https://archive.mpim-bonn.mpg.de/id/eprint/3412/1/preprint_1995_6.pdf#page=11).

The relative locally complete intersection cotangent class is perfect. Its virtual Chern numbers and its pairings with the extended Cartier classes are constant. Thus

\[
\eta_{\rm vir}(Y_t)=\eta_{\rm vir}(Y)<0,
\qquad
c_2^{\rm vir}(Y_t)\beta_t=0,
\qquad
\beta_t^3=0,
\quad \beta_t^2H_t=\beta^2H>0.
\tag{6}
\]

Minimality of the rational envelope is preserved by (5), so the transported space is exactly \(W_t\).

The class \(\beta_t\) is nef on a sufficiently very general fiber. To see this, use the relative Hilbert schemes of curves for an extended ample polarization. Their countably many components are proper over the base. At a sufficiently very general point, any component containing a curve dominates the base. Such a curve specializes to an effective one-cycle on \(Y\), and its intersection with every extended Cartier class is unchanged. The intersection with \(\beta\) is nonnegative, so every curve on this fiber has nonnegative \(\beta_t\)-degree. Together with (6), this gives \(\nu(\beta_t)=2\).

The chosen surface \(S\) also deforms to a smooth ample surface \(S_t\). Ampleness of the real restriction persists: in the finite-dimensional space of restrictions of the extended Cartier classes, express \(\beta|_S\) as a positive combination of finitely many rational ample restrictions. Their ample multiples remain ample on nearby surfaces, and so does their fixed real positive combination. Hence

\[
\beta_t|_{S_t}\text{ is ample}.
\tag{7}
\]

Every hypothesis of the nodal cotangent theorem now holds on a sufficiently very general \(Y_t\). The smooth case is its case of zero nodes with negative virtual Euler number. Therefore \(W_t\) is spanned by rational nef classes.

## Specialization gives a pseudoeffective span

Choose finitely many rational nef classes \(D_{1,t},\ldots,D_{s,t}\) spanning \(W_t\). Use (5) to extend Cartier multiples of these classes across the family.

Fix a positive rational \(\epsilon\). Each \(D_{i,t}+\epsilon H_t\) is ample, so some positive integral multiple has a nonzero section. Choose the fiber sufficiently very general also with respect to the countably many cohomology jumping loci for all extended integral line classes and their positive powers. A nonzero section at this fiber then implies a nonzero section on the central fiber by upper semicontinuity. Consequently

\[
D_{i,0}+\epsilon H\text{ is pseudoeffective on }Y.
\]

Letting positive rational \(\epsilon\) tend to zero gives

\[
D_{i,0}\in\overline{\operatorname{Eff}}(Y).
\tag{8}
\]

This step uses only nefness plus an ample perturbation on the general fiber; numerical semiampleness is not needed for specialization. The finite collection in (8) still spans \(W\) by (5). Thus rational pseudoeffective classes span the original envelope.

Pull these classes back to the original smooth small resolution \(X\). Their Chern degrees vanish by (3). The established integral small-fixed-part selection then makes the span a rational nef span, exactly as in the [nodal selection argument](general-nodal-cotangent-selection.md#rational-selection). All selected classes lie in \(f^*W\), so they descend nef to \(Y\). Minimality of \(W\) preserves every original null-curve equation. Tangency and the existing [constraint transport](general-orbifold-euler-selection.md#smooth-selection-and-retained-null-constraint) give the remaining assertions.

This completes the proof of the theorem. It neither identifies the general-fiber nef cone with the central nef cone nor assumes that a general-fiber nef class is nef on the special fiber.

## Consequence and remaining boundary

The original projectivized cotangent space can fail to be log canonical, as the explicit terminal \(cA_4\) germ in the nodal note shows. The projective nodal deformation bypasses that local obstruction for targets in the theorem. It does not prove the missing vanishing on the original space.

In particular, an attained nontrivial small crepant contraction from an Euler-zero smooth strict Calabi–Yau threefold is no longer excluded from rational selection merely because its target has nonquotient cDV points. The nef numerical-dimension-two class and ample-section hypothesis are still required. General nonterminal canonical targets with crepant exceptional divisors or singular curves, the opposite virtual-Euler sign, and actual attainment after an infinite chamber sequence remain outside this extension. No universal primitive-volume bound or ordinary-model finiteness theorem follows.
