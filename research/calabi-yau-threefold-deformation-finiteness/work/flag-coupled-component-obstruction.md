# The obstruction module of the integrated plane component

Date: 2026-10-14. Status: exact characteristic-zero calculation. The component module is rigid, but its degree-zero obstruction space has dimension twelve. Thus vanishing of its obstruction group cannot prove that this component persists through every global deformation.

## Statement

Let \(R=S/I\) be the full homogeneous ring of the [integrated family](flag-coupled-rational-integration.md) at \(t=1\), with all 34 coordinates and all 329 quadratic equations. Let
\[
K=(u-b,A-x,a,y,B,C,v,z_0,\ldots,z_{18},d,p,q,T)\subset S,
\quad J=K/I\subset R.
\]
Here the long-path notation is that of the integrated family; the certificate uses numeric indices for its 19 coordinates. The quotient
\[
M=R/J=S/K=\mathbf k[b,c,x,E]
\]
is the homogeneous coordinate ring of a component \(D\cong\mathbf P^3\).

The following are exact:
\[
\operatorname{ann}_R(J)=hM\cong M(-4),\qquad h=bcxE,
\tag{1}
\]
\[
\operatorname{Ext}^1_R(M,M)=0,
\qquad
\dim_{\mathbf k}\operatorname{Ext}^2_R(M,M)_0=12.
\tag{2}
\]
The boundary where this component meets the union of the other components is the reduced quartic
\[
B=V_D(bcxE).
\tag{3}
\]
The [certificate](flag-coupled-component-obstruction-calculation.py) computes the second group using conormal equations over the polynomial ring \(M\), without constructing a free resolution over \(R\).

## Annihilator and rigidity

Reduction by the specialized monic quadratic basis proves
\[
hK\subset I,\qquad h\notin I.
\tag{4}
\]
The certificate checks all thirty linear generators of \(K\). Therefore \(h\) defines a nonzero degree-four element of \(\operatorname{Hom}_R(M,R)\), and \(R_h=M_h\).

Since the full ring is Gorenstein of dimension four with \(\omega_R\cong R\), and \(M\) is Cohen–Macaulay of the same dimension, canonical-module duality gives
\[
\operatorname{Hom}_R(M,R)\cong\omega_M\cong M(-4).
\]
Its degree-four piece is one-dimensional. Thus the nonzero element \(h\) generates this entire module, proving (1). In a reduced ring the annihilator of a minimal prime is the ideal of the union of the other components, so restriction to \(D\) gives (3).

Applying \(\operatorname{Hom}_R(-,M)\) to \(0\to J\to R\to M\to0\) gives
\[
\operatorname{Ext}^1_R(M,M)\cong\operatorname{Hom}_R(J,M).
\]
Every homomorphism on the right is zero: its source is annihilated by \(h\), whereas \(h\) acts injectively on the polynomial ring \(M\). This proves the first assertion in (2) in every internal degree. The argument concerns module rigidity in a fixed ring and makes no assertion about lifting that module across a deformation of the ring.

## A smaller exact complex

There is a natural graded isomorphism
\[
\operatorname{Ext}^2_R(M,M)
\cong
\operatorname{coker}\left[
\operatorname{Hom}_M(K/K^2,M)
\longrightarrow \operatorname{Hom}_S(I,M)
\right].
\tag{5}
\]
The map sends an infinitesimal motion of the linear subspace \(D\) to the restrictions of the derivatives of the equations of \(R\).

