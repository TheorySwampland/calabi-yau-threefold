# The conifold obstruction at a minimum polarization

Date: 2026-10-28. Status: a metric obstruction with complete deductions from the cited analytic theorems, pending separate mathematical review. No new bounded high-volume sector, smaller integral selector, or fibration is produced. The existing [normalized-positivity note](normalized-positivity-hodge.md) is retained as input; its diameter counterexample is not re-audited.

The new point is independent of that diameter obstruction. An actual minimum polarization can coexist with bounded diameter, metric noncollapse, a fixed Chern curvature integral, a shrinking nonzero calibrated middle-dimensional cycle, and an unbounded scale-invariant curvature integral. Moreover, if the actual minimum lies on a nodal small-contraction wall, every ample approach to that wall has unbounded scale-invariant curvature integral, even when the nodal target has no global smoothing. Thus an analytic argument cannot discard the exceptional topology or charge each shrinking core a fixed amount of the available second-Chern energy.

## The relevant scale

For a smooth Ricci-flat Kähler metric with class \(\beta\), write

\[
E_p(g)=\int_X|\operatorname{Rm}(g)|^p\,d\operatorname{vol}_g.
\]

In real dimension six,

\[
E_p(s^2g)=s^{6-2p}E_p(g).
\tag{1}
\]

For the actual integral selector \(H\), put \(V=H^3\), \(c=c_2(X)H\), and \(\alpha=V^{-1/3}H\). The established Chern–Weil normalization is

\[
E_2(g_\alpha)=C_{\rm CW}\frac{c}{V^{1/3}}.
\tag{2}
\]

The residual estimate \(c+12j<32V^{3/4}-332\) therefore supplies only \(E_2=O(V^{5/12})\). Here \(E_3\), not \(E_2\), is unchanged by a metric homothety. No new example below is obtained by replacing the minimum \(H\) by \(nH\).

## A fixed minimum with a shrinking calibrated cycle

**Proposition.** There is a family of smooth strict projective Calabi–Yau threefolds \((X_t,H_t)\), with \(H_t\) the actual minimum positive integral movable-volume selector and with no fibred smooth flop model, whose Ricci-flat metrics in \(c_1(H_t)\) have all of the following properties as \(t\to0\):

\[
H_t^3=5,\qquad c_2(X_t)H_t=50,\qquad
\operatorname{Vol}(X_t)=5/6,\qquad
\operatorname{diam}(X_t)\le D;
\tag{3}
\]

\[
E_2(g_t)=50C_{\rm CW},\qquad E_3(g_t)\longrightarrow\infty;
\tag{4}
\]

and there is a special Lagrangian sphere \(L_t\subset X_t\), nonzero in \(H_3(X_t,\mathbb R)\), such that

\[
\operatorname{Vol}_{g_t}(L_t)\longrightarrow0.
\tag{5}
\]

The family is uniformly noncollapsed: after increasing \(D\) if necessary, Bishop–Gromov gives

\[
\operatorname{Vol}_{g_t}(B_r(x))\ge\frac56(r/D)^6
\quad(0<r\le D)
\tag{6}
\]

for every \(x\in X_t\).

**Construction and proof.** Take a transverse one-parameter smoothing of a quintic hypersurface with exactly one ordinary double point, polarized by \(H_t=\mathcal O_{X_t}(1)\). Lefschetz gives \(\operatorname{Pic}(X_t)=\mathbb ZH_t\), while adjunction and the hypersurface sequence give the strict Calabi–Yau conditions. Every positive integral movable class is \(mH_t\) with \(m\ge1\). There is no nontrivial projective flop or morphism onto a positive-dimensional smaller base, since every nonzero nef class is ample. The total Chern class formula \(c(TX_t)=(1+H_t)^5/(1+5H_t)\) gives \(c_2=10H_t^2\), hence (3) and the first equality of (4).

