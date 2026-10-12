# Degree-four lattice at the toric collar

Date: 2026-10-12. Scope: the actual positive toric collar in [flag-collar-height.md](flag-collar-height.md), inside a hypothetical projective Calabi–Yau smoothing that realizes this marked local family analytically. This is a stronger local identification than an equality of rational Cartier-relation sheaves. The exterior remains unspecified. No global smoothing or degree bound is constructed. The required convergent identification is only on a bounded analytic neighborhood; the formal and algebraic distinctions are recorded in [flag-algebraization.md](flag-algebraization.md).

## Result

A compact nearby piece of the marked collar is the product pair

\[
(M,Y)\cong(T^3\times D^3,T^3\times S^2).
\tag{1}
\]

Its integral boundary maps and relative intersection pairing are primitive and unimodular. Write a nearby smooth fiber as \(X=M\cup_Y E\), and put

\[
A=H_2(E,\mathbf Z),\qquad
e=i_{E*}[\{\mathrm{point}\}\times S^2].
\]

Then the complete integral degree-four lattice has the exterior presentation

\[
\boxed{H^4(X,\mathbf Z)\cong A/\mathbf Ze.}
\tag{2}
\]

Relative exterior Chern classes supply \(p,q\in A\) representing \(H^2,c_2(X)\). Consequently

\[
\boxed{
H^4(X,\mathbf Z)/\mathbf ZH^2
\cong A/(\mathbf Ze+\mathbf Zp),
\qquad [c_2(X)]\longleftrightarrow[q].}
\tag{3}
\]

The polarization functional \(\ell:A\to\mathbf Z\) satisfies

\[
\ell(e)=0,\qquad
\ell(p)=6(L+31),\qquad
\ell(q)=12.
\tag{4}
\]

Thus the required Chern-class order is an explicit exterior lattice index. The collar contributes no finite discriminant to (1), but this does not make (3) saturated. In particular, primitivity of its middle-dimensional torus does not bound the order in (3).

## Nearby product piece

