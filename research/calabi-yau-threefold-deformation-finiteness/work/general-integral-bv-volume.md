# Integral BV torsion and primitive volume

Date: 2026-10-25. Status: an intrinsic integral volume formula and a limitation of the compact-exact categorical route. Independent mathematical review remains pending. No universal volume bound or infinite family of Calabi–Yau deformation classes is proved.

Continuation: [boundary equivariance and asymptotic convexity](general-boundary-equivariant-obstruction.md) shows that higher differentials in the boundary circle-action Borel sequence absorb the torsion, and that the actual contact boundary is not asymptotically dynamically convex. Neither the torsion-free Borel limit nor the usual ADC filling framework supplies a bound on the primitive volume.

## Result

Let \(X\) be a smooth strict projective Calabi–Yau threefold, and let \(S\subset X\) be a smooth irreducible ample divisor satisfying

\[
\operatorname{Pic}(X)=\mathbf Z[S].
\tag{1}
\]

Equivalently, the actual smooth affine chart \(U=X\setminus S\) is factorial. Give \(U\) its standard exact symplectic structure and the integer grading induced by a volume form extending without zero or pole to \(X\). Write

\[
d=S^3,\qquad c=c_2(X)S,\qquad r=d+c-3.
\tag{2}
\]

The integral Batalin–Vilkovisky operator has

\[
\boxed{
\Delta:SH^5(U;\mathbf Z)\longhookrightarrow SH^4(U;\mathbf Z),
\qquad
\operatorname{coker}\Delta\simeq\mathbf Z\oplus\mathbf Z/d.
}
\tag{3}
\]

Thus the primitive cube itself, rather than only the sum \(d+c\), is recovered by

\[
\boxed{
d=\left|\operatorname{Tor}\operatorname{coker}
\bigl(\Delta:SH^5(U;\mathbf Z)\to SH^4(U;\mathbf Z)\bigr)\right|.
}
\tag{4}
\]

The free summand in (3) need not have a preferred splitting. The torsion subgroup and its order are intrinsic to the graded integral BV structure. This concerns an incoming BV cokernel; it does not identify BV homology or assert anything about \(\Delta:SH^4\to SH^3\).

## The primitive integral lattice

The exponential sequence gives \(H^2(X;\mathbf Z)\simeq\operatorname{Pic}(X)\). Since \(b_1(X)=0\), the torsion term \(\operatorname{Ext}(H_1(X;\mathbf Z),\mathbf Z)\) in the universal coefficient sequence and (1) imply

\[
H_1(X;\mathbf Z)=0.
\tag{5}
\]

Integral Lefschetz gives \(H_1(S;\mathbf Z)=0\) and a saturated inclusion \(H^2(X;\mathbf Z)\hookrightarrow H^2(S;\mathbf Z)\). Consequently

\[
L=H^2(S;\mathbf Z)
\tag{6}
\]

is a free unimodular intersection lattice, and

\[
h=[S]|_S=c_1(K_S)\in L
\tag{7}
\]

is primitive, with \(h^2=d>0\). Simple connectivity is not needed.

For the unit normal circle bundle \(\pi:Y\to S\), the integral Gysin sequence gives

\[
H^2(Y;\mathbf Z)=L/\mathbf Zh,\qquad
H^3(Y;\mathbf Z)=h^\perp,
\qquad H^1(Y;\mathbf Z)=H^4(Y;\mathbf Z)=0.
\tag{8}
\]

These groups are free. The map \(\pi_*:H^3(Y)\to H^2(S)\) identifies the source with \(h^\perp\), while \(\pi^*:H^2(S)\to H^2(Y)\) is the quotient map.

## The low-degree BV map has no correction ambiguity

The degeneration argument in [intrinsic affine rank](general-intrinsic-affine-rank.md) works here with integral coefficients. The winding-one unit has an integral closed log-PSS lift, every other winding-one generator has differential target above the affine cohomological dimension, and multiplication generates all windings. Since \(U\) has the homotopy type of a three-dimensional CW complex, \(H^{\ge4}(U;\mathbf Z)=0\).

The degree shift of winding \(v\) is \(2v\). Therefore the resulting filtration gives

\[
SH^5(U;\mathbf Z)\simeq H^3(Y;\mathbf Z)t,
\qquad
0\longrightarrow H^2(Y;\mathbf Z)t
\longrightarrow SH^4(U;\mathbf Z)
\longrightarrow\mathbf Zt^2\longrightarrow0.
\tag{9}
\]

Both groups are free. There is no ordinary-cohomology summand in either degree.

For one smooth boundary, the logarithmic BV operator at winding one is the circle action, or equivalently

\[
\Delta_{\log}(\alpha t)=\pm\pi^*\pi_*(\alpha)t.
\tag{10}
\]

