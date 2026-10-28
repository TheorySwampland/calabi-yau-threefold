# The conormal defect of a multiple non-Cartier fixed prime

Date: 2026-10-28. Status: new local algebra and a precise reduction, awaiting independent review. This note uses the actual-sector conclusions of [source-stable-map-tail.md](source-stable-map-tail.md) and [source-tail-hilbert-limit.md](source-tail-hilbert-limit.md) without changing them. The subsequent [source-transport theorem](source-noncartier-multiple-hessian.md) closes the declared normal-support case; the addendum below explains how its global input overcomes this note's local obstruction.

## Result and scope

Let \(S\subset Y\) be a normal integral full support in the retained actual nodal ideal-kernel setting, with \(Y\) smooth and \(K_Y\simeq\mathcal O_Y\). Let \(A\) be an actual Cartier tangent-limit curve on \(S\), and let \(R\) be a reduced fixed prime occurring in \(A\) with coefficient \(n\ge2\), outside the controlled residual curve. Retain

\[
\omega_A\simeq\lambda|_A,\qquad
\lambda=K_S+A,\qquad \lambda R=0,
\qquad HA\le K.
\tag{N1}
\]

The bounded embedded curve \(A\) does control its intrinsic normal and nilpotent data. It does **not**, by itself, control the zero divisor of the chosen support equation in that normal data. The precise residual quantity is an effective conormal defect \(D_{S,R}\), and on the normalization of \(R\) one has

\[
\boxed{\qquad AR=\deg J_{A,R}-\deg D_{S,R}.\qquad}
\tag{N2}
\]

The line \(J_{A,R}\) is determined by the bounded pair \((A,R)\). The defect depends on \(S\). A bound on \(\deg D_{S,R}\) supplies a lower bound for \(AR\), without asking for a Cartier-index bound. The subsequent global transport argument controls \(AR\) directly in the actual sector and hence also controls this defect there.

The local family below shows why neither the multiplicity, the embedded multiple curve, nor even a Cartier index fixed equal to two controls this defect. It also occurs inside a flat nodal incidence with a constant branch in the nonflat source locus. This is a local obstruction to that proposed proof mechanism, not an actual global ideal-kernel counterexample.

## The conormal reduction

The curve \(A\) is lci in \(Y\), because it is Cartier on the Cartier surface \(S\). Its conormal bundle has the exact sequence

\[
0\longrightarrow\mathcal O_A(-S)
\longrightarrow N_{A/Y}^{\vee}
\longrightarrow\mathcal O_A(-A)\longrightarrow0.
\tag{N3}
\]

At the generic point of \(R\), the normal surface is smooth and the multiplicity assumption gives local equations

\[
I_A=(h,t^n),\qquad n\ge2.
\tag{N4}
\]

The differential of the conormal bundle has generic rank one along \(R\). Write \(\nu:\overline R\to R\) for its normalization, pull back the differential, and saturate its rank-one image in \(\nu^*\Omega_Y^1\). Denote this image line by

\[
J_{A,R}\subset\nu^*\Omega_Y^1.
\tag{N5}
\]

It depends only on the embedded pair \((A,R)\). The first map of (N3), followed by the differential, gives a generically nonzero line map

\[
\nu^*\mathcal O_R(-S)\longrightarrow J_{A,R}.
\tag{N6}
\]

Its zero divisor is \(D_{S,R}\). Hence

\[
\nu^*\mathcal O_R(-S)
\simeq J_{A,R}(-D_{S,R}).
\tag{N7}
\]

The degree of its left side equals \(-SR=AR\), by \(\lambda R=0\), proving (N2).

The bounded pair \((A,R)\) supplies bounded differential sheaves and their images after finite stratification; normalization and saturation give bounded degrees for (N5). Thus (N2) identifies a finite zero-divisor degree, rather than an unspecified normal subline, as the exact remaining datum. At a smooth point of \(R\) where the rank-one conormal image of \(A\) is already a line subbundle, its zero scheme is precisely the restriction of the Jacobian ideal of \(S\) to \(R\). Since \(S\) is normal, these zeros are isolated, but normality alone gives no length bound.

This reduction does not use \(R\) being Cartier or \(\mathbf Q\)-Cartier on \(S\).

## A fixed double curve with arbitrarily large defect

Work in the smooth affine threefold with coordinates \((x,y,z)\). For \(m\ge1\), put