Here is a derivation that does not use Serre duality for the nonperfect module \(M\). Choose the finite Koszul resolution \(P\) of \(M\) over \(S\). Apply the hyper-Ext spectral sequence to \(R\otimes_S P\), and use derived tensor–Hom adjunction. Its second page and target are
\[
E_2^{p,q}
=\operatorname{Ext}^p_R(\operatorname{Tor}^S_q(R,M),M)
\Longrightarrow \operatorname{Ext}^{p+q}_S(M,M).
\]
This is the standard bounded-above-complex hyper-Ext construction in [Stacks Project, Example 21.32.1](https://stacks.math.columbia.edu/tag/07AA). Since \(I\subset K\), its degree-one homology is \(\operatorname{Tor}^S_1(R,M)=I/KI\). The five-term sequence is consequently
\[
\begin{aligned}
0\longrightarrow\operatorname{Ext}^1_R(M,M)
&\longrightarrow\operatorname{Ext}^1_S(M,M)
\longrightarrow\operatorname{Hom}_S(I,M)\\
&\longrightarrow\operatorname{Ext}^2_R(M,M)
\longrightarrow\operatorname{Ext}^2_S(M,M).
\end{aligned}
\tag{6}
\]
The Koszul resolution identifies the first ambient Ext group with \(\operatorname{Hom}_M(K/K^2,M)\cong M(1)^{30}\), and the second with \(M(2)^{435}\). The latter is torsion-free over \(M\). On the other hand, \(\operatorname{Ext}^2_R(M,M)\) becomes zero after inverting \(h\), because \(R_h=M_h\). Thus it is an \(M\)-torsion module, and the last arrow in (6) is zero. The first term is zero by the previous argument. This proves (5).

Equivalently, one can use the 136 ambient linear coordinate derivations in place of the 120 normal motions: the additional 16 directions are derivations of \(M\), and act trivially on the restricted equations.

## Exact calculation

Write the defining quadrics as \(F_g=g-\operatorname{tail}(g)\), using the established monic basis. A degree-zero homomorphism \(I\to M\) assigns an arbitrary quadratic in \(b,c,x,E\) to each of 329 generators. There are \(329\cdot10=3290\) scalar unknowns.

The 6821 pairs of quadratic heads with a shared factor give the linear syzygies by reduction of their cubic S-polynomials. Restricting their coefficients to \(D\) gives 19,887 scalar equations, whose exact rational rank is 3158. Hence
\[
\dim\operatorname{Hom}_S(I,M)_0=3290-3158=132.
\]
Pairs with coprime heads contribute the Koszul syzygies \(F_{g'}e_g-F_ge_{g'}\). Their coefficients vanish on \(D\), so they impose no additional conditions. Together these are a generating syzygy family by the standard monic-basis reduction argument; the calculation therefore computes the entire Hom space.

The restricted coordinate derivatives have rank 120, as also predicted by rigidity and the left side of (6). Equation (5) now gives
\[
\dim\operatorname{Ext}^2_R(M,M)_0=132-120=12.
\]
The certificate retains a sparse representative for every quotient basis vector in `temp/section-ring/coupled-component-obstruction.json`.

Six particularly simple independent representatives send only
\[
F_{bz_0}\longmapsto E^2,\ Ec,\ Ex,\ c^2,\ cx,\ x^2,
\tag{7}
\]
respectively, and send every other generator to zero. These classes are supported at the boundary \(b=0\), which is absent from the previously studied affine chart \(b=1\).

## Meaning for deformation

For a degree-zero ambient first-order deformation \(\phi:I\to R\), the component-lifting obstruction is computed by
\[
\phi\longmapsto
\left[I\xrightarrow{\phi}R\longrightarrow M\right]
\in\operatorname{Ext}^2_R(M,M)_0,
\tag{8}
\]
using (5). The same small complex computes the residual obstruction at each successive small extension after a lift of the component has been chosen to the preceding order. Thus all-order persistence requires vanishing of the obstruction classes actually reached by global families.

The nonzero target alone neither exhibits a global deformation that destroys the component nor proves that any one of its twelve classes occurs as such an obstruction. Conversely, the vanishing of the global tangent image in the previously analyzed local complete-intersection germ does not force (8) to vanish at the other points of \(D\).

The subsequent [global restriction calculation](flag-coupled-component-merger.md) determines the full image: it is one-dimensional, represented by \(F_{bz_0}\mapsto Ex\). An exact global flat family realizes this class and merges \(D\) with its neighboring plane component into a quadric cone. The twelve-dimensional target therefore does detect a failure of component persistence, while the completed germ on \(b=1\) remains unchanged in that family.
