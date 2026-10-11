# Mixed boundary topology

Date: 2026-10-12. Status: a topological obstruction for the automorphism gluing in [mixed-boundary-obstruction.md](mixed-boundary-obstruction.md), conditional on existence of a proper analytic semistable smoothing with smooth total space. No Kähler hypothesis on the central fiber or total space is used. The argument is an exploratory deduction awaiting independent review.

## Result

Use the mixed caps of the preceding note, with rational double surface

\[
S=\operatorname{Bl}_{15}\mathbb P^2,\qquad
T=-K_S,\qquad T^2=-6,
\]

and the two other double surfaces smooth cubic surfaces. Let an automorphism \(\theta\) of \((S,T)\) fix \(T\) pointwise, and put \(v=\theta^*h\), where \(h\) is the plane class. Suppose \(v\ne h\). Correct the rational-interface normal class

\[
A_\theta=h+v+T
\]

by blowing up one cap along one smooth irreducible curve in \(|A_\theta|\) disjoint from \(T\). If the resulting normal crossing space admits a proper analytic semistable smoothing with smooth total space, every smooth nearby fiber \(M\) satisfies

\[
\boxed{b_1(M)=b_2(M)=0.}
\tag{1}
\]

It follows that \(M\) is not Kähler and in particular not projective. This strengthens the previous obstruction to an ample bundle on the central fiber: allowing a nonprojective analytic central fiber does not repair this particular construction.

For a correction split into \(N\) distinct smooth connected curves \(C_j\), distributed between the two caps and disjoint from \(T\), there is a precise replacement. Transport all their classes to \(S\), suppose their sum is \(A_\theta\), and define

\[
W=\operatorname{span}_{\mathbb Q}\{2h+T,2v+T\},\qquad
u=\dim_{\mathbb Q}\operatorname{span}\{[C_j]\bmod W\}.
\]

Whenever the indicated successive smooth blowups and a semistable smoothing exist,

\[
\boxed{b_2(M)=N-1-u.}
\tag{2}
\]

Thus a projective smoothing requires at least two independent relations among the correction classes modulo \(W\), or equivalently \(N\ge u+2\). Equation (2) is only a necessary topological condition for projectivity. It does not construct a compatible smoothing or an ample line bundle.

## Analytic scope

Write the central fiber as

\[
Y=V_1\cup V_2\cup V_3,
\qquad D_{ij}=V_i\cap V_j,
\qquad T=V_1\cap V_2\cap V_3.
\]

All three double surfaces and the triple curve are connected; there are no further strata. The components are smooth projective, although their glued union need not be Kähler. The smoothing hypothesis means that \(Y\) is a reduced simple normal crossing fiber of a proper holomorphic map from a smooth complex fourfold to a disk, locally given by a product of coordinates.

