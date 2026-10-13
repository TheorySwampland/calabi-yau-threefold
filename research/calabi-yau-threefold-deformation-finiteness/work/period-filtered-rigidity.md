# Rigidity of the logarithmic filtered isomonodromy problem

Date: 2026-10-13. Status: an algebraic first-order rigidity theorem for the explicit CY-type chain, together with local isolation of its fixed-integral-monodromy polarized Hodge locus. The logarithmic filtered Atiyah theory of Lam–Litt and the relative polarized flag space of Esnault–Kerz supply the boundary comparison left conditional in [period-higgs-tangent.md](period-higgs-tangent.md). The conclusion is local; it does not imply global finiteness.

## Result

Let \(C=\mathbf P^1\), let \(\Sigma\) be fourteen distinct marked points, and write \(K_{\log}=\Omega_C^1(\log\Sigma)=\mathcal O_C(12)\). Let \((V,\nabla,Q,F^\bullet)\) be a symplectic logarithmic flat bundle with a filtration by subbundles satisfying logarithmic Griffiths transversality. Suppose its associated graded Higgs bundle is the chain in [period-higgs-realization.md](period-higgs-realization.md):

\[
E=\operatorname{gr}_F V
=L\oplus M\oplus M^{-1}\oplus L^{-1},
\qquad L=\mathcal O_C(a),\quad M=\mathcal O_C(a+1),
\qquad 1\le a\le5,
\]

with consecutive arrows \((\alpha,\beta,\alpha)\). Assume that \(\alpha\) and \(\beta\) have no common zero. The filtration is self-dual for \(Q\).

Consider a first-order pointed deformation \((C_\epsilon,\Sigma_\epsilon)\) over \(\mathbf C[\epsilon]/(\epsilon^2)\), its isomonodromic logarithmic flat bundle \((V_\epsilon,\nabla_\epsilon,Q_\epsilon)\), and a self-dual subbundle filtration \(F^\bullet_\epsilon\) extending \(F^\bullet\). Require relative logarithmic Griffiths transversality:

\[
\nabla_\epsilon(F^p_\epsilon)
\subset F^{p-1}_\epsilon\otimes
\Omega^1_{C_\epsilon/\mathbf C[\epsilon]/(\epsilon^2)}(\log\Sigma_\epsilon).
\tag{1}
\]

Then the pointed Kodaira–Spencer class is zero. After identifying the pointed deformation and its isomonodromic logarithmic bundle with the trivial deformation, the infinitesimal filtration deformation is also zero. Thus the logarithmic filtered isomonodromy problem has zero tangent space at this point.

Here “isomonodromic logarithmic bundle” means the extension supplied by the isomonodromy construction, rather than an arbitrary regular-singular lattice with the same monodromy. For the zero-weight unipotent situation, use the nilpotent-residue Deligne extension. The theorem does not need the connection to arise from a real VHS once the displayed filtered logarithmic data are given.

If the initial object is an irreducible real polarized VHS with an integral monodromy lattice, its fixed-monodromy polarized Hodge realization is locally isolated in the space of marked fourteen-pointed rational curves. In particular this applies to any realization of the prescribed \(\rho_n\) by one of these chains. The degree and disjointness assumptions are needed at the initial point; they need not be imposed as extra infinitesimal equations on the family.

## Logarithmic deformation input

