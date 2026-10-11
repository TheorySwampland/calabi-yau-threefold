# Repeated correction and the nearby Chern sign

Date: 2026-10-12. Status: a deduction extending the specified split-correction obstruction to every placement and ordering of its centers, and to a more general repeated-class configuration. The argument is conditional on a proper analytic semistable smoothing with smooth total space. It does not assert such smoothability and awaits independent review.

## Result

Use the two mixed caps, cubic third component, and boundary-fixing automorphism from [mixed-boundary-topology.md](mixed-boundary-topology.md). Thus the rational interface is

\[
S=\operatorname{Bl}_{15}\mathbf P^2,\qquad
T=-K_S,\qquad T^2=-6,\qquad
v=\theta^*h\ne h,
\]

and its required normal correction is \(A=h+v+T\). Suppose

\[
A=C_1+\cdots+C_N
\]

is represented by distinct smooth connected curves disjoint from \(T\). Distribute the centers arbitrarily between the two caps and perform the indicated successive smooth blowups. Assume that two distinct centers have the same numerical class \(D\), with

\[
D^2=m\ge0.
\]

Let

\[
u=\dim_{\mathbf Q}\operatorname{span}
\{[C_j]\bmod \operatorname{span}(2h+T,2v+T)\}.
\]

If \(u=N-2\), then **no proper analytic semistable smoothing with smooth total space has a Kähler Calabi–Yau nearby fiber**. This conclusion is independent of the distribution and order of all the centers.

The numerical hypothesis means precisely that the nearby second Betti number is one. Since every center avoids \(T=-K_S\), adjunction gives \(D^2=2g(D)-2\). Thus the repeated centers may have any positive genus, including genus one.

In particular, the actual correction

\[
A=2D_n+U
\]

constructed in [split-correction-chern-obstruction.md](split-correction-chern-obstruction.md) is excluded for **every** placement of the two general \(D_n\)-curves and the rational curve \(U\) between the two caps, and every order of their blowups. The previous note treated only one placement and order.

## A central class

Let \(F\) and \(G\) be the total transforms of the exceptional divisors corresponding to the two equal-class centers.

If both are on one cap, label them in their blowup order and set the class on that cap equal to \(F-G\), with zero on the other two components.

If they lie on different caps, use \(F\) on the first cap and \(G\) on the second cap, again with zero on the cubic component.

In either case the restrictions match on \(S\): the first construction restricts to zero, and the second restricts to \(D\) on both sides. The restrictions to the cubic interfaces vanish. On the rational surface \(S\), numerical equivalence of integral divisor classes is linear equivalence. The boundary trivializations agree after rescaling one of them along the connected triple curve, as in the Picard-kernel proof of the topology note. Hence these component classes give a central line-bundle class \(\delta_Y\), and the collapse map gives a nearby class \(\delta\).

This class is nonzero even if its cube vanishes. In the exact calculation

\[
H^2(M,\mathbf Q)
=\ker\mu/\operatorname{im}\gamma
\]

of the topology note, no nonzero component-transgression class can be supported entirely on the new exceptional-divisor directions. Indeed, before the new corrections the two boundary divisors on the first cap have independent classes \(H\) and \(3H-E_{\mathrm{old}}\). Vanishing of the coefficients of \(E_{\mathrm{old}}\) and \(H\) in

\[
\gamma(a)|_{V_1}
=(a_2-a_1)D_{12}+(a_3-a_1)D_{13}
\]

forces \(a_3=a_1\) and \(a_2=a_1\). Thus \(\gamma(a)=0\). The class \(\delta_Y\) is nonzero in the component Picard groups, since the total-transform exceptional classes form part of a blowup Picard basis. Consequently \(\delta\ne0\).

Under \(u=N-2\), the already proved formula \(b_2(M)=N-1-u\) now says that \(\delta\) spans \(H^2(M,\mathbf R)\).

## Blowup identity

For a blowup of a smooth threefold \(V\) along a smooth curve \(C\), with exceptional divisor \(E\), use

\[
\begin{aligned}
E^3&=-\deg N_{C/V},&
(\pi^*L)^2E&=0,&
\pi^*L\,E^2&=-LC,\\
c_2(\widetilde V)\pi^*L&=c_2(V)L+LC,&
c_2(\widetilde V)E&=-K_VC.
\end{aligned}
\tag{1}
\]