[Rong–Zhang, *Continuity of extremal transitions and flops for Calabi–Yau manifolds*, arXiv:1012.2940v2, Theorem 1.4](https://arxiv.org/pdf/1012.2940v2), gives the diameter bound and smooth convergence away from the node to the singular Ricci-flat metric. [Hein–Sun, *Calabi–Yau manifolds with isolated conical singularities*, arXiv:1607.02940v2, Theorem 1.4 and Corollary A.2](https://arxiv.org/pdf/1607.02940v2), gives polynomial conical asymptotics and a special Lagrangian vanishing sphere for this versal smoothing. The curvature calculation in the next section proves the second assertion of (4).

For completeness, the calibration also detects that the sphere is homologically nonzero. In local coordinates the family has equation

\[
z_1^2+z_2^2+z_3^2+z_4^2=t.
\]

A relative holomorphic volume form is a nowhere-zero holomorphic factor times the residue of \(dz_1\wedge\cdots\wedge dz_4/(\sum z_i^2-t)\). Substitution \(z=\sqrt t\,w\) shows that its period on the vanishing sphere is \(\kappa t+o(t)\), with \(\kappa\ne0\). Normalizing it as the Ricci-flat calibration multiplies it by a factor tending to a finite nonzero limit: this can be checked at one fixed regular point using smooth metric convergence there. Thus

\[
\operatorname{Vol}_{g_t}(L_t)
=\left|\int_{L_t}\Omega_t\right|\asymp |t|.
\tag{7}
\]

In particular \([L_t]\ne0\), whereas \(H_t|_{L_t}=0\), both because \(L_t\) is Lagrangian and because \(H^2(S^3,\mathbb Z)=0\). The integral polarization supplies no positive quantization of this calibrated volume. \(\square\)

This proposition is a test of the proposed metric implication, not a new high-volume sequence. Its Hodge numbers are constant, and \(V=5\) is outside the residual large-volume regime. It does not disprove a theorem using additional high-volume geometry, nor one that first selects a different point in every deformation class.

## The curvature carried by a conifold neck

Let \(g_C=dr^2+r^2h\) be the standard six-dimensional Ricci-flat conifold cone. Its link is \(S^2\times S^3\), so the cone is nonflat. There is a nonzero nonnegative function \(a\) on the link such that

\[
|\operatorname{Rm}(g_C)|(r,y)=r^{-2}a(y).
\]

Writing \(A_p=\int a(y)^p\,d\operatorname{vol}_h>0\), direct integration gives

\[
\int_{\varepsilon<r<R}|\operatorname{Rm}(g_C)|^2
\,d\operatorname{vol}_{g_C}
=\frac{A_2}{2}(R^2-\varepsilon^2),
\tag{8}
\]

\[
\int_{\varepsilon<r<R}|\operatorname{Rm}(g_C)|^3
\,d\operatorname{vol}_{g_C}
=A_3\log(R/\varepsilon).
\tag{9}
\]

The polynomial asymptotics include derivatives through order two. Consequently the same leading terms hold for the singular compact metric, with an integrable error in (9). In particular its punctured node neighborhood has finite \(E_2\), tending to zero as \(R\to0\), but infinite \(E_3\).

To infer \(E_3(g_t)\to\infty\), fix any finite \(M\). Choose a compact annulus in the regular locus where the limit's \(E_3\) exceeds \(2M\). Smooth convergence implies that the corresponding annulus on \(X_t\) has \(E_3>M\) for every sufficiently small \(t\). This argument requires no rate for the shrinking neck and no exchange of an infinite-domain limit with an integral.

There is also a precise compact-core version of the subcritical scaling in (1). [Benabida, *Asymptotics for resolutions and smoothings of Calabi–Yau conifolds*, arXiv:2503.16702v3, Theorem C and Example 1.4](https://arxiv.org/html/2503.16702v3), supplies smooth convergence to the Stenzel metric after rescaling the smoothing core by \(s^{-2}\), with \(s\asymp |t|^{1/3}\) in the transverse threefold node case. Its local hypotheses are satisfied by \(\sum z_i^2=t\); the Stenzel Kähler form is exact. For every fixed compact core \(K\) containing the zero section, its image \(K_t\) therefore satisfies

\[
\int_{K_t}|\operatorname{Rm}(g_t)|^2
\,d\operatorname{vol}_{g_t}
=s^2\left(\int_K|\operatorname{Rm}(g_{\rm St})|^2
\,d\operatorname{vol}_{g_{\rm St}}+o(1)\right)
\longrightarrow0.
\tag{10}
\]

The scaled convergence and local hypothesis are the only uses of this additional theorem. Formula (10) rules out a fixed positive \(E_2\) cost for the topological core itself. It does not assert that arbitrarily many such cores can be inserted into compact projective threefolds.

## The actual nef minimum on a nodal wall

Suppose the actual minimum has \(H=f^*A\), where \(f:X\to Y\) is a projective small contraction and \(A\) is ample Cartier. Assume \(Y\) has at least one ordinary double point. Choose an ample integral divisor \(B\) on \(X\), and let \(g_\delta\) be the Ricci-flat metric in \(H+\delta B\), \(\delta>0\). Then

\[
\operatorname{Area}_{g_\delta}(C)=\delta B\cdot C\to0
\tag{11}
\]

for each exceptional curve \(C\), and

\[
E_2(g_\delta)=C_{\rm CW}
\bigl(c_2(X)H+\delta c_2(X)B\bigr)
\longrightarrow C_{\rm CW}c.
\tag{12}
\]

**Proposition.** In this setup, \(E_3(g_\delta)\to\infty\). The assertion also holds after normalizing \((H+\delta B)^3\) to one.

**Proof.** [Tosatti, *Limits of Calabi–Yau metrics when the Kähler class degenerates*](https://doi.org/10.4171/JEMS/165), gives smooth convergence away from the exceptional locus to the pullback of the singular Ricci-flat metric. [Junsheng Zhang, *On polynomial convergence to tangent cones for singular Kähler–Einstein metrics*, Theorem 1.4 and the following paragraph](https://arxiv.org/pdf/2407.07382), gives conical asymptotics for a bounded-potential Ricci-flat metric on a germ itself isomorphic to a Calabi–Yau cone. This applies to the ordinary double point and does not require a global smoothing. Formula (9) and the fixed-annulus argument now apply. Finally \(E_3\) is scale invariant by (1). \(\square\)

The minimum has not been replaced by a larger integral divisor: \(H\) stays fixed, and \(\delta B\) is only the required smooth-metric approximation. Integrality gives \(H\cdot C=0\), not a positive area threshold. The exceptional curves are not a covering family, so the inherited bound \(V\le27(H\cdot C)^3\) for covering curves does not apply to them.

When \(Y\) also has a polarized smoothing \((Y_t,A_t)\), there is an exact algebraic check on the Chern budget:

\[
H^3=A_t^3,\qquad c_2(X)H=c_2(Y_t)A_t.
\tag{13}
\]

Indeed, rational singularities give \(Rf_*\mathcal O_X=\mathcal O_Y\); the projection formula identifies the Hilbert polynomial of \(H\) with that of \(A\). Flatness identifies the latter with that of \(A_t\). Comparing the cubic and linear coefficients in Calabi–Yau Riemann–Roch proves (13). No minimum property is assigned to \(A_t\).

Thus the limiting second-Chern energy has no additive node-count correction, although the small resolution and smoothing have different exceptional and vanishing-cycle topology. For \(N\) nodes and exceptional-curve rank \(k\), the familiar changes are \(\Delta h^{1,1}=k\) and \(\Delta h^{2,1}=-(N-k)\), from smoothing to resolution. The analytic limit does not justify removing this contribution from the source Hodge sum.

## Why the known singular-set budget misses the remaining charge

[Jiang–Naber, *L² curvature bounds on manifolds with bounded Ricci curvature*, arXiv:1605.05583v2, Theorem 1.15 and Remark 1.16](https://arxiv.org/pdf/1605.05583v2), controls the \((n-4)\)-dimensional measure of the singular set and the sum \(\sum r_i^{n-4}\) for disjoint singular balls under metric noncollapse and bounded Ricci curvature. In real dimension six these become a two-dimensional measure bound and a bound on \(\sum r_i^2\).

An isolated nodal set has zero two-dimensional Hausdorff measure. A bound on \(\sum r_i^2\) gives no cardinality bound without a common positive lower radius. Equations (7), (10), and (11) show exactly why integrality and minimum selection do not supply that lower radius through calibrated volume or core energy. This identifies a dimension mismatch between the analytic codimension-four budget and the point-supported charge remaining after the high-volume small-model reduction.

This is an obstruction to that charging argument, not a claim that bounded diameter and Ricci flatness can never imply a Hodge bound by another method. No sequence with unbounded Hodge number is constructed.

## Remaining production problem

The actual covering-degree and section-atomicity conditions constrain algebraic families and divisor sections. A Lagrangian vanishing sphere has no divisor class to which atomicity applies; a small exceptional curve is isolated and has zero degree under \(H\). The analytic results above produce neither a movable divisor nor a rational nonbig nef class from either kind of topology.

A successful continuation therefore needs a new global mechanism that turns the relevant metric concentration or collapse into an integral movable competitor, a fibration, or a controlled source-Hodge surgery. Simply adding a diameter bound to the present Chern estimate, counting conifold cores by \(E_2\), or imposing a uniform \(E_3\) bound on every ample approximation of the minimum cannot provide that mechanism. Selecting another deformation representative remains possible, but no uniform selection is supplied here. The unrestricted proposition remains unresolved.
