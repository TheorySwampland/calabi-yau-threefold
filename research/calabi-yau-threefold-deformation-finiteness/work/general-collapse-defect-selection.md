# Determinant concentration in the collapsing null face

Date: 2026-10-25. Status: derived a quantified second-fundamental-form constraint and an explicit local flat countermodel to a proposed analytic implication; independent mathematical review remains pending. No rational selector or exclusion of the compact prime-free residual is proved.

Continuation: [fixed cohomology and determinant concentration](general-cohomological-collapse-selection.md) derives a global variation identity that excludes the flat defect below from an actual compact linear-class path. On a fixed regular holomorphic kernel chart with bounded ambient curvature, it also bounds the normalized determinant potentials. Existence and control of that regular locus, its complement and diffuse energy remain unresolved.

## Result

Let \(X\) be a smooth strict projective Calabi–Yau threefold, and let \(\alpha\) be nef with

\[
\nu(\alpha)=2,\qquad
\alpha^2=\kappa c_2(X),\qquad
\kappa>0,\qquad c_2(X)\ne0.
\tag{1}
\]

Assume every prime divisor has positive Chern degree. Under the accepted numerical-semiampleness input, the [prime-free stability theorem](general-prime-free-null-selection.md), together with [the exclusion of a rational endpoint](general-null-holonomy-selection.md#rational-selection-is-already-excluded-by-prime-freeness), supplies a uniform determinant gap. The present application is to the Euler-zero residual, but the energy statement below does not require \(c_3(X)=0\).

Fix an ample class \(H\), and let \(\omega_\epsilon\) be the Ricci-flat Kähler metric in \(\alpha+\epsilon H\). For any fixed proper saturated subsheaf \(\mathcal F\) of a nontrivial irreducible tangent tensor representation, its second fundamental form has total squared norm tending to a **strictly positive, quantized limit**, while the ambient curvature energy tends to zero. The average squared norm consequently diverges at least as \(\epsilon^{-1}\).

This difference cannot be repaired by assuming only smooth convergence to a rank-two form and bounded ambient curvature. An explicit local family is exactly flat, has spatially constant volume density, and converges smoothly to such a form, but its holomorphic limit kernel acquires a divisorial determinant-curvature measure. Thus the missing analytic assertion must control the collapsing subbundle or its determinant, beyond control of ambient curvature.

## Quantized subbundle energy

Let \(V\) be the tensor representation, equipped with the metric and connection induced by \(\omega_\epsilon\). Its connection is Hermitian–Einstein with zero Einstein constant. Set

\[
D=-c_1(\mathcal F),\qquad
d_X=\text{the positive generator of }c_2(X)\operatorname{Pic}(X).
\]

The established determinant argument gives

\[
D\text{ pseudoeffective},\qquad
c_2(X)D\in d_X\mathbb Z_{>0},\qquad d_X\ge2.
\tag{2}
\]

On the bundle locus of \(\mathcal F\), let \(P_\epsilon\) be the orthogonal projection and let \(B_\epsilon=\bar\partial_VP_\epsilon\). Use the normalization

\[
dV_\epsilon=\frac{\omega_\epsilon^3}{3!},\qquad
\deg_{\omega_\epsilon}\mathcal F
=\int_Xc_1(\mathcal F)\frac{\omega_\epsilon^2}{2!}.
\]

The Chern–Weil projection formula is

\[
2\pi\deg_{\omega_\epsilon}\mathcal F
=\int_X\left(
\operatorname{tr}\bigl(P_\epsilon i\Lambda_{\omega_\epsilon}R_V\bigr)
-|B_\epsilon|^2
\right)dV_\epsilon.
\tag{3}
\]

It holds for saturated subsheaves using their weakly holomorphic projections; the codimension-at-least-two nonbundle set is not an omitted divisor term. The pointwise identity is obtained by taking the trace of the subbundle curvature equation and contracting with \(\omega_\epsilon\). For the projection formulation, see [Daskalopoulos–Wentworth, equation (2.9)](https://arxiv.org/pdf/math/0410055) and the [weak projection theorem of Uhlenbeck–Yau in Popovici's proof](https://arxiv.org/abs/math/0311031); the displayed factorials specify the threefold degree normalization used here.

The first term in (3) vanishes. Therefore

\[
\begin{aligned}
\mathcal E_\epsilon(\mathcal F)
&:=\int_X|B_\epsilon|^2dV_\epsilon\\
&=\pi D(\alpha+\epsilon H)^2\\
&=\pi\kappa c_2(X)D
+2\pi\epsilon D\alpha H+\pi\epsilon^2DH^2.
\end{aligned}
\tag{4}
\]

In particular,

\[
\boxed{
\lim_{\epsilon\to0}\mathcal E_\epsilon(\mathcal F)
=\pi\kappa c_2(X)D
\in\pi\kappa d_X\mathbb Z_{>0}.
}
\tag{5}
\]

Writing \(A=\alpha^2H>0\), one has

\[
\operatorname{Vol}(X,\omega_\epsilon)
=\frac{A}{2}\epsilon+O(\epsilon^2),
\qquad
\lim_{\epsilon\to0}
\epsilon\frac{\mathcal E_\epsilon(\mathcal F)}
{\operatorname{Vol}(X,\omega_\epsilon)}
=\frac{2\pi\kappa c_2(X)D}{A}>0.
\tag{6}
\]

The same argument applies on every connected finite étale cover, with its own \(d_Y\). Equation (5) is for a fixed subsheaf. The lower bound in (4) is uniform even if the subsheaf varies, but convergence of its total energy is not asserted in that situation.

For a fixed \(\mathcal F\), the positive measures \(|B_\epsilon|^2dV_\epsilon\) have bounded total mass and subsequential weak limits. Every such limit has the mass in (5). If their mass tends to zero on each compact subset of \(X\setminus Z\), all that positive mass must remain on \(Z\). Consequently local vanishing together with uniform nonconcentration near \(Z\) is impossible. This is a constraint on the subbundle energy, and does not follow merely from an estimate on \(R_{\omega_\epsilon}\).

## Flat local countermodel

On a fixed polydisc in \(\mathbb C^3\), with coordinates \((z,w,u)\), choose \(\delta_\epsilon>0\) satisfying

\[
\delta_\epsilon\longrightarrow0,
\qquad \frac{\epsilon}{\delta_\epsilon^2}\longrightarrow0;
\quad\text{for example }\delta_\epsilon=\epsilon^{1/4}.
\]

Define

\[
g_\epsilon
=\epsilon|dz|^2
+|dw+\delta_\epsilon z\,dz|^2+|du|^2.
\tag{7}
\]

The holomorphic coordinate change

\[
\Phi_\epsilon(z,w,u)
=\left(\sqrt\epsilon z,
w+\frac{\delta_\epsilon z^2}{2},u\right)
\]

pulls the Euclidean metric back to (7). Thus

\[
R_{g_\epsilon}\equiv0,\qquad
\det g_\epsilon=\epsilon,
\qquad
g_\epsilon\longrightarrow |dw|^2+|du|^2
\text{ in }C^\infty.
\tag{8}
\]

The limit kernel is the regular holomorphic line bundle \(F=\mathcal O\partial_z\). Its induced squared norm is

\[
a_\epsilon=\epsilon+\delta_\epsilon^2|z|^2.
\]

Its canonical line \(K_F=F^*\), with the dual induced metric, has curvature

\[
\begin{aligned}
c_1(K_F,a_\epsilon^{-1})
&=\frac{i}{2\pi}\partial\bar\partial\log a_\epsilon\\
&=\frac{i}{2\pi}
\frac{\epsilon\delta_\epsilon^2}
{(\epsilon+\delta_\epsilon^2|z|^2)^2}
\,dz\wedge d\bar z
\longrightarrow [z=0].
\end{aligned}
\tag{9}
\]

Indeed, its integral over a \(z\)-disc of radius \(R\) is

\[
\frac{\delta_\epsilon^2R^2}
{\epsilon+\delta_\epsilon^2R^2}\longrightarrow1.
\tag{10}
\]

The determinant concentration occurs on the shrinking scale \(\sqrt\epsilon/\delta_\epsilon\). It is present although the ambient curvature vanishes everywhere and the limiting distribution is nonsingular.

The quotient metric exposes the lost estimate. In the coordinate classes of \(\partial_w,\partial_u\), its Schur complement is

\[
g_{TX/F,\epsilon}
=\operatorname{diag}\left(
\frac{\epsilon}{\epsilon+\delta_\epsilon^2|z|^2},1
\right).
\tag{11}
\]

Away from \(z=0\), this converges to a degenerate quotient metric, although the rank-two limit form itself induces the positive metric \(\operatorname{diag}(1,1)\) on \(TX/F\). Formation of the orthogonal quotient does not commute with this collapsing limit.

Equivalently, \(g_\epsilon^{z\bar z}=\epsilon^{-1}\), and the flat ambient subbundle formula gives

\[
|B_\epsilon|^2
=\frac{\delta_\epsilon^2}
{(\epsilon+\delta_\epsilon^2|z|^2)^2}.
\tag{12}
\]

Multiplication by the volume density \(\epsilon\) produces the same concentrating density as (9), up to the fixed volume and curvature normalization constants. Its mass stays positive on a fixed polydisc. Thus even the strongest ambient curvature nonconcentration does not imply second-fundamental-form nonconcentration for the holomorphic limit kernel.

This is a local calculation. It has neither a compact Calabi–Yau completion nor the global cohomological hypotheses (1), and does not refute a possible global argument excluding the prime-free residual.

## A precise removable-current criterion

One useful sufficient condition can be stated without assuming that a proposed limit foliation is regular everywhere. Suppose a closed smooth semipositive form \(\beta\in\alpha\) has rank two on \(U=X\setminus Z\), and its kernel there extends to a saturated rank-one holomorphic foliation \(\mathcal F\subset T_X\). Suppose also that \(K_{\mathcal F}\) admits a metric whose curvature \(T\) is a globally defined order-zero closed \((1,1)\)-current representing \(c_1(K_{\mathcal F})\), such that

* \(T\) has no coefficient-measure mass on \(Z\).
* On \(U\), \(T\) is transverse to the foliation, so \(T\wedge\beta^2=0\).

Then \(T\wedge\beta^2\) is a well-defined measure, vanishes off \(Z\), and has no mass on \(Z\). Hence

\[
c_1(K_{\mathcal F})\alpha^2
=\int_XT\wedge\beta^2=0,
\tag{13}
\]

contradicting (2). On the regular locus, the transverse determinant bundle is \(\det(T_X/\mathcal F)\simeq K_{\mathcal F}\), because \(K_X\) is trivial. A transverse Hermitian metric gives the required transverse curvature there; the global extension and the no-mass assertion are the substantive extra hypotheses.

In particular, knowing only that a determinant weight is locally integrable does not give this criterion. A logarithmic weight can contribute a divisor current. If a candidate limit has divisorial terms \(\sum a_E[E]\), their contribution is \(\sum a_E\alpha^2E\), which prime-freeness makes strictly positive when the coefficients are nonnegative and nonzero. It does not remove those terms. The flat model (9) demonstrates this issue explicitly.

## Scope of the compactness input

The ambient Chern–Weil energy is proportional to \(c_2(X)(\alpha+\epsilon H)=\epsilon c_2(X)H\), whereas (5) has positive limit. The [earlier normalized-energy calculation](general-prime-free-null-selection.md#what-remains-in-the-analytic-route) already explains why vanishing ambient absolute energy alone is not a flatness argument. The present calculation additionally separates ambient curvature from determinant and subbundle concentration.

Two existing analytic statements do not supply the missing global estimate. [Tosatti's 2009 discussion of Ruan's theorem, page 763](https://ems.press/content/serial-article-files/31676), describes a holomorphic collapsing foliation under a uniform sectional-curvature bound; this is not a no-defect statement for its determinant, and identifying its open-set rank with \(\nu(\alpha)\) also requires control of loss of the square-current mass. [Huang–Rong–Wang, Theorem 5.1](https://arxiv.org/pdf/2008.12419#page=17), produces an invariant Ricci-flat metric only under a collapse threshold depending on the particular metric through its Ricci-flow stability neighborhood. That threshold is not stated uniformly along the present degeneration.

The remaining target is therefore genuinely global: construct a holomorphic collapsing distribution and control its orthogonal quotient or determinant strongly enough to exclude the positive mass in (5). The local flat countermodel rules out obtaining that control from ambient curvature and smooth tensor convergence alone. No additional compactness, foliation-extension, or rational-selection theorem is assumed here.
