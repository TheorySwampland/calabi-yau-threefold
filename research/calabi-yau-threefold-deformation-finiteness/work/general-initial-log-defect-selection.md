# Choosing the logarithmic invariant to remove the initial defect

Date: 2026-10-27. Status: a family of logarithmic Chern functionals with nonnegative cost across arbitrary directed smooth flops, strict cost when a step leaves the fixed support, and an automatic initial sign for the full \(A_1/V_4\) conic-resolution class, including self-incidences and arbitrary base genus. In the rational-base case a rank-five choice gives a quantitative positive lower bound. The established finite-history and common-endpoint results apply to rational effective initial classes. These deductions await independent mathematical review. Arbitrary canonical moving-part positivity, rational selection from an irrational null face, and deformation finiteness remain unresolved.

## Result

Let \(X\) be a smooth projective Calabi–Yau threefold and let \(E\) be a reduced divisor. Retain the intrinsic logarithmic reflexive sheaf and residue cycle

\[
\mathcal F_E=
\left(\Omega_X^1+\mathcal O_X\,df/f\right)^{**},
\qquad
c_1(\mathcal F_E)=E,
\qquad
\operatorname{ch}_2(\mathcal F_E)
=-c_2(X)-\frac12E^2+[Z_E].
\tag{ID1}
\]

For \(1/2\le\alpha\le2/3\), set

\[
\Psi_{\alpha,E}
=c_2(X)+\alpha E^2-[Z_E].
\tag{ID2}
\]

The previous logarithmic discriminant is \(\Psi_{2/3,E}=\Theta_E\). The other endpoint is particularly useful:

\[
\boxed{\Psi_{1/2,E}=-\operatorname{ch}_2(\mathcal F_E).}
\tag{ID3}
\]

Use a rational exact shared decomposition

\[
L=P_0+N_0,\qquad N_0=N_\sigma(L)\ge0,
\qquad E_0=\operatorname{Supp}N_0,
\qquad L|_{E_0}\equiv0.
\tag{ID4}
\]

Assume a finite \(P_0\)-directed history of smooth projective flops reaches a nef positive part, and use the common endpoint from the [shared exceptional construction](general-shared-exceptional-selection.md). Nonordinary steps and reducible exceptional loci are allowed. The support can become singular, nonnormal, or nonreduced along an exceptional normal cone; only its reduced strict transform is used.

**Invariant selection theorem.** For every \(\alpha\in[1/2,2/3]\),

