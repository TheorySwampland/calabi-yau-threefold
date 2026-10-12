# Integral cancellation at the flag collar

Date: 2026-10-12. Scope: the actual positive toric collar in [flag-collar-height.md](flag-collar-height.md), with \(L\ge3\). The global statements below are conditional on a hypothetical full smoothing carrying these marked integral toric charts. They do not follow from local zero charge alone. This note continues the rational attachment calculation in [flag-boundary.md](flag-boundary.md). Marked formal comparisons of the vertical Cartier lattices and their restriction maps suffice; an embedding of the whole algebraic torus family is neither assumed nor possible, as explained in [flag-algebraization.md](flag-algebraization.md).

## Result

The marked collar has genuinely growing integral local class-group torsion. Nevertheless, neither that torsion nor the growing tube coefficient space survives in the admissible generic-ring boundary data. Vanishing on the interior imposes the same integral congruences as the Cartier lattice. After imposing those congruences, each of the six reduced generic-ring quotients is \(\mathbf Z^3\), and its three exterior components form an integral basis.

Thus all eighteen generic-ring residues lift by actual global vertical divisors, without an index. The remaining integral relation-sheaf obstruction is the quotient (15) below: it involves boundary junctions, the other complement strata, and the actual special locus. It has not been computed.

This integral relation-sheaf obstruction maps to \(\operatorname{Pic}(X_\eta)/\mathbf ZH\). It is distinct from the degree-four vanishing-cycle torsion containing the Chern class. No bound on that latter torsion, and no contradiction to a primitive Picard-one smoothing, is obtained here.

## Integral sheaf

In this note the coefficient sheaves are integral:

\[
\mathscr W_{\mathrm{vert},\mathbf Z}
=\bigoplus_D(i_D)_*\mathbf Z,
\qquad
\mathscr P_{\mathrm{vert},\mathbf Z}
=\ker(\mathscr W_{\mathrm{vert},\mathbf Z}\to\mathscr C),
\]

where \(\mathscr C\) is the actual local Weil/Cartier class sheaf, and \(\mathscr C_{\mathrm{vert},\mathbf Z}\) is the image. Thus \(\mathscr P_{\mathrm{vert},\mathbf Z}\) means Cartier, rather than merely \(\mathbf Q\)-Cartier. In particular its stalk need not be saturated in the coefficient lattice. Write \(\mathscr C_v=\mathscr C_{\mathrm{vert},\mathbf Z}\).

