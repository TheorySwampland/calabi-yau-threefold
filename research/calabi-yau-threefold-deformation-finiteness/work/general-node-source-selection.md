# A source curve from a node

Date: 2026-10-23. Status: a scheme-theoretic lifting theorem for the all-elliptic quotient branch, with a resulting restriction on the residual node face. The new arguments await independent review. They do not settle the mixed ancestry or prove a uniform volume bound.

## Setup and result

Retain the free quotient branch and notation of [small-wall continuation](general-small-wall-continuation.md). In this note every fixed curve on the source \(X\) is elliptic. Write

\[
b:W=\operatorname{Bl}_{\coprod C_i}X\longrightarrow X,
\qquad
p:W\longrightarrow Z,
\]

where \(Z\) is the smooth crepant quotient resolution and \(p\) is the finite flat double cover. Its branch data satisfy

\[
2B=\sum_iE_i,\qquad
p_*\mathcal O_W=\mathcal O_Z\oplus\mathcal O_Z(-B),
\qquad
p^*L=b^*H.
\tag{1}
\]

Here \(H\) is primitive ample on \(X\), \(H^3=2a\), and the \(E_i\) are ruled over the elliptic fixed curves. The endpoint \(M\) is a sufficiently very general smooth projective deformation of \(Z\). The transported classes are \(A,D_i,B_M\), with

\[
2B_M=\sum_iD_i,\qquad A^3=a.
\]

In particular this step is a smooth deformation; no conifold transition has intervened.

**Theorem.** Let \(C_M\subset M\) be an actual smooth rational curve. Put

\[
\alpha=A\cdot C_M>0,\qquad
r=2B_M\cdot C_M=\sum_iD_i\cdot C_M.
\tag{2}
\]

If

\[
r\ge2\alpha+4,
\tag{3}
\]

then there is an embedded pure Cohen–Macaulay curve \(\Gamma\subset X\) such that

\[
H\cdot\Gamma=2\alpha,\qquad
H^0(\Gamma,\omega_\Gamma(-H))\ne0.
\tag{4}
\]

Consequently the accepted source-curve lemma gives

\[
\boxed{a\le4\alpha.}
\tag{5}
\]

Thus every such curve with \(\alpha<a/4\) satisfies

\[
\boxed{r\le2\alpha+2.}
\tag{6}
\]

The integer \(r\) is even. It is the numerical intersection with the original total branch class, transported through the smooth family. No effective branch divisor on \(M\), or interpretation as distinct branch points there, is asserted.

## An actual flat limit

Choose a smooth projective family through \(Z\), with a fixed relatively ample polarization, and take the endpoint sufficiently very general in its marked deformation base. The line bundles in (1) extend after shrinking the base.

There are countably many components of the relative Hilbert scheme, each proper over this base. A component containing a curve on a sufficiently very general fiber dominates the base. Therefore, after passing to a curve in that component and making a finite base change, \(C_M\) has a flat Hilbert limit

\[
C_0\subset Z,\qquad
\chi(\mathcal O_{C_0})=1,\quad
L\cdot C_0=\alpha,\quad
2B\cdot C_0=r.
\tag{7}
\]

For an ordinary double point exceptional curve the required generic curve is precisely the actual \((-1,-1)\)-curve. Its normal bundle also gives unobstructed persistence near its original fiber. The Hilbert argument supplies the extension to the central resolution, including possible multiplicities and embedded points.

