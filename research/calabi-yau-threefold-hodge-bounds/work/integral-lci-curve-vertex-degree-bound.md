# Integral lci curve vertex degree bound

Batch-forty-three extension: [nonreduced lci structure and descent](nonreduced-lci-vertex-cycle-descent.md) retain the scheme-theoretic identities without reducedness and produce a strictly smaller weighted vertex cycle above d+3s=48. The new vertex need not remain lci; this does not prove a bound for every nonreduced curve.

## Result

Let \(X\) be a smooth strict projective Calabi–Yau threefold with \(\operatorname{Pic}(X)=\mathbb Z[H]\), where \(H\) is primitive and very ample. Suppose its complete embedding lies on a rank-six quadric and the entire scheme-theoretic vertex intersection is a nonempty reduced integral locally complete-intersection curve \(C\). If \(c_2(X)H\ge2H^3\), then

\[
\boxed{H^3\le123,
\qquad h^{1,1}(X)+h^{2,1}(X)\le4674.}
\tag{1}
\]

The curve may be singular. The two spinor hulls remain vector bundles, their canonical cokernels remain invertible sheaves \(A,B\) on \(C\), and \(A\otimes B\simeq\omega_C\). No additional point-defect term appears. The blow-up can be singular, but its intersection identities persist on a resolution. The genus in those identities is the arithmetic genus.

More generally, all these structural and intersection assertions hold for a connected reduced lci curve. In that case the only obstruction to the same numerical argument is a specified excess in the two complementary section spaces. A bound in terms of that excess is given below, together with an example showing that connectedness alone does not remove it.

This extends the accepted [smooth connected curve theorem](smooth-curve-vertex-degree-bound.md). The proof uses its stability, canonical-section and numerical mechanisms after establishing the inputs at singular points; it does not repeat the accepted Segre line-family argument. The [very-ample Hodge estimate](polarized-bound.md) gives the second inequality in (1). These are new deductions pending independent mathematical review. The original unrestricted Hodge-number problem remains open.

## Setup

Initially let \(C\) be connected, reduced and lci, allowing several irreducible components. Its ideal sheaf is exactly the image of the six nonvertex coordinate sections of \(H\); there are no additional isolated or embedded components. Write

\[
d=H^3,\qquad c=c_2(X)H,\qquad
s=HC>0,\qquad g=p_a(C)=h^1(C,\mathcal O_C).
\tag{2}
\]

The equality defining \(g\) uses connectedness and reducedness, which give \(h^0(\mathcal O_C)=1\). Since \(C\) is lci of codimension two, it is Cohen–Macaulay and Gorenstein, and adjunction gives

\[
\det N_{C/X}\simeq\omega_C,
\qquad \deg\omega_C=2g-2.
\tag{3}
\]

In this ambient smooth threefold, a Cohen–Macaulay curve that is Gorenstein is automatically lci. Indeed, locally its minimal Hilbert–Burch resolution has ranks \((t,t+1,1)\), and the Cohen–Macaulay type is \(t\). Type one forces two ideal generators, which form a regular sequence. Thus the integral theorem also covers every reduced integral Gorenstein vertex curve.

## Normal form at a singular point

**Proposition.** Suppose \(R\) is a regular local ring of dimension three, the Plücker coordinates generate a height-two ideal \(I=(u,v)\) which is a regular sequence, and they satisfy the Plücker quadratic relation. An invertible local congruence of the alternating matrix puts them in the form

\[
(p_{12},p_{13},p_{14},p_{23},p_{24},p_{34})
=(a,b,0,0,0,0),\qquad (a,b)=I.
\tag{4}
\]

This requires regularity of the ideal, not smoothness of \(R/I\).

**Proof.** The regular-sequence property gives

\[
\operatorname{gr}_I R\simeq (R/I)[U,V].
\tag{5}
\]

In particular, the degree-two products of a basis of \(I/\mathfrak m_RI\) are independent in \(I^2/\mathfrak m_RI^2\). Write each of the six coordinates as an \(R\)-linear combination of \(u,v\), and take its two coefficient columns modulo \(\mathfrak m_R\). They are independent because the coordinates generate \(I\). Reducing the Plücker relation in \(I^2/\mathfrak m_RI^2\) says that their span is a totally isotropic two-plane in \(\bigwedge^2\mathbb C^4\).

Two independent decomposable two-vectors with zero wedge have a common one-dimensional factor. A constant change of basis therefore takes this span to \(\langle e_1\wedge e_2,e_1\wedge e_3\rangle\). The resulting \(a=p_{12},b=p_{13}\) generate \(I\) by Nakayama's lemma.

