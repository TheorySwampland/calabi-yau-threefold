# Degree-seven type-II miniversal deformation

Research date: 2026-10-16. Status: new proof and exact characteristic-zero computation, pending independent mathematical review. This note resolves the singular normal degree-seven case left open in [singular-normal-type-ii-zero-gain.md](singular-normal-type-ii-zero-gain.md). The singular normal degree-six and nonnormal degree-seven cases remain outside its conclusion.

## Result

Let \(X\to Y\rightsquigarrow X_t\) be an actual primitive projective type-II transition between smooth strict Calabi–Yau threefolds, and suppose its exceptional divisor \(E\) is normal, singular, and satisfies \(K_E^2=7\). Then every projective smoothing of the contracted target satisfies

\[
h^{2,1}(X_t)-h^{2,1}(X)=1.
\tag{1}
\]

More precisely, the contracted analytic germ has an ordinary analytic miniversal deformation with base

\[
B=\operatorname{Specan}\frac{\mathbf C\{u,v,w\}}{(uv,v^2)}.
\tag{2}
\]

Its reduced base is the smooth plane \(v=0\). The smoothing locus in that plane is

\[
u(u-w^2)\ne0.
\tag{3}
\]

Every local smoothing Milnor fiber has

\[
b_2(F)=1,\qquad b_3(F)=2,\qquad \chi(F)=0.
\tag{4}
\]

Thus the extra abstract tangent direction found in the previous note is real but nilpotent. It produces no additional reduced smoothing component. This is an assertion about all ordinary deformation components, not merely embedded hypersurface deformations or deformations preserving a chosen divisor class.

## Analytic model

Write

\[
V=\operatorname{Bl}_{[1:0:0:0]}\mathbf P^3,\qquad L=2H-P,
\]

where \(P\) is the exceptional plane. The affine cone of the \(L\)-embedding is

\[
A=\operatorname{Spec}\mathbf C[a_1,a_2,a_3,b_{11},b_{12},b_{13},b_{22},b_{23},b_{33}]/I_2(M),
\]

\[
M=
\begin{pmatrix}
b_{11}&b_{12}&b_{13}&a_1\\
b_{12}&b_{22}&b_{23}&a_2\\
b_{13}&b_{23}&b_{33}&a_3
\end{pmatrix},
\qquad a_i=x_0x_i,\quad b_{ij}=x_ix_j.
\tag{5}
\]

Here \(I_2\) denotes the ideal of all two-by-two minors. The certificate below verifies that this ideal is exactly the kernel of the monomial map in (5). In particular this presentation has no extra component. Consider

\[
Y_0=\{a_1+b_{22}+b_{33}^2=0\}\subset A.
\tag{6}
\]