These identities are derived in the preceding split-correction note. Every center here lies on the strict transform of \(S\), which remains isomorphic to \(S\). Thus a previous exceptional divisor restricts to the class of its center, and blowing up a previous center \(C'\) reduces both

\[
\deg N_{C/V}
\quad\text{and}\quad
-K_VC
\]

by \(C'C\).

Before any new correction, the normal bundles of \(S\) on the two caps have classes \(h\) and \(v\), after transporting them to \(S\). For a curve of class \(D\) disjoint from \(T\), therefore,

\[
\deg N_{D/V_1}=m+hD,\qquad
\deg N_{D/V_2}=m+vD,
\tag{2}
\]

and \(-K_{V_1}D=hD\), \(-K_{V_2}D=vD\). The other boundary meets \(S\) in \(T\), which accounts for these last equalities.

Distinct effective curves on a smooth surface have nonnegative intersection. All the sums of pairwise intersections introduced below are consequently nonnegative.

## Two centers on one cap

Let \(R_{\mathrm{mid}}\) be the sum of the other centers on that cap blown up strictly between the two repeated centers, and put

\[
r=D R_{\mathrm{mid}}\ge0.
\]

Centers before both can be absorbed into the starting cap: they have the same intersections with the two numerically equivalent centers. Let \(a\) be the first center's normal degree in this starting cap. At the second blowup the normal degree has become \(a-m-r\). Total-transform intersections give

\[
F^3=-a,\qquad
F^2G=0,\qquad
FG^2=-m,\qquad
G^3=-a+m+r.
\]

It follows that

\[
\delta^3=(F-G)^3=-4m-r.
\tag{3}
\]

For the Chern pairing, the first exceptional divisor receives \(m+r\) from subsequent centers through the second repeated blowup. The anticanonical degree used for the second exceptional divisor has decreased by \(m+r\). Their difference is therefore

\[
c_2\delta=2m+2r.
\tag{4}
\]

Every center after both changes this difference by \((D-D)C=0\), while preserving the cube of the pulled-back class. Centers on the other cap make no contribution. Thus (3)–(4) hold after all corrections.

## Two centers on different caps

Write

\[
R=A-2D
\]

for the total residual correction. Let \(R_{\mathrm{before}}\) be the sum of those residual centers lying before the repeated center on their respective cap, and let \(R_{\mathrm{after}}\) be the sum of those lying after it. Set

\[
p=DR_{\mathrm{before}},\qquad
r=DR_{\mathrm{after}}\ge0.
\]

Here \(p+r=DR\). The component classes are \(F\) and \(G\), so their cubes add. By (2),

\[
\delta^3=-2m-(h+v)D+p.
\]

Since \(TD=0\) and \(A=2D+R=h+v+T\),

\[
(h+v)D=2m+DR=2m+p+r.
\]

Consequently the same formula holds:

\[
\delta^3=-4m-r.
\tag{5}
\]

For the Chern pairing, preceding centers decrease the anticanonical degrees by \(p\), and subsequent centers add \(r\) to the pairing with the exceptional classes. Therefore

\[
c_2\delta=(h+v)D-p+r=2m+2r.
\tag{6}
\]

This argument includes every distribution and order of the residual centers.

## Nearby obstruction

On each cap the logarithmic second Chern class is \(c_2(V)-[T]\). The class \(\delta_Y\) has zero pairing with \(T\). Thus (3)–(6) compute the logarithmic Chern pairing as well. Specialization of the relative logarithmic tangent bundle and of the fundamental class gives, on a smooth nearby fiber,

\[
\boxed{\delta^3=-4m-r,\qquad c_2(M)\delta=2m+2r,\qquad r\ge0.}
\tag{7}
\]

As in the topology and split-correction notes, these are topological characteristic-class identities in the analytic semistable setting; they do not require a Kähler central fiber.

If \(m=r=0\), then the nonzero generator \(\delta\) has cube zero, so no class in \(H^2(M,\mathbf R)\) has positive volume. If \(m+r>0\), a class \(x\delta\) with positive cube has \(x<0\), and (7) gives \(c_2(M)(x\delta)<0\). A compact Kähler manifold with vanishing real first Chern class has nonnegative second-Chern pairing against a Kähler class, by the Ricci-flat Chern–Weil identity. Both cases exclude a Kähler Calabi–Yau nearby fiber.

For the explicit \(2D_n+U\) construction, \(m=D_n^2>0\) and \(DU=2\). The parameter \(r\) is either zero or two: it is two exactly when \(U\) lies between the repeated centers on one cap, or after the repeated center on the cap containing \(U\) when the pair is split. The two possible pairs are

\[
(\delta^3,c_2\delta)=(-4m,2m)
\quad\text{or}\quad
(-4m-2,2m+4).
\]

Thus changing the placement or order cannot repair that construction.

## Scope

The obstruction uses one-dimensional nearby second cohomology. In larger second cohomology, the existence of a nonzero class with the signs in (7) does not contradict Kählerness: that class need not generate a Kähler ray. Repeated rational centers of self-intersection \(-2\) also lie outside the condition \(m\ge0\). Corrections without two numerically equivalent positive-genus centers require a different argument. The theorem closes the remaining placement and order choices for the actual high-genus construction, without excluding every reducible correction of the same normal class.
