# Ordinary compensation for an SNC divisor

Date: 2026-10-27. Status: logarithmic compensation and a strictness classification for every ordinary flop starting with a reduced simple normal crossings divisor, including a contained center meeting other residue curves. Together with the exact negative-part argument below, a complete history preserving SNC support gives equality-to-nef under the stated initial weighted-defect hypothesis. The deductions await independent mathematical review. The separate [reflexive surface-charge theorem](general-reflexive-flop-discriminant.md) now proves ordinary compensation even after loss of normal crossings.

## Result

Let \(X\dashrightarrow X^+\) be an ordinary Atiyah flop with curves \(C,C^+\), and let \(E\) be a reduced SNC divisor near the whole of \(C\). Use the intrinsic residue cycle

\[
Z_E=\left[
(\Omega_X^1+\mathcal O_Xdf/f)^{**}/
(\Omega_X^1+\mathcal O_Xdf/f)
\right]_2
\]

and the functional \(\Theta_E=c_2(X)+2E^2/3-Z_E\) from the [logarithmic discriminant note](general-log-discriminant-compensation.md). Write

\[
a=\operatorname{mult}_C E,\qquad
b=\operatorname{mult}_{C^+}E^+,\qquad k=EC=b-a,
\tag{1}
\]

\[
Z_E=z_-[C]+Z_{\mathrm{rem}},\qquad
Z_{E^+}=z_+[C^+]+Z_{\mathrm{rem}}^{\mathrm{str}}.
\]

On the common blow-up \(p:W\to X\), \(q:W\to X^+\), with exceptional quadric \(Q\), put

\[
m=Q\widetilde Z_{\mathrm{rem}},\qquad
\kappa=2-\frac23(b-a)^2+z_-+z_+-m.
\tag{2}
\]

Thus, for \(PC=-\delta<0\),

\[
\Theta_EP-\Theta_{E^+}P^+=\delta\kappa.
\tag{3}
\]

**Theorem.** Under the SNC hypothesis,

\[
\boxed{\kappa\ge0.}
\tag{4}
\]

The new assertions concern the two possibilities with \(C\subset E\):

* If exactly one component contains \(C\), then \(\kappa>0\), with no restriction on tangency to the other components or on old residue contact.
* If exactly two components contain \(C\), let \(d\) be the number of their triple points on \(C\), counted with the remaining boundary. Then \(b=d\), \(m=2d\), and \(\kappa=0\) exactly when \(d=2\).

SNC permits no third component to contain a curve. The case \(a=0\) is already the [normal-translation theorem](general-normal-translation-compensation.md). Its zero-cost case requires \(b\ge3\) and \(3\mid b\); in particular its target support is not normal crossings along the new center.

The proof retains the absolute Jacobian, including differentiation along the center. It does not assume that the divisor is homogeneous in the normal directions.

## A center in one component

Write

\[
E=H+D,\qquad C\subset H,\qquad C\not\subset D,
\]

where \(H\) is the unique containing component. It is smooth near \(C\). Set

\[
h=HC,\qquad b_0=h+1,\qquad d=DC,\qquad b=b_0+d.
\tag{5}
\]

The normal quotient

\[
\mathcal O_C(-1)^{\oplus2}=N_{C/X}
\twoheadrightarrow N_{H/X}|_C=\mathcal O_C(h)
\]

shows \(h\ge-1\), so \(b_0\ge0\). For the SNC residue cycle,

\[
Z_E=H\cdot D+Z_D,\qquad z_-=0.
\tag{6}
\]

The curve \(C\) is Cartier on \(H\). Consequently the full contact of \(H\cdot D\) with \(C\) is its intersection number on \(H\), namely \(d\), even when that intersection is tangent. Therefore

\[
m=d+m_D,\qquad m_D:=Q\widetilde Z_D.
\tag{7}
\]

The term \(m_D\) includes contacts at triple points of the original support. It must not be discarded.

## Moving the noncontaining boundary pays its extra contact