Let \(U\) be the interior tube, obtained by deleting all 186 complementary central components as in [flag-boundary.md](flag-boundary.md#geometric-setting). Its coefficient arrays have entries \(a_{j,i}\), with \(0\le j<L\) and cyclic \(i\in\mathbf Z/6\mathbf Z\).

Set

\[
C=L+1,\qquad T_j=\frac{j(j+1)}2.
\]

The positive collar has core height \(Cj(j-1)/2\) and ring heights \(C(0,0,1,4,2,1)\). If \(\beta_i\) interpolates the two unscaled ring heights and \(\ell_i\) takes value one on their primitive ray vectors, its core vertical rays are

\[
n_{j,i}=(-g_{j,i},-Cj,1),
\qquad g_{j,i}=C(\beta_i+T_j\ell_i).
\tag{1}
\]

All \(\ell_i\) are primitive. The perturbation by one at the exterior vertex \(A_2\) leaves these core rays unchanged.

## Interior lifting and its index

The interior integral local-class sections still lift:

\[
\mathbf Z^{6L}\twoheadrightarrow\Gamma(U,\mathscr C_v),
\qquad H^1(U,\mathscr P_{\mathrm{vert},\mathbf Z})=0.
\tag{2}
\]

Here is why the integral torsion omitted by rationalization causes no gap in this assertion. The maximal cones of the interior toric open correspond to the core vertices \(p_1,\ldots,p_{L-1}\). Consecutive such cones meet in the core-edge cone; nonconsecutive ones have no common vertical ray. Every smaller interior cone is a face of one of them. A section is therefore specified by its actual integral junction classes, agreeing on their common core classes; this includes its restrictions to torsion class groups on double planes.

At a core line, the integral Cartier coefficient lattice is

\[
\{(\langle A,g_{j,i}\rangle+c)_i:
A\in\mathbf Z^2,\ c\in\mathbf Z\}.
\]

At a core vertex the two incident rows use the same integral \(A\), with constants \(c_-,c_+\) satisfying \(c_+-c_-\in C\mathbf Z\). This follows by evaluating one integral character on (1). Restriction of the vertex Cartier lattice onto either core Cartier lattice is surjective: one may choose the other row constant equal to the prescribed one. Consequently the row-by-row lifting in [flag-cartier.md](flag-cartier.md#interior-cancellation) works over \(\mathbf Z\), including every torsion restriction. This proves (2).

Its integral kernel, however, is

\[
K_{T,\mathbf Z}
=\left\{a_{j,i}=\langle A,g_{j,i}\rangle+c_j:
A\in\mathbf Z^2,\ c\in\mathbf Z^L,
\ c_j\equiv c_{j-1}\pmod C\right\}.
\tag{3}
\]

The common \(A\) follows from the uniqueness of the two slope coordinates on each complete six-ray fan. Its row constants have index \(C^{L-1}\) in \(\mathbf Z^L\). Rationally they become arbitrary, so this is precisely an index that the previous calculation could not see. It does not, by itself, produce global torsion.

More generally the same calculation for axis height \(\lambda j^2+\mu j\) replaces \(C\) by the integral second difference \(2\lambda\). Thus this index also changes under ramified base change.

## Actual ring Smith form

The following computation uses the complete marked collar, including its exterior height perturbation. Put

\[
N=\frac{L(L+1)}2,\qquad
\epsilon=(1,0,0,1,0,0),\qquad
d=(0,1,0,0,2,1),\qquad
\delta=(0,0,0,1,1,1).
\]

In a saturated basis of the rank-three transverse lattice at ring \(i\), its \(L+3\) primitive ray columns are \((a,b,1)\), where

| Incident tetrahedron | \(a\) | \(b\) |
| --- | --- | --- |
| Tube row \(j\), \(0\le j<L\) | \(CT_j\) | \(Cj\) |
| Top exterior \(p_LA_i\) | \(C(N+L\epsilon_i)+L\delta_i\) | \(C(L+\epsilon_i)+\delta_i\) |
| Middle exterior \(A_iB_i\) | \(C(N+L+\epsilon_i+d_i)+\delta_i\) | \(C(L+\epsilon_i)+\delta_i\) |
| Bottom exterior \(B_ip_0\) | \(0\) | \(-C(N+d_i)\) |

These are the affine-interpolant slopes in [flag-collar-height.md](flag-collar-height.md#global-support), after its strict perturbation. The primitive covector \(\ell_i\), together with the independent vertical coordinate and the parameter coordinate, gives the asserted saturated transverse basis.

Let \(R_i\) be this three-by-\((L+3)\) matrix. The toric divisor sequence gives

\[
\operatorname{Cl}_i=\operatorname{coker}(R_i^{\mathsf T});
\]

see [Cox–Little–Schenck, *Toric Varieties*, Theorem 4.1.3](https://web.ma.utexas.edu/users/ikmartin/pages/additional-pages/toric-page/documents/Toric-Varieties_Cox-Little-Schenck.pdf).

The row \(j=0\) supplies \((0,0,1)\), while the rows \(j=1,2\) have slope pairs \(C(1,1)\), \(C(3,2)\). Those pairs generate \(C\mathbf Z^2\). On the first three rings, all exterior pairs also belong to this lattice. On the other three, their extra residues modulo \(C\) are \((L,1)\) and \((1,1)\). It follows that

\[
\operatorname{SNF}(R_i)=
\begin{cases}
(1,C,C),&i=0,1,2,\\
(1,1,\gcd(C,2)),&i=3,4,5,
\end{cases}
\]

and hence

\[
\boxed{
\operatorname{Cl}_i\cong
\begin{cases}
\mathbf Z^L\oplus(\mathbf Z/C)^2,&i=0,1,2,\\
\mathbf Z^L\oplus\mathbf Z/\gcd(C,2),&i=3,4,5.
\end{cases}}
\tag{4}
\]

Thus growing local torsion is present in the actual marked model. It is not legitimate simply to discard it. Nor is the whole model an unmarked uniform base change: its bends include \(C\) and \(2C+1\), whose greatest common divisor is one. A further uniform height scaling by \(e\) multiplies both last Smith factors by \(e\), illustrating nevertheless that these local indices are sensitive to ramification.

## Integral high-mode cancellation

Define

\[
\mathcal B_{L,\mathbf Z}
=\ker[\Gamma(\mathcal X,\mathscr C_v)
\longrightarrow\Gamma(U,\mathscr C_v)].
\]

Equation (2) gives the exact integral attachment quotient

\[
H^1(\mathcal X,\mathscr P_{\mathrm{vert},\mathbf Z})
\cong
\mathcal B_{L,\mathbf Z}/
(\operatorname{loc}\mathbf Z^{186}
+\operatorname{loc}K_{T,\mathbf Z}).
\tag{5}
\]

Let

\[
S_{\mathbf Z}
=\operatorname{span}_{\mathbf Q}(\mathbf1,(j)_j,(j^2)_j)
\cap\mathbf Z^L
=\mathbf Z\mathbf1\oplus\mathbf Z(j)_j\oplus\mathbf Z(T_j)_j.
\tag{6}
\]

The last equality follows by taking the first three values and their integral forward differences. It also shows that \(S_{\mathbf Z}\) is saturated in \(\mathbf Z^L\). Put \(\Lambda_L=\mathbf Z^L/S_{\mathbf Z}\), a free lattice of rank \(L-3\).

As in the rational argument, projection to a ring's tube column defines a common map

\[
\theta_{\mathbf Z}:\mathcal B_{L,\mathbf Z}\longrightarrow\Lambda_L.
\tag{7}
\]

Changing a local Cartier representative adds a polynomial column in \(S_{\mathbf Z}\). At a ring vertex, zero classes on its interior spokes force the two incident columns to differ by a scalar multiple of the known bend sequence, which lies in the rational space in (6). Since the columns are integral, that difference lies in \(S_{\mathbf Z}\). Thus all six projections agree, even if no toric chart is assumed at that vertex.

The new point is that the image of (7) is not the whole lattice. From (1),

\[
n_{j,i}-n_{j-1,i}=-C(j\ell_i,1,0).
\tag{8}
\]

A boundary section vanishes at the generic interior spoke. Any coefficient representative near its ring endpoint therefore takes integral-character values on the four spoke rays. Equation (8) forces

\[
a_{j,i}-a_{j-1,i}\in C\mathbf Z.
\tag{9}
\]

Consequently every ring column is constant modulo \(C\). This is also independent of its Cartier representative. It proves \(\operatorname{im}\theta_{\mathbf Z}\subset C\Lambda_L\). Conversely the global tube array \(a_{j,i}=Cz_j\), with zero complement coefficients, belongs to (3) and maps to \(C[z]\). Therefore

\[
\boxed{
\operatorname{im}\theta_{\mathbf Z}
=\theta_{\mathbf Z}(\operatorname{loc}K_{T,\mathbf Z})
=C\Lambda_L.}
\tag{10}
\]

This proves that the entire growing coefficient quotient cancels integrally. Replacing its actual image by \(\Lambda_L\) would spuriously leave \((\mathbf Z/C)^{L-3}\); (9) is the missing constraint in that incorrect inference.

Let \(\mathcal B_{L,\mathbf Z}^{\mathrm{red}}=\ker\theta_{\mathbf Z}\). Its tube adjustment lattice is

\[
K_{T,\mathbf Z}^{\mathrm{red}}
=\left\{a_{j,i}=\langle A,g_{j,i}\rangle+c_0
+Cuj+CvT_j:
A\in\mathbf Z^2,\ c_0,u,v\in\mathbf Z\right\},
\tag{11}
\]

of rank five. Replacing \(\mathcal B_{L,\mathbf Z}\) and \(K_{T,\mathbf Z}\) in (5) by these reduced lattices leaves the quotient unchanged.

## No residual ring torsion

Every reduced admissible ring column lies in

\[
S_{\mathbf Z,C}
=S_{\mathbf Z}\cap(\mathbf Z\mathbf1+C\mathbf Z^L)
=\mathbf Z\mathbf1\oplus C\mathbf Z(j)_j
\oplus C\mathbf Z(T_j)_j.
\tag{12}
\]

Let \(P_{i,\mathbf Z}\subset\mathbf Z^L\oplus\mathbf Z^3\) be the integral Cartier lattice of the full ring chart. Its projection onto its tube column is an isomorphism

\[
P_{i,\mathbf Z}\xrightarrow{\sim}S_{\mathbf Z,C}.
\tag{13}
\]

Indeed the core columns \((CT_j,Cj,1)\) evaluate integral characters onto the displayed basis in (12). They span the transverse vector space when \(L\ge3\), so an integral character vanishing on all of them also vanishes on the three exterior rays. This proves both surjectivity and injectivity in (13).

Subtract the unique Cartier vector matching a prescribed admissible tube column. What remains has zero tube coefficients and three arbitrary integral exterior coefficients. Therefore

\[
\boxed{
(S_{\mathbf Z,C}\oplus\mathbf Z^3)/P_{i,\mathbf Z}
\cong\mathbf Z^3.}
\tag{14}
\]

The local torsion in (4) lies in coefficient directions excluded by (9), rather than in (14). In particular it supplies no surviving torsion class in the admissible generic-ring residue.

The eighteen exterior tetrahedra are distinct, and each belongs to precisely one of the six full ring stars. Their global component divisors therefore lift all six copies of (14), with an integral identity matrix. This gives a further exact reduction. Let \(\mathcal B^0_{L,\mathbf Z}\) be the subgroup of \(\mathcal B_{L,\mathbf Z}^{\mathrm{red}}\) whose six generic ring classes vanish. For \(k\in K_{T,\mathbf Z}^{\mathrm{red}}\), subtract from \(\operatorname{loc}(k)\) the unique linear combination of these eighteen exterior components realizing its ring residues, and denote the resulting section by \(\widehat{\operatorname{loc}}(k)\). Then

\[
\boxed{
H^1(\mathcal X,\mathscr P_{\mathrm{vert},\mathbf Z})
\cong
\frac{\mathcal B^0_{L,\mathbf Z}}
{\operatorname{loc}\mathbf Z^{168}
+\widehat{\operatorname{loc}}
(K_{T,\mathbf Z}^{\mathrm{red}})}.}
\tag{15}
\]

The 168 divisors are the remaining complement components, none of which meets a generic ring line. Equation (15) does not assert acyclicity of the complement, bound the number of additional special points, or discard classes supported at a boundary junction. Those are the remaining unknown data.

## Picard and vanishing-cycle distinction

There is an integral version of the global Picard injection. The previously proved identities

\[
\operatorname{Pic}(\mathcal X)=\mathbf ZH,
\qquad H^2_{\mathrm{Zar}}(\mathcal X,\mathcal O^*)=0
\]

hold integrally; see [smoothing-picard.md](smoothing-picard.md#extension-of-the-polarization) and [smoothing-cartier.md](smoothing-cartier.md). The only principal vertical coefficient relation is the all-one vector. Integral divisor localization and the local-class exact sequence consequently give

\[
\boxed{
H^1(\mathcal X,\mathscr P_{\mathrm{vert},\mathbf Z})
\hookrightarrow\operatorname{Pic}(X_\eta)/\mathbf ZH.}
\tag{16}
\]

One may make a finite base change so that all geometric generic Picard generators, including torsion generators, are defined. If \(\rho=1\) and \(H\) is primitive in the free Picard lattice, the target in (16) is isomorphic to the torsion Picard group. If that group is zero, (16) forces the entire integral obstruction to vanish. Primitivity and Picard number one alone do not silently remove torsion line bundles.

For a complex strict Calabi–Yau fiber, \(\operatorname{Pic}(X)\cong H^2(X,\mathbf Z)\). Since the central \(H^3(Z,\mathbf Z)=\mathbf Z\) is free, the integral nearby-cycle sequence gives

\[
\operatorname{tors}\mathbb H^2(Z,R\phi\mathbf Z)
\cong
\operatorname{tors}\bigl(H^2(X,\mathbf Z)/\mathbf ZH\bigr).
\tag{17}
\]

This is the relevant cohomological degree for (16). It is not the degree-four group in [smoothing-integral.md](smoothing-integral.md). For the full flag sphere,

\[
H^3=6L+186=6(L+31),\qquad c_2H=12.
\]

That independent calculation says that a Picard-one smoothing requires a degree-four Chern-class image of order divisible by

\[
\frac{L+31}{\gcd(L+31,2)}.
\tag{18}
\]

No identification between (18) and either the local torsion in (4) or the relation-sheaf quotient (15) has been established. Such an identification cannot be automatic: the coordinate-hyperplane quintic smoothing has \(\operatorname{Pic}(X)=\mathbf ZH\), so (16) is zero, while its degree-four vanishing-cycle torsion is \(\mathbf Z/5\).

The actual collar calculation therefore removes a plausible integral obstruction at the growing ring directions, without bounding the required global Chern torsion. A new result must compute the remaining attachment quotient (15), or supply a separate bridge to the integral degree-four vanishing-cycle complex.
