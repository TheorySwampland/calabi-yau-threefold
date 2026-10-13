# Isolation at a common Higgs zero

Date: 2026-10-14. Status: a derived local isolation theorem for every hypothetical polarized integral realization of the ten-puncture candidate with Hodge degree profile \((a,b)=(1,3)\). The argument applies even when the two Higgs arrows vanish at the same interior point. It establishes isolation of the reduced Hodge locus, while allowing an obstructed infinitesimal tangent. It does not establish existence, a global finiteness theorem, or faithfulness of the monodromy representation.

## Statement

Let \(U=\mathbf P^1\setminus S\), \(|S|=10\), and let \(\rho_n\), \(n\ge1\), be the Zariski-dense integral symplectic representation in [period-mum-content-counterfamily.md](period-mum-content-counterfamily.md). Its local monodromies are nine primitive transvections and one regular unipotent \(T_n\). Suppose that it admits a polarized real weight-three variation with Hodge numbers \((1,1,1,1)\) and with Deligne-extended Hodge lines

\[
E^{3,0}=L=\mathcal O(1),\qquad
E^{2,1}=M=\mathcal O(3),\qquad
E^{1,2}=M^{-1},\qquad E^{0,3}=L^{-1}.
\tag{1}
\]

**Theorem.** Every holomorphic disk of fixed-monodromy polarized Hodge realizations through this point has constant image in the moduli space of marked ten-pointed rational curves. The normalized polarized flag itself is locally isolated on the reduced analytic flag space. This holds without a disjointness condition on the zero divisors of the outer and middle Higgs arrows.

There are two new ingredients. First, negativity of the deeper Hodge components upgrades relative Griffiths transversality to transversality on the total space of any actual family. Second, the unique primitive MUM monodromy forces the map to the normalized period image to have degree one, including when that image has orbifold points. The nonintegrability of the rank-two horizontal distribution then rules out a positive-dimensional family.

## Total transversality

Consider a smooth proper family \(\pi:\bar X\to B\) of pointed rational curves over a disk, with the marked sections forming a relative divisor \(D\), and put \(X=\bar X\setminus D\). Fix the topological marking and the monodromy representation. The integral local system on \(X\) therefore has a flat symplectic pairing and a total nilpotent-residue Deligne extension \((V,\nabla,Q)\) on \(\bar X\).