The [previous model construction](singular-normal-type-ii-zero-gain.md#explicit-degree-seven-model) proves that blowing up the cone vertex gives a smooth crepant resolution of (6), with exceptional surface the unique degree-seven del Pezzo surface with one \(A_1\) singularity. To recall the smoothness check, the strict transform in \(\operatorname{Tot}(L^{-1})\) is \(\ell+s q=0\), where \(\ell=x_0x_1+x_2^2\) and \(q=x_3^4\). At the singular point of \(\{\ell=0\}\), the coefficient \(q\) is nonzero. At every other point its differential is nonzero. Adjunction gives \(N_{E/X}\simeq\omega_E\) and trivial canonical bundle near \(E\).

The model applies to every contraction in (1). [Tamás, Corollary 5.3, Theorem 5.4, and Corollary 5.8](https://arxiv.org/pdf/math/0204015#page=13), compare embeddings of the same normal rational del Pezzo surface into smooth threefolds with normal bundle \(\omega_E\). Section 6 proves the required \(H^1(E,T_E)=0\) in degree at least five. The comparison gives formal equivalence of the neighborhoods; Corollary 5.8 then invokes the Hironaka–Rossi formal principle for the exceptional divisor to obtain analytic equivalence. Both the projective source in (1) and the smooth local model just constructed satisfy those embedding hypotheses. Their analytic contractions therefore agree, by uniqueness of the contraction to a normal Stein germ. The local model need not itself be realized as a compact projective extremal contraction for this comparison argument.

## Exact certificate

The calculation is preserved in two new artifacts:

* [degree-seven-miniversal.m2](degree-seven-miniversal.m2) contains the complete executable calculation and assertions.
* [degree-seven-miniversal-certificate.txt](degree-seven-miniversal-certificate.txt) contains every entry of the equation, relation, tangent, and obstruction matrices, together with the successful assertion output.

The run used Macaulay2 1.26.06 and VersalDeformations 4.0 over \(\mathbf Q\). Eliminate \(a_1=-b_{22}-b_{33}^2\) from (5), and let \(F_0\) be the resulting row of fourteen minimal generators. Its complete relation module has thirty-five generators. Give the remaining variables the weights

\[
\begin{array}{c|rrrrrrrr}
&a_2&a_3&b_{11}&b_{12}&b_{13}&b_{22}&b_{23}&b_{33}\\ \hline
\text{weight}&4&3&4&4&3&4&3&2.
\end{array}
\]

The full finite-dimensional cotangent cohomology spaces, without a weight cutoff, are

\[
\dim T^1_{Y_0}=3,\qquad \operatorname{weight}(T^1)=(-4,-3,-2),
\]

\[
\dim T^2_{Y_0}=4,\qquad \operatorname{weight}(T^2)=(-7,-7,-6,-6).
\tag{7}
\]

Thus \(u,v,w\) have weights \(4,3,2\), respectively. These finite-length cotangent cohomology modules are supported at the isolated singular point, so extension from \(\mathbf Q\) to \(\mathbf C\) and passage to the analytic germ preserve their dimensions and displayed bases. The columns returned by `cotangentCohomology1` and `cotangentCohomology2` are vector-space bases, not merely module generators; the unrestricted call computes the entire finite-dimensional space. See the [official cotangent-cohomology documentation](https://macaulay2.com/doc/Macaulay2-1.26.06/share/doc/Macaulay2/VersalDeformations/html/_cotangent__Cohomology1.html).

The resulting polynomial matrices have shapes

\[
F:1\times14,\qquad R:14\times35,\qquad C:35\times4,
\]

and satisfy the exact identity

\[
(FR)^{\mathsf t}+CG=0,
\qquad
G=\begin{pmatrix}-uv\\0\\-v^2\\0\end{pmatrix}.
\tag{8}
\]

This is an identity in the polynomial ring, not an equality modulo an unspecified parameter order. Moreover,

\[
F|_{u=v=w=0}=F_0,
\qquad
\operatorname{im}(R|_{u=v=w=0})=\ker F_0.
\tag{9}
\]

The certificate checks the equality of the complete relation modules in (9). It also checks that the parameter-degree-zero part \(C_0\), modulo the relation coboundaries and the central ideal, represents exactly the displayed basis of \(T^2\); the resulting four-by-four basis-change matrix is the identity. Finally, the parameter-degree-two part of (8) is verified independently as

\[
\bigl(F_0R_2+F_1R_1+F_2R_0\bigr)^{\mathsf t}+C_0G=0.
\tag{10}
\]

Consequently the primary quadratic obstruction ideal in the full tangent space is precisely \((uv,v^2)\). The stored `QUADRATIC_CLASS_IDENTITY` matrix has all thirty-five entries zero.

The deformation algorithm reports polynomial termination at order four. The [official `versalDeformation` documentation](https://macaulay2.com/doc/Macaulay2-1.26.06/share/doc/Macaulay2/VersalDeformations/html/_versal__Deformation_lp__Matrix_rp.html) explains the polynomial termination check; [Ilten, *Versal Deformations and Local Hilbert Schemes*, p. 13](https://msp.org/jsag/2012/4-1/jsag-v4-n1-p03-s.pdf#page=2), describes the deformation equation used by the package. The argument below establishes completeness directly from (7)–(10), so the claim does not depend on treating a finite truncation as a full miniversal base.

## Analytic completeness

Put \(P=\mathbf C\{u,v,w\}\), \(\mathfrak m=(u,v,w)\), and \(I=(uv,v^2)\). Equations (8) and (9) lift every central relation over \(P/I\), so the family defined by \(F\) is flat. This is the relation-lifting criterion in [Stevens, *Computing Versal Deformations*, §2, printed p. 132](https://emis.de/ft/51992#page=4). Its Kodaira–Spencer map is an isomorphism by the full \(T^1\) computation in (7).

Take an analytic miniversal deformation of \(Y_0\), whose existence for an isolated analytic singularity is recalled on printed p. 133 of the same source. Embed its base as \(S\subset(\mathbf C^3,0)\), using \(\dim T^1=3\). Versality gives a holomorphic classifying map \(B\to S\) for our polynomial flat family. Its differential is an isomorphism. Lifting its three coordinate functions to \(P\) gives an ambient holomorphic map with invertible derivative. The analytic inverse function theorem therefore permits an analytic change of the three coordinates after which the classifying map is induced by

\[
P/J\longrightarrow P/I,\qquad J\subseteq I.
\tag{11}
\]

The primary obstruction calculation (10) gives

\[
J+\mathfrak m^3=I+\mathfrak m^3.
\tag{12}
\]

Here one can use the usual obstruction interpretation of \(T^2\), stated in Stevens, Proposition 2.3, printed p. 135. Concretely, the nonzero obstruction classes in (10) require the independent quadratic equations \(uv\) and \(v^2\), while the displayed quadratic solution exists after imposing them. Thus (12) identifies the entire quadratic ideal, not just two potentially redundant equations.

Because \(I\) is generated by homogeneous quadrics,

\[
I\cap\mathfrak m^3=\mathfrak m I.
\]

Together with (11) and (12), this gives \(I=J+\mathfrak m I\). Nakayama's lemma applied to the finite \(P\)-module \(I/J\) yields \(I=J\). This proves (2) in the convergent local ring itself. In particular, no convergence of an arbitrarily chosen formal coordinate change is being assumed. Equivalently, the polynomial family is analytically miniversal; the formal-to-holomorphic versality criterion cited by Stevens on p. 133 gives the same conclusion.

The scheme structure is

\[
(uv,v^2)=(v)\cap(u,v^2).
\tag{13}
\]

There is one reduced component, \(v=0\), together with nilpotent structure supported on the line \(u=v=0\). Every morphism from a reduced base, in particular every ordinary one-parameter smoothing, kills \(v\).

## Reduced family

On \(v=0\), make the invertible coordinate change

\[
B_{33}=b_{33}-w,\qquad B_{22}=b_{22}-u+w^2,
\qquad A_1=-b_{22}-b_{33}^2,
\]

and keep \(a_2,a_3,b_{11},b_{12},b_{13},b_{23}\) unchanged. The certificate verifies equality of the reduced deformation ideal with the two-by-two minors of the matrix (5) using these new entries. It also verifies

\[
A_1+B_{22}+B_{33}^2+2wB_{33}+u=0.
\]

Consequently the entire reduced miniversal family is the embedded family

\[
Y_{u,w}=\{a_1+b_{22}+b_{33}^2+2wb_{33}+u=0\}\subset A.
\tag{14}
\]

This also resolves the previous divisor-extension target for reduced deformations of this germ. The central Weil plane extends in (14) by

\[
\mathcal D=\{b_{ij}=0\text{ for all }i,j,\ a_1=-u\}.
\tag{15}
\]

It is the product of the \((a_2,a_3)\)-plane with the parameter plane, hence is flat. Pulling it back along a smoothing disc extends the specified central divisor. The conclusion follows from the full miniversal calculation; it does not assume a general divisor-extension or unprojection theorem.

To determine the discriminant, outside \(\{b_{ij}=0\}\) the cone is the free \(\{\pm1\}\)-quotient of \(\mathbf C^4\setminus\{x_1=x_2=x_3=0\}\). There (14) is the quotient of

\[
x_0x_1+x_2^2+x_3^4+2wx_3^2+u=0.
\tag{16}
\]

A critical point in this open set has \(x_0=x_1=x_2=0\) and \(x_3^2=-w\ne0\), and occurs exactly when \(u=w^2\). For \(w\ne0\), its two lifts are exchanged by the involution and give one ordinary double point on the quotient. At a nonzero point of the boundary \(\{b_{ij}=0\}\), coordinates can be written as \((a_1,a_2,a_3,\lambda)\) with \(b_{ij}=\lambda a_i a_j\). The derivative of the defining equation in the \(a_1\)-direction is one at \(\lambda=0\), so this boundary is smooth in every fiber. The cone vertex lies on the fiber exactly when \(u=0\) and remains singular there. This proves (3). Its complement in a sufficiently small parameter neighborhood is connected.

## Milnor fiber and Hodge gain

On the unique reduced component, the Milnor fibers over the smooth locus are diffeomorphic after choosing a common Milnor representative. Indeed, the family is a proper submersion with boundary over that locus, and (3) is connected. Therefore their Betti numbers and Euler characteristic do not depend on the smoothing branch or on the order of contact of a smoothing disc.

The compatible smoothing branch supplied by [Gross, Lemma 5.6 and the proof of Theorem 5.8](https://arxiv.org/pdf/alg-geom/9506022#page=43), has gain one, by deformation of the resolved neighborhood to a smooth degree-seven exceptional surface. The relative surgery argument and its scope are already recorded in [type-ii-smoothing-depth.md](type-ii-smoothing-depth.md#positive-case). Since every local smoothing lies on the same component, its Milnor Euler characteristic is the one on that compatible branch. The exceptional surface in the central resolution is fixed. Thus the local surgery formula gives gain one for every global smoothing to which the germ contributes.

For completeness, the individual Betti numbers can also be recovered. On the smoothing disc \(w=0\), the total fourfold germ is \(A\) itself, with map \(-f:A\to\mathbf C_u\). Its link \(K\) is the circle bundle of \(L^{-1}\) over \(V\). The Gysin sequence gives

\[
H^2(K,\mathbf Q)\simeq H^2(V,\mathbf Q)/\mathbf Qc_1(L)\simeq\mathbf Q.
\]

The general open-book calculation in [type-ii-zero-gain-picard-extension.md](type-ii-zero-gain-picard-extension.md#topological-calculation) identifies \(H^2(K,\mathbf Q)\) with \(H^2(F,\mathbf Q)\); that identification does not require zero gain. Hence \(b_2(F)=1\). The degree-seven \(A_1\) surface has \(b_2(E)=2\) and \(b_3(E)=0\). Substituting the compatible gain one into the accepted local surgery identity

\[
2g=b_2(E)-1+b_3(F)-b_2(F)
\]

gives \(b_3(F)=2\), proving (4). Conversely these local Betti numbers give (1) for any actual projective primitive type-II smoothing with this exceptional surface. This does not assert that every local deformation globalizes.

## Computational provenance

The certificate can be regenerated with this command, whose only requested output is the adjacent file inside this research unit:

```sh
M2 --read-only-files --stop -q --silent --no-readline /Users/Reiko/Project/Research/Topic/calabi-yau-threefold/research/calabi-yau-threefold-hodge-bounds/work/degree-seven-miniversal.m2 > /Users/Reiko/Project/Research/Topic/calabi-yau-threefold/research/calabi-yau-threefold-hodge-bounds/work/degree-seven-miniversal-certificate.txt 2>&1
```

An earlier package-version query, run from this research unit before the read-only flag was adopted, was

```sh
M2 --no-readline --silent -e 'loadPackage "VersalDeformations"; print options VersalDeformations; exit 0'
```

The package loader reported the following automatic write outside the research unit:

```text
-- storing configuration for package VersalDeformations in /Users/Reiko/Library/Application Support/Macaulay2/init-VersalDeformations.m2
```

That environmental side effect was reported when it occurred. The external file was not opened, inspected, removed, or subsequently edited as part of this work. All later Macaulay2 runs used `-q` and `--read-only-files`; the lasting mathematical inputs and certificate are the two artifacts linked above. No partner research material was accessed, and this calculation does not use any external configuration file as mathematical evidence.

## Remaining scope

The singular normal degree-seven zero-gain possibility is excluded by (1). Together with the previously established smooth degree-seven result, every normal degree-seven primitive type-II transition has gain one. The residual type-II cases are singular normal degree six and nonnormal degree seven. Neither is decided by this calculation, and no universal contraction-depth or reachability theorem follows from closing this one case.
