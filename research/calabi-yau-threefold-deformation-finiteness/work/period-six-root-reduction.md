# A subdivided six-conifold side reduces to a MUM five-conifold attachment

Date: 2026-10-16. Batch 35. Consider a stable degeneration containing the actual constant six-conifold cut of [the six-side construction](period-six-constant-carrier.md). Its component adjacent to the finite boundary must have zero outer arrow, even when the six-side subdivides. All outer energy then lies on the root of one five-conifold branch. Its exact boundary must be a positive regular MUM.

This is a reduction of a degeneration in which this cut occurs. It does not show that every degeneration of the ten-puncture family contains the cut, identify the remaining five-factor Hurwitz orbit, or solve the MUM attachment.

## Setting

The six-side has the constant peripheral tuple

\[
(W,D,R,S,U,V,F),\qquad F=(WD)^{-1},
\qquad F^6=I,
\qquad \chi_F(X)=(X-1)^2\Phi_6(X).
\tag{1}
\]

Call its component adjacent to \(F\) the root \(Y\). The opposite branch contains the original MUM \(T_n\) and three original conifolds. The accepted [TC3 branch theorem](period-global-tc3-budget.md) gives zero outer arrow on every component of that complementary branch. Its top character at \(F^{-1}\) is one, so finite-node matching gives top character one at \(F\) on \(Y\).

The global outer energy is one. Therefore the sum of the outer degrees on the six-side is one.

All transported vanishing vectors inside this constant side lie in the invariant lattice

\[
\Lambda=3\mathbf Zp+\mathbf Zr+\mathbf Zw+\mathbf Zd
\tag{2}
\]

in the integral symplectic basis \((p,r,w,d)\). They also preserve the quadratic refinement of the full family. These restrictions apply to actual transported factors, independently of their order.

## Every proper branch of size at most four has zero outer energy

A conifold-only branch with at most three original marks has a common fixed vector, and every component in it has zero outer arrow.

For four marks, dependent vanishing vectors give the same conclusion. If the four vectors are independent, their determinant is divisible by three by (2). The quasi-unipotent four-factor determinant bound forces determinant three and characteristic polynomial \(\Phi_3^2\). The full family's quadratic refinement excludes that polynomial. This is the [constant-side specialization of the generic four-conifold filter](period-six-constant-carrier.md#a-conditional-reduction-to-five-conifolds).

Consequently, within this six-side,

\[
\boxed{\text{a branch with at most four original conifolds has zero outer energy}.}
\tag{3}
\]

This is stronger than the general full-family four-conifold bound. It uses the invariant lattice (2), which belongs to this actual constant side.

