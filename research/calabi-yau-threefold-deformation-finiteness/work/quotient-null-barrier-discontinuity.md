# A barrier discontinuity in the measured null direction

Date: 2026-10-14. Status: new derived local counterexample. It rules out a proposed local promotion argument using closedness and nonpolar hypersurface barriers. It does not contradict the compact Calabi–Yau residual or its weighted orbit construction. Independent review remains pending.

The local extensions in [quotient-null-local-energy.md](quotient-null-local-energy.md) need not extend the direction of the whole measured carrier near a good supported pair. The counterexample below has a positive closed current with Lipschitz potentials, zero cube, laminar square, compatible common-null plaques, and no trace mass on proper analytic subsets. Two full nonpolar hypersurface families pass through the limiting carrier, but the measured direction has no continuous extension on any relative neighborhood of one of its points.

## Construction

Work on a tridisc in coordinates \((z,w,t)\), with \(|z|<1\). Fix a smooth radial subharmonic function \(v\) on \(\mathbf C\) such that
\[
dd^cv\ge0,\qquad v_{s\bar s}(0)>0,\qquad
\operatorname{supp}(dd^cv)\subset\{|s|<1/4\},
\qquad v(s)=\log|s|\quad(|s|\ge1/4).
\tag{1}
\]
For example, use the logarithmic potential of a smooth radial probability measure supported in that disk and positive near zero, with the normalization of \(dd^c\) absorbed into the measure.

Put
\[
\delta_n=10^{-n},\qquad b_n=2i\delta_n,\qquad
g_n(z,t)=\delta_n^{-2}(t-b_n)^2-z,
\qquad S_n=dd^c(v\circ g_n).
\tag{2}
\]
Each \(S_n\) is a smooth closed positive rank-one form wherever it is nonzero. In particular,
\[
S_n^2=0.
\tag{3}
\]
Its hypersurface plaques are the fibers \(g_n=c\), with \(w\) free. These hypersurfaces are smooth because \(\partial_zg_n=-1\).

If a point lies in \(\operatorname{supp}S_n\), then \(|g_n|\le1/4\), so
\[
|t-b_n|\le\sqrt{5/4}\,\delta_n.
\tag{4}
\]
The closed transverse bands on the right are mutually disjoint: their imaginary-coordinate ranges lie between \((2-\sqrt{5/4})\delta_n\) and \((2+\sqrt{5/4})\delta_n\), and successive scales have ratio \(1/10\). Every band avoids \(\{\Im t=0\}\).

Choose
\[
a_n=\exp(-\delta_n^{-2}),\qquad
U=\sum_{n\ge1}a_n\,v(g_n),
\qquad T_t=dd^c|\Im t|.
\tag{5}
\]
The series for \(U\) converges in \(C^\infty\) on every relatively compact tridisc. Indeed, its zeroth-order terms grow at most logarithmically in \(\delta_n^{-1}\); every fixed derivative order has a bound polynomial in \(\delta_n^{-1}\), since \(g_n\) is a polynomial and the positive-order derivatives of the smooth function \(v\) are globally bounded. The weights in (5) make all these bounds summable.

Define
\[
A=T_t+dd^cU,\qquad
T_w=i\,dw\wedge d\bar w,\qquad
P=T_w+A.
\tag{6}
\]
This is a positive closed \((1,1)\)-current with Lipschitz local potentials. The current \(T_t\) is the integral of the hypersurfaces \(t=b\), \(b\in\mathbf R\), against a constant multiple of Lebesgue measure. The form \(T_w\) similarly integrates all hypersurfaces \(w=a\) against transverse area.

## Wedge and plaque property

**Proposition.** The current in (6) satisfies
\[
P^3=0,\qquad
R:=P^2=2T_w\wedge A\ne0.
\tag{7}
\]
Its square is laminar, its supported curve plaques are mutually compatible and common-null for \(P\), and its trace \(\mu=R\wedge\omega\), for a smooth Kähler form \(\omega\), charges no proper analytic subset.

**Proof.** The one-variable current \(T_t\) has zero square. The smooth form \(dd^cU=\sum_na_nS_n\) vanishes on \(\{\Im t=0\}\), since every summand does and the series converges smoothly. Consequently
\[
T_t\wedge dd^cU=0.
\]
Disjointness of the bands and (3) also give \((dd^cU)^2=0\). These products are well defined; the only nonsmooth factor has a Lipschitz potential, and the mixed product with \(dd^cU\) is its ordinary product with a smooth form. Thus \(A^2=0\). Since \(T_w^2=0\), expansion proves (7).

The positive expansion
\[
R=2T_w\wedge T_t+2\sum_na_nT_w\wedge S_n
\tag{8}
\]
describes its local curve plaques explicitly:
\[
\{w=a,\ t=b\},\quad b\in\mathbf R,
\qquad\text{and}\qquad
\{w=a,\ g_n=c\}.
\tag{9}
\]
The latter curves are smooth, again because \(\partial_zg_n=-1\), and form uniformly laminar families after restriction to ordinary smaller graph boxes. The transverse measure in \(c\) is the smooth measure \(dd^cv\). The locally finite positive sum (8) is therefore laminar. Plaques at different indices occupy disjoint bands; the baseline plaques occupy \(\{\Im t=0\}\); and different fibers within one family are disjoint. All the displayed supported curve germs are consequently compatible.

