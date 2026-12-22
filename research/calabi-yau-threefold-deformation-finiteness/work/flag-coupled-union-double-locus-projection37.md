# The complete generic double-locus projection

Date: 2026-10-16. **Batch37 draft; paused at the research owner's request.** The complete projection below is proved. Global compatibility further compresses its target to one constant, but attainability of that constant remains unresolved. This draft does not claim a nonzero global opening or a new flat family.

This note identifies the entire global first-order opening target along both generic double-locus branches of the actual [five-parameter family](flag-coupled-union-chi-family.md). The map factors through precisely nineteen specified coefficients before their global compatibility is imposed; this is a complete target description, not a nineteen-coefficient ansatz for the global deformation.

## Intrinsic local target

Work over \(k=\mathbf Q(r,s,t,\rho,\chi)\). On \(z_0=1\), with \(B\) invertible, put

\[
w=z_1/r,\quad W=w-1,\quad D=B-\rho/2,\quad
X=Bx,\quad Y=By,\quad \alpha=\rho\chi/r.
\]

Multiplying the two accepted chart equations by \(B\) gives the exact local complete intersection

\[
Q=YD-\rho XW+\alpha C^2,\qquad G=YC.
\tag{1}
\]

Its two double-locus branches are

\[
\Sigma_X=(Y,C,X),\qquad \Sigma_W=(Y,C,W).
\tag{2}
\]

On the generic open of \(\Sigma_X\), the coordinate \(W\) is a unit and \(Q_X=-\rho W\) eliminates the first equation direction from the Jacobian cokernel. What remains is the ordinary product equation \(YC\), whose \(T^1\) is

\[
\mathcal O_{\Sigma_X}e_G.
\]

On the generic open of \(\Sigma_W\), the unit derivative \(Q_W=-\rho X\) gives the same identification with \(\mathcal O_{\Sigma_W}e_G\). Thus the two generic opening functions are exactly the restrictions of the correction to \(G\). No coefficient of the first equation supplies an additional generic opening direction.

Let \(\phi:I\to R\) be an arbitrary homogeneous global embedded first-order deformation, and write \(g_\phi=\phi(yC)\) for its raw quadratic tail. Since \(G=B(yC)\), its normalized local correction is \(B g_\phi\). Coordinate derivatives of \(yC\) vanish on \(y=C=0\), and changes of the equation basis add multiples of the vanishing equations. These branch restrictions therefore descend to the intrinsic global-to-local tangent map.

## A single boundary thickening removes every pure path coefficient

Set \(h=rs\) and define

\[
Z_0(w)=1,\qquad
Z_i(w)=r h^{i-1}w(w-1)^{i-1}\quad(1\le i\le18).
\tag{3}
\]

The actual \(\Sigma_X\) chart has \(x=A=y=C=E=0\), all other core coordinates zero, and \(z_i=Z_i(w)\). Its only nonzero homogeneous coordinates are \(B,z_0,\ldots,z_{18}\).

There is also a global infinitesimal boundary curve obtained by setting

\[
B=0,\quad C=\delta,\quad \delta^2=0,\quad
z_i=Z_i(w),
\tag{4}
\]

with every remaining core coordinate zero. The new substitution in the [projection helper](flag-coupled-union-double-locus-projection37-calculation.py) checks all 329 actual equations and gives zero. In particular the formula includes the actual endpoint \(z_{18}\); it does not truncate the long path.

Apply \(\phi\) to the unchanged exact cone syzygy

\[
B(yE)-C(yC)-y(BE-C^2)=0.
\]

On (4) it gives \(\delta g_\phi=0\) in \(k[w,\delta]/(\delta^2)\). Hence the \(B\)-independent part of \(g_\phi|_{\Sigma_X}\) vanishes identically in \(w\).

The fixed standard quadratic basis has exactly 57 monomials with nonzero restriction to \(\Sigma_X\): \(B^2\), nineteen terms \(Bz_i\), and 37 pure path terms. The latter are the squares \(z_i^2\) and consecutive products \(z_i z_{i+1}\). Their images have distinct degrees \(0,1,\ldots,36\) in \(w\), with nonzero leading coefficients. Thus their restrictions are linearly independent, and the thickening proves the coefficientwise statement

\[
[g_\phi]_{z_i^2}=0\quad(0\le i\le18),\qquad
[g_\phi]_{z_i z_{i+1}}=0\quad(0\le i\le17).
\tag{5}
\]