The same family of generic embeddings has, after base change, a genus-zero stable-map limit. Its pushforward cycle is the one-cycle of \(C_0\), by uniqueness of the cycle limit. Every irreducible component of that cycle is therefore rational. Properness is the input of [Fulton–Pandharipande, Proposition 6, §4](https://arxiv.org/pdf/alg-geom/9608011).

In particular, a component contained in \(E_i\) cannot dominate its elliptic base: a morphism from \(\mathbf P^1\) to an elliptic curve is constant. Such a component is a ruling fiber. This is the support statement needed below. Central nefness of a chosen wall divisor is not needed.

Let \(T_0\subset\mathcal O_{C_0}\) be the maximal subsheaf with zero-dimensional support, and let \(\ell=\operatorname{length}(T_0)\). It is an ideal of \(\mathcal O_{C_0}\), so

\[
\mathcal O_C=\mathcal O_{C_0}/T_0
\]

defines a closed pure one-dimensional subscheme \(C\subset Z\). A pure one-dimensional scheme has no embedded associated point and is Cohen–Macaulay. Its one-cycle is unchanged, and

\[
\chi(\mathcal O_C)=1-\ell,\qquad
p_a(C)=\ell.
\tag{8}
\]

Removing the embedded points therefore improves the Euler-characteristic estimate that will produce the dualizing section.

## The whole finite-flat pullback

Set \(D=p^{-1}C\), as a scheme. The morphism

\[
\pi:D\longrightarrow C
\]

is finite flat of degree two. Hence \(D\) is pure Cohen–Macaulay, even over a nonreduced ruling component, and

\[
\pi_*\mathcal O_D=\mathcal O_C\oplus\mathcal O_C(-B).
\]

Finite duality gives

\[
\pi_*\omega_D
=\mathcal Hom_C(\pi_*\mathcal O_D,\omega_C)
=\omega_C\oplus\bigl(\omega_C\otimes\mathcal O_C(B)\bigr).
\tag{9}
\]

These are ordinary dualizing modules; neither \(C\) nor \(D\) is being assumed Gorenstein. The finite-duality construction is [Stacks, Remark 48.20.12](https://stacks.math.columbia.edu/tag/0AU5); the curve-duality statements, including the nonreduced Cohen–Macaulay case, are [Stacks, §53.4](https://stacks.math.columbia.edu/tag/0E31).

Serre duality on \(C\), followed by Riemann–Roch for an invertible sheaf on a proper Cohen–Macaulay curve, yields

\[
\begin{aligned}
\chi\bigl(\omega_C\otimes\mathcal O_C(B-L)\bigr)
&=-\chi\bigl(\mathcal O_C(L-B)\bigr)\\
&=-\chi(\mathcal O_C)-L\cdot C+B\cdot C\\
&=\frac r2-\alpha-1+\ell.
\end{aligned}
\tag{10}
\]

Condition (3) makes this positive. By (9) and \(p^*L=b^*H\),

\[
H^0\bigl(D,\omega_D\otimes b^*\mathcal O_X(-H)\bigr)\ne0.
\tag{11}
\]

No ruling component has been deleted from \(D\). In particular the calculation retains the intersection contributions of connectors and of their scheme-theoretic thickenings.

## Dualizing sections survive the blow-down

The following elementary property of a blow-up along a smooth curve supplies the missing descent.

**Lemma.** Every closed subscheme \(F\subset W\) supported on finitely many fibers of \(b\) satisfies

\[
H^1(F,\mathcal O_F)=0.
\tag{12}
\]

**Proof.** For a fiber \(f\simeq\mathbf P^1\), the normal sequence inside the exceptional ruled surface gives

\[
N_{f/W}\simeq\mathcal O_{\mathbf P^1}\oplus
\mathcal O_{\mathbf P^1}(-1).
\]

The extension splits because \(H^1(\mathbf P^1,\mathcal O(1))=0\). Filter \(\mathcal O_F\) by powers of the ideal of \(f\). The filtration is finite, and each graded piece is a quotient of

\[
\operatorname{Sym}^kN_{f/W}^{\vee}
=\bigoplus_{j=0}^{k}\mathcal O_{\mathbf P^1}(j).
\tag{13}
\]

Such a quotient is globally generated and has vanishing first cohomology on \(\mathbf P^1\). The filtration proves (12). Distinct fibers are disjoint, so the same proof handles finitely many fibers. \(\square\)

Let \(S\subset X\) be the scheme-theoretic image of \(D\), and let \(\Gamma\) be its pure one-dimensional part. Every component of \(D\) in the exceptional divisor of \(b\) is supported on a fiber, by the stable-map observation above. On all other components \(b\) is generically an isomorphism, including their generic nilpotent structure. In particular \(\Gamma\ne\varnothing\).

Proper duality gives the trace

\[
(b|_D)_*\omega_D\longrightarrow
\mathcal H^{-1}(\omega_S^\bullet)
\simeq\omega_\Gamma.
\tag{14}
\]

This is the dual of the unit \(\mathcal O_S\to R(b|_D)_*\mathcal O_D\); see [Stacks, Example 48.20.11](https://stacks.math.columbia.edu/tag/0AU5) and [§48.7](https://stacks.math.columbia.edu/tag/0AWG). Removing zero-dimensional torsion from \(\mathcal O_S\) does not change \(\mathcal Ext_X^2(-,\omega_X)\), which gives the last identification.

The trace is an isomorphism away from the blow-up centers. Suppose a section of \(\omega_D\otimes b^*H^{-1}\) maps to zero. Its support lies on finitely many exceptional fibers. Its annihilator defines a closed subscheme \(F\subset D\) supported on those fibers. Closed-immersion duality identifies the subsheaf annihilated by the ideal of \(F\) with \(\omega_F\); this is [Stacks, Lemma 53.4.5](https://stacks.math.columbia.edu/tag/0E31).

The twist \(b^*H^{-1}\) is trivial near each such fiber, since \(H\) is locally trivial near its image point. Thus the proposed section belongs to

\[
H^0(F,\omega_F)=H^1(F,\mathcal O_F)^\vee=0
\]

by (12). Therefore (14) induces an injection

\[
H^0\bigl(D,\omega_D\otimes b^*H^{-1}\bigr)
\lhook\joinrel\longrightarrow
H^0\bigl(\Gamma,\omega_\Gamma(-H)\bigr).
\tag{15}
\]

The one-cycle of \(\Gamma\) is the pushforward of the horizontal part of \([D]\); vertical fibers have \(b^*H\)-degree zero. Hence

\[
H\cdot\Gamma=b^*H\cdot D=2L\cdot C=2\alpha.
\tag{16}
\]

Equations (11), (15), and (16) prove (4). Applying the already established stable-reflexive source-curve lemma gives \(H^3\le4H\cdot\Gamma=8\alpha\), proving the theorem.

## What the selected wall forces

The theorem supplies an actual source obstruction; its numerical hypothesis must still be checked for the selected curve. This distinction matters for both selectors.

For any nearest-face node curve to which \(\alpha<a/4\) applies, (6) is now unconditional within the all-elliptic branch. However the earlier cubic-root degree estimate was proved for the directed first wall, not for an arbitrary nearest face.

For the original directed selection, write

\[
G=A-\sum_{j\in J}D_j,\qquad
\delta=\sum_{j\in J}\delta_j,\qquad
U=a-2\delta,\qquad L_0=6\delta-a.
\]

The established support and degree bounds are

\[
P_0=(1+t)A-t\sum_{j\in J}D_j,\qquad
0<t\le\frac{U}{L_0},\qquad
\alpha\le\frac{U}{L_0^{2/3}}.
\tag{17}
\]

Assume \(a\ge9\) and \(\delta>a/4\). Then \(t<1\), and the existing stronger estimate gives

\[
\alpha^3\le a/2,\qquad \alpha<a/4.
\tag{18}
\]

Let \(\beta_i=D_i\cdot C_M\). A contracted curve satisfies

\[
\sum_{j\in J}\beta_j
=\left(1+\frac1t\right)\alpha>2\alpha.
\tag{19}
\]

The sign symmetries outside \(J\) preserve this face. If it is a blocked one-node face, its outside coordinates vanish. If it is a blocked two-node face of the type found by the nearest-face theorem, choose its actual node curve on the ray with positive outside coordinate. This choice is made among the two actual exceptional curves; their degrees need not be identified. Bound (17) applies to the chosen first ray.

For a one-node face, \(r=\sum_J\beta_j\). Equations (6), (19), and evenness of \(r\) force

\[
\boxed{
r=2\alpha+2,\qquad
t=\frac{\alpha}{\alpha+2},\qquad
\alpha(4\delta-a)\le a-2\delta.
}
\tag{20}
\]

For a two-node face, let \(\beta_i>0\) be its sole outside coordinate on the chosen ray. Integrality and (6) force

\[
\boxed{
\beta_i=1,\quad
\sum_J\beta_j=2\alpha+1,\quad
r=2\alpha+2,\quad
t=\frac{\alpha}{\alpha+1}.
}
\tag{21}
\]

In this case (17) gives

\[
2\alpha(4\delta-a)\le a-2\delta.
\tag{22}
\]

Since \(\alpha\ge1\), a necessary condition is

\[
\boxed{\delta\le\frac{3a}{10}.}
\tag{23}
\]

Thus a blocked two-node face satisfying the directed first-wall estimates is excluded when \(\delta>3a/10\). In particular this applies to the section-nearest selection for a singleton \(J\), where the two selectors coincide. For a general coordinate section, (23) cannot be assigned to its nearest face without the missing degree comparison.

In either remaining case (20) or (21), every chosen Hilbert limit has \(\ell=0\): otherwise (10) is positive even when \(r=2\alpha+2\), and the same source argument contradicts (18). Hence the surviving limit is already pure Cohen–Macaulay of arithmetic genus zero. This is a consequence of the source obstruction, not an assumption on the degeneration.

## Exact ancestry limit

The theorem resolves the embedded-curve hypothesis in the all-elliptic smooth-deformation branch. It does not show that the total numerical branch degree always reaches \(2\alpha+4\). Equations (20)–(21) describe the remaining small branch degree, rather than exclude it.

The same blow-down and duality argument works whenever an actual genus-zero curve can be specialized through a smooth projective family to the original quotient resolution with its full integral class \(B\). The centers only need positive genus for the stable-map support argument.

The mixed endpoint in the existing construction is different: the higher-genus contraction and smoothing remove divisor classes before the final elliptic deformation. The full half-branch class \(B\) has degree \(-1\) on a higher-genus ruling fiber. It therefore does not descend through that contraction. A curve on the later endpoint has no established specialization carrying the required total \(B\)-degree to the original resolution.

Likewise, after the new nearest-face smoothing, the inherited coordinate and branch systems have not been reconstructed. The Lorentz cubic and the decreasing intrinsic invariant \(J\) do not by themselves supply such a specialization. The trace theorem removes embedded points, multiplicities, and vertical fibers as obstacles; it does not replace the missing map through those changes of topology.