Apply the monic normal translation from the [noncontaining-center proof](general-normal-translation-compensation.md#a-monic-equation-near-the-whole-center) to \(D\), leaving \(H\) fixed. This gives a Cartier family

\[
E_\epsilon=H+D_\epsilon
\tag{8}
\]

near the whole center. For sufficiently small parameter, it remains SNC near \(C\): translation preserves the branches of \(D\), and their transversality with \(H\) is open near the compact central configuration.

For a general parameter \(\eta\), \(D_\eta\) meets \(C\) transversely in \(d\) distinct points, and \(Z_{D_\eta}\) misses \(C\). Thus

\[
m_\eta=d,\qquad
Z_{E_\eta}=H\cdot D_\eta+Z_{D_\eta}.
\tag{9}
\]

There is an exact distinction between the two terms in (9). Since \(C\) is Cartier on \(H\), its blow-up on \(H\) is the identity:

\[
\widetilde H\simeq H.
\]

The intersections \(H\cdot D_\epsilon\) are a flat Cartier-divisor family on this fixed smooth surface. Their lifted special fiber has no component equal to \(C\), because \(D\) does not contain \(C\). Pushing this family through \(q\) therefore gives

\[
\operatorname{sp}\bigl((H\cdot D_\eta)^{\mathrm{str}}\bigr)
=(H\cdot D)^{\mathrm{str}}.
\tag{10}
\]

For the other term, the normal-translation cycle calculation gives

\[
\operatorname{sp}\bigl(Z_{D_\eta}^{\mathrm{str}}\bigr)
=Z_D^{\mathrm{str}}+m_D[C^+].
\tag{11}
\]

The coefficient \(m_D\) comes from the exceptional lines in the blow-up of the translated residue branches, with their full contact orders.

The transformed divisors \(E_\epsilon^+\) form a reduced Cartier family near \(C^+\), with constant generic center multiplicity \(b\). Apply the [effective Jacobian specialization construction](general-transverse-residue-transport.md#specialization-of-the-residue-cycle) to this family. Equations (10)–(11) imply

\[
z_+^{\,0}\ge z_+^{\,\eta}+m_D.
\tag{12}
\]

The possible additional vertical torsion in the Jacobian quotient has the favorable sign. No commutation of reflexive hulls with specialization is asserted.

Combining (7), (9) and (12) proves

\[
\boxed{\kappa(E)\ge\kappa(E_\eta).}
\tag{13}
\]

Thus only the transversal configuration in (9) needs a numerical estimate. The argument uses the flat intersections on \(H\), not a translation of the containing component.

## Strictness in the one-component case

Suppose first that \(b_0\ge1\). The [absolute central-multiplicity estimate](general-central-residue-compensation.md#a-generic-multiplicity-bound) gives

\[
2-\frac23(b-1)^2+z_+^{\,\eta}\ge b
\qquad(b\ge2).
\]

Using \(m_\eta=d\), one obtains

\[
\boxed{\kappa(E)\ge\kappa(E_\eta)\ge b-d=b_0\ge1.}
\tag{14}
\]

If \(b=1\), then \(b_0=1,d=0\), and the cost is exactly two, so (14) still holds.

Now let \(b_0=0\), or \(HC=-1\). The strict transform \(H^+\) does not generically contain \(C^+\). Hence the new central residue of \(E_\eta^+\) is that of \(D_\eta^+\). The noncontaining-center estimate supplies

\[
z_+^{\,\eta}\ge\left\lceil\frac23d^2-2\right\rceil
\qquad(d\ge2).
\tag{15}
\]

For \(d=2\), the two distinct leading branches give \(z_+^{\,\eta}=1\). For \(d=0,1\), the central residue is zero. Substitution in (2), followed by (13), yields

\[
\kappa(E)\ge
\begin{cases}
\frac43,&d=0,\\
1,&d=1,\\
\frac13,&d=2,\\
\frac{d-2}{3},&d\ge3.
\end{cases}
\tag{16}
\]

Every entry is positive. This completes the proof for a center contained in exactly one component, including arbitrary original tangency and triple-point contact.

## A center in two components

Write

\[
E=H_1+H_2+D,\qquad C\subset H_1\cap H_2.
\]

Transversality identifies \(C\) with a component of their smooth intersection and gives

\[
N_{C/X}\simeq
\mathcal O_C(H_1)\oplus\mathcal O_C(H_2).
\]

The normal bundle of the ordinary center is \(\mathcal O(-1)^{\oplus2}\), so

\[
H_1C=H_2C=-1.
\tag{17}
\]

Each remaining boundary intersection on \(C\) is transverse, and exactly one branch of \(D\) passes through it; otherwise the source would not be SNC. If \(d=DC\), there are exactly \(d\) such triple points. The residue coefficient of \(C\) is one. At each triple point, the other two pairwise intersection curves each meet \(C\) with order one. Thus

\[
a=2,\qquad b=d,\qquad z_-=1,\qquad m=2d.
\tag{18}
\]

Both \(H_i^+\) generically miss \(C^+\), by (17). The central coefficient \(z_+\) therefore belongs entirely to \(D^+\). Its leading form has the \(d\) distinct old intersection points as roots and is constant along the new center up to a unit. Formula (15) applies directly, without translating the divisor.

For \(d=0,1\), \(z_+=0\). For \(d=2\), \(z_+=1\). Consequently

\[
\boxed{
\begin{aligned}
\kappa&=\frac13 &&(d=0,1),\\
\kappa&=0 &&(d=2),\\
\kappa&\ge\frac{2d-5}{3}>0 &&(d\ge3).
\end{aligned}}
\tag{19}
\]

Together with the previously proved noncontaining case and (14)–(16), this proves (4). \(\square\)

## Geometry of the zero contained step

In the zero case of (19), \(a=b=2\) and \(EC=0\). The two branches through \(C\) are exchanged with the two branches meeting it at the triple points. Near the new center the latter are smooth and transverse: their distinct old intersection points give independent linear normal equations. The former branches are smooth and meet the new center at two distinct points.

One way to see the smoothness is on the common blow-up. Each containing surface has a \((-1)\)-curve \(C\), and its transform contracts that curve to a smooth point. Each transversal branch is blown up at its intersection point with \(C\), and its exceptional line maps isomorphically onto \(C^+\). These local surface descriptions give normal crossings on the target. If the two transversal branches came from the same global component, that component can acquire a self-intersection; global simple normal crossings is not asserted in that case.

The common boundary formula is

\[
p^*(K_X+E)
=K_W+\widetilde E+Q
=q^*(K_{X^+}+E^+).
\tag{20}
\]

Thus these zero steps are log crepant. With four distinct global components, their incidence change replaces the diagonal joining \(H_1,H_2\) by the diagonal joining the two other components. Both morphisms on the common blow-up are blow-ups of boundary strata. This describes the toroidal zero case; it does not force the original directed class to be nef.

## Consequence for a complete SNC history

Take the shared exceptional setup of the [common endpoint identity](general-log-discriminant-compensation.md#a-complete-conditional-compensation-theorem):

\[
L=P_0+N_0,\qquad L|_{\operatorname{Supp}N_0}\equiv0,
\qquad N_0\Theta_{E_0}\ge0.
\]

Assume there is a finite directed ordinary-flop history making \(P_0\) nef, and that the reduced support is SNC on every model in the history, including its final model. There is no further restriction on residue contact. Theorem (4) and the nonnegative common endpoint term give

\[
\boxed{
c_2(X)L
=N_0\Theta_{E_0}
+\Theta_{E_Z}g^*\beta
+\sum_j\delta_j\kappa_j
\ge0.
}
\tag{21}
\]

If equality holds, every directed step has zero cost. A noncontaining zero step would give multiplicity at least three along its new center, contradicting SNC on the next model. The one-component case is strictly positive. Therefore every step is the two-triple-point case (20), with four distinct components if global SNC is to be preserved.

For the actual negative part \(N_0=N_\sigma(L)\), the [contained-history obstruction](general-toroidal-zero-history.md#proof-of-the-contained-history-obstruction) now excludes a nonempty complete zero history. Every zero center is contained in the current support, so numerical triviality of \(L\) on that support persists across every step. At the endpoint, \(P_r\) is nef and \(N_r\) is effective; supportwise triviality makes \(L_r=P_r+N_r\) nef as well. Its actual negative part therefore vanishes. Small modifications preserve the divisorial negative part, giving

\[
\boxed{c_2(X)L=0\Longrightarrow N_0=0,\quad L=P_0\text{ is nef}.}
\tag{22}
\]

No strictly directed step can remain. This uses the exact global decomposition, which is absent from the local zero-cost grid. The existence of an SNC-preserving directed history and the sign of an arbitrary initial weighted logarithmic defect remain hypotheses. Nonnegativity for general non-SNC ordinary intermediate divisors is supplied separately by the [surface-charge theorem](general-reflexive-flop-discriminant.md); this note supplies the sharper SNC classification.