\[
\boxed{
c_2(X)L
=N_0\Psi_{\alpha,E_0}
+\Psi_{\alpha,E_{Z'}}g^*\beta
+\sum_j K_{\alpha,j},
\qquad
\Psi_{\alpha,E_{Z'}}g^*\beta\ge0,\quad
K_{\alpha,j}\ge0.
}
\tag{ID5}
\]

Here \(K_{\alpha,j}=\Psi_{\alpha,E_j}P_j-\Psi_{\alpha,E_{j+1}}P_{j+1}\) is the full cost of the step. If \(\alpha<2/3\), any step with even one contracted curve outside the current support has strictly positive cost. Consequently

\[
\boxed{
N_0\Psi_{\alpha,E_0}\ge0,\quad \alpha<2/3
\ \Longrightarrow\
c_2(X)L\ge0,\qquad
c_2(X)L=0\Longrightarrow N_0=0,\ L=P_0\text{ nef}.
}
\tag{ID6}
\]

No normal-crossings condition is needed along the history in (ID6).

**Conic-support consequence.** Suppose the initial reduced support is any subcollection of the exceptional primes on the canonical Hilbert resolution of a projective quotient threefold whose singularities are transverse \(A_1\) curves and \(V_4\) enhancements. Let \(C_i\) be the normalized singular curve underlying the exceptional prime \(E_i\), and let \(d_i\) be its number of enhancement branches, with self-incidences counted separately. Write \(N_0=\sum_i n_iE_i\). Then

\[
\boxed{
N_0\Psi_{1/2,E_0}\ge\frac12\sum_i n_i d_i\ge0.
}
\tag{ID7}
\]

Thus (ID6) applies automatically, without a weighted logarithmic-defect hypothesis, a valence bound, an index-cancellation hypothesis, or a rationality assumption on the \(C_i\). If all \(C_i\) are rational, the rank-five invariant gives the stronger numerical estimate

\[
\boxed{
c_2(X)L\ge
N_0\Psi_{3/5,E_0}
\ge\frac45\sum_i n_i.
}
\tag{ID8}
\]

This lower bound is strict for every nonzero exact negative part. For a rational \(\mathbb Q\)-effective \(L\), the [existing finite-history argument](general-canonical-compensation-selection.md#obtaining-the-finite-history-for-an-effective-rational-class) gives rationality of the exact negative part and a finite directed smooth-flop history for its positive part. Thus an ordinary-history premise is not required in this rational effective setting.

## Adding trivial summands

For an integer \(r\ge3\), put

\[
\mathcal H_{r,E}
=\mathcal F_E\oplus\mathcal O_X^{\oplus(r-3)}.
\]

Its normalized discriminant is

\[
\frac1{2r}\Delta(\mathcal H_{r,E})
=\frac1{2r}E^2-\operatorname{ch}_2(\mathcal F_E)
=\Psi_{\alpha_r,E},
\qquad
\alpha_r=\frac{r+1}{2r}.
\tag{ID9}
\]

The choices \(r=3\) and \(r=5\) give \(\alpha_3=2/3\) and \(\alpha_5=3/5\), respectively. Letting \(r\to\infty\) gives (ID3). Equivalently, the entire interval of functionals is obtained by affine interpolation between the rank-three invariant and its limit. No infinite-rank sheaf is introduced.

The gain is not a new choice of reduced boundary. All these sheaves retain the same intrinsic residue cycle; only the coefficient of \(E^2\) changes.

## Transport across an arbitrary smooth flop

The [general reflexive compensation theorem](general-reflexive-flop-compensation.md) proves, for corresponding rank-\(r\) reflexive sheaves and every directed smooth flop,

\[
\mathfrak d_r(\mathcal F)P-\mathfrak d_r(\mathcal F^+)P^+\ge0,
\qquad
-\operatorname{ch}_2(\mathcal F)P
+\operatorname{ch}_2(\mathcal F^+)P^+\ge0.
\tag{ID9a}
\]

Its proof takes a smooth target surface, resolves its graph on the old side by point blow-ups, and keeps the isolated nonfree defects and the curve torsion of the pulled-back reflexive sheaf. It therefore does not assume that the old strict surface is smooth or normal.

Applied to \(\mathcal F_E\), the two signs in (ID9a) give nonnegative costs for \(\alpha=2/3\) and \(\alpha=1/2\). Affine interpolation gives

\[
K_\alpha=(4-6\alpha)K_{1/2}+(6\alpha-3)K_{2/3}\ge0
\qquad\left(\frac12\le\alpha\le\frac23\right).
\tag{ID9b}
\]

The same general theorem proves that \(K_{1/2}=0\) forces every old contracted curve to lie in \(E\). Briefly, the determinant difference \(\Lambda\) on its graph surface is exceptional, and the second-character charge is the normalized charge minus \(\Lambda^2/(2r)\). Vanishing forces both charges and the negative-definite determinant square to vanish. The pulled-back logarithmic sheaf is then trivial on every exceptional \(\mathbb P^1\). A contracted curve outside \(E\) would have \(E\)-degree zero, so it would miss \(E\); the resulting nonconstant map from that \(\mathbb P^1\) to \(X\) would give a nonzero map from a trivial bundle to \(\mathcal O_{\mathbb P^1}(-2)\), which is impossible.

The coefficient of \(K_{1/2}\) in (ID9b) is positive whenever \(\alpha<2/3\). Hence

\[
\boxed{
\alpha<\frac23,\quad K_\alpha=0
\ \Longrightarrow\
\text{every old contracted curve lies in }E.
}
\tag{ID9c}
\]

This is the strictness needed in the complete history. It applies to nonordinary flops and reducible fibers as well as ordinary steps.

## The local ordinary cost

For one ordinary flop use the notation of the [reflexive surface-charge theorem](general-reflexive-flop-discriminant.md):

\[
k=EC=b-a,\qquad
Z_E=z_-[C]+Z_{\mathrm{rem}},\qquad
Z_{E^+}=z_+[C^+]+Z_{\mathrm{rem}}^{\mathrm{str}},
\qquad
m=Q\widetilde Z_{\mathrm{rem}}.
\]

Its rank-three conclusion is

\[
\kappa_{2/3}
=2-\frac23k^2+z_-+z_+-m\ge0.
\tag{ID10}
\]

The same exact Chern transport computation for (ID2) gives

\[
\boxed{
\kappa_\alpha
=2-\alpha k^2+z_-+z_+-m
=\kappa_{2/3}+\left(\frac23-\alpha\right)k^2\ge0,
}
\tag{ID11}
\]

\[
\Psi_{\alpha,E}P-\Psi_{\alpha,E^+}P^+
=\delta\kappa_\alpha.
\tag{ID12}
\]

Thus all higher normal terms, nonreduced exceptional normal cones, and noncentral residue contact remain included. For the finite ranks in (ID9), this is also an immediate application of the general-rank surface lemma to \(\mathcal H_{r,E}\).

There is a useful linear lower bound for the limiting choice:

\[
\boxed{\kappa_{1/2}\ge\frac{|EC|}{2}.}
\tag{ID12a}
\]

Indeed, choose an integer \(r\ge3\) with \(r>|k|\). The general-rank surface lemma gives \(\kappa_{\alpha_r}\ge d(r-d)/(2r)\), where \(0\le d<r\) and \(d\equiv-k\pmod r\). This right side is \(|k|/2-k^2/(2r)\), while \(\kappa_{\alpha_r}=\kappa_{1/2}-k^2/(2r)\). Cancelling the quadratic terms proves (ID12a), without passing to an infinite-rank object.

Suppose \(C\not\subset E\). Effectiveness gives \(k=EC\ge0\). If \(k>0\) and \(\alpha<2/3\), the last term of (ID11) is strictly positive. If \(k=0\), the effective Cartier divisor \(E\) is disjoint from the complete curve \(C\). There is then no local boundary or residue contribution on either side, and \(\kappa_\alpha=2\). Therefore

\[
\boxed{
\alpha<\frac23,\quad \kappa_\alpha=0
\ \Longrightarrow\
C\subset E,\quad EC=0.
}
\tag{ID13}
\]

The known noncontaining zero steps for \(\Theta_E\) have \(EC>0\), so they acquire positive cost for every invariant in the strict subinterval. Zero contained steps can remain.

## Positivity at the same endpoint

The [common endpoint](general-shared-exceptional-selection.md#a-smooth-crepant-model-over-the-same-base) gives \(g:Z'\to T\) and \(P_{Z'}=g^*\beta\), where \(\beta\) is nef and the full reduced exceptional divisor is the transformed \(E\). The additional flops used to reach this endpoint are \(P\)-trivial. Pairing with \(P\) makes their Chern, square, and residue corrections vanish, so they need not be ordinary.

At a singular curve \(B\subset T\), let \(r_B\) be the number of vertices of the generic transverse ADE resolution and \(G_B\subset\mathrm{SL}_2\) its group. The three contributions are

\[
c_2(Z')g^*\beta
=\widehat c_2(T)\beta
+\sum_B\left(r_B+1-\frac1{|G_B|}\right)\beta B,
\]

\[
E^2g^*\beta=-2\sum_B\beta B,
\qquad
Z_Eg^*\beta=\sum_B(r_B-1)\beta B.
\tag{ID14}
\]

The reduced ADE tree has square \(-2\), and its residue cycle has one copy of each of its \(r_B-1\) edges. These are exactly the generic-cycle computations in the [shared logarithmic endpoint](general-log-discriminant-compensation.md#positivity-at-the-common-endpoint); isolated points contribute no curve pairing.

Consequently

\[
\boxed{
\Psi_{\alpha,E}g^*\beta
=\widehat c_2(T)\beta
+\sum_B\left(2-2\alpha-\frac1{|G_B|}\right)\beta B\ge0.
}
\tag{ID15}
\]

Nef orbifold Chern positivity gives the first sign. Since \(|G_B|\ge2\), every displayed coefficient is positive throughout \([1/2,2/3]\). In particular it is \(1-1/|G_B|\) for \(\alpha=1/2\), and \(4/5-1/|G_B|\) for the rank-five choice.

Numerical triviality in (ID4) implies \(L E_0^2=LZ_{E_0}=0\). Thus \(c_2(X)L=\Psi_{\alpha,E_0}L\). Split \(L=P_0+N_0\), telescope the full step costs in (ID9b), and use (ID15). This proves (ID5).

If the first term in (ID5) is nonnegative and the left side is zero, every directed cost vanishes. Equation (ID9c) makes every contracted curve contained in the transformed fixed support. The [exact contained-history obstruction](general-toroidal-zero-history.md#proof-of-the-contained-history-obstruction) then gives \(N_0=0\) and nefness of the original \(L\), proving (ID6). The obstruction uses the actual \(\sigma\)-negative part, preservation of its coefficients under small modifications, and transport of \(L|_E\equiv0\). It does not require smooth or normal support components.

## The conic calculation on the normalization

The [global conic-resolution result](general-conic-resolution-boundary.md) supplies a projective smooth crepant Hilbert resolution for an \(A_1/V_4\) quotient target. Its reduced exceptional divisor has normal crossings, possibly with self-intersections of a global prime. Let

\[
\nu_i:S_i\longrightarrow E_i
\]

be the normalization of a prime in the chosen support. The surface \(S_i\) is a smooth conic bundle over the normalized singular curve \(C_i\). Let \(g_i=g(C_i)\). Each enhancement branch contributes one reduced two-component fiber; there are \(d_i\) of these, counting branches separately.

The selected-branch boundary \(D_i\) includes the conductor preimages when a global prime has self-incidences. At each of the \(d_i\) reducible fibers, it consists of zero, one, or both of the two components, according to which other global exceptional primes belong to the chosen support. When the support is a union of connected incidence components, all these fibers are included in full. The residue exact sequence is

\[
0\longrightarrow\Omega^1_{S_i}(\log D_i)
\longrightarrow\nu_i^*\mathcal F_E
\longrightarrow\mathcal O_{S_i}
\longrightarrow0.
\tag{ID16}
\]

This sequence is canonical on the normalization even when the same global prime supplies more than one local branch. Projection formula and (ID16) give

\[
\boxed{
\Psi_{\alpha,E}E_i
=e(S_i\setminus D_i)
-(1-\alpha)(K_{S_i}+D_i)^2.
}
\tag{ID17}
\]

First take the full selected-branch boundary \(D_i^{\mathrm{full}}\), consisting of all \(d_i\) reducible fibers. The conic-bundle invariants are

\[
e(S_i)=4(1-g_i)+d_i,\qquad
K_{S_i}^2=8(1-g_i)-d_i,
\qquad
D_i^{\mathrm{full}}\equiv d_i f,\qquad K_{S_i}f=-2.
\tag{ID18}
\]

Each reducible fiber has Euler number three. Therefore

\[
e(S_i\setminus D_i^{\mathrm{full}})=4(1-g_i)-2d_i,
\qquad
(K_{S_i}+D_i^{\mathrm{full}})^2=8(1-g_i)-5d_i.
\tag{ID19}
\]

Substitution in (ID17), with this full boundary, proves the affine formula

\[
\boxed{
\Psi_{\alpha,E^{\mathrm{full}}}E_i
=(8\alpha-4)(1-g_i)+(3-5\alpha)d_i.
}
\tag{ID20}
\]

For an arbitrary selected support, let \(k_i\) be the total number of individual fiber components included in \(D_i\), so \(0\le k_i\le2d_i\). The components have self-intersection \(-1\). Adding one to the boundary changes \(e(S_i\setminus D_i)-(1-\alpha)(K_{S_i}+D_i)^2\) by

\[
(1-3\alpha)+(2\alpha-1)j,
\qquad j\in\{0,1\},
\tag{ID20a}
\]

where \(j\) records whether its partner in the same reducible fiber is already present. For \(\alpha=1/2\) the change is always \(-1/2\). The empty-boundary value is \(3d_i/2\), giving the exact subset formula

\[
\boxed{
\Psi_{1/2,E}E_i=\frac{3d_i-k_i}{2}\ge\frac{d_i}{2}\ge0.
}
\tag{ID20b}
\]

For \(\alpha=3/5\), the change in (ID20a) is \(-4/5\) or \(-3/5\). Thus the full boundary minimizes the pairing, and

\[
\boxed{
\Psi_{3/5,E}E_i\ge\frac45(1-g_i).
}
\tag{ID20c}
\]

This proves (ID7)–(ID8) for the actual support \(\operatorname{Supp}N_0\), without enlarging it and without an incidence-closure premise. If the support is a union of connected components, the sharp equalities follow directly from (ID20).

For rational bases, write \(W=\sum_i n_i\) and \(D_w=\sum_i n_i d_i\). The change in (ID20a) is also nonpositive at \(\alpha=2/3\), so the full-boundary value is a lower bound at both ends of the interval. Applying (ID5) gives the sharper combined estimate

\[
c_2(X)L\ge
\max\left\{\frac{D_w}{2},\frac{4W-D_w}{3}\right\}
\ge\frac45W.
\tag{ID20d}
\]

The two affine bounds intersect at \(D_w=8W/5\). Thus the rank-five value in (ID8) is the optimal uniform lower bound supplied by this family when no further restriction on weighted valence is imposed.

For comparison, the full-boundary rank-three value is

\[
\Theta_{E^{\mathrm{full}}}E_i=\frac{4(1-g_i)-d_i}{3}.
\]

For rational bases it can be negative when \(d_i>4\), even though (ID7) and (ID8) are nonnegative. The initial weighted-sign problem in this entire conic class is removed by choosing a different Chern functional.

## The sharp formula for actual null support

Let \(f:X\to Y\) be the indicated Hilbert resolution and assume \(L\) is numerically trivial on every exceptional prime. Suppose \(P_0=L-N_0\) is in the closed movable cone. If an exceptional prime \(E_j\) is absent from \(N_0\) but meets its support, restriction to its normalization gives

\[
\nu_j^*P_0=-\nu_j^*N_0.
\tag{ID21}
\]

The right side is nonzero anti-effective. The left side is pseudoeffective: approximate a closed movable class by movable classes, choose effective representatives avoiding \(E_j\), and restrict them to its normalization. Intersecting with an ample class on that normalization contradicts (ID21). Hence the support of \(N_0\) is a union of connected incidence components. This argument permits nonnormal primes and repeats the actual-weight restriction from the [fixed-weight note](general-rational-inertia-weight-obstruction.md#consequence-for-an-actual-graph-weight).

In particular, take a rational effective movable class \(D\) on \(Y\) which annihilates every normalized singular curve. Then \(L=f^*D\) is numerically trivial on all exceptional primes, and \(N_\sigma(L)\) is supported there. Thus the exact equalities of the full-boundary formula apply. The preceding subset estimate already supplies the sign without this additional observation.

The rational effective finite-history theorem and the common-endpoint construction apply to this \(L\). Consequently (ID5)–(ID7) give

\[
\boxed{
c_Y(D)=c_2(X)f^*D\ge0,\qquad
c_Y(D)=0\Longrightarrow f^*D\text{ nef}\Longrightarrow D\text{ nef}.
}
\tag{ID22}
\]

Every pre-existing equation \(D\Gamma_\lambda=0\) remains an equation on the original target and is retained. No replacement of \(D\) by an unrelated nef class on another model is made.

## Boundary of the conclusion

The general invariant-selection argument uses reflexive compensation for arbitrary smooth flops, the exact fixed part, and the existing common endpoint. It applies to arbitrary reduced support under the stated initial sign. The automatic sign in (ID7) uses the full conic-resolution geometry; it is not a statement about arbitrary exceptional surfaces.

For example, a disjoint exceptional plane has \(\Theta_EE_i=0\) but \(\Psi_{1/2,E}E_i=-3/2\). Thus decreasing the square coefficient cannot establish a universal initial sign by itself. Different support geometries may require different invariants or a combination of estimates.

The result does not show that an arbitrary canonical residual target is an \(A_1/V_4\) quotient, does not produce a rational class inside a prescribed irrational null face, and does not establish unrestricted deformation finiteness. It removes the weighted-sign and noncontaining-zero-step obstructions for the stated conic class and arbitrary smooth histories, without a restriction on valence, base genus, or self-incidence.

Continuation (2026-10-27): the [full conic closed-cone theorem](general-conic-null-rational-selection.md) retains the initial image-curve error and proves real equality-to-nef on the entire constrained closed movable cone, with no effectivity or constrained-approximation premise. The [mixed invariant](general-mixed-initial-invariant.md) and [complete plane rigidity theorem](general-scalar-cotangent-rigidity.md) also give rational effective equality in the disjoint plane/rational-conic sector. Real mixed equality and rational-point existence remain separate.
