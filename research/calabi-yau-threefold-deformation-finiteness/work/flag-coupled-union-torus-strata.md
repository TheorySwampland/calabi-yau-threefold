# Torus strata of the polynomial departure family

Date: 2026-10-16. Status: an exact trivialization of the accepted polynomial family on every coordinate stratum of its three-parameter base. This identifies a limitation of continuing inside that family; it does not exclude deformations transverse to it.

## The open parameter stratum is a product

Let \(\mathscr X\to\mathbf A^3_{r,s,t}\) be the projective family constructed in [the formal-departure note](flag-coupled-union-formal-departure.md). Its residual grading assigns each original variable a degree in \(\mathbf Z^5\), in the coordinate order \((u,E,z_0,z_{18},p)\). The correction characters are

\[
K=(17,0,-16,-1,0),\qquad
H=(-18,0,17,1,0),\qquad
Z=(1,0,-1,-1,1).
\tag{1}
\]

Consequently the parameters have degrees \(-K,-H,-Z\). Every equation of the full polynomial family is homogeneous for this grading. This includes all the higher \(r,s\)-tails; no truncation or change of the accepted family is involved here.

The three characters generate a saturated rank-three sublattice. Indeed, their columns in the coordinates \((u,z_0,p)\) give

\[
\det\begin{pmatrix}
17&-16&0\\
-18&17&0\\
1&-1&1
\end{pmatrix}=1.
\tag{2}
\]

There is therefore an effective three-dimensional subtorus acting freely and transitively on the open parameter stratum \(rst\ne0\). The trivialization is explicit. For a point of that stratum choose the residual torus element

\[
\lambda=(r^{17}s^{16},\ 1,\ r^{18}s^{17},\ 1,\ rst).
\tag{3}
\]

The torus acts on a variable of residual degree \(d\) by multiplication by \(\lambda^d\). On the parameters it acts by

\[
r\longmapsto\lambda^{-K}r=1,\qquad
s\longmapsto\lambda^{-H}s=1,\qquad
t\longmapsto\lambda^{-Z}t=1.
\tag{4}
\]

For example, \(\lambda^{-K}=r^{-1}\), \(\lambda^{-H}=s^{-1}\), and \(\lambda^{-Z}=(rs)/(rst)=t^{-1}\). Scaling the homogeneous variables by (3) therefore identifies the fiber with the fixed fiber \(X_{1,1,1}\). These scalings and their inverses are Laurent monomials in the parameters, so they define an isomorphism over the entire open stratum:

\[
\boxed{\quad
\mathscr X\big|_{(\mathbf G_m)^3}
\cong X_{1,1,1}\times(\mathbf G_m)^3.
\quad}
\tag{5}
\]

The isomorphism comes from a diagonal linear change of the original projective coordinates. In particular, it preserves the polarization and all projective scheme invariants.

## At most eight fiber types

The same argument works on every coordinate stratum. For a fixed zero pattern, replace the zero coordinates by 1 only in formula (3), and use the resulting torus element to normalize each nonzero parameter to 1. A parameter that was zero remains zero. Thus every fiber on that stratum is isomorphic to the fiber whose parameter coordinates are the corresponding zeros and ones.

There are eight zero patterns, hence at most eight polarized fiber isomorphism types in this explicit family. Different patterns may still produce isomorphic fibers; no distinction between all eight is asserted. In particular, the diagonal arc \(r=s=t=\tau\) has constant polarized generic fiber \(X_{1,1,1}\). Its nontrivial content is its degeneration at \(\tau=0\), including the loss of the retained degree-23 quotient.

The exact completed retained-quotient locus \(rst=0\) from the formal-departure note is compatible with this picture: all seven boundary strata retain the fixed quotient, whereas the open stratum does not.

## What the merger changes, and what it leaves fixed

The [component-merger calculation](flag-coupled-union-departure-geometry.md) identifies a cubic cone inside the retained union and an endpoint \(\mathbf P^3\) outside it. Their union deforms to the smooth quartic scroll \(S(1,1,2)\). This is a genuine change of global components across the boundary \(rst=0\).

It does not continue to remove components as the nonzero parameters vary. Equation (5) proves this for the entire fiber, rather than for a selected chart. The independent [\(z_0\)-chart calculation](flag-coupled-union-zero-chart.md) gives nine reduced three-dimensional components. The constant \(b\)-chart has five more. Since \(bz_0=0\) identically, a component meeting one chart cannot meet the other: nonempty open subsets of an irreducible component must intersect. Hence

\[
\#\operatorname{Irr}(X_{1,1,1})\ge14.
\tag{6}
\]

This is a lower bound, since components supported in \(b=z_0=0\) have not been exhaustively classified. The five branches and singular section on the \(b\)-chart persist over the whole base. The \(z_0\)-chart additionally contains a persistent ordinary double crossing, described in the linked chart note. These are actual local singularities of the fiber, not merely singularities of its chosen components.

Thus an additional parameter inside the same open torus orbit cannot smooth this family or reduce its component count. A useful continuation must deform the fixed fiber in a direction transverse to that orbit. The tangent directions of the displayed three-parameter family itself have zero intrinsic class on the open stratum, because (5) trivializes the family there.

The accepted zero global-to-local tangent theorem applies at the central integrated fiber. It does not automatically apply to every new tangent of \(X_{1,1,1}\): tangent spaces and their restriction maps can change under degeneration. Nor does the failure of an individual central smoothing coefficient to extend exclude mixed higher-order effects. The concrete remaining problem is the restriction of transverse deformations of \(X_{1,1,1}\) to its persistent local singularities.

## A transverse continuation that does merge two more branches

The [new \(R_0\)-extension](flag-coupled-union-r0-family.md) realizes one such continuation. It adds only

\[
yB\longmapsto\rho Lz_0,\qquad L=A-x+\frac12y,
\tag{7}
\]

to the full accepted polynomial family, and is flat over \(\mathbf Q[r,s,t,\rho]\). On a specified \(z_0\)-open set, it changes an ordinary crossing \(yB=0\) to \(yB=\rho L\), where \(L\) is a unit. Its generic \(z_0\)-chart has eight components: precisely two of the previous nine merge. The five \(b\)-chart components still persist, giving at least thirteen global components. The new merged component has an ordinary double point, and the whole chart has three branches at that point. Thus this is further geometric progress, with explicit remaining singularities.

The fourth correction character is

\[
R_0=(2,-1,1,0,-2).
\]

Its \(E\)-coordinate \(-1\) makes it independent of the three characters in (1), and the enlarged character lattice is again saturated. Over \(rst\rho\ne0\), retain the four entries of (3) outside the \(E\)-coordinate and replace its \(E\)-entry by

\[
\lambda_E=\frac{r^{50}s^{47}}{\rho t^2}.
\tag{8}
\]

Then \(\lambda^{-R_0}\rho=1\), while the first three parameter normalizations remain unchanged. Consequently this larger family also becomes a product on its open parameter torus. The new merger occurs by crossing \(\rho=0\), transverse to the previous three-parameter orbit; varying four nonzero parameters does not continue to remove its remaining components.

The [opposite-endpoint calculation](flag-coupled-union-r18-extension.md) gives a complementary limitation: the direction \(R_{18}\) cannot be added to the fixed three-parameter cubic jet through mixed order \(\rho rst\). Its exact ambient obstruction survives every allowed lower companion. Thus not every endpoint direction that could interact with the moved \(z_{18}\) extends to this family.

This argument uses only the accepted homogeneous character data and the new chart identifications. It performs no critical-pair or global tangent recalculation.