\[
h_m=x^2+y^2+xz^m,\qquad
S_m=(h_m),\qquad R=(x,y),\qquad
A_m=V_{S_m}(x).
\tag{N8}
\]

As an embedded curve in the threefold,

\[
I_{A_m}=(h_m,x)=(x,y^2).
\tag{N9}
\]

Thus the entire embedded double structure \(A_m\) is independent of \(m\). Its reduced support is the same smooth line \(R\), and the Cartier divisor \((x)\) on \(S_m\) has cycle \(2R\).

The gradient of the support equation is

\[
dh_m=(2x+z^m)\,dx+2y\,dy+mxz^{m-1}\,dz.
\tag{N10}
\]

Its only zero on \(S_m\) is the origin. Therefore \(S_m\) is normal: it is a hypersurface, hence Cohen–Macaulay, and it is regular in codimension one. Completing the square gives

\[
\left(x+\tfrac12z^m+iy\right)
\left(x+\tfrac12z^m-iy\right)=\tfrac14z^{2m},
\tag{N11}
\]

so its singularity is of type \(A_{2m-1}\).

The prime \(R\) has Cartier index exactly two. Indeed \(2R=\operatorname{div}(x)\) is Cartier. If \(R\) itself were Cartier at the origin, then \(x\) would be a unit times a square of a local defining equation. But \(x\) has order one in the maximal ideal of the hypersurface local ring, while such a square has order at least two. Hence \(R\) is not Cartier.

The intrinsic differential image of the fixed curve (N9), restricted to \(R\), is generated by \(dx\). On the other hand,

\[
dh_m|_R=z^m\,dx.
\tag{N12}
\]

Consequently

\[
D_{S_m,R}=m[0].
\tag{N13}
\]

This is an unbounded conormal defect with fixed multiplicity two, fixed embedded multiple curve, and fixed Cartier index two. In particular, bounding the index would not repair the component-adjunction argument by itself.

## The numerical adjunction correction

