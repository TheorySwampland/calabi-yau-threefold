# Dual-ideal selection on a singular target

Date: 2026-10-25. Status: a complete proposed argument giving a positive actual-sheaf correction for every isolated hypersurface singularity, and an extension at embedding-dimension-five complete-intersection points. The new deduction awaits independent review. It does not establish unrestricted deformation finiteness.

Continuation: [reflexive-duality selection](general-reflexive-duality-selection.md) gives an Euler-sign-independent criterion through local Ext defects, with no complete-intersection or embedding-dimension condition on its cohomology theorem. The [local symmetric-defect calculation](general-local-symmetric-defect-selection.md) verifies sufficient growth for suitable surface cones, including the degree-four embedding-dimension-five cone, and computes the curve correction together with an actual elliptic zero example. The historical sign restrictions below concern the present dual-ideal construction.

## Result

Let \(Y\) be a singular normal projective Gorenstein Calabi–Yau threefold with isolated locally complete intersection singularities and a smooth strict projective crepant resolution
\[
f:X\longrightarrow Y.
\]
Exceptional divisors are allowed. Write
\[
c_Y(L)=c_2(X)f^*L,
\qquad \eta_Y=\int_Yc_3^{\mathrm{vir}}(Y).
\tag{DI1}
\]
Let \(\beta\) be nef of numerical dimension two, with \(c_Y(\beta)=0\), and let \(W\) be its minimal rational linear envelope. Assume that \(\beta|_S\) is ample for a general sufficiently ample Cartier surface \(S\).

**Theorem.** Rational nef Chern-zero classes span \(W\) in either of the following cases:

* Every singular point is a hypersurface singularity, with no restriction on \(\eta_Y\).
* Every singular point has embedding dimension at most five, and \(\eta_Y\le0\).

All selected classes retain every original \(\beta\)-null curve equation and the constraints of any preceding smooth null-flop history. If \(\beta^2W=0\), the accepted numerical-semiampleness input gives a fibration through the established transport argument.

At zero virtual Euler number, nonemptiness of the singular set is essential to the positive correction used here. No smoothing, projective nodalization, normalization calculation, or auxiliary log-canonicity hypothesis is imposed. In particular, the first case includes the isolated \(cA_2\) targets excluded by the [half-conductor mechanism](general-triple-conductor-obstruction.md).

The construction uses the dual of the ideal of a reduced codimension-one exceptional fiber on the auxiliary space. This is an actual torsion-free sheaf. The fixed Grauert–Riemenschneider adjoint ideal supplies vanishing, while relative Serre vanishing transfers that vanishing to the sheaf whose exact Euler characteristic is used.

**Curve extension.** Allow \(\operatorname{Sing}Y\) to have dimension at most one in the same setup. If every singularity has embedding dimension at most five, \(\eta_Y=0\), and at least one point has embedding dimension exactly five, the same conclusion holds. That point may lie on a singular curve. The negative-Euler case with singular curves was already covered by adjoint selection.

## Vanishing transfer

Use an auxiliary space \(\pi:V\to Y\) from the [adjoint selection theorem](general-adjoint-singular-selection.md): it is an integral projective Gorenstein fivefold, smooth over \(Y_{\mathrm{reg}}\), with a relatively ample line bundle \(\mathcal O_V(\theta)\) and
\[
\omega_V\simeq\mathcal O_V(-3\theta).
\]
Let \(\mathcal J\subset\mathcal O_V\) be the fixed Grauert–Riemenschneider adjoint ideal constructed there, and set \(\mathcal C=\mathcal O_V/\mathcal J\). Its support maps into \(\operatorname{Sing}Y\).

