# Source extension and movement obstruction

Date: 2026-10-27. Status: the actual negative ribbon has reduced contact with the original elliptic curve, the negative quotient degree is an exact cross-Ext dimension against the original small-Chern Serre bundle, and every attempted extension by copies of that bundle is unstable. An explicit noncompact Calabi–Yau model shows that positive normal degree and the symplectic involution do not force movement. These deductions await independent review. No primitive-volume bound or compact counterexample is proved.

## Actual source data

Retain the persistent nonisotropic setting of [source dualizing selection](general-determinant-high-curve-selection.md). The smooth strict source \(X\) has Picard number one and primitive ample free \(H\). Its complete \(H\)-map has symplectic deck involution \(\sigma\), and
\[
d=H^3,\qquad s=h^0(X,H).
\]
The selected smooth elliptic curve \(\Gamma\subset X\) has \(H\Gamma=2\), and its Serre bundle satisfies
\[
0\longrightarrow\mathcal O_X
\xrightarrow{e_0}E
\longrightarrow\mathcal I_\Gamma
\longrightarrow0,\qquad
E\simeq E^*,\qquad Hc_2(E)=2.
\tag{1}
\]
The [actual ACM theorem](general-degree-two-source-selection.md#an-actual-acm-serre-bundle) gives
\[
H^1(X,E(tH))=H^2(X,E(tH))=0
\quad(t\in\mathbf Z),\qquad
h^0(E)=h^3(E)=1.
\tag{2}
\]
The bundle \(E\) is slope semistable of slope zero.

Let \(C\) be a fixed elliptic center supporting a negative quotient of the descended \(G\). Write
\[
H_C=H|_C,\qquad h=\deg H_C,\qquad
P=C\cap\Gamma,\qquad n=\deg P\le4.
\]
Its normal bundle and negative section have the established form
\[
N_{C/X}=A\oplus A^{-1},\qquad
a=\deg A>h+n,\qquad
S_-\subset E_C=\mathbf P_C(N_{C/X}^*).
\tag{3}
\]
The negative-conormal quotient defines the actual ribbon
\[
R=V\!\left(\ker(\mathcal I_C\longrightarrow N_{C/X}^*
\longrightarrow A^{-1})\right)\subset X.
\tag{4}
\]
The involution gives a canonical retraction \(r:R\to C\), with
\[
r_*\mathcal O_R=\mathcal O_C\oplus A^{-1},\qquad
H|_R=r^*H_C.
\tag{5}
\]
Consequently
\[
u:=h^0(R,\omega_R(-H))=a-h>0,\qquad HR=2h.
\tag{6}
\]
The full universal extension is
\[
0\longrightarrow\mathcal O_X^{\oplus u}
\longrightarrow F_R
\longrightarrow\mathcal I_R(H)
\longrightarrow0.
\tag{7}
\]
It is reflexive and \(H\)-stable by the [universal-extension theorem](general-determinant-high-curve-selection.md#selection-by-a-space-of-dualizing-sections), and
\[
d\le4h\left(1+\frac1u\right).
\tag{8}
\]

The bundle on the negative elliptic section splits as
\[
G|_{S_-}=K\oplus Q,\qquad
q:=\deg Q<0,\qquad
\deg K=2h-a-q>0.
\tag{9}
\]
The splitting follows from \(H^1(KQ^{-1})=0\) on the elliptic curve.

## A union cannot amplify an existing selection

There is a numerical obstruction to combining several source curves through only the universal-extension inequality.

**Lemma.** Suppose \(T_1,\ldots,T_m\subset X\), \(m\ge2\), have no common irreducible components and each satisfies a universal-extension inequality
\[
d\le2\left(1+\frac1{u_i}\right)q_i,\qquad
q_i=HT_i,\qquad u_i\ge1.
\]
Any application of the same inequality to their union, with a finite-dimensional generically generating section space of dimension \(v\), gives a weaker numerical bound than at least one of the individual bounds.

**Proof.** The union has degree \(\sum_iq_i\). Put \(q_{\min}=\min_iq_i\). Its bound has right-hand side
\[
2\left(1+\frac1v\right)\sum_iq_i
>2\sum_iq_i\ge4q_{\min}.
\]
The individual curve of degree \(q_{\min}\) already has a right-hand side at most \(4q_{\min}\). This proves the assertion. \(\square\)

The statement allows the curves to meet at finitely many points. Even arbitrarily large additional dualizing cohomology at those intersections cannot overcome the degree increase, because the coefficient in the universal-extension inequality has lower limit two. This does not rule out a different construction that produces a new curve of smaller degree.

## Reduced contact with the original curve

Let \(\mathfrak b_X\) be the base ideal of the source determinant subsystem
\[
W=\operatorname{im}\!\left(
\bigwedge\nolimits^2H^0(X,E(H))^+
\longrightarrow H^0(X,2H)^-
\right).
\]
The [intrinsic alternating-form calculation](general-elliptic-pencil-variation.md#the-trace-norm-is-an-intrinsic-alternating-form) says, in the nonisotropic case,
\[
W|_\Gamma=\mathbf Cw,
\]
where \(w\) vanishes at the four fixed points of \(\sigma|_\Gamma\), each simply. Thus
\[
V(\mathfrak b_X)\cap\Gamma
=\{p_1,\ldots,p_4\}
\]
scheme-theoretically and reduced.

**Proposition.** The ribbon (4) satisfies
\[
\boxed{
\mathfrak b_X\subset\mathcal I_R,\qquad
R\cap\Gamma=P\text{ reduced}.
}
\tag{10}
\]

**Proof.** Work locally along \(C\), with odd normal coordinates \(x,y\), where the quotient onto \(A^{-1}\) selects \(x\). The ribbon ideal is
\[
\mathcal I_R=(y,x^2).
\]
On the blow-up chart \(y=xz\), the negative section has quotient coordinates \(x^2=0,z=0\). A source determinant section is odd and has the form
\[
w_X=x\,\widetilde w(x^2,z,t).
\]
Here \(\widetilde w\) is its corresponding section of \(N\) on the quotient resolution. Since every global section of \(G|_{S_-}\) maps to zero in its negative summand \(Q\), every determinant vanishes on \(S_-\). Thus
\[
\widetilde w(0,0,t)=0,\qquad
w_X\in(y,x^3)\subset(y,x^2).
\]
This proves the first assertion in (10).

The intersection \(R\cap\Gamma\) is consequently a closed subscheme of the four reduced points cut by \(\mathfrak b_X\) on \(\Gamma\). Its support is precisely \(C\cap\Gamma=P\), so it is exactly that reduced scheme. \(\square\)

In particular, the positive normal direction \(A|_p\subset N_{C/X}|_p\) is not the tangent direction of \(\Gamma\) at any \(p\in P\). Otherwise \(\Gamma\) would meet the ribbon with length at least two there.

This also bounds the possible section-space gain from adjoining \(\Gamma\). Put \(T=R\cup\Gamma\). Dualizing
\[
0\longrightarrow\mathcal O_T
\longrightarrow\mathcal O_R\oplus\mathcal O_\Gamma
\longrightarrow\mathcal O_P
\longrightarrow0
\]
on the smooth threefold gives
\[
0\longrightarrow\omega_R\oplus\omega_\Gamma
\longrightarrow\omega_T
\longrightarrow\omega_P
\longrightarrow0.
\]
Since \(H^0(\Gamma,\omega_\Gamma(-H))=0\),
\[
\boxed{
h^0(T,\omega_T(-H))\le u+n\le u+4,\qquad
HT=2h+2.
}
\tag{11}
\]
If a generically generating section space exists on both components, its best possible universal-extension right-hand side is therefore at least
\[
4(h+1)\left(1+\frac1{u+n}\right).
\tag{12}
\]
When \(P\) is empty, all dualizing sections come from \(R\) and vanish generically on the disjoint \(\Gamma\), so that generic-generation hypothesis fails for the union. In general, adjoining \(\Gamma\) adds at most four sections; it gives no unbounded amplification of the original section space.

## Restriction of the small-Chern bundle

The preceding reduced intersection determines one entire eigensheaf of \(E\) on the ribbon.

**Proposition.** As bundles on \(C\),
\[
\boxed{
(r_*(E|_R))^-\simeq\mathcal O_C\oplus A^{-1},
\qquad
(r_*(E(H)|_R))^+\simeq G|_{S_-}.
}
\tag{13}
\]
Consequently
\[
\boxed{
h^1(R,E(H)|_R)=u-q.
}
\tag{14}
\]

**Proof.** The established Serre eigenlines on the center are
\[
E|_C^-\simeq\mathcal O_C(P),\qquad
E|_C^+\simeq\mathcal O_C(-P).
\]
Using the negative character on the nilpotent line \(A^{-1}\), the negative eigensheaf
\[
M_-=(r_*(E|_R))^-
\]
fits
\[
0\longrightarrow A^{-1}(-P)
\longrightarrow M_-
\longrightarrow\mathcal O_C(P)
\longrightarrow0,\qquad
\det M_-=A^{-1}.
\tag{15}
\]

The original section \(e_0\) is a section of \(M_-\). It is nowhere zero as a section of this rank-two bundle. Away from \(P\), this follows from its nonzero restriction to \(C\). At a point of \(P\), (10) makes its local zero ideal on the ribbon the reduced-point ideal \((x,t)\). In an equivariant frame, its two components have the form \((x,t)\), with \(x^2=0\). The negative eigensheaf has local basis consisting of the negative frame and \(x\) times the positive frame, so \(e_0\) has coordinates \((t,1)\) at that point. It is nonzero there as well.

Hence
\[
0\longrightarrow\mathcal O_C
\xrightarrow{e_0}M_-
\longrightarrow A^{-1}
\longrightarrow0.
\]
Its extension group is \(H^1(C,A)=0\), proving the first assertion of (13). The splitting need not be canonical.

For the positive eigensheaf, use the same blow-up chart as in (10). The invariant transformed bundle has frames \(e_+,xe_-\). Restricting to the negative section sets \(x^2=z=0\), exactly the positive eigenspace of the bundle on the ribbon \((y,x^2)\). These identifications respect the transition maps and the restricted \(H_C\) twist. This proves the second assertion in (13).

After twisting the first splitting by \(H_C\), the negative eigensheaf has first cohomology
\[
h^1(H_C\oplus H_CA^{-1})=a-h=u.
\]
By (9), the positive eigensheaf has first cohomology \(-q\). Their sum is (14). \(\square\)

## The exact cross-Ext obstruction

**Theorem.** For the actual universal extension \(F_R\) in (7),
\[
\boxed{
\dim\operatorname{Ext}^1_X(F_R,E)=-q.
}
\tag{16}
\]

**Proof.** Tensor (7) by the locally free \(E\). The ACM vanishings in (2) and
\[
0\longrightarrow E\otimes\mathcal I_R(H)
\longrightarrow E(H)
\longrightarrow E(H)|_R
\longrightarrow0
\]
give
\[
H^2(X,E\otimes\mathcal I_R(H))
\simeq H^1(R,E(H)|_R).
\]
The relevant part of the tensor-extension cohomology sequence is
\[
0\longrightarrow H^2(X,E\otimes F_R)
\longrightarrow H^1(R,E(H)|_R)
\longrightarrow H^3(X,E)^{\oplus u}
\longrightarrow H^3(X,E\otimes F_R)
\longrightarrow0.
\tag{17}
\]
The last group vanishes. Indeed, Serre duality identifies its dual with
\(\operatorname{Hom}(F_R,E)\), which is zero because \(F_R\) is stable of positive slope and \(E\) is semistable of slope zero.

Since \(h^3(E)=1\), equations (14) and (17) give
\[
h^2(X,E\otimes F_R)=(u-q)-u=-q.
\]
Serre duality, with \(E\simeq E^*\), identifies this dimension with \(\dim\operatorname{Ext}^1_X(F_R,E)\). \(\square\)

Thus the remaining negative quotient is an actual global extension obstruction against the original bundle of \(Hc_2=2\). The ACM property supplies (17); it does not make its kernel vanish.

The full universal extension has the additional exact property
\[
\operatorname{Hom}(F_R,\mathcal O_X)
=\operatorname{Ext}^1(F_R,\mathcal O_X)=0.
\tag{18}
\]
The first vanishing follows from stability. For the second, applying \(\operatorname{Hom}(-,\mathcal O_X)\) to (7) makes the map
\[
\mathbf C^u\longrightarrow
\operatorname{Ext}^1(\mathcal I_R(H),\mathcal O_X)
\]
an isomorphism: its components are the full independent basis used in (7).

Combining (18) with (1) and the ideal sequence of \(\Gamma\) gives a more precise form of the gap:
\[
\boxed{
\operatorname{Ext}^1(F_R,E)
\simeq
\ker\!\left[
\operatorname{Hom}(F_R,\mathcal O_\Gamma)
\longrightarrow
\operatorname{Ext}^2(F_R,\mathcal O_X)
\right].
}
\tag{19}
\]
Here
\[
\operatorname{Ext}^2(F_R,\mathcal O_X)
\simeq
\operatorname{coker}\!\left[
H^0(X,H)\longrightarrow H^0(C,H_C)
\right]^*.
\tag{20}
\]
Equation (20) follows from Serre duality, (7), and \(H^0(R,H)=H^0(C,H_C)\). The map in (19) is a global map determined by the original Serre extension. Reduced contact of length at most four does not by itself prove its injectivity.

## Extension by the original bundle is always unstable

The preceding positive-dimensional Ext space cannot be inserted into the earlier stability lemma by replacing \(\mathcal O_X\) with \(E\).

**Proposition.** For every \(p>0\), every extension
\[
0\longrightarrow E^{\oplus p}
\longrightarrow K
\longrightarrow F_R
\longrightarrow0
\tag{21}
\]
is \(H\)-slope unstable.

**Proof.** The nonzero map
\[
\eta:E\longrightarrow\mathcal I_\Gamma
\hookrightarrow\mathcal O_X
\]
has image \(\mathcal I_\Gamma\). By (18), the diagonal map
\[
\eta^{\oplus p}:E^{\oplus p}\longrightarrow\mathcal O_X^{\oplus p}
\]
extends to a map \(K\to\mathcal O_X^{\oplus p}\). Its image contains \(\mathcal I_\Gamma^{\oplus p}\), so it has rank \(p\) and first Chern class zero. Its kernel \(K_0\) is saturated in \(K\) and satisfies
\[
\operatorname{rk}K_0=u+1+p,\qquad c_1(K_0)=H,
\]
whereas
\[
\operatorname{rk}K=u+1+2p,\qquad c_1(K)=H.
\]
Consequently
\[
\mu_H(K_0)=\frac d{u+1+p}
>\frac d{u+1+2p}=\mu_H(K).
\tag{22}
\]
This proves the assertion. \(\square\)

This obstruction applies to the universal extension by all the classes in (16), as well as to any chosen subspace. It is stronger than a failure to prove stability. The original \(E\) also has the nonzero nilpotent endomorphism \(e_0\eta\), so simplicity of \(E\) is unavailable.

## Positive normal degree does not force movement locally

There is an explicit algebraic Calabi–Yau neighborhood in which arbitrarily many positive normal directions are all obstructed cubically.

**Proposition.** Let \(C\) be a smooth elliptic curve and \(A\) a line bundle of degree \(a>0\). There exists a smooth quasiprojective threefold \(M\), with \(K_M\simeq\mathcal O_M\), and a symplectic involution whose fixed locus is \(C\), such that
\[
N_{C/M}\simeq A\oplus A^{-1}
\]
and the embedded Hilbert germ of \(C\) is
\[
\boxed{
\operatorname{Spec}
\mathbf C[z_1,\ldots,z_a]/(z_1^3,\ldots,z_a^3).
}
\tag{23}
\]
In particular, the curve has no nonconstant embedded deformation despite its \(a\)-dimensional tangent space.

**Proof.** Let \(\pi:\operatorname{Tot}(A)\to C\), with tautological fiber coordinate \(x\). A class
\[
\kappa\in H^1(C,A^{-4})
\]
defines an affine-line torsor over \(\operatorname{Tot}(A)\), under \(\pi^*A^{-1}\), with cocycle \(\kappa x^3\). Denote its total space by \(M\). In local coordinates its transition maps have the form
\[
x_j=g_{ij}x_i,\qquad
y_j=g_{ij}^{-1}y_i+\beta_{ij}x_i^3.
\tag{24}
\]
The cocycle is zero to third order along \(x=0\), so \(x=y=0\) gives a distinguished copy of \(C\), with the displayed normal bundle.

The morphism \(M\to C\) is affine and locally a smooth affine-plane bundle; hence \(M\) is smooth and quasiprojective. If \(\eta\) is a nowhere-vanishing differential on \(C\), the local forms
\[
dx_i\wedge dy_i\wedge\eta
\]
glue: the fiber Jacobian of (24) has determinant one, and base-derivative terms disappear after wedging with \(\eta\). Thus \(K_M\) is trivial. The involution
\[
(x,y)\longmapsto(-x,-y)
\]
respects the cubic transition and preserves the volume form. Its fixed locus is exactly the zero section \(C\).

Every infinitesimal embedded deformation of \(C\) remains a section of \(M\to C\). Indeed, the projection on the special fiber is an isomorphism; for an Artinian deformation, properness, the fiberwise isomorphism, and Nakayama's lemma make the induced projection an isomorphism as well. Such a section first chooses
\[
s\in H^0(C,A).
\]
It lifts to the affine torsor exactly when
\[
\kappa s^3=0\quad\text{in }H^1(C,A^{-1}).
\tag{25}
\]
A lift, if it exists, is unique because \(H^0(C,A^{-1})=0\). The same description holds over every local Artinian base, so (25) gives the exact embedded deformation germ, with no omitted higher obstruction.

Serre duality identifies
\[
H^1(C,A^{-4})=H^0(C,A^4)^*,
\qquad
H^1(C,A^{-1})=H^0(C,A)^*.
\]
Choose \(a\) distinct points whose evaluation map
\[
H^0(C,A)\longrightarrow\bigoplus_{\nu=1}^a A|_{p_\nu}
\]
is an isomorphism. Such points exist because a general divisor \(D\) of degree \(a\) has \(A(-D)\) nontrivial of degree zero. After trivializing the fibers, let \(z_\nu\) be the resulting coordinates on \(H^0(C,A)\). Choose \(\kappa\) as the sum of the corresponding evaluation functionals on \(H^0(C,A^4)\). Then
\[
\langle\kappa,s^4\rangle=\sum_{\nu=1}^a z_\nu^4.
\]
Under the second duality above, the cubic map in (25) has coordinates \(z_\nu^3\). This proves (23). \(\square\)

The model is noncompact and has a retraction onto an elliptic curve. It does not realize the compact strict source, its primitive complete \(H\)-map of degree two, or the prescribed global section algebra. It proves the narrower point needed here: unstable normal splitting and the actual sign of a symplectic involution do not force a family. A movement argument must use an additional global property of the source.

## Remaining requirement

The source route now has a specific obstruction rather than an unproved automatic-vanishing claim. Eliminating the exceptional negative section through the original small-Chern bundle would require injectivity of the map in (19), or another global constraint implying the cross-Ext group in (16) vanishes. The extension construction (21) cannot supply that vanishing, because it is always unstable.

Combining already-selected curves does not strengthen the universal-extension bound, and adjoining the original \(\Gamma\) adds at most four dualizing sections. Local normal instability does not force movement, as (23) shows. The complete polarization and multiplication algebra remain possible sources of the missing global constraint, but no upper degree bound, covering family, or primitive-volume bound is proved here.