The relevant deformation theory already exists for a smooth proper pointed curve with regular-singular connection. [Landesman–Litt, *Geometric local systems on very general curves and isomonodromy*, Proposition 3.5.5, Proposition 3.5.7 and Lemma 3.5.8, pp. 25–27](https://arxiv.org/pdf/2202.00039) identify filtered parabolic deformations using the logarithmic Atiyah bundle, identify the infinitesimal isomonodromy section with the connection splitting, and give the obstruction to extending a filtration. These are results for pointed curves, with the poles included.

The stronger formulation retaining relative Griffiths transversality is [Lam–Litt, *Algebraicity and integrality of solutions to differential equations*, Proposition 7.4.1, pp. 38–39](https://arxiv.org/html/2501.13175v1#S7.SS4). For a smooth pair with relative normal-crossing divisor it identifies the obstruction with the image in the hypercohomology of the filtered de Rham quotient \(\operatorname{End}(V)_{\mathrm{dR}}/F^0\). Its proposition requires neither geometric origin nor compactness of the open fibers. We use its symplectic summand, or equivalently the same filtered Atiyah proof for symplectic operators.

The ordinary sheaf-cohomology obstruction by itself loses information in the present example. The extra ingredient below is the linearized equation (1). We give a Čech proof that retains this equation and hence produces a vanishing statement in the full Higgs complex.

## Negative Hodge component

Put \(\mathfrak a=\mathfrak{sp}(V,Q)\), with its filtration induced by \(F\), and set

\[
\mathcal Q=\mathfrak a/F^0\mathfrak a,
\qquad
\mathcal Q_r=F^{-r}\mathfrak a/F^0\mathfrak a
\quad (1\le r\le3).
\]

Thus \(\mathcal Q_3=\mathcal Q\) and

\[
\mathcal Q_1=\mathfrak g_1,
\qquad
\mathcal Q_2/\mathcal Q_1=\mathfrak g_2,
\qquad
\mathcal Q_3/\mathcal Q_2=\mathfrak g_3,
\]

where \(\mathfrak g_r\) consists of symplectic endomorphisms of \(E\) lowering Hodge degree by \(r\). Directly from the four lines and their symplectic pairing,

\[
\begin{aligned}
\mathfrak g_1&=ML^{-1}\oplus M^{-2}
=\mathcal O(1)\oplus\mathcal O(-2a-2),\\
\mathfrak g_2&=(LM)^{-1}=\mathcal O(-2a-1),\\
\mathfrak g_3&=L^{-2}=\mathcal O(-2a).
\end{aligned}
\tag{2}
\]

In particular,

\[
H^0(C,\mathfrak g_2)=H^0(C,\mathfrak g_3)=0.
\tag{3}
\]

No holomorphic splitting of the original filtered flat bundle \(V\) is being assumed. The \(\mathcal Q_r\) are filtered quotients of that bundle; only their associated graded pieces are identified with the displayed line bundles.

## Filtered de Rham comparison

Here is a direct connection to the obstruction group in Lam–Litt. On a curve put

\[
\mathcal B^\bullet=
\left[
\mathfrak a/F^0\mathfrak a
\xrightarrow{\nabla^{\mathrm{ad}}}
(\mathfrak a/F^{-1}\mathfrak a)\otimes K_{\log}
\right].
\]

Its filtered subcomplex \(F^{-1}/F^0\) is

\[
\mathcal B_1^\bullet=
[\mathfrak g_1\xrightarrow{[\theta,-]}\mathfrak g_2K_{\log}].
\tag{4}
\]

The degree-zero term of \(\mathcal B^\bullet/\mathcal B_1^\bullet\) is \(\mathcal Q/\mathcal Q_1\), an extension of \(\mathfrak g_3\) by \(\mathfrak g_2\). Equation (3) gives \(H^0(C,\mathcal Q/\mathcal Q_1)=0\), hence

\[
\mathbb H^0(C,\mathcal B^\bullet/\mathcal B_1^\bullet)=0.
\]

The long exact sequence therefore makes

\[
\mathbb H^1(C,\mathcal B_1^\bullet)
\longrightarrow\mathbb H^1(C,\mathcal B^\bullet)
\tag{5}
\]

injective. The connection-induced morphism from \(T_C(-\Sigma)[0]\) to \(\mathcal B^\bullet\) factors through (4), and this factor is contraction by \(\theta\). Consequently the vanishing of Lam–Litt's obstruction implies the vanishing of the complete grading-one Higgs class. No degeneration of a Hodge-to-de Rham spectral sequence is asserted or required.

For clarity, the following Čech calculation proves the same implication explicitly, including the linearized transversality equation.

## Čech proof

Choose a sufficiently fine open cover \(\{U_i\}\) that trivializes the pointed first-order deformation. Its transitions give a cocycle

\[
v_{ij}\in T_C(-\Sigma)(U_i\cap U_j)
\]

representing \(\kappa\in H^1(C,T_C(-\Sigma))\). The logarithmic isomonodromy lift uses the connection operators \(\nabla_{v_{ij}}\). They are regular operators at a marked point: a logarithmic vector field cancels the simple pole of \(\nabla\).

In each local trivialization, the first-order filtration deformation is a section \(\xi_i\in\mathcal Q(U_i)\), the tangent space to the symplectic flag bundle. The connection splitting and Griffiths transversality identify its overlap equation, up to the common choice of Čech sign, as

\[
\xi_j-\xi_i=\theta(v_{ij})\in\mathcal Q_1(U_i\cap U_j).
\tag{6}
\]

This is the Čech form of the logarithmic Atiyah obstruction cited above. The right side is the second fundamental form of the original filtration evaluated on \(v_{ij}\), hence exactly contraction by the associated graded Higgs field.

Modulo \(\mathcal Q_2\), equation (6) says that the images of \(\xi_i\) glue to a global section of \(\mathfrak g_3\). This section is zero by (3), so every \(\xi_i\) lies in \(\mathcal Q_2\). Reducing modulo \(\mathcal Q_1\) now gives a global section of \(\mathfrak g_2\); it too is zero. Therefore

\[
\xi_i\in\mathcal Q_1(U_i)=\mathfrak g_1(U_i).
\tag{7}
\]

Next impose (1). Locally lift \(\xi_i\) to a section \(\widetilde\xi_i\) of \(F^{-1}\mathfrak a\). Replacing the filtration by \((1+\epsilon\widetilde\xi_i)F\) transforms the connection by

\[
\nabla\longmapsto
\nabla+\epsilon\nabla^{\mathrm{ad}}\widetilde\xi_i.
\]

The original connection lowers the filtration by at most one. The component of the added term lowering it by two is precisely

\[
[\theta,\xi_i]\in\mathfrak g_2\otimes K_{\log}.
\]

Consequently relative Griffiths transversality gives

\[
[\theta,\xi_i]=0.
\tag{8}
\]

Equations (6) and (8) say that the Čech representative \((\theta(v_{ij}),0)\) is a coboundary in

\[
\left[\mathfrak g_1\xrightarrow{[\theta,-]}
\mathfrak g_2\otimes K_{\log}\right].
\]

Thus the necessary vanishing criterion is

\[
\boxed{\quad
\theta_*(\kappa)=0\quad\text{in}\quad
\mathbb H^1\!\left(C,
[\mathfrak g_1\longrightarrow\mathfrak g_2K_{\log}]
\right).
\quad}
\tag{9}
\]

This proves the criterion for the stated logarithmic filtered deformation problem, including the boundary at every marked point. It also proves vanishing in the full unrestricted logarithmic symplectic Higgs complex, because this is a direct summand of that complex.

## Consequence for the explicit chain

By [period-higgs-tangent.md](period-higgs-tangent.md), disjointness of the zero divisors gives an exact sequence

\[
0\longrightarrow T_C(-\Sigma)
\xrightarrow{\ (\alpha,\beta)\ }
\mathfrak g_1
\xrightarrow{\ (\beta,-\alpha)\ }
\mathfrak g_2K_{\log}
\longrightarrow0.
\tag{10}
\]

Hence contraction by \(\theta\) is a quasi-isomorphism from \(T_C(-\Sigma)[0]\) to this two-term complex. Equation (9) implies \(\kappa=0\).

After trivializing the pointed first-order deformation, the isomonodromic connection is the constant one. The local filtration tangent sections then glue. The same argument puts their global tangent in

\[
H^0\!\left(C,\ker[\theta,-]|_{\mathfrak g_1}\right)
=H^0(C,T_C(-\Sigma))
=H^0(\mathbf P^1,\mathcal O(-12))=0.
\]

This proves the asserted zero tangent space. Multiple zeros of \(\beta\) cause no problem; only its lack of common zeros with \(\alpha\) enters (10).

## Polarized Hodge locus

To pass from filtered deformations to the Hodge realization locus, use [Esnault–Kerz, *A non-abelian version of Deligne's Fixed Part Theorem*, Appendix A, Proposition A.2, pp. 19–20](https://page.mi.fu-berlin.de/esnault/preprints/helene/152_non_ab_Hodge.pdf). This appendix treats a good holomorphic family: a projective holomorphic submersion together with a relative normal-crossing boundary. Its base may be an arbitrary complex manifold. Our universal family over a sufficiently small contractible chart in the space of marked fourteen-pointed rational curves has precisely this form, with the punctures given by disjoint sections.

Fix an irreducible integral local system \(\rho\) which at the initial point has the displayed real polarized VHS, and extend it over this local family by the marking. This is an integral local system on the total open family. Its local boundary monodromies are the same unipotent matrices throughout. The polarization also extends as a flat pairing, and the total family has a nilpotent-residue Deligne extension.

Esnault–Kerz construct a relative analytic flag space \(G\) for Griffiths-transverse filtrations on this Deligne extension. Fixing the ranks and degrees of their graded pieces gives a piece projective over the base. Their subset \(G^0\) of filtrations polarized by the fixed flat Hermitian pairing is a finite union of connected components of \(G\). This is the actual logarithmic boundary input: openness uses the nilpotent-orbit criterion of Kato–Usui, and closedness uses continuity of tame harmonic metrics due to Mochizuki, as explained in Claims A.3–A.4 and Proposition A.5 of that appendix.

Impose in addition the closed flag condition of self-duality for the fixed symplectic form. Every real polarized weight-three realization under consideration satisfies it. Near the initial flag the universal filtration is a filtration by subbundles, and its infinitesimal deformations are exactly of the kind treated above. Therefore the Zariski tangent space of this symplectic polarized flag space at the initial point is zero. A finite-dimensional complex analytic local ring with zero tangent space is the residue field by Nakayama's lemma, so the flag point is isolated and reduced.

Finally, the normalized Hodge filtration on an irreducible local system is unique, by [Esnault–Kerz, Theorem 5.1(ii), p. 13](https://page.mi.fu-berlin.de/esnault/preprints/helene/152_non_ab_Hodge.pdf). Thus no other normalized polarized flag lies above the initial base point. Properness of the relevant polarized flag space now excludes a sequence of other realization points approaching it: such a sequence would have a subsequence of flags converging to that unique isolated flag. There are only five possible degree patterns in this problem, so the same properness argument applies to their finite union. This proves local isolation of the fixed-\(\rho\) polarized Hodge locus, including for a prescribed \(\rho_n\).

This argument uses the existing analytic flag space rather than assuming a tame analogue of the antiholomorphic Higgs-section formula. It closes the local comparison needed for this integral polarized Hodge locus. It makes no assertion that every holomorphic family of arbitrary tame Higgs bundles has a holomorphic de Rham filtration.

## Global limitation

Finally, even rigidity of every relevant local germ would not bound the number of isolated integral representations, exclude accumulation as the marked curve degenerates, or construct a Calabi–Yau family. The global boundary problem in [period-unipotent-neck.md](period-unipotent-neck.md) remains separate.