Every curve in (9) is null for every summand of \(P\). The \(w\)-coordinate is constant. A baseline curve is null for \(T_t\) and avoids the supports of every \(S_n\). A curve from the \(n\)-th family has constant \(g_n\), avoids the supports of all other \(S_m\), and lies in a half-plane on which \(|\Im t|\) is pluriharmonic. Thus these are common-null curves, not merely a formal rank-one description of \(R\).

Finally, the trace of the first term of (8) is a smooth positive multiple of five-dimensional hypersurface measure on \(\{\Im t=0\}\). Each other term has a smooth density with respect to ambient volume. A proper complex analytic subset of the tridisc has real dimension at most four and receives zero mass from either type of measure. The countable sum has the same property. \(\square\)

## Essential discontinuity

**Theorem.** There is no continuous line field on any relative neighborhood of \(x=(0,0,0)\) in \(\operatorname{supp}\mu\) that agrees with the measured plaque direction \(\mu\)-almost everywhere.

**Proof.** At \(x\), the supported pair \(w=0\), \(t=0\) has intersection direction
\[
\ell_x=\mathbf C\partial_z.
\tag{10}
\]
Both transverse parameter measures are nonpolar: area for \(w\), and real-interval Lebesgue measure for \(t\). These are full families in their respective transverse supports, not two isolated barriers.

Consider
\[
y_n=(0,0,b_n)\longrightarrow x.
\tag{11}
\]
At this point \(g_n=0\) and \(dg_n=-dz\). Since \(v_{s\bar s}(0)>0\), the trace of \(T_w\wedge S_n\) has positive smooth density on an open neighborhood of \(y_n\). The corresponding direction is continuous there and satisfies
\[
\ell_{y_n}=\mathbf C\partial_t.
\tag{12}
\]

A continuous field agreeing almost everywhere with the measured field must agree everywhere on those open neighborhoods, because their trace density is positive. It must also equal \(\mathbf C\partial_z\) everywhere on the baseline hypersurface near \(x\): that component has full hypersurface support, and the prescribed direction there is constant. Equations (10)–(12) contradict continuity at \(x\). This also shows that changing the direction on a null set does not remove the discontinuity. \(\square\)

The mechanism is ramification over the \(z\)-coordinate. A curve \(g_n=c\) is smooth but its projection to \(z\) ramifies at \(t=b_n\). At such a point its tangent is entirely transverse to the baseline direction, even though the whole curve stays in a thin band avoiding every real \(t\)-barrier. The available graph scale degenerates with \(\delta_n\). Closedness and nonpolar barrier families do not prevent this degeneration.

## Mass and regularity gap

The weights \(a_n\) make the masses and coefficient derivatives of the added pieces arbitrarily small at the accumulating scale. The direction in (12) is unchanged by every positive choice of those weights. Thus small discarded trace mass and strong regularity of the potential do not give pointwise control of the normalized direction on the whole support.

This identifies a gap in an exhaustion argument: a piece can carry negligible current mass while still forcing a large directional change on an open part of its own support. Selecting finitely many pieces controls their separate local extensions, but does not produce an extension agreeing with the other pieces near the baseline carrier. The example does not prove divergence of a global Sobolev energy or exclude a weaker measurable approximation. Its established obstruction is the failure of continuous extension even on a relative neighborhood of a good supported pair.

The support here is not the entire tridisc. No claim of full ambient support is made.

## Bers–Royden restriction issue

There is also a separate reason that canonical holomorphic-motion extensions do not automatically glue. Let \(\eta\) be smooth on \(\mathbf C\), zero for \(|a|\ge1\), and nonzero arbitrarily close to the unit circle from inside. For sufficiently small \(|z|\),
\[
h(z,a)=a+z\eta(a)
\tag{13}
\]
is a holomorphic motion of the sphere: the Lipschitz bound \(|z|\operatorname{Lip}(\eta)<1\) gives injectivity, and the map is the identity outside a compact set. Normalize using three fixed points outside that set.

On the unit circle the motion is stationary. Its canonical Bers–Royden harmonic extension is therefore the identity. On the closed disk of radius two, however, every extension must preserve the nonstationary values already specified by (13). The two extensions disagree in every neighborhood of the unit circle. The uniqueness statement fixes the prescribed closed set and harmonicity on its complement; it does not assert naturality under restriction to a smaller carrier. See [Mitra–Shiga, proof of Proposition 7.1, pp. 1183–1184](https://ir.library.osaka-u.ac.jp/repo/ouka/all/12708/ojm47_04_1167.pdf#page=18).

This restriction issue can occur among supported subfamilies of one local current: integrate the hypersurfaces \(w=h(z,a)\) against the sum of area on the radius-two disk and arclength on the unit circle, then intersect with the constant \(t\)-hypersurface family. The circle component is stationary and has a Lipschitz logarithmic potential; the area component is smooth locally. Thus naming a canonical extension does not supply compatibility between the selected subfamilies. This observation does not exclude a different, compatible choice.

## Scope

The construction is local and has no realization here as the weighted orbit of Green currents for a non-elementary automorphism group on a compact Calabi–Yau threefold. It therefore does not settle the residual case. It does show that its accepted local positivity, closedness, Hölder regularity, nonpolar barrier geometry, and plaque compatibility cannot alone supply the proposed continuity step. Further global promotion must use additional information from compactness or the actual orbit action.