The collar is a PL three-ball. Indeed [flag-gluing.md](flag-gluing.md#fixed-complement) identifies its combinatorics as the stellar subdivision of \(A_{\rm near}*B_{\rm near}\), the join of two intervals. Its positive height realizes that ball as an embedded regular subcomplex of a toric subdivision.

Let \(\mathcal A\subset\mathbf Z^3\) be the collar vertex configuration and \(h_v\) its strict height. On the dense torus of a nonzero fiber, use coordinates \(z\in(\mathbf C^*)^3\), with homogeneous monomials \(t^{h_v}z^v\). The weighted moment map is

\[
\mu_t(z)=
\frac{\sum_{v\in\mathcal A}|t|^{2h_v}|z^v|^2v}
{\sum_{v\in\mathcal A}|t|^{2h_v}|z^v|^2}.
\tag{5}
\]

Write \(z=\exp(y+i\theta)\). The map in (5) is half the gradient of

\[
F_t(y)=\log\sum_{v\in\mathcal A}
\exp(2h_v\log|t|+2\langle v,y\rangle).
\]

Its Hessian is positive definite because the configuration affinely spans \(\mathbf R^3\). For any point in the interior of its convex hull, subtracting the corresponding linear function makes \(F_t\) coercive, so it has a unique critical point. Hence \(\mu_t\) identifies the modulus coordinates with the interior of that convex hull, while the phase coordinates remain a fixed \(T^3\).

Choose a smooth compact inward ball \(B\) in the interior of the developed collar. It may contain any prescribed compact subset of that interior. Then

\[
M=\mu_t^{-1}(B),\qquad Y=\mu_t^{-1}(\partial B)
\]

give (1). The moment map extends continuously to the proper toric degeneration; a central point over \(B\) lies only in collar cells. Properness therefore puts \(M\) in any prescribed neighborhood of those central collar strata for sufficiently small \(t\). This is the step that permits using the piece in a global smoothing with the stated marked analytic identification.

This is a compact analytic cut, not an assertion that the entire Zariski-open nearby torus has compact boundary. The logarithmic counterpart of the moment/phase description is [Argüz–Siebert, Proposition 2.5 and Proposition 4.6](https://arxiv.org/pdf/1610.07195v1), which identify the toric Kato–Nakayama pieces and the torus bundle away from the log singular locus. The explicit map (5) suffices for the present globally developed collar.

## Boundary chain and pairing

Put \(V=H_1(T^3,\mathbf Z)\cong\mathbf Z^3\), and let \(s=[S^2]\). The integral groups and maps of (1) are

\[
\begin{aligned}
H_k(M)&=\bigwedge^k V,\\
H_k(Y)&=\bigwedge^k V\oplus
\left(\bigwedge^{k-2}V\right)s,\\
H_k(M,Y)&=\bigwedge^{k-3}V.
\end{aligned}
\tag{6}
\]

An exterior power outside degrees zero through three is understood to be zero. Boundary inclusion is the projection onto the first summand, and the relative boundary map sends \(b\) to \(\pm bs\). Every displayed image is primitive. In particular

\[
H_4(M)=0,\quad H^4(M)=0,\quad
H_4(Y)=\bigwedge^2V\cong\mathbf Z^3,
\quad H_4(M,Y)=V\cong\mathbf Z^3.
\]

The relative intersection pairing is

\[
H_2(M)\times H_4(M,Y)\longrightarrow\mathbf Z,
\qquad
\bigwedge^2V\times V\longrightarrow\bigwedge^3V\cong\mathbf Z.
\tag{7}
\]

It is unimodular. The boundary cohomological pairing between \(H^2(Y)\) and \(H^3(Y)\) is likewise unimodular: the \(H^2(T^3)\) summand pairs with \(H^1(T^3)\otimes H^2(S^2)\), and the \(H^2(S^2)\) summand pairs with \(H^3(T^3)\).

There is a useful chain presentation retaining all exterior data. Use the standard cellular chain complex \(C_*(T^3)\), whose groups are \(\bigwedge^*V\) and whose differential is zero. After a compatible cellular replacement of the gluing diagram, Mayer–Vietoris and cancellation of the common torus summand give

\[
C_*(X)\simeq
\operatorname{Cone}\!\left[
g:C_*(T^3)[2]\longrightarrow C_*(E)
\right].
\tag{8}
\]

Here the shift means that a degree-\(k\) torus generator has degree \(k+2\), and \(g\) is induced by the exterior inclusion of its product with the boundary sphere. Thus the piece adds one, three, three, and one chain generators in degrees three, four, five, and six. Their attaching chains are exactly the unknown exterior images

\[
i_{E*}(s),\quad i_{E*}(Vs),\quad
i_{E*}((\bigwedge^2V)s),\quad
i_{E*}((\bigwedge^3V)s).
\tag{9}
\]

Neither the ranks of these added groups nor their internal product-pair maps depend on \(L\) or a height scaling. The exterior attaching chains in (9) may depend on both the smoothing and \(L\). Equation (8) is not a calculation of them, and it does not encode the cup product without the additional exterior data below.

## Full degree-four presentation

In homological degree two, the boundary map to the two pieces is

\[
\bigwedge^2V\oplus\mathbf Zs
\longrightarrow
\bigwedge^2V\oplus A,
\qquad
(a,ms)\longmapsto(a,i_{E*}a+me),
\]

up to the irrelevant Mayer–Vietoris sign. The next boundary map on \(H_1(Y)=V\) has an identity component in \(H_1(M)=V\), and is therefore injective. Canceling the \(\bigwedge^2V\) summands yields

\[
H_2(X,\mathbf Z)\cong A/\mathbf Ze.
\tag{10}
\]

Integral Poincaré duality on the closed oriented six-manifold \(X\) identifies this group with \(H^4(X,\mathbf Z)\), proving (2). This computation uses homological degree two deliberately; homological \(H_4(X)\) would instead be dual to cohomological \(H^2(X)\).

For comparison, (8) also gives

\[
0\to\operatorname{coker}\bigl[
Vs\xrightarrow{i_{E*}}H_3(E)\bigr]
\to H_3(X)
\to\ker[\mathbf Zs\xrightarrow{i_{E*}}H_2(E)]\to0.
\tag{11}
\]

The last group is free. Together with the universal coefficient theorem this describes \(\operatorname{tors}H^4(X)\) through a three-generator exterior map. However the desired finite specialization quotient can be nonzero even when \(H^4(X)\) itself is torsion-free; (3), rather than only (11), is needed for that question.

## Relative Chern class

The polarization is trivial on the dense torus: any one nonzero projective monomial gives a trivializing section there. Its tangent bundle is trivialized by the logarithmic coordinate vector fields. Thus

\[
H|_M=0,\qquad c_2(X)|_M=0.
\tag{12}
\]

Choose the induced trivializations along \(Y\), and let

\[
h=H|_E\in H^2(E,\mathbf Z),\quad
\widehat h\in H^2(E,Y;\mathbf Z),\quad
\widehat c\in H^4(E,Y;\mathbf Z)
\]

be relative lifts of the polarization and second Chern class. Excision from \((X,M)\) and Poincaré–Lefschetz duality define

\[
p=(\widehat h\smile h)\cap[E,Y]\in A,
\qquad
q=\widehat c\cap[E,Y]\in A.
\tag{13}
\]

Their images under (10) are precisely \(\operatorname{PD}_X(H^2)\) and \(\operatorname{PD}_X(c_2(X))\). Different relative choices can change the representatives, but not their images in (10). This proves (3).

Define \(\ell(a)=\langle h,a\rangle\). Since \(h|_Y=0\), it kills \(e\). The relative cup-product evaluations give

\[
\begin{aligned}
\ell(p)&=\langle\widehat h\smile h^2,[E,Y]\rangle=H^3,\\
\ell(q)&=\langle\widehat c\smile h,[E,Y]\rangle=c_2(X)H.
\end{aligned}
\tag{14}
\]

For the flag sphere these numbers are \(6L+186\) and 12, proving (4). In particular the collar's vanishing of absolute \(H^4\) does not set either global intersection number to zero. They are relative exterior intersections.

If \(H\) is primitive and \(\rho(X)=1\), \(\ell\) induces an isomorphism from the free quotient of \(A/\mathbf Ze\) onto \(\mathbf Z\). Indeed primitivity and integral Poincaré duality make the polarization pairing primitive, and its free rank is one. In this coordinate \(p\) has value \(d=6(L+31)\) and \(q\) has value 12. Hence the free-lattice quotient of (3) is

\[
\mathbf Z/d,\qquad [q]=12\bmod d,
\]

whose Chern-class order is

\[
\frac d{\gcd(d,12)}
=\frac{L+31}{\gcd(L+31,2)}.
\tag{15}
\]

When \(H^4(X,\mathbf Z)\) is torsion-free, (3) is exactly the specialization cokernel in [smoothing-integral.md](smoothing-integral.md#specialization-image), and the order in (15) is exact. With torsion present, central weight-two classes may specialize to torsion, so the full specialization cokernel has an additional quotient by that image. Its free-lattice projection, and the divisibility conclusion for the Chern-class order, remain the ones above.

## Meridian and torus divisibility

There is a separate integral invariant in the boundary calculation. Let

\[
\delta=[T^3\times\{0\}]\in H_3(X,\mathbf Z).
\]

Excision for the pair \((X,E)\) and (6) give

\[
H_3(X,\mathbf Z)
\xrightarrow{\,\cdot\delta\,}\mathbf Z
\xrightarrow{1\mapsto e}A
\longrightarrow H_2(X,\mathbf Z)\longrightarrow0.
\tag{16}
\]

The first map is oriented intersection with the collar torus. If the free part of \(\delta\) is nonzero with divisibility \(\kappa\), the unimodular middle intersection form has image \(\kappa\mathbf Z\). Therefore

\[
\boxed{\mathbf Ze\cong\mathbf Z/\kappa.}
\tag{17}
\]

In particular a primitive torus gives \(e=0\). If the torus had zero free class, this meridian would instead have infinite order.

In the Calabi–Yau smoothing under discussion the torus has nonzero free class. A generator of the relative dualizing bundle restricts on a central component \(\mathbf P^3\), away from its four conductor hyperplanes, to

\[
c\,d\log z_1\wedge d\log z_2\wedge d\log z_3,
\qquad c\ne0.
\]

Such a relative generator exists because the relative dualizing bundle is invertible and its central restriction is trivial, while \(\operatorname{Pic}(\mathcal X)\to\operatorname{Pic}(Z)\) is an isomorphism. The normalization residue formula gives the displayed logarithmic form, by the three-dimensional version of the argument in [smoothing-zero-local.md](smoothing-zero-local.md#period-argument). A compact phase torus in the smooth part of that component deforms into \(M\), and its period tends to \((2\pi i)^3c\ne0\). Therefore \(\delta\) cannot be torsion.

Even the strongest possibility \(\kappa=1\) does not bound (15). For example, under primitive \(H\), \(\rho=1\), and torsion-free \(H^4(X)\), (16)–(17) imply an abstract splitting

\[
A\cong\mathbf Zg\oplus(\mathbf Z/\kappa)e,
\qquad
p=dg+ae,\qquad q=12g+be.
\tag{18}
\]

Quotienting by \(e,p\) always gives \(\mathbf Z/d\), with \(q\) represented by 12. The divisibility \(\kappa\) disappears from that quotient. Formula (18) describes the actual exterior lattice if the stated smooth-fiber hypotheses hold; it does not construct an exterior manifold or a smoothing for each \(d\).

## Remaining datum

The product collar supplies a chain complex with primitive internal maps, and (3), (13), and (16) specify the exterior data that a degree-four calculation must determine. Its large local divisor-class Smith factors are not finite discriminants of (7). Nor does primitivity of the nonzero collar torus force the polarization-square image to be saturated.

What remains unknown is the exterior integral attaching map together with its relative Chern and cup-product classes \((e,p,q,\ell)\). A geometric restriction on those data could still bound the order in (15). The marked collar alone supplies no such restriction and no realization of the full Calabi–Yau degeneration.