For any branch in (3), its top line is flat on every component. Each original conifold has top character one. Multiplying the flat top-holonomy relations over the branch and cancelling the internal node terms gives external top Chern holonomy one. This uses the accepted [small-branch holonomy argument](period-exterior-k-zero-outer.md#a-small-conifold-branch-has-trivial-top-character), with the same cancellation valid for the four-mark zero-outer case. No identification with the opposite carrier's top weight at an arbitrary mixed quasi-unipotent node is used here.

## A positive root would be absolutely irreducible

First record a consequence of the new [constant original-MUM finite-cluster theorem](period-mum-finite-cluster-constant.md). At least the component carrying the original MUM is constant. Its defect

\[
\delta_v=\kappa_v-2b_v,\qquad \kappa_v=m_v-2\ge1,
\]

is therefore at least one. The accepted [global defect identity](period-global-carrier-budget.md#a-global-defect-of-two) is \(\sum_v\delta_v=2\).

If a positive-outer component had \(\beta=0\), then \(b=-a\), and its defect would be

\[
\delta=\kappa+2a>1.
\]

It is distinct from the constant MUM component. Their two defects would already exceed two. Thus, in the present actual degeneration,

\[
\alpha\ne0\quad\Longrightarrow\quad\beta\ne0.
\tag{4}
\]

Both arrows nonzero give a regular length-four Higgs chain. The centralizer of a regular nilpotent has no nontrivial idempotent, so the corresponding semisimple local system is absolutely irreducible. The new [finite TC3 attachment lemma](period-tc3-attachment-without-energy.md#hodge-data-needed-on-a-positive-h6-root) records this argument without requiring a retained original conifold on the component.

Suppose now that \(Y\) has positive outer arrow. A detached branch containing all six conifolds would leave \(Y\) with only two special points, contrary to stability. If a detached branch contains five, the only remaining mark is one original conifold on \(Y\), and its tuple is

\[
(F,\tau_a,(F\tau_a)^{-1}).
\tag{5}
\]

The two-dimensional plane \(\ker(F-I)\) meets \(a^\perp\) in a nonzero real subspace. Every vector in that intersection is fixed by both \(F\) and \(\tau_a\). The fixed-vector theorem makes the whole root in (5) zero outer, a contradiction.

Hence every child of a positive root has at most four original conifolds. By (3), all such children have zero outer energy, and the root itself has

\[
a_Y=1.
\tag{6}
\]

It is absolutely irreducible by (4). It is attached through the exact finite edge \(F\) to a zero-outer \(TC^3\) branch with top character one. These are exactly the hypotheses of the new [energy-independent finite attachment theorem](period-tc3-attachment-without-energy.md#statement). That theorem excludes the configuration.

Therefore

\[
\boxed{\alpha_Y=0.}
\tag{7}
\]

No value of \(b_Y\) was assumed. In particular, the unsplit value \(13/6\) is not transferred to a subdivided root.

## Exactly one five-conifold branch carries the outer energy

By (7), all outer energy one lies in children of \(Y\). By (3), any positive child contains at least five original conifolds. There are only six conifolds, so there is exactly one positive child. It cannot contain all six by stability. Thus it contains exactly five.

The remaining conifold must lie on \(Y\): a detached branch with one original mark and one attachment is unstable. Therefore \(Y\) is exactly the three-point component (5). Put

\[
Q=F\tau_a.
\tag{8}
\]

The component on the five-conifold side adjacent to \(Q\) carries all outer energy one. Indeed, every proper child has at most four conifolds and satisfies (3), while a child containing all five would make that component unstable. By (4), this positive component is absolutely irreducible. The bounded integral-lattice lemma retains its exact peripheral Jordan type, including that of \(Q\).

Thus the reduction controls the location of the positive component even if zero-outer descendants remain inside the five-conifold branch.

## The boundary is regular MUM

Write

\[
F=I_2\oplus
\begin{pmatrix}1&-1\\1&0\end{pmatrix},
\qquad
a=(x,z,y,h)^t,
\qquad
a_E=(x,z,0,0)^t,
\qquad
e=y^2-yh+h^2.
\]

The exact [boundary spectral calculation](period-six-constant-carrier.md#the-exact-boundary-of-the-five-conifold-branch) gives

\[
\chi_Q(X)=(X-1)^2\bigl(X^2-(1+e)X+1\bigr),
\qquad e\in\{0,1\}.
\tag{9}
\]

For \(e=0\), \(a=a_E\ne0\) and

\[
Q^6=I+6a_Ea_E^tJ.
\tag{10}
\]

The new [mixed-boundary exclusion](period-six-zero-root-mixed-exclusion.md#mixed-case) applies to the retained positive root just obtained. It excludes (10).

For \(e=1\),

\[
(Q-I)^4=0,\qquad (Q-I)^3=a_Ea_E^tJ.
\tag{11}
\]

If \(a_E=0\), the exact boundary is a negative rank-one transvection. Its retained sign is incompatible with a polarized positive component. Hence

\[
\boxed{e=1,\qquad a_E\ne0,\qquad Q\text{ is a positive regular MUM}.}
\tag{12}
\]

Its cubic content is \(\gcd(x,z)^2\). Equation (12) is a necessary exact boundary class; it does not assert that every vector satisfying it belongs to the actual six-factor Hurwitz orbit.

On \(Y\), the semisimplification is a trivial outer plane plus the nonconstant rank-two middle system described in [the remaining-boundary calculation](period-six-zero-root-mixed-exclusion.md#remaining-boundary). Therefore \(Y\) cannot belong to the original MUM finite cluster, all of whose components are constant. At least one exact infinite-order edge lies on the complementary \(TC^3\) path from \(Y\) to the original MUM.

## Remaining problem

The only residual H6-side shape has a zero-outer three-point root \((F,\tau_a,Q^{-1})\), a positive five-conifold component with the regular MUM boundary (12), and a complementary \(TC^3\) path containing an infinite-order edge. Zero-outer children of the five-conifold component are still permitted.

The proof does not transfer a Jordan block or a polarized flag across that infinite edge. It also does not identify the five individual factors with the earlier solved five-conifold tuple. Those are the remaining attachment and orbit questions.

This note assembles new batch-35 deductions and the indicated accepted inputs. The new companion algebra certificate belongs to the finite attachment lemma; no earlier certificate is rerun.