Assume a holomorphic self-dual filtration \(F^\bullet V\) by subbundles gives the polarized variation on each fiber and satisfies relative logarithmic Griffiths transversality. This is precisely the setting obtained by pulling the universal filtration back along a disk in the relative polarized flag space of [Esnault–Kerz, Appendix A, Proposition A.2](https://arxiv.org/html/2408.13910v5#A1). Its pieces with fixed ranks and degrees are projective over the pointed-curve base, and its polarized locus is a union of connected components. Thus the premise is supplied by the actual analytic Hodge locus; it is not an assumed parametric extension theorem for separately chosen fiberwise filtrations.

Put

\[
\mathfrak a=\mathfrak{sp}(V,Q),\qquad
R=\mathfrak a/F^{-1}\mathfrak a.
\]

The total connection and filtration define the second fundamental form modulo horizontal directions,

\[
\sigma:T_{\bar X}(-\log D)\longrightarrow R.
\tag{2}
\]

This is an \(\mathcal O_{\bar X}\)-linear map: the symbol of the connection disappears in the quotient by filtration-preserving operators, and further quotienting by \(F^{-1}\mathfrak a\) tests the failure of Griffiths transversality. Relative transversality means that (2) vanishes on the relative logarithmic tangent bundle. The logarithmic tangent sequence consequently gives a factorization

\[
\bar\sigma:\pi^*T_B\longrightarrow R.
\tag{3}
\]

On a fiber \(C\), the Hodge filtration of \(R\) has the exact sequence

\[
0\longrightarrow (LM)^{-1}
\longrightarrow R|_C
\longrightarrow L^{-2}\longrightarrow0.
\tag{4}
\]

The two line bundles are \(\mathcal O(-4)\) and \(\mathcal O(-2)\). Hence \(H^0(C,R|_C)=0\). Restricting (3) to every fiber gives zero, so \(\sigma=0\). The family is therefore logarithmically Griffiths transverse on its total space:

\[
\nabla F^p\subset F^{p-1}\otimes\Omega^1_{\bar X}(\log D).
\tag{5}
\]

There is no extra divisor twist from moving punctures. Near a marked section write \(x=z-p(t)\), so that \(D=(x=0)\). The horizontal lift \(\partial_t|_x\) is tangent to \(D\), and contracting the logarithmic connection with it is regular. The apparent term \(p'(t)N/x\) in the nonlogarithmic lift \(\partial_t|_z\) is an artifact of that lift.

The proof used only the negativity of the two line bundles in (4). In particular, it is unaffected by a common zero of the Higgs arrows or by failure of a holomorphic splitting of \(V\).

## Rank of the total period map

For Hodge numbers \((1,1,1,1)\), the period domain is

\[
\mathcal D=\operatorname{Sp}_4(\mathbf R)/(U(1)\times U(1)).
\]

Its horizontal tangent distribution has complex rank two. In a symplectic Hodge basis, its negative-degree Lie algebra components can be written as

\[
\mathfrak g^{-1}=\langle A,B\rangle,
\quad A=E_{21}-E_{43},\quad B=E_{32},
\qquad
\mathfrak g^{-2}=\langle C\rangle,
\quad C=E_{31}+E_{42}.
\]

Direct multiplication gives

\[
[A,B]=-C\ne0.
\tag{6}
\]

Thus the Levi bracket \(\Lambda^2\mathfrak g^{-1}\to\mathfrak g^{-2}\) is an isomorphism between one-dimensional spaces. For a horizontal holomorphic map, its tangent image is annihilated by this bracket. Equivalently, the degree \(-2\) Maurer–Cartan equation for a negative component \(A\eta+B\zeta\) is \(\eta\wedge\zeta=0\). Therefore every such map has complex differential rank at most one.

By (5), the period map of \(X\) is horizontal, so its rank is at most one. Its restriction to any fiber is nonconstant: a constant polarized period map has monodromy in a compact stabilizer and hence finite integral monodromy, contrary to Zariski density.

## Degree of the period map

The following argument extends the smooth-target pullback obstruction in [period-primitive-pullback.md](period-primitive-pullback.md) to the actual arithmetic period image.

Let \(\Phi:U\to\operatorname{Sp}_4(\mathbf Z)\backslash\mathcal D\) be a hypothetical realization. All ten boundary monodromies have infinite order. [Griffiths, *Periods of integrals on algebraic manifolds, III*, Proposition 9.11(i) and the proof of Theorem 9.6, pp. 157–158](https://publications.ias.edu/sites/default/files/periodsofintegralIII.pdf) therefore make \(\Phi\) proper. Its image \(Z\) is a closed analytic curve. The [Bakker–Brunebarbe–Tsimerman algebraicity theorem, Theorem 1.1](https://benjamin-bakker.github.io/griffiths.pdf), makes this image quasi-projective and the map to it algebraic. Let \(Y\to Z\) be its normalization. The induced map

\[
f:U\longrightarrow Y
\tag{7}
\]

is finite and surjective, and extends to a finite map

\[
\bar f:\mathbf P^1\longrightarrow\bar Y
\tag{8}
\]

of smooth compact curves. Write \(d=\deg f\).

### Generic stabilizer

The integral local system need not descend to an ordinary local system on all of the coarse curve \(Y\). This issue cannot be suppressed by referring only to the earlier smooth-target pullback theorem.

Let \(\widetilde\Phi:\widetilde U\to\mathcal D\) be the lifted period map, and let \(K\) be the subgroup of \(\operatorname{Sp}_4(\mathbf Z)\) fixing its entire image pointwise. The stabilizer of any point of \(\mathcal D\) is compact, so \(K\) is finite. Equivariance makes \(K\) normalized by the monodromy group \(\Gamma=\rho_n(\pi_1(U))\). The kernel of the resulting finite conjugation action \(\Gamma\to\operatorname{Aut}(K)\) has finite index and is still Zariski dense. Every element of \(K\) consequently commutes with \(\operatorname{Sp}_4\), so

\[
K=\{I,-I\}.
\tag{9}
\]

Here both scalar matrices act trivially on \(\mathcal D\). If an integral matrix fixes a nonempty open arc of the lifted image, the identity theorem makes it fix the entire image. It follows that the generic stabilizer along the period curve is exactly (9).

After deleting finitely many points of \(Y\), its map to the effective period quotient therefore lies in the free locus and pulls back the universal projective integral local system. Its structure group is

\[
\operatorname{PSp}_4(\mathbf Z)
=\operatorname{Sp}_4(\mathbf Z)/\{\pm I\}.
\tag{10}
\]

One can see the finiteness of the exceptional set without assuming the ambient quotient is algebraic. Pass to a principal congruence subgroup of level at least three. The finite cover of \(U\) and its period image are algebraic by the same period-image theorem. The induced finite map of normalized period images is algebraic: it is dominated by the algebraic map from the source cover, so its pullback on function fields is rational, and its holomorphic extension is a morphism of algebraic curves. A stabilizer preserving the local lifted branch contributes a branch value unless it is the generic central stabilizer. A stabilizer permuting distinct lifted branches contributes a singularity or intersection point in the finite union of translated level period images. All these sets are finite on algebraic curves. Removing their images yields (10). No change of the original integral lattice is made.

### Integral root with a central sign

Let \(p_0\) be the unique MUM puncture and set \(y=\bar f(p_0)\). Properness of (7) implies \(y\in\bar Y\setminus Y\). A sufficiently small punctured disk about \(y\) avoids the finitely many exceptional interior points. Its projective monodromy has a lift \(B\in\operatorname{Sp}_4(\mathbf Z)\). If \(e\) is the ramification index of (8) at \(p_0\), comparison with the source projective local system gives, after integral conjugacy,

\[
B^e=\delta T_n,\qquad \delta\in\{1,-1\}.
\tag{11}
\]

This central sign is necessary; no ordinary integral descent across a generic \(\{\pm I\}\)-stabilizer is being assumed.

Put \(A=T_n-I\) and let \(L_j=\mathbf Z^4\cap\ker A^j\), \(0\le j\le4\). These form the saturated full Jordan flag. The absolute adjacent coefficients of \(A\) are

\[
(m_1,m_2,m_3)=(2n,1,2n),
\tag{12}
\]

as established in the primitive-pullback note. Equation (11) implies that \(B\) commutes with \(T_n\), so it preserves this flag and acts on each rank-one quotient by a sign. Commutation with each nonzero adjacent map forces all signs to equal one common \(\varepsilon\in\{1,-1\}\). Hence \(N=B-\varepsilon I\) lowers the flag by at least one step. Modulo two steps,

\[
B^e=\varepsilon^e I+e\varepsilon^{e-1}N.
\tag{13}
\]

Comparison with (11) shows \(\varepsilon^e=\delta\) and \(e\mid m_j\) for every \(j\). The coefficient \(m_2=1\) gives

\[
e=1.
\tag{14}
\]

This also treats a quasi-unipotent lift \(B\), including a nontrivial scalar semisimple part. No positivity or unipotence assumption on \(B\) was used.

The matrix \(B\) has a single length-four Jordan block: a positive power of an invertible complex matrix preserves its Jordan-block sizes, and (11) has that block type. At every other point \(p\in\bar f^{-1}(y)\), source projective monodromy is the class of \(B^{e_p}\). Its integral lift, up to a central sign, still has one length-four Jordan block. Such a matrix is neither a transvection nor the identity. There is therefore no other point over \(y\):

\[
\bar f^{-1}(y)=\{p_0\},\qquad d=e=1.
\tag{15}
\]

Consequently (7) is an isomorphism onto the normalization of the period image. This is a statement about the degree of the period map; it does not assert that \(\pi_1(U)\to\Gamma\) is injective.

## Constancy of an actual family

Return to the disk family and let \(Z_0\) be the closed period image of the fiber over \(0\). Choose a point of that fiber where its period map is immersive and its image belongs to the smooth, generic-stabilizer locus of \(Z_0\). The total period map has rank at most one and the vertical derivative is nonzero there. The holomorphic constant-rank theorem makes its local image the same curve germ as the central fiber. In particular, an open subset of \(X\) maps into \(Z_0\).

Since \(Z_0\) is a closed analytic subset of the period quotient, its inverse image is a closed analytic subset of the connected smooth space \(X\). It contains an open set, and therefore equals \(X\). The total period map factors through \(Z_0\), and normality of \(X\) lifts this factorization to its normalization \(Y_0\).

Every fiber map \(U_t\to Y_0\) is proper and nonconstant, hence finite and surjective. The argument (11)–(15), applied on that fiber, gives degree one. Thus every \(U_t\) is isomorphic to the same curve \(Y_0\). Their compactifications and puncture sets are isomorphic; the labels remain fixed after shrinking the disk because their possible permutations form a discrete finite set. The map from the disk to the moduli space of marked ten-pointed rational curves is constant.

For an irreducible integral local system, the normalized polarized Hodge filtration on a fixed curve is unique; this is [Esnault–Kerz, Theorem 5.1(ii)](https://arxiv.org/html/2408.13910v5#S5). Hence an actual disk in the normalized polarized flag space is constant as well.

A positive-dimensional germ of a finite-dimensional reduced complex analytic space contains a nonconstant analytic disk after normalization of a curve section. The preceding argument excludes such a disk. The reduced polarized flag germ is therefore an isolated point. Properness of its fixed-degree piece over the pointed-curve base and uniqueness of the flag over the initial base point give local isolation of the fixed-monodromy realization locus in the base.

## Infinitesimal consequence and limitation

The conclusion does not require the filtered deformation tangent space to vanish. The bidirectional Čech construction in [period-new-filtered-tangent.md](period-new-filtered-tangent.md) proves that, when the common divisor is the single simple interior point, the full filtered first-order tangent space has dimension exactly one. The theorem above says that no nonzero such tangent can be the tangent of a nonconstant actual holomorphic family. Consequently the local analytic flag ring is Artinian of embedding dimension one and has the form

\[
\boxed{\quad \mathcal O_{G,\xi}\cong\mathbf C\{t\}/(t^m),\qquad 2\le m<\infty.\quad}
\tag{16}
\]

Here \(G\) denotes the local self-dual logarithmic filtered flag space at the polarized point. Polarization is open there, so it does not add an infinitesimal equation. The exponent \(m\), and hence the first obstructed lifting order, is not computed by this argument.

In particular, birationality onto the normalized image permits the period map to have a cusp in its coarse image. Such a cusp explains how a first-order branch direction can coexist with rigidity of actual parametrizations.

The remaining realization question is unchanged: the argument applies to each hypothetical polarized integral realization and does not construct one. It also does not bound the number of isolated realizations, rule out their accumulation at the boundary of pointed-curve moduli, or bound \(n\). Its new content is that a common Higgs zero does not provide a positive-dimensional fixed-monodromy family for these primitive-MUM candidates.