The remaining elimination is the regular-sequence calculation in the [curve-defect normal form](smooth-vertex-curve-spinor-defect.md#local-normal-form). Kill \(p_{14}\in(a,b)\) by a congruence. The relation becomes \(ap_{34}=bp_{24}\), so regularity gives \(p_{24}=at,p_{34}=bt\) for some \(t\in R\). A further congruence kills these two entries, and a final one kills \(p_{23}\in(a,b)\). All operations are invertible and preserve the alternating form, proving (4). \(\square\)

The standard regular-immersion fact (5), including at singular points of the center, is recorded in [Stacks Project, Lemma 31.22.5](https://stacks.math.columbia.edu/tag/0638). Its use here replaces the smooth-center language of linear normal coordinates.

The two saturated kernels in (4) are free. Each canonical evaluation has cokernel \(R/(a,b)\), and its reduction on that quotient has constant rank one. Consequently both reflexive spinor hulls \(E,F\) are rank-two bundles on \(X\), with determinant \(H\), and there are line bundles \(A,B\) on the possibly singular \(C\) such that

\[
0\longrightarrow F^*\longrightarrow\mathcal O_X^4
\longrightarrow E\longrightarrow i_*A\longrightarrow0,
\]

\[
0\longrightarrow E^*\longrightarrow\mathcal O_X^4
\longrightarrow F\longrightarrow i_*B\longrightarrow0.
\tag{6}
\]

For the regular immersion \(i:C\hookrightarrow X\), duality identifies

\[
\mathcal Ext_X^2(i_*A,\mathcal O_X)
\simeq i_*(A^{-1}\otimes\det N_{C/X}).
\]

Dualizing (6) and using (3) therefore gives

\[
\boxed{A\otimes B\simeq\omega_C.}
\tag{7}
\]

The rank-one canonical images on \(C\) are line subbundles, including at its singular points. Thus

\[
M=H|_C\otimes A^{-1},\qquad
N=H|_C\otimes B^{-1}
\quad\text{are globally generated}.
\tag{8}
\]

Their degrees on every irreducible component are nonnegative. In particular \(\deg A,\deg B\le s\). These assertions also show why no isolated spinor-hull defect has to be added at a curve singularity.

## Blow-up and projection

Let \(\pi:Y=\operatorname{Bl}_C X\to X\), let \(Z\) be its exceptional Cartier divisor, and put

\[
\overline H=\pi^*H,\qquad L=\overline H-Z.
\tag{9}
\]

The six sections generate \(L\), giving \(f:Y\to Q^4\). The blow-up is locally the hypersurface \(aT_1-bT_0=0\) in \(\operatorname{Spec}R\times\mathbb P^1\). Hence it is Cohen–Macaulay. It is integral and smooth away from the inverse image of the finite set \(\operatorname{Sing}C\). Each fiber over that set is \(\mathbb P^1\), so the possible singular locus has dimension at most one. Serre's criterion therefore makes \(Y\) normal.

The exceptional divisor is

\[
Z=\mathbb P_C(I_C/I_C^2),\qquad
\mathcal O_Y(-Z)|_Z=\mathcal O_Z(1).
\tag{10}
\]

This is a projective bundle over the singular curve; it need not be smooth. The description follows from (5) and the blow-up's exceptional normal-cone description in [Stacks Project, Section 42.53](https://stacks.math.columbia.edu/tag/0FBG). Every geometric fiber of \(Z\to C\) is a projective line, and \(L\) has degree one on it. Its image under the six generating sections is therefore a line in \(\mathbb P^5\).

The proof that \(\dim f(Y)=3\) in the smooth curve theorem needs only this ruling property and primitivity of \(H\). It applies here as follows. An image of dimension at most one contradicts the primitive fibre-divisor observation. If the image were a surface, some irreducible component of \(Z\) would dominate it: otherwise a complete general fiber curve could be chosen disjoint from \(Z\), contradicting ampleness of \(H\). That component supplies a one-dimensional family of lines covering the nondegenerate image. The accepted ruling argument gives a rational map to their parameter curve. A hyperplane containing two general ruling lines then pulls back to a section of \(H\) containing two nonzero general fiber divisors, again contradicting primitivity. This also works when \(C\) has several components, since one dominating component suffices.

Thus, writing \(T=f(Y)\in|\mathcal O_{Q^4}(k)|\) and \(e\) for the generic degree,

\[
\dim T=3,\qquad V:=L^3=2ke\ge4.
\tag{11}
\]

Nondegeneracy of \(T\) gives \(k\ge2\), exactly as in the smooth case.

Choose a resolution \(\rho:\widehat Y\to Y\) which is an isomorphism over the smooth locus. All further intersections may be computed on \(\widehat Y\) with the pullbacks of \(L,\overline H,Z\); the projection formula preserves their triple intersections.

## Intersection and Chern identity

The projective-bundle formula on (10), valid over the singular base, gives

\[
\overline H^2Z=0,\qquad
\overline H Z^2=-s,\qquad
Z^3=-\deg N_{C/X}=-(2g-2).
\tag{12}
\]

For example, if \(\xi=c_1(\mathcal O_Z(1))\), then \(Z|_Z=-\xi\), while the rank-two quotient convention gives \(p_*\xi=1\) and \(p_*\xi^2=c_1(I_C/I_C^2)\). This proves the signs and shows that the arithmetic genus in (12) already accounts for the curve singularities.

Consequently

\[
\boxed{V=d-3s+2g-2,\qquad
b:=L^2Z=2s-2g+2,\qquad d=V+s+b.}
\tag{13}
\]

Both \(L\) and \(\overline H\) are nef on the resolution, and are big by (11) and \(d>0\). Also \(b\ge0\), since \(Z\) is effective. The mixed-intersection inequality there gives

\[
(d-s)^2\ge dV,
\qquad
d\le V+2b+\frac{b^2}{V},
\qquad
s\le b+\frac{b^2}{V}.
\tag{14}
\]

Put \(\alpha=c_2(E)H\), \(\beta=c_2(F)H\), and \(\epsilon=\chi(C,A)\). Since the cokernels in (6) are line bundles on a Cohen–Macaulay curve, their Chern characters still have degree-two part \([C]\) and degree-three part their Euler characteristic. Thus the exact sequences yield the same identities as before:

\[
\alpha+\beta=d-s,\qquad \beta-\alpha=2\epsilon,
\qquad
\chi(E)+\chi(F)=\frac{c-d+3s}{6}.
\tag{15}
\]

There is no smoothness assumption in this Chern-character calculation.

If \(C\) is integral, let \(\nu:\widetilde C\to C\) be its normalization, let \(\widetilde g=g(\widetilde C)\), and let \(\delta=\ell(\nu_*\mathcal O_{\widetilde C}/\mathcal O_C)\). Then \(g=\widetilde g+\delta\), so normalization notation would instead read

\[
V=d-3s+2\widetilde g-2+2\delta,
\qquad b=2s-2\widetilde g+2-2\delta,
\]

\[
\epsilon=\chi(\widetilde C,\nu^*A)-\delta.
\tag{16}
\]

These are the explicit singularity corrections if geometric genus is used. They disappear from the formulas when arithmetic genus and line bundles on \(C\) are retained.

## Stability and canonical section

The accepted stability argument applies to \(E,F\): they are bundles, their canonical sections generate off \(C\), and a section of either dual would put the three-dimensional Grassmannian image in a plane. With \(\operatorname{Pic}(X)=\mathbb Z[H]\), a saturated rank-one subsheaf therefore has nonpositive slope. Both rank-two bundles are \(H\)-slope-stable. The same Bogomolov inequality gives

\[
\alpha\ge d/4,\qquad\beta\ge d/4,\qquad
s\le d/2.
\tag{17}
\]

The four-section argument is applied to the pulled-back spinor bundles on the smooth resolution \(\widehat Y\). Its determinant and tautological intersection inputs remain \(c_1=L\), \(c_2L=V/2\), \(\xi^4=0\), and \(\xi^3p^*L=V/2>0\). Sections inject into those of the stable hulls on \(X\), so the same determinant-span bound holds. The curve-of-planes alternative is excluded by the same primitive fibre-divisor observation.

For the remaining smooth-quadric alternative, it is unnecessary to compute \(\operatorname{Pic}(\widehat Y)\). That alternative would make \(L\) divisible by two. Choose a fiber \(\ell\simeq\mathbb P^1\) over a smooth point of \(C\). The resolution is an isomorphism there and \(L\ell=1\), which directly excludes such divisibility. Thus the accepted canonical-section argument gives exactly four sections for each pulled-back spinor bundle, and consequently for both canonical image sheaves \(E',F'\) on \(X\).

Cohomology of (6) and Serre duality on the smooth threefold then give the numerical input

\[
\frac{c-d+3s}{6}
\le8+h^0(C,A)+h^0(C,B),
\qquad d\ge3s-18.
\tag{18}
\]

The latter uses the same no-subpencil determinant estimate and \(c\ge2d\). Neither cohomology calculation requires a smooth curve base.

## Integral curve degree

Suppose now that \(C\) is integral. Its Gorenstein duality and line-bundle Riemann–Roch give

\[
h^1(A)=h^0(B),\qquad
\chi(A)=\deg A+1-g.
\tag{19}
\]

If both section spaces are nonzero, multiplication into \(H^0(\omega_C)\) has no zero products because \(C\) is integral and the factors are line bundles. The Hopf inequality therefore still gives

\[
h^0(A)+h^0(B)\le g+1.
\tag{20}
\]

Equations (13), (17)–(18), and (20) are precisely the inputs used in the accepted smooth-curve numerical calculation: they yield \(b\le26\), \(V\le60\), \(d\le2(V+b)\), and (14). For \(V\le26\), these give \(d\le104\); for \(26\le V\le60\), they give

\[
d\le V+52+\frac{676}{V}
\le\frac{1849}{15}<124.
\tag{21}
\]

If \(h^0(A)=0\), then \(\epsilon=-h^0(B)\), while \(\deg B\le s\) gives \(h^0(B)\le s-g+1\). Combining (15), (17), and (18) gives

\[
s\le d/12+8,\qquad
d\le3s+54-6g,
\qquad d\le104-8g\le104.
\tag{22}
\]

The other vanishing case exchanges \(A,B\). Thus the integer \(d\) is at most \(123\) in every integral case, proving (1).

## Connected reducible defect

For a connected reduced lci curve, all results through (18) remain valid, as do the duality and Riemann–Roch formulas (19). Consequently if either section space vanishes, (22) still gives \(d\le104\).

If both are nonzero, define the nonnegative integer

\[
\kappa=\max\{0,\ h^0(A)+h^0(B)-g-1\}.
\tag{23}
\]

This measures the precise failure of the integral multiplication bound. Replacing (20) by its definition, (18) gives

\[
d+3s\le6g+54+6\kappa,
\qquad b\le B_\kappa:=26+2\kappa.
\tag{24}
\]

Write \(K_\kappa=60+6\kappa\). Substituting \(g=s+1-b/2\), \(d=V+s+b\), and (14) into the first inequality of (24) gives

\[
V^2+2bV-K_\kappa V-2b^2\le0.
\tag{25}
\]

Since \(b\le B_\kappa<K_\kappa\), equation (25) excludes \(V>K_\kappa\). If \(V\le B_\kappa\), stability gives \(d\le2(V+b)\le4B_\kappa\). If \(B_\kappa\le V\le K_\kappa\), (14) gives

\[
d\le V+2B_\kappa+\frac{B_\kappa^2}{V}
\le K_\kappa+2B_\kappa+\frac{B_\kappa^2}{K_\kappa}.
\]

The last expression also dominates \(4B_\kappa\), because their difference is \((K_\kappa-B_\kappa)^2/K_\kappa\). Therefore

\[
\boxed{
d\le\left\lfloor
\frac{(86+8\kappa)^2}{60+6\kappa}
\right\rfloor
\quad\text{when }h^0(A)h^0(B)>0.
}
\tag{26}
\]

At \(\kappa=0\), this is the same bound \(123\). A uniform bound for this one section-space defect would consequently extend the degree bound to connected reduced reducible Gorenstein vertex curves.

Connectedness alone does not bound \(\kappa\) from the abstract line-bundle data (7)–(8). Take \(C=C_1\cup C_2\) to be two projective lines meeting transversely at one node. It is connected, reduced and Gorenstein, with \(g=0\). For any integer \(n\ge1\), choose line bundles of multidegrees

\[
\deg H|_C=(n,n),\qquad
\deg A=(n,-n-1),\qquad
B=\omega_C\otimes A^{-1},\quad
\deg B=(-n-1,n).
\tag{27}
\]

Since \(\omega_C\) has multidegree \((-1,-1)\), these are complementary. A section of \(A\) is a section of \(\mathcal O_{C_1}(n)\) vanishing at the node and zero on \(C_2\), so \(h^0(A)=n\); similarly \(h^0(B)=n\). Their products are zero. On the other hand, \(H|_C\otimes A^{-1}\) and \(H|_C\otimes B^{-1}\) have multidegrees \((0,2n+1)\) and \((2n+1,0)\), respectively, and both are globally generated. Thus

\[
\kappa=2n-1
\tag{28}
\]

is unbounded under these curve-line-bundle conditions. This is an obstruction to the section-space argument, not a claimed realization as the vertex data of a Calabi–Yau threefold.

## Scope

The singular integral lci curve case has the same explicit degree bound as the smooth integral case. The singularities require arithmetic genus and a resolution for intersection theory; they do not create additional local spinor cokernel terms. Reduced connected reducible curves retain all the module and intersection structure but may have the nonzero multiplication defect (23).

The local normal form itself also works for nonreduced lci ideals, but reducedness was used for normality of the blow-up, the smooth generic ruling fiber on the chosen resolution, and the curve section estimates. No degree bound for a nonreduced base, a non-lci curve, or a curve with additional isolated or embedded vertex structure is asserted here. No computer-algebra computation or unchanged verification was needed.