For clarity, the same defect is visible on the minimal resolution. The \(A_{2m-1}\) exceptional locus is a chain \(E_1,\ldots,E_{2m-1}\) of \((-2)\)-curves. The standard affine resolution charts and chain intersection matrix are described in [Asega–De Oliveira–Weiss, Section 3.1](https://link.springer.com/article/10.1007/s40879-025-00810-3). In the coordinates (N11), the strict transform of \(R\) meets the middle curve \(E_m\) transversely once and misses the others.

Solving the intersection equations for the Mumford numerical pullback gives

\[
\pi^{\mathrm{num},*}R=\widetilde R+
\sum_{i=1}^{2m-1}c_iE_i,
\qquad
c_i=\frac12\min\{i,2m-i\}.
\tag{N14}
\]

Indeed, \(\widetilde R E_j=\delta_{jm}\), and direct substitution gives
\(\delta_{jm}-2c_j+c_{j-1}+c_{j+1}=0\), with \(c_0=c_{2m}=0\). Therefore this singularity contributes

\[
R^2-\widetilde R^2=c_m=\frac m2.
\tag{N15}
\]

The resolution is crepant. Thus, in a projective realization with no other defect along a smooth \(R\), the numerical adjunction relation would be

\[
K_SR+R^2=2p_a(R)-2+\frac m2.
\tag{N16}
\]

The correction has the sign that obstructs the desired upper bound for \(-R^2\): substituting \(\lambda R=0\) into (N16) adds \(m/2\) to the right side of the multiple-component identity. Equation (N16) is a local correction computation; no global realization with all actual-kernel hypotheses is claimed.

## Compatibility with local nodal incidence

Let the source coordinates be \((u,v,w)\), retain the parameter coordinates \((x,y,z)\), and choose an integer \(N\ge2\). Define the incidence by

\[
f=u-h_m,\qquad
 g=w(v+x)+h_m^{N-1}u.
\tag{N17}
\]

At the source origin, its transposed fiber is exactly the integral surface \(S_m\), with empty residual curve. The actual first source derivatives restricted to \(S_m\) give the tangent section \(x\) in the \(w\)-direction and zero in the other directions. Its tangent divisor is therefore the fixed embedded double curve (N9).

Eliminating \(u\) gives the original curve family

\[
w(v+x)+h_m^N=0.
\tag{N18}
\]

This is the base change of the standard nodal equation. Every fiber is smooth or a reduced node locally, and the family is flat. Along \(R\), the source origin is a node with nondegenerate source Hessian \(vw\). Its parameter critical value is \(h_m^N\).

There is also an actual local source curve

\[
\Gamma=(u,w)\subset X.
\tag{N19}
\]

Every point of \(\Gamma\) has the same transposed divisorial fiber \(S_m\), because (N17) restricts there to \((-h_m,0)\). Thus \(\Gamma\) is contained in the local nonflat locus. Its tangent direction is the \(v\)-direction, which annihilates the tangent system. At the specified node it is exactly the constant kernel branch. Hence the conormal defect (N13) is compatible with the local configuration left over when one original branch is contained in \(\Sigma\).

The model is affine. It has no asserted projective original curve family, strict projective CY source, distinguished common-point package, or Fourier–Mukai equivalence. In particular its one-dimensional tangent span is not asserted to realize the global residual-free positive-charge sector. It does show that local nodality, normality of the full support, the constant-kernel-branch condition, a fixed nonreduced tangent curve, and a bounded Cartier index do not on their own bound the defect.

## A useful special-case diagnostic

For an isolated primitive ribbon \(A=2R\) with \(R\) smooth, write \(\mathcal N=I_R/I_A\) for its nilpotent conormal line. Intrinsic ribbon duality gives

\[
\omega_A|_R\simeq\omega_R\otimes\mathcal N^{-1}.
\tag{N20}
\]

Thus \(\deg\omega_A|_R=0\) forces \(\deg\mathcal N=2g(R)-2\). The normal conormal sequence in the smooth CY threefold gives

\[
0\longrightarrow J_{A,R}\longrightarrow N_{R/Y}^{\vee}
\longrightarrow\mathcal N\longrightarrow0,
\qquad \deg J_{A,R}=4-4g(R).
\tag{N21}
\]

Combining with (N2),

\[
AR=4-4g(R)-\deg D_{S,R}.
\tag{N22}
\]

When \(A=2R\) is Cartier, \(AR=2R^2\), and the numerical adjunction correction is exactly \(\deg D_{S,R}/2\). This isolates the defect even without a resolution. Bounded intrinsic ribbon data control the first term in (N22), not the second.

## The actual global transport resolves the defect

The [source-transport theorem](source-noncartier-multiple-hessian.md#result), equations (N1)–(N14) there, supplies the global input absent from the local model. Its hypotheses retain the full integral multiplicity-one surface \(S\), the actual proper nodal incidence, \(R\not\subset C\), and \(\lambda R=0\); no Cartierness or multiplicity-one hypothesis on \(R\) is added.

If one original node branch lies in \(\Sigma\), it belongs to a fixed actual source curve \(\Gamma\), with \(\Gamma\times R\subset\mathcal Z\). Moving the source point along that branch preserves the degree of its horizontal divisorial support and keeps \(R\) outside the generic residual. At the generic transported source point the original curves are smooth along \(R\). Their source-gradient minors are sections of a degree-zero line, so a nonzero minor has no zeros and trivializes the pulled-back rank-two conormal bundle. The generically nonzero parameter conormal map to \(\mathcal O_R(-S_\eta)\) then gives

\[
AR=-SR=-S_\eta R\ge0.
\tag{N23}
\]

Thus in this actual \(\Sigma\)-branch case, (N2) also yields \(\deg D_{S,R}\le\deg J_{A,R}\). If both original branch components meet the ordinary open, the frozen stable-map node-retention and symbolic-jet theorems give \(AR\ge-aHR\) for one uniform \(a\). Hence the conormal defect is controlled in that alternative as well.

Summing these primewise bounds on the normal surface, with the already established \(AM\ge0\) for the moving Weil part, gives \(A^2\ge-aK\). The companion theorem consequently removes the multiple-prime Cartier hypothesis for both declared normal-support cases: proper residual intersection, and a whole schematically contained Cartier residual curve whose own normal data are already controlled.

## The local limitation retained

The coefficient-one argument in the frozen tail theorem bounds a support-equation defect using the conductor of the reduced component inside \(A\). Example (N8)–(N13) shows why that local argument does not extend merely by retaining a multiplicity coefficient: its intrinsic ribbon remains unchanged while the chosen support equation acquires an arbitrarily long zero.

The local model is therefore a warning about local-data arguments, not an unresolved obstruction in the actual integral sector now covered by (N23) and its ordinary-branch alternative. It has not been globalized to the proper projective kernel setting, where source transport excludes its putative unbounded degree behavior. Reducible or nonreduced full support, general mixed residual schemes, universal ideal-kernel existence, and unrestricted deformation finiteness remain outside the stated conclusion.