Relative Serre vanishing gives a fixed integer \(m_0\) such that
\[
R^q\pi_*\mathcal C(m\theta)=0
\qquad(q>0,\ m\ge m_0).
\tag{DI2}
\]
This is [Stacks Project, Lemma 30.16.2](https://stacks.math.columbia.edu/tag/0B5S). Projection formula makes the same threshold work after tensoring by \(\pi^*L\), for every line bundle \(L\) on \(Y\). Since \(\pi_*\mathcal C(m\theta)\) is supported at finitely many points, Leray gives
\[
H^q(V,\mathcal C(m\theta)\otimes\pi^*L)=0
\qquad(q>0,\ m\ge m_0),
\tag{DI3}
\]
uniformly in \(L\). Infinitesimal thickening of the support does not affect this argument.

The adjoint proof already establishes that for
\[
L_j=t_j\beta+\delta_j,
\qquad t_j\to\infty,
\qquad \delta_j\text{ bounded},
\qquad m_j\to\infty,
\qquad m_j=o(t_j),
\tag{DI4}
\]
one has
\[
H^q(V,\mathcal J(m_j\theta)\otimes\pi^*L_j)=0
\qquad(q\ge2,\ j\gg0).
\tag{DI5}
\]
It follows from (DI3) and the adjoint-ideal exact sequence that
\[
\boxed{
H^q(V,\mathcal O_V(m_j\theta)\otimes\pi^*L_j)=0
\qquad(q\ge2,\ j\gg0).
}
\tag{DI6}
\]
Thus the exact Euler characteristic of the unmodified auxiliary structure sheaf may be retained.

There is a useful broader form of this transfer. If the image of \(\operatorname{Supp}\mathcal C\) has dimension at most one, (DI2) instead gives vanishing of the groups in (DI3) for \(q\ge2\). That still suffices for the implication (DI5) to (DI6): in the long exact sequence, both groups adjoining \(H^q(\mathcal O_V(m\theta)\otimes\pi^*L)\) vanish for \(q\ge2\). One should not claim a cohomology isomorphism in degree two in the curve case. The positive Euler correction below is asserted only for fibers over points.

## A positive codimension-one fiber

Let \(B=\coprod_p B_p\subset V\) be a reduced disjoint union of Cohen–Macaulay four-dimensional fibers over finitely many points of \(Y\). Put
\[
\mathcal I=\mathcal I_{B/V},
\qquad \mathcal M=\mathcal Hom_V(\mathcal I,\mathcal O_V).
\tag{DI7}
\]
The ideal \(\mathcal I\) is maximal Cohen–Macaulay by the depth lemma, and Gorenstein duality gives the same property for \(\mathcal M\). In particular, \(\mathcal M\) is an actual rank-one torsion-free sheaf; it is viewed inside the rational-function sheaf using its agreement with \(\mathcal O_V\) away from \(B\).

Dualize \(0\to\mathcal I\to\mathcal O_V\to\mathcal O_B\to0\). Codimension-one duality for the Cohen–Macaulay closed immersion gives
\[
\mathcal Ext_V^1(i_*\mathcal O_B,\mathcal O_V)
=i_*(\omega_B\otimes\omega_V^{-1}|_B).
\]
This is the canonical-module description from duality for [Cohen–Macaulay rings](https://stacks.math.columbia.edu/tag/0DW4), applied to a quotient of codimension one in a Gorenstein ring. Consequently,
\[
\boxed{
0\longrightarrow\mathcal O_V
\longrightarrow\mathcal M
\longrightarrow\bigoplus_p i_{p*}\omega_{B_p}(3\theta)
\longrightarrow0.
}
\tag{DI8}
\]
The sign in this extension is positive. It comes from an actual quotient of torsion-free sheaves on \(V\), rather than a virtual difference of representations.

Since \(\theta|_{B_p}\) is ample, positive cohomology of \(\omega_{B_p}((m+3)\theta)\) vanishes for all sufficiently large \(m\). Equations (DI6) and (DI8) therefore give
\[
H^q(V,\mathcal M(m_j\theta)\otimes\pi^*L_j)=0
\qquad(q\ge2,\ j\gg0)
\tag{DI9}
\]
in the same asymptotic range.

If \(R^{>0}\pi_*\mathcal O_V(m\theta)=0\), the corresponding vanishing for the fiber quotient in (DI8) gives \(R^{>0}\pi_*\mathcal M(m\theta)=0\) as well. Writing
\[
F_m=\pi_*\mathcal O_V(m\theta),
\qquad E_m=\pi_*\mathcal M(m\theta),
\]
one obtains the actual positive elementary modification
\[
0\to F_m\to E_m\to
\bigoplus_p H^0(B_p,\omega_{B_p}((m+3)\theta))\otimes k_p\to0.
\tag{DI10}
\]
The sheaf \(E_m\) is torsion-free on \(Y\): a nonzero base function remains nonzero on the dominating integral space \(V\), and multiplication by it is injective on \(\mathcal M\). Hence restriction to \(Y_{\mathrm{reg}}\) is injective. This observation will preserve the tensor-section obstruction even though (DI10) has a point quotient.

## Isolated hypersurface

Suppose every singular point is a hypersurface singularity. Set
\[
V_+=\operatorname{Gr}_Y(\Omega_Y^1,2),
\qquad \theta=\det Q,
\qquad B_p=\operatorname{Gr}(2,4).
\tag{DI11}
\]
The dimension and Koszul argument in the [rank-two quotient construction](general-adjoint-singular-selection.md#the-rank-two-quotient-space) makes \(V_+\) an integral Gorenstein fivefold with \(\omega_{V_+}=\mathcal O(-3\theta)\). Every singular-point fiber \(B_p\) has dimension four, so (DI8) applies to their union. Since \(\omega_{B_p}=\mathcal O(-4\theta)\), its quotient is \(\mathcal O_{B_p}(-\theta)\).

For \(m\ge1\), the relative Grassmannian Koszul terms are acyclic in positive degree. Locally, the cotangent presentation has ranks one and four, and the three terms on the ambient Grassmannian are
\[
\det Q^{m-1},\qquad Q^*\otimes\det Q^m
\simeq Q\otimes\det Q^{m-1},\qquad \det Q^m,
\]
with the appropriate conormal factors from the base. Their positive relative cohomology vanishes. Thus both the unmodified sheaf and the dual-ideal sheaf have vanishing higher direct images in this range. The unmodified direct image \(F_m^+\) has the perfect Schur class \(\mathbb S_{(m,m)}[\Omega_Y^{\mathrm{vir}}]\).

Let \(n_4=\#\operatorname{Sing}Y\). Applying (DI10) and the Grassmannian dimension formula gives
\[
\chi(E_m^+\otimes L)-\chi(F_m^+\otimes L)
=n_4\frac{m(m+1)^2(m+2)}{12}.
\tag{DI12}
\]
This formula is independent of the local Milnor number, conductor multiplicity, or analytic singularity type. On \(Y_{\mathrm{reg}}\),
\[
E_m^+|_{Y_{\mathrm{reg}}}
=\operatorname{Sym}^mT_{Y_{\mathrm{reg}}}.
\]
Put
\[
r_m=\binom{m+2}{2},
\qquad B_m=\frac{m(m+3)(2m+3)}{120}.
\]
The exact virtual Riemann–Roch formula from the adjoint construction and (DI12) yield, for \(L\in W\),
\[
\boxed{
\frac{\chi(Y,E_m^+\otimes L)}{r_m}
=\frac{L^3}{6}+B_m\eta_Y+\frac{n_4m(m+1)}6.
}
\tag{DI13}
\]
The positive singular correction previously obtained by nodal normalization is therefore realized by a different actual sheaf for every isolated hypersurface singularity.

For \(\eta_Y<0\), use the unmodified cotangent direct image
\[
F_m^-=\operatorname{Sym}^m\Omega_Y^1.
\]
The vanishing-transfer lemma applies to its projectivized cotangent auxiliary space and gives the required higher-cohomology vanishing directly. Its exact normalized Euler characteristic is
\[
\frac{\chi(Y,F_m^-\otimes L)}{r_m}
=\frac{L^3}{6}-B_m\eta_Y.
\tag{DI14}
\]
There is no adjoint-error term in either (DI13) or (DI14).

## Embedding dimension five

Now allow isolated complete-intersection points of embedding dimension five as well as isolated hypersurface points. Let \(n_5\) be the number of points of embedding dimension exactly five. The integral Gorenstein fivefold
\[
V_-=\mathbf P_Y(\Omega_Y^1)
\]
has \(\omega_{V_-}=\mathcal O(-3\theta)\), as proved in the [cotangent construction](general-adjoint-singular-selection.md#the-cotangent-space). Over an embedding-dimension-five point, the reduced fiber is \(B_p=\mathbf P^4\), a divisor in \(V_-\). Choose for \(B\) only the union of these four-dimensional fibers. The fibers \(\mathbf P^3\) at hypersurface points need not be included in this ideal.

Since \(\omega_{\mathbf P^4}=\mathcal O(-5)\), the quotient in (DI8) is \(\mathcal O_{\mathbf P^4}(-2)\). The cotangent Koszul resolution gives \(R^{>0}\pi_*\mathcal O_{V_-}(m\theta)=0\) for \(m\ge0\), and for \(m\ge2\) the dual-ideal modification therefore has point correction
\[
n_5h^0(\mathbf P^4,\mathcal O(m-2))
=n_5\binom{m+2}{4}.
\tag{DI15}
\]
The resulting actual torsion-free sheaf \(E_m^-\) restricts to \(\operatorname{Sym}^m\Omega_{Y_{\mathrm{reg}}}^1\), has the vanishing (DI9), and satisfies
\[
\boxed{
\frac{\chi(Y,E_m^-\otimes L)}{r_m}
=\frac{L^3}{6}-B_m\eta_Y+\frac{n_5m(m-1)}{12}.
}
\tag{DI16}
\]
If \(\eta_Y<0\), (DI14) already suffices in this embedding-dimension range. If \(\eta_Y=0\) and \(n_5>0\), use (DI16). If \(\eta_Y=0\) and \(n_5=0\), every singular point is a hypersurface point, so (DI13) applies. This proves the asserted coverage of every singular isolated complete-intersection target of embedding dimension at most five with \(\eta_Y\le0\).

For the curve extension, the same cotangent construction remains an integral Gorenstein fivefold: the generic singular-curve point is transversely Du Val and has embedding dimension four, so its bad inverse image has dimension four; the finitely many embedding-dimension-five fibers also have dimension four. At an embedding-dimension-five point \(p\), including one lying on a singular curve, the scheme-theoretic fiber is still the reduced \(\mathbf P^4\). As a closed subscheme of the fivefold it is Cohen–Macaulay of codimension one. Applying (DI8) to one or more of these fibers therefore gives exactly the point quotient \(\mathcal O_{\mathbf P^4}(-2)\), without a new curve-supported quotient.

The fixed adjoint quotient now maps into curves and points. The broader form of (DI2)–(DI6) still transfers higher-cohomology vanishing in degrees at least two to the unmodified cotangent space. The point quotient transfers it further to \(E_m^-\). Formula (DI16) remains exact, because it uses the perfect cotangent class and only the chosen point modification; no adjoint Euler error is inserted. Thus \(\eta_Y=0\) and \(n_5>0\) again give the positive quadratic correction needed in the selection argument below.

## Section obstruction

Each sheaf used above is torsion-free and restricts to an actual symmetric tangent or cotangent sheaf on \(Y_{\mathrm{reg}}\). Therefore a nonzero section after twisting by \(L\) gives a nonzero tensor on that open set. Pull it to the smooth crepant source and clear its divisorial poles with an effective exceptional divisor \(E\). The established Campana–Păun tensor-determinant argument gives pseudoeffectivity of \(f^*L+E\).

The [descent argument without smallness](general-adjoint-singular-selection.md#section-obstruction-without-smallness) then gives pseudoeffectivity of \(L\) itself. It uses normality and \(f_*\mathcal O_X(kE)=\mathcal O_Y\), so it imposes neither smallness of \(f\) nor \(\mathbf Q\)-factoriality of \(Y\). Consequently,
\[
L\text{ not pseudoeffective}
\quad\Longrightarrow\quad
H^0(Y,E_m^\pm\otimes L)=0,
\tag{DI17}
\]
and the same implication holds for \(F_m^-\). This verifies the section obstruction for the actual positive modification, rather than merely for its Euler class.

## Rational selection

Let \(W_0\) be the rational span of the rational pseudoeffective classes in \(W\). Suppose \(W_0\ne W\). Minimality of \(W\) gives \(\beta\notin W_0\). The virtual second-Chern functional agrees with \(c_Y\) by the existing line-bundle Riemann–Roch argument, so it vanishes on all of \(W\).

For nonzero \(\eta_Y\), choose bounded-error lattice approximants \(L_j=t_j\beta+O(1)\) in \(W\), with \(t_j\to\infty\). They lie outside \(W_0\) for large \(j\), and hence are not pseudoeffective. Take \(m_j=\lfloor t_j^{3/4}\rfloor\). For positive \(\eta_Y\) in the hypersurface case, (DI13) has a positive term of order \(m_j^3\); for negative \(\eta_Y\), use (DI14). Since \(\beta^3=0\), the cubic approximation error is \(O(t_j^2)\), while \(m_j^3\) has order \(t_j^{9/4}\). The exact Euler characteristic is positive for large \(j\).

For \(\eta_Y=0\), simultaneous lattice approximation instead gives
\[
L_j=t_j\beta+\delta_j,
\qquad t_j\to\infty,
\qquad \epsilon_j:=\|\delta_j\|\to0.
\tag{DI18}
\]
These classes again lie outside \(W_0\). Set
\[
m_j=\left\lfloor\max\{t_j^{3/4},\ t_j\epsilon_j^{1/4}\}\right\rfloor.
\tag{DI19}
\]
Then \(m_j\to\infty\) and \(m_j/t_j\to0\), so all fixed relative-Serre thresholds and the adjoint vanishing range are satisfied. Moreover,
\[
L_j^3=O(t_j^2\epsilon_j)=o(m_j^2).
\tag{DI20}
\]
Indeed, when \(\epsilon_j>0\), the second term in (DI19) makes the ratio bounded by a constant times \(\sqrt{\epsilon_j}\); when \(\epsilon_j=0\), the cubic is zero. The first term ensures that \(m_j\) still tends to infinity when the approximation error decays very rapidly.

Use (DI13) when there is a hypersurface-only singular set, and (DI16) when \(n_5>0\). Their positive quadratic corrections dominate (DI20). Thus the chosen actual sheaf \(\mathcal E_j\) satisfies
\[
\chi(Y,\mathcal E_j\otimes L_j)>0.
\]
But (DI6), (DI9), and (DI17) give \(H^{q\ge2}=0\) and \(H^0=0\), whence
\[
\chi(Y,\mathcal E_j\otimes L_j)=-h^1(Y,\mathcal E_j\otimes L_j)\le0.
\]
This contradiction proves that rational pseudoeffective classes span \(W\).

Pull the spanning classes to \(X\) and apply the established [small-fixed-part selection](general-rank-two-null-selection.md#small-fixed-part-for-a-pseudoeffective-integral-class). It produces a rational nef span inside \(f^*W\), hence a rational nef span on \(Y\). Every null-curve equation is rational and vanishes on \(\beta\), so it vanishes on \(W\). The [retained-constraint transport](general-orbifold-euler-selection.md#smooth-selection-and-retained-null-constraint) gives the remaining assertions, including the fibration conclusion under tangency and the accepted numerical-semiampleness input.

## Boundary

This theorem removes the virtual-Euler-zero gap for every nonempty isolated hypersurface target in the stated ample-section setup, including cuspidal examples whose small contractions do not deform globally to nodes. It also covers zero virtual Euler number when an embedding-dimension-five point occurs, including on a singular curve, provided the whole target satisfies the embedding-dimension-five bound.

Positive virtual Euler number with an embedding-dimension-five point remains outside the stated theorem: the cotangent correction does not reverse its cubic leading sign, while the rank-two quotient Grassmannian then acquires an oversized vertical fiber. Higher embedding dimension and non-complete-intersection targets likewise require a different auxiliary geometry. At zero virtual Euler number, a target with singular curves and no embedding-dimension-five point is not covered by the point modification; positivity of a curve-supported dual-ideal Euler correction has not been proved here.

The ample-section condition, actual nef attainment, a universal movable-volume bound, and finiteness of ordinary smooth models in a fixed birational class are not supplied by this argument.