The topological nearby fiber can be recovered from the logarithmic central fiber without a Kähler assumption: [Nakayama–Ogus, *Relative rounding in toric and logarithmic geometry*, Theorem 5.1 and the discussion following Corollary 5.2](https://math.berkeley.edu/~ogus/preprints/nakayamaogus.pdf) gives the required topological fiber bundle over the real oriented blowup of the disk. Fixing an argument of the parameter supplies a proper collapse map

\[
c:M\longrightarrow Y.
\]

Its fiber over a point lying on \(k\) components is \((S^1)^{k-1}\). The computations below use this local model and the Leray spectral sequence, not a Kähler version of the Clemens–Schmid sequence. In particular, [Lee's projective type-III Hodge formula](https://arxiv.org/html/1811.11531#S3) is not applied outside its stated hypotheses.

## Cohomology of the central fiber

The three components have \(H^1(\mathcal O)=H^2(\mathcal O)=0\): two are iterated blowups of \(\mathbb P^3\) along smooth curves, and the third is a smooth cubic threefold. Their first rational Betti numbers vanish as well. The double surfaces are rational. The normalization sequence for the structure sheaf, ending at \(\mathcal O_T\), gives

\[
H^1(Y,\mathcal O_Y)=H^2(Y,\mathcal O_Y)=0.
\]

Indeed, the complex of constant global sections is the augmented cochain complex of one filled triangle, and \(H^1(T,\mathcal O_T)\) first occurs in total degree three. The same constant-sheaf normalization calculation in degree one gives \(H^1(Y,\mathbb Q)=0\).

Let

\[
\mu:\bigoplus_i H^2(V_i,\mathbb Q)
\longrightarrow\bigoplus_{i<j}H^2(D_{ij},\mathbb Q)
\]

be the difference of restrictions, with the gluing automorphism included. Then

\[
H^2(Y,\mathbb Q)\simeq\ker\mu.
\tag{3}
\]

Here is a line-bundle proof avoiding any degeneration assumption on a mixed Hodge spectral sequence. The exponential sequence identifies the integral second cohomology of \(Y\), its components, and its double surfaces with their Picard groups. Matching line bundles on the components admit identifications on the double surfaces. Around the single triple curve their composition differs from the identity by a constant in \(\mathbb C^*\), since \(T\) is compact and connected; rescaling one identification removes that constant. Conversely, gluing trivial bundles is unique up to isomorphism because the filled triangle has no first cohomology with constant \(\mathbb C^*\) coefficients. This proves the integral restriction-kernel statement and hence (3).

## Nearby-cycle sheaf

Put \(\mathcal R=R^1c_*\mathbb Q\). The phase coordinates in the local equation \(z_1\cdots z_k=t\) give

\[
R^0c_*\mathbb Q=\mathbb Q_Y,\qquad
0\longrightarrow\mathbb Q_Y
\longrightarrow\bigoplus_i\mathbb Q_{V_i}
\longrightarrow\mathcal R\longrightarrow0,
\tag{4}
\]

where the first map is diagonal on the components through a point. At such a point, \(H^1((S^1)^{k-1},\mathbb Q)=\mathbb Q^k/\mathbb Q(1,\ldots,1)\); dropping absent components gives the generization maps. Also

\[
R^2c_*\mathbb Q=\mathbb Q_T,\qquad
R^qc_*\mathbb Q=0\quad(q>2).
\tag{5}
\]

The labels of the three global components trivialize the orientation local system in (5). Using (3), (4), and the first-cohomology vanishings gives

\[
H^0(Y,\mathcal R)=\mathbb Q^3/\mathbb Q(1,1,1),
\qquad H^1(Y,\mathcal R)=0.
\tag{6}
\]

The potentially nonzero Leray terms in total degree two are therefore

\[
E_2^{2,0}=H^2(Y,\mathbb Q),\qquad
E_2^{1,1}=0,\qquad E_2^{0,2}=\mathbb Q.
\]

Both relevant transgressions can be determined from the normal bundles.

## Component transgression

For \(a=(a_1,a_2,a_3)\), let

\[
\gamma(a)=\sum_i a_i\,
c_1\bigl(\mathcal O_{\mathcal Y}(V_i)|_Y\bigr).
\]

The total central divisor is principal, so \(\gamma\) factors through \(\mathbb Q^3/\mathbb Q(1,1,1)\). The Leray differential

\[
d_2^{0,1}:H^0(Y,\mathcal R)\longrightarrow H^2(Y,\mathbb Q)
\]

is \(\gamma\), up to the common sign convention for phase coordinates. To see this directly, choose local defining equations for \(V_i\). Their arguments give local lifts of the meridian classes; on overlaps the lifts differ by the arguments of the transition units of \(\mathcal O(V_i)\). The resulting degree-two Čech cocycle is its first Chern class.

This map is injective. On \(V_j\), its value is

\[
\gamma(a)|_{V_j}
=\sum_{i\ne j}(a_i-a_j)[D_{ij}].
\tag{7}
\]

If the \(a_i\) are not all equal, choose an index with maximal coefficient and a neighbor with smaller coefficient. The right side is the negative of a nonzero effective divisor on the projective component \(V_j\). Its intersection with the square of an ample class on that component is strictly negative, so it cannot be cohomologically zero. Thus \(d_2^{0,1}\) has rank two. This also proves \(b_1(M)=0\).

## Triple-curve transgression

The degree-two torus-fiber class in \(E_2^{0,2}\) must also be removed; omitting it would leave a gap in (1).

Restrict the collapse map to \(c^{-1}(T)\to T\). This is the principal two-torus bundle formed by the unit circles in

\[
L_i=\mathcal O_{\mathcal Y}(V_i)|_T,\qquad
L_1\otimes L_2\otimes L_3\simeq\mathcal O_T,
\]

with their product phase fixed. For distinct \(i,j,k\), restricting \(V_i\) first to \(V_j\) and then to \(D_{jk}\) gives the divisor \(T\) on \(D_{jk}\). Consequently

\[
\deg L_i=(T^2)_{D_{jk}}.
\]

The mixed caps have triple-curve squares \((-6,3,3)\) on their three double surfaces. All new centers avoid \(T\), so these numbers remain unchanged. Labeling the cubic interfaces as \(D_{23},D_{13}\), the line-bundle degrees are

\[
(\deg L_1,\deg L_2,\deg L_3)=(3,3,-6).
\tag{8}
\]

Let \(\eta\) generate \(H^2(T,\mathbb Q)\), and take fiber generators \(e_1,e_2\) from the first two circle coordinates. The ordinary torus-bundle transgression satisfies, up to a simultaneous sign,

\[
d_2e_1=3\eta,\qquad d_2e_2=3\eta,
\qquad
d_2(e_1e_2)=3\eta(e_2-e_1)\ne0.
\tag{9}
\]

For example, (9) follows by choosing circle connections whose curvature forms represent \(c_1(L_i)\) and applying the Leibniz rule to their wedge product. Proper base change and naturality of Leray compare this restricted bundle with the global collapse map. The global generator of \(H^0(Y,R^2c_*\mathbb Q)\) restricts to \(e_1e_2\), so its global \(d_2^{0,2}\) also is nonzero and therefore injective.

There are now no surviving terms in total degree two except \(H^2(Y,\mathbb Q)/\operatorname{im}\gamma\). No higher differential can enter or leave its position. Hence

\[
\boxed{b_2(M)=\dim\ker\mu-2.}
\tag{10}
\]

The proof of (10) in this setting did not require the central fiber or total space to be Kähler.

## Restriction rank

Before the additional normal correction, the three component Picard ranks are \(2,2,1\). Each connected smooth curve blowup adds one. With \(N\) correction curves,

\[
\sum_i b_2(V_i)=5+N.
\]

Write the coefficients of a component class, before its new exceptional terms, as \(a_iH-b_iE_{\mathrm{old},i}\) on the first two caps and \(tH\) on the cubic threefold. Matching on the two cubic interfaces imposes exactly two independent equations

\[
a_1-5b_1=t,\qquad a_2-5b_2=t.
\tag{11}
\]

Their restriction images on those cubic surfaces have rank one; the other six second-cohomology directions on each cubic surface add no equation. The rational-interface equation is

\[
t(h-v)+b_1(2h+T)-b_2(2v+T)
-\sum_{j\text{ on cap }1}c_j[C_j]
+\sum_{j\text{ on cap }2}c_j[C_j]=0.
\tag{12}
\]

For successive centers, use total transforms for the exceptional-divisor basis. Every center remains a smooth curve on the unchanged strict-transform surface \(S\), so its restriction class in this basis is the displayed \([C_j]\). The centers avoid the cubic interfaces, and do not change (11).

As proved in the preceding note, \(h,v,T\) are linearly independent if \(v\ne h\). Thus \(W\) has dimension two. The first three columns of (12) span exactly \(W\), since

\[
h-v=\tfrac12\bigl((2h+T)-(2v+T)\bigr).
\]

The correction columns increase this rank by exactly \(u\). After imposing (11), there are \(3+N\) variables. Therefore

\[
\dim\ker\mu=3+N-(2+u)=N+1-u.
\]

Combining with (10) proves (2). Since \(\sum_j[C_j]=A_\theta\in W\), one always has \(u\le N-1\), as also required by nonnegativity of the resulting Betti number.

For the single irreducible correction, \(N=1\) and \([C_1]=A_\theta\in W\), so \(u=0\) and \(b_2(M)=0\). A compact Kähler manifold of positive dimension has a nonzero second cohomology class, supplied by its Kähler form. This proves (1) and the claimed exclusion of projective nearby fibers.

## Euler comparison

The original curve blown up on each cubic interface is a member of \(|5H|\) on a cubic surface and has genus 31. Thus the two caps before the new corrections have Euler characteristic \(4+(2-62)=-56\). The cubic threefold has Euler characteristic \(-6\). The three double surfaces have Euler numbers \(18,9,9\), and \(e(T)=0\).

The collapse map has torus fibers of positive dimension on the double and triple strata, whose Euler numbers vanish. Inclusion–exclusion on the component interiors consequently gives

\[
e(M)=\sum_i e(V_i)-2\sum_{i<j}e(D_{ij})+3e(T)
=-190+2N-2\sum_j g(C_j).
\tag{13}
\]

For one correction, \(g(C_1)=5+h\cdot v\), so

\[
e(M)=-198-2h\cdot v,\qquad
b_3(M)=200+2h\cdot v
\quad(v\ne h).
\]

The last equality uses (1) and Poincaré duality. Even if automorphisms with unbounded \(h\cdot v\) and smoothings exist, their growing third Betti numbers would occur outside the projective class because \(b_2=0\). Neither existence assertion is made here.

When \(v=h\), the rational-interface rank drops by one. With one correction the same calculation gives \(b_2=1\), \(g=6\), and \(e=-200\), agreeing with the Hodge numbers of the ordinary quintic smoothing. This check illustrates exactly where changing the plane class removes the remaining second-cohomology direction.

## Remaining construction

For several correction curves, the numerical test \(N\ge u+2\) leaves possible projective nearby fibers. It does not imply them: ample matching, analytic smoothability, and preservation of the required canonical and cohomology conditions still need proof. Different caps or different triple-curve normal degrees also lie outside this calculation. The unrestricted Hodge-bound problem remains unresolved.

The subsequent [split-correction construction](split-correction-chern-obstruction.md) realizes actual boundary-fixing automorphisms and three correction curves with unbounded genus on a special member of this same surface family. It attains \(b_2=1\), but a spanning nearby class has negative cube and positive second-Chern pairing. The [repeated-correction extension](repeated-correction-obstruction.md) now proves this obstruction for every order and distribution of the equal numerical positive-genus pair between the caps. Unrelated decompositions remain outside it.

If the central fiber is projective, [mixed-correction ample matching](mixed-correction-ample-bound.md) separately gives \(h\theta^*h\le5\), at most nine centers, and total genus at most ten, even allowing repeated centers and arbitrary placement. It excludes every nontrivial element of the actual cubic-involution subgroup used in the split construction. Those ample-matching bounds are not asserted for a nonprojective central fiber with a projective nearby fiber.