This kills the entire pure path contribution, including all possible cancellations. The earlier [boundary obstruction](flag-coupled-union-attachment-syzygies.md) already gives \([g_\phi]_{B^2}=[g_\phi]_{xB}=0\), and the [complete four-row obstruction](flag-coupled-union-ab-obstruction36.md) gives \([g_\phi]_{AB}=0\). Those accepted calculations are not repeated here.

## Exact nineteen-coefficient map on both branches

Define

\[
c_i=[g_\phi]_{Bz_i}\quad(0\le i\le18),\qquad
P_\phi(w)=c_0+\sum_{i=1}^{18}c_i r h^{i-1}w(w-1)^{i-1}.
\tag{6}
\]

Equations (3)–(5) and the accepted \(B^2\) obstruction prove

\[
g_\phi|_{\Sigma_X}=B P_\phi(w).
\tag{7}
\]

On \(\Sigma_W\), one has \(w=1,A=x,z_0=1,z_1=r\), and \(z_i=0\) for \(i\ge2\). There are fourteen raw standard quadratic terms before applying compatibility. The earlier boundary argument kills their whole \(B\)-independent projection, while the \(B^2,xB,AB\) coefficients vanish by the accepted obstructions. Therefore

\[
g_\phi|_{\Sigma_W}=B(c_0+rc_1)=B P_\phi(1).
\tag{8}
\]

Consequently the entire pair of normalized generic opening functions is

\[
\boxed{\quad
\phi\longmapsto
\left(B^2P_\phi(w),\ B^2P_\phi(1)\right).
\quad}
\tag{9}
\]

The factor \(B^2\) is a unit on the chart. The nineteen polynomials in (6) have distinct degrees \(0,\ldots,18\), so they form a basis of \(k[w]_{\le18}\). Thus vanishing of all nineteen \(c_i\) is equivalent to vanishing of the generic opening on \(\Sigma_X\); it also forces vanishing on \(\Sigma_W\). The second branch supplies the evaluation at \(w=1\), rather than another independent set of coefficients.

Every companion on every global equation is still allowed in this factorization. At the deeper intersection \(X=W=0\), the complete local \(T^1\) can have additional behavior; (9) is the full image on the two generic double-locus strata, not a description of that entire deeper module.

## Completed compression and unresolved constant

The companion [global image draft](flag-coupled-union-double-locus-image37-draft.md) proves that the actual endpoint syzygies force \(P_\phi(w)\) to be constant. Its complete nineteen-target calculation therefore reduces (9) to

\[
\operatorname{im}\subseteq k\cdot(B^2,B^2).
\]

Whether this image is zero or one-dimensional remains open. A new central tangent \(\theta\), with corrections \(AC\mapsto B^2\) and \(AE\mapsto BC\), suggested the actual four-head candidate

\[
AC\mapsto B(B-\rho z_0/2),\quad
AE\mapsto C(B-\rho z_0/2),\quad
yC\mapsto\rho Bz_0,\quad yE\mapsto\rho Cz_0.
\]

The completed new first-order check selected 109 actual dependency pairs and found 34 nonzero residual coefficients. The first includes \(-st\chi BCz_1\) at \((xz_1,xz_{18})\). Thus this four-head candidate is not a global tangent; failure of this candidate does not prove that the remaining constant is obstructed with arbitrary companions. No further companion search was started before the pause.

A separate small character calculation had already found the feasible parameter weights \((1,1,1,1,92,1)\) for \((r,s,t,\rho,\chi,\theta)\), using the functional \((0,-61,-2,33,30)\) and the character relation \(\theta+\rho=r+s\). No variable-order audit, termination certificate, or flatness calculation was run for this proposed extension.

## Calculation record

The new helper checks exactly one 329-equation boundary substitution and constructs the complete restriction map from the fixed 266 standard quadratic tails. It exports all nineteen target head/tail indices, the global slot indices, and their branch polynomials to `temp/section-ring/coupled-union-double-locus-projection37.json`.

The first execution passed the substitution and all map assertions, then stopped while serializing a SymPy integer. The exporter was corrected and the map was saved with `--projection-only`, without repeating the passed substitution. A subsequent read of the saved map checked the distinct degrees \(0,\ldots,36\) of the 37 path terms. The promoted helper also passes syntax validation. No previous flatness or tangent-image computation was repeated.