[Ganatra–Pomerleano, Definition 3.19, Corollary 4.31 and Remark 4.32](https://arxiv.org/pdf/1611.06849#page=49) establish BV compatibility with log-PSS for every primitive admissible class of a single smooth divisor, permitting a bounding cochain. Their coefficient convention includes \(\mathbf Z\). Here winding one is admissible: normalizing \([\omega]=[S]\), every positive-area integral spherical class has integral area at least one, and a class of area one cannot split into two positive-area classes.

For \(\alpha\in H^3(Y)\), the degree-five log-PSS obstruction lies in \(H^6(U)=0\), and ambiguity of its lift lies in \(H^5(U)=0\). The degree-four output has no ambiguity because \(H^4(U)=0\). Thus (10) computes the actual map in (9), including integral information. Under (8), it is precisely

\[
h^\perp\longrightarrow L/\mathbf Zh,\qquad x\longmapsto[x],
\tag{11}
\]

up to an overall sign. No statement about higher-winding BV corrections is required.

## The cokernel is cyclic of order the cube

Map (11) is injective because \(h^2>0\). Its cokernel is

\[
L/(h^\perp+\mathbf Zh).
\tag{12}
\]

Unimodularity and primitivity imply that \(x\mapsto(x,h)\) maps \(L\) onto \(\mathbf Z\), with kernel \(h^\perp\). The image of \(\mathbf Zh\) is \(d\mathbf Z\). Hence (12) is \(\mathbf Z/d\). Quotienting (9) by the image of \(\Delta\) gives

\[
0\longrightarrow\mathbf Z/d
\longrightarrow\operatorname{coker}\Delta
\longrightarrow\mathbf Z\longrightarrow0,
\tag{13}
\]

which splits as an abelian-group extension. This proves (3).

The Smith normal form of \(\Delta\) has \(r-1\) entries equal to one and one entry equal to \(d\). Consequently its reduction modulo a prime \(p\) has

\[
\dim_{\mathbf F_p}\operatorname{coker}(\Delta\bmod p)
=1+\mathbf 1_{p\mid d},\qquad
\dim_{\mathbf F_p}\ker(\Delta\bmod p)=\mathbf 1_{p\mid d}.
\tag{14}
\]

This also describes the BV map with \(\mathbf F_p\) coefficients: the integral symplectic cohomology groups in degrees four, five and six are free, so coefficient change introduces no additional terms in these degrees. Rational BV rank alone loses this information.

## Compact exact objects miss the relevant degree

The standard open–closed map from compact exact objects of the wrapped Fukaya category factors through compactly supported cohomology. This factorization is stated in [Ganatra, introduction setup (3)](https://arxiv.org/pdf/1912.13510#page=3); its geometric constructions allow integral coefficients, as specified in Section 1.4.

In the present chart, integral Gysin gives \(H^2(U;\mathbf Z)=0\), and \(H_1(U;\mathbf Z)=0\). For the latter assertion, use compact-support duality for the affine complement to identify \(H_1(U)\) with \(H^5(X,S)\): the map \(H^4(X)\to H^4(S)\simeq\mathbf Z\) is onto because \([S]\) is primitive, and \(H^5(X)\simeq H_1(X)=0\). The universal coefficient theorem then implies that \(H_2(U;\mathbf Z)\) is finite. Thus

\[
H_c^5(U;\mathbf Z)=0,\qquad
H_c^4(U;\mathbf Z)\simeq H_2(U;\mathbf Z)\text{ is finite}.
\tag{15}
\]

Since both targets in (9) are free, the compact-exact open–closed image in \(SH^4\) and \(SH^5\) is zero. The proper-category Hodge–de Rham degeneration theorem therefore does not supply saturation control for (11) through this map. A comparison with the Fukaya category of the compact \(X\) would require the relative compactification data; an undeformed compact-exact inclusion into \(\mathcal W(U)\) does not provide it.

The distinction matters: ordinary generation of the wrapped category, or degeneration over a characteristic-zero field, does not bound the index

\[
\left[
\operatorname{Sat}_{SH^4(U;\mathbf Z)}(\operatorname{im}\Delta)
:
\operatorname{im}\Delta
\right]=d.
\tag{16}
\]

A uniform integral annihilator of this saturation defect would bound \(d\). No such annihilator or bound is established here.

## Remaining gap

The new formula isolates primitive volume in an intrinsic integral operation and identifies why the compact-exact open–closed map does not constrain it. It gives a sharper target for an integral relative compactification argument, but neither finite generation nor the existing proper-category degeneration statement supplies the required quantitative input. There is still no universal bound on \(d\), on the boundary rank \(d+c-3\), or on minimum big movable volume.
