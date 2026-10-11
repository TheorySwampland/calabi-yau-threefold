# A fixed-fiber reduction for the Euler-zero reflection

Date: 2026-10-12. Status: a derived reduction theorem and sufficient finite-generation criterion, followed by an exact limitation of the elliptic period argument. Independent review remains pending.

In a bounded covering family, every residual free reflection action deforms to an action on one of finitely many fixed threefolds. Thus the remaining family problem reduces to free involutions on finitely many fixed fibers. If their automorphism groups are finitely generated, the rank-four Lorentz representation gives the required finiteness.

This applies to strict Calabi–Yau intermediate covers with finite fundamental group, not only to simply connected covers. It does not prove that the selected automorphism groups are finitely generated.

## The fixed-fiber theorem

Let \(f:\mathcal Y\to S\) be a smooth projective family of strict Calabi–Yau threefolds over a smooth complex algebraic variety of finite type. Suppose its relevant fibers have

\[
h^{1,1}=h^{2,1}=4.
\tag{1}
\]

Call a free involution a **reflection action** if its eigenvalues on rational \(H^2\) are \(1,1,1,-1\). As established in [quotient-lorentz-hodge.md](quotient-lorentz-hodge.md), such an involution has eigenvalue multiplicities \(8,2\) on \(H^3\), fixes \(H^{3,0}\), and acts as a complex reflection on the four-dimensional Kuranishi germ.

**Theorem.** There are finitely many fibers \(Y_1,\ldots,Y_m\) of \(f\) such that every reflection action on every fiber of \(f\) is equivariantly deformation equivalent to a reflection action on some \(Y_j\). The fibers can be chosen very general over finitely many smooth strata of the space of Hodge involutions.

Here equivariant deformation uses a connected smooth algebraic base carrying a fiberwise involution which is free on every fiber. In particular, every quotient in question is deformation equivalent to \(Y_j/\langle\iota\rangle\) for some free reflection \(\iota\in\operatorname{Aut}(Y_j)\).

### A finite target for the cohomological action

Write

\[
\mathbb V_{\mathbb Z}=(R^3f_*\mathbb Z)/\mathrm{torsion}.
\]

Use the finite reduced algebraic space \(T\to S\) of integral polarized Hodge isometries constructed in [quotient-hodge-isometry.md](quotient-hodge-isometry.md#a-finite-space-of-hodge-isometries). Its input is [Cattani–Deligne–Kaplan, Theorem 1.1](https://arxiv.org/pdf/alg-geom/9402009): the weight-zero endomorphism variation has polarization

\[
q(A,B)=\operatorname{Tr}(AB^\dagger),
\]

and every isometry has \(q(u,u)=\operatorname{rank}\mathbb V=10\). Thus all possible actions on \(H^3\) belong to a single bounded-norm Hodge-class space, finite over \(S\).

Let \(T_{\mathrm{ref}}\subseteq T\) retain the isometries with

\[
u^2=1,\qquad
\dim V^-=2,\qquad
u|_{H^{3,0}}=1.
\tag{2}
\]

The integral relations and eigenvalue multiplicities are locally constant on the space of flat classes. The last condition is locally constant on the involution locus as well. Therefore \(T_{\mathrm{ref}}\) is an open-and-closed union of components and is of finite type.

Let \(\mathcal R\) be the reduced space of free reflection involutions on the fibers. It is represented inside the relative automorphism scheme by the relation \(\iota^2=1\), the free locus, and the indicated locally constant \(H^2\)-eigenvalue condition. There is a morphism

\[
\rho:\mathcal R\longrightarrow T_{\mathrm{ref}}.
\tag{3}
\]

It is separated, étale, and locally of finite type. It is not asserted to be quasi-compact.

For clarity, the local comparison is the one proved in [quotient-hodge-isometry.md](quotient-hodge-isometry.md#the-local-comparison-with-automorphisms). An automorphism \(g\) induces an action \(\alpha_g\) on its full Kuranishi germ. Local Torelli and equivariance give

\[
g^*|H^3\text{ is Hodge at }t
\quad\Longleftrightarrow\quad
\alpha_g(t)=t.
\tag{4}
\]

The automorphism germ and the corresponding Hodge-isometry germ are consequently identical. This remains true after pullback to the given family and reduction.

The additional relation \(g^2=1\) is open and closed locally over the cohomological involution locus: \(g^2\) lies in the relative \(H^3\)-kernel, which is étale over \(S\), and equality with its identity section is open and closed. Freeness is also locally constant in a smooth proper family carrying an involution. Its fixed locus is smooth over the base, by averaging lifts in the infinitesimal smoothness criterion, and proper over the base; its image is therefore both open and closed. Finally, the \(H^2\)-eigenvalue condition is locally constant. Restricting the local comparison by these conditions proves the assertion about (3).

### Choosing finitely many fibers

Choose a finite stratification of \(T_{\mathrm{ref}}\) by smooth connected irreducible locally closed varieties \(Z_j\). Put

\[
\mathcal R_j=\mathcal R\times_{T_{\mathrm{ref}}}Z_j.
\]

Each connected component \(R_{j,\alpha}\) is a smooth irreducible variety of finite type. To justify finite type despite the possible non-quasi-compactness of \(\mathcal R_j\), use the étale-component lemma in [quotient-hodge-isometry.md](quotient-hodge-isometry.md#a-finite-type-lemma-for-an-étale-morphism): a connected component of a separated étale scheme over a normal finite-type base embeds openly into the finite normalization of that base in its finite function-field extension. The assertion concerns each component individually; it does not assume that there are finitely many components.

There are at most countably many \(R_{j,\alpha}\). Indeed, the relative automorphism scheme is contained in the union of graph loci of relative Hilbert schemes, indexed by the countably many Hilbert polynomials; each such Hilbert scheme is of finite type and has finitely many irreducible components.

Étaleness makes every nonempty image

\[
U_{j,\alpha}:=\rho(R_{j,\alpha})\subset Z_j
\tag{5}
\]

open. Since \(\mathbb C\) is uncountable, a complex irreducible variety is not a countable union of proper closed subvarieties. We may therefore choose

\[
z_j\in\bigcap_\alpha U_{j,\alpha}.
\tag{6}
\]

One may additionally avoid any prescribed countable collection of proper closed subvarieties of \(Z_j\). Empty action strata are omitted.

Let \(Y_j\) be the cover fiber over the image of \(z_j\) in \(S\). Every action point in \(R_{j,\alpha}\) is connected within that same smooth component to an action point over \(z_j\), by (6). The pulled-back universal cover family on \(R_{j,\alpha}\) carries its universal free involution. Its quotient is smooth and projective: the norm of a relative ample line bundle has a canonical involution linearization and descends to a relative ample line bundle on the finite free quotient.

Thus the two quotient fibers are deformation equivalent, and the actions themselves are equivariantly deformation equivalent. There are only finitely many strata \(Z_j\), proving the theorem.

This argument does not identify the components \(R_{j,\alpha}\) with a finite covering of \(Z_j\). Their images can be different open subsets, and there can still be infinitely many components. The common very-general point in (6) is what permits a reduction to fixed fibers without asserting properness of the automorphism space.

## A finite-generation criterion

Assume also that the numerical data of every relevant fiber satisfy

\[
F=cQ,\qquad
0\ne c=c_2,\qquad
\operatorname{signature}(Q|_{\ker c})=(1,2).
\tag{7}
\]

**Corollary.** If the finitely many selected groups \(\operatorname{Aut}(Y_j)\) are finitely generated, all reflection quotients in the original family form finitely many deformation classes.

**Proof.** Fix \(Y_j\). The kernel of its action on \(H^2(Y_j,\mathbb Z)/\mathrm{torsion}\) is finite. It fixes an ample numerical class, hence a fixed ample line bundle after killing the finite Picard torsion. The stabilizer of that line bundle is a finite-type algebraic group with zero Lie algebra, since \(H^0(T_{Y_j})=H^{2,0}(Y_j)=0\), and is therefore finite.

Completing the square in (7), as in [quotient-rank-four-group.md](quotient-rank-four-group.md#the-nondegenerate-quadratic-case), identifies the full rational stabilizer of \(F,c\) with \(O(1,2)\). Thus the \(H^2\)-image \(\Gamma_j\) is a finitely generated discrete Lorentz group.

Such a group has only finitely many conjugacy classes of finite subgroups. One route is to pass to its orientation-preserving Fuchsian subgroup of finite index. A finitely generated Fuchsian group has a finite-sided convex fundamental polygon by [Heins, *Fundamental polygons of Fuchsian and Fuchsoid groups*, Theorem 1.1](https://www.acadsci.fi/mathematica/1964/no337pp01-30.pdf). Its finite-type orbifold description makes it word-hyperbolic: in the compact case it is a compact hyperbolic orbifold group, and in the noncompact case it is a finite free product of cyclic groups and a finitely generated free group. See also [Bridson–Conder–Reid, §5–§6](https://people.maths.ox.ac.uk/bridson/papers/BCR/BCR2013.pdf). Finite extension preserves word-hyperbolicity. Finally, a finite subgroup of a word-hyperbolic group is conjugate into a ball of uniformly bounded radius in a finite generating set, by the bounded-diameter quasi-center of its orbit. This gives finitely many finite-subgroup conjugacy classes, including the orientation-reversing reflections. A standard detailed proof is [Bridson–Haefliger, III.\(\Gamma\), Theorem 3.2](https://webhomes.maths.ed.ac.uk/~v1ranick/papers/bridsonhaefligerx.pdf).

Choose a representative \(P\) for each finite-subgroup conjugacy class in \(\Gamma_j\). Its inverse image in \(\operatorname{Aut}(Y_j)\) is finite, because the \(H^2\)-kernel is finite. It has only finitely many subgroups. Lifting conjugators from \(\Gamma_j\) therefore proves that \(\operatorname{Aut}(Y_j)\) has only finitely many conjugacy classes of finite subgroups. In particular it has only finitely many conjugacy classes of free involutions.

Conjugate actions give isomorphic quotients. The fixed-fiber theorem now supplies finitely many quotient deformation classes. \(\square\)

It would suffice to establish finite generation of the actual \(H^2\)-images \(\Gamma_j\), or directly finite conjugacy of their involution subgroups. The corollary does not require finite generation of the larger group preserving the common generic nef cone.

### Intermediate cover scope

For an original free action \(G\curvearrowright Y\), let

\[
K=\ker\bigl(G\longrightarrow
\operatorname{GL}(H^2(Y,\mathbb Q))\bigr).
\]

In the residual cohomological reflection case, \(G/K\simeq C_2\). The intermediate quotient \(Z=Y/K\) is smooth, strict Calabi–Yau, and has finite fundamental group, but need not be simply connected. When \(e(Y)=0\), the free \(H^2\)- and \(H^3\)-kernels coincide; hence \(Z\) still has \(h^{1,1}=h^{2,1}=4\), and its residual involution is free with the required reflection spectrum. Its rational cubic retains form (7), up to the finite étale scaling.

The cohomological-kernel theorem supplies a bounded finite union of families containing all such intermediate \(Z\); see [quotient-cone-action.md](quotient-cone-action.md#the-cohomologically-trivial-kernel). Apply the fixed-fiber theorem and its corollary to these families. The selected fibers are therefore allowed to have finite nontrivial fundamental group. No splitting of \(1\to K\to G\to C_2\to1\) is used or needed.

## The elliptic variation on a reflection locus

There is a useful description of the period geometry, but it supplies no additional control of the number of automorphism lifts.

Over a smooth Hodge-involution stratum, the universal involution \(u\) splits the rational variation into \(V^+\oplus V^-\). The negative part has rank two and types \((2,1),(1,2)\). Thus

\[
W=V^-(1)
\tag{8}
\]

is a polarized integral variation of weight one with Hodge numbers \((1,1)\).

The integral polarization has only two possibilities. Let \(L=H^3(Y,\mathbb Z)/\mathrm{torsion}\), with its unimodular alternating pairing, and \(L^-=\ker(u+1)\). This is a primitive rank-two sublattice. For any element \(x\in(L^-)^\vee\), extend the associated integral linear functional on \(L^-\) to \(L\), using primitivity. Unimodularity represents that extension by some \(z\in L\). Orthogonal projection gives

\[
x=\frac{z-uz}{2}\in L^-\otimes\mathbb Q,
\]

so \(2x\in L^-\). Therefore the discriminant group of \(L^-\) is killed by two. Its Gram matrix is \(dJ\) in a suitable basis, and its discriminant group is \((\mathbb Z/d)^2\); hence

\[
d\in\{1,2\}.
\tag{9}
\]

Dividing the weight-one polarization by \(d\), with its polarization sign, makes it principal without changing the integral local system. The equivalence between polarized weight-one variations and abelian schemes yields an elliptic scheme after a finite level cover of the stratum. For example, level three suffices. The relevant equivalence is stated and proved in [Milne, *Shimura varieties and moduli*, Theorem 7.13](https://www.jmilne.org/math/xnotes/svhIP.pdf).

Locally use a full Kuranishi base \(B\) of dimension four and the fixed divisor \(A\subset B\) of a realized involution. Write

\[
\mathcal L=F^3,\qquad N=N_{A/B},\qquad
\lambda=F^1W.
\]

The equivariant Kodaira–Spencer isomorphism, or local Torelli, identifies the anti-invariant normal direction with \(\mathcal L^\vee\otimes H^{2,1}_-\). Thus

\[
\lambda\simeq\mathcal L\otimes N.
\tag{10}
\]

The elliptic Higgs field is

\[
\theta_W:\lambda\longrightarrow
\lambda^\vee\otimes\Omega_A^1.
\tag{11}
\]

Under (10), it is the component of the Calabi–Yau Yukawa cubic with one tangent argument in \(T_A\) and two normal arguments in \(N\). Equivalently, both are the pairing of the Gauss–Manin derivative of the anti-invariant \(H^{2,1}\)-line with that line. The equality is up to the common polarization-sign convention.

This is an elliptic scheme over a deformation parameter space. It is not an elliptic fibration of \(Y\).

## An exact limit of the period method

**Proposition.** Two automorphisms of one strict Calabi–Yau threefold inducing the same action on \(H^3\) induce the same action on its marked Kuranishi germ. Consequently, two involution lifts of the same cohomological reflection have identical fixed germs, elliptic variations (8), normal lines (10), and mixed Yukawa data (11).

**Proof.** The quotient of the two automorphisms acts trivially on \(H^3\). Naturality makes its induced Kuranishi action commute with, and act trivially on the image of, the period map. Local Torelli makes that period map injective after shrinking. The Kuranishi action is therefore the identity. Everything listed subsequently is constructed from this base action, the common cohomological involution, and the same variation of Hodge structure. \(\square\)

This is stronger than the absence of a current numerical estimate: the enriched Hodge package is the same for every lift of the specified \(u\). It does not prove that infinitely many lifts exist, and it does not rule out a geometric theorem controlling those lifts.

### A local variation with arbitrary elliptic period

The local constraints also impose no constancy requirement on the elliptic variation. Let \(z=(z_1,z_2,z_3)\), let \(w\) be a transverse coordinate, and choose any holomorphic function \(\tau(z)\) with values in the upper half-plane. On a small polydisc put

\[
\mathcal F(z,w)=\frac{i}{2}
\left(1-\sum_{j=1}^3z_j^2\right)
-\frac12\tau(z)w^2.
\tag{12}
\]

Take a constant integral symplectic lattice with basis \(e_0,\ldots,e_4,f_0,\ldots,f_4\) and \(Q(e_i,f_j)=\delta_{ij}\). Define

\[
\begin{aligned}
\Omega={}&e_0+\sum_{j=1}^3z_je_j+we_4\\
&+\left(2\mathcal F-\sum_{j=1}^3z_j\mathcal F_j
-w\mathcal F_w\right)f_0
+\sum_{j=1}^3\mathcal F_jf_j+\mathcal F_wf_4.
\end{aligned}
\tag{13}
\]

Set \(F^3=\langle\Omega\rangle\), let \(F^2\) be spanned by \(\Omega\) and its four first derivatives, and set \(F^1=(F^3)^\perp\). The homogeneous Lagrangian graph of the prepotential gives the bilinear relations and Griffiths transversality. At the origin, the lines are generated by

\[
e_0+if_0,\quad e_j-if_j\ (1\le j\le3),\quad
e_4-\tau(0)f_4.
\]

They satisfy the Hodge–Riemann inequalities with the usual weight-three polarization sign; positivity persists after shrinking. The period map is immersive because its \(e\)-coordinates contain \(z_1,z_2,z_3,w\).

Let \(R\) negate \(e_4,f_4\) and fix the other eight basis elements. Then

\[
R\Omega(z,w)=\Omega(z,-w).
\]

Along \(w=0\), the anti-invariant line is

\[
H^{2,1}_-=\langle e_4-\tau(z)f_4\rangle,
\qquad
Q(\Omega,\partial_j\partial_w^2\Omega)
=\partial_j\tau.
\tag{14}
\]

Thus an arbitrary constant or nonconstant elliptic period is compatible with the reflection, polarization, transversality, and local Torelli. This is an abstract local variation of Calabi–Yau type, not a realization by projective Calabi–Yau threefolds and not a free geometric involution.

### The missing connection to the nef null divisor

The rank-two summand is of Hodge coniveau one. Realizing its elliptic factor by an algebraic correspondence would require placing it inside the geometric coniveau subspace

\[
V^-\subseteq N^1H^3(Y,\mathbb Q).
\tag{15}
\]

The distinction is substantive: [Achter–Casalaina-Martin–Vial, introduction and Proposition 1.1](https://arxiv.org/pdf/1611.07471) identifies the algebraic intermediate-Jacobian contribution with this geometric coniveau and constructs the corresponding curve correspondence. Hodge level one alone is not that assertion. The algebraic graph projector \((1-\iota)/2\) does not show that its image is supported on a divisor.

Even granting such a correspondence, there is no resulting numerical relation between its supporting divisor and the second-Chern-null nef divisor \(D\) produced by the Lorentz argument. In particular, \(H^5(Y,\mathbb Q)=0\), so cup product by every divisor annihilates \(H^3\); that map cannot recognize the null face. Also \(H^1(Y,\mathcal O_Y)=0\) precludes a nonconstant morphism from \(Y\) to an elliptic curve.

The results here therefore give a new fixed-fiber reduction and a precise finite-generation condition. They do not prove nonvanishing of a positive multiple of \(D\), finite generation of the selected automorphism groups, or finite conjugacy of all free reflection lifts without that extra input.
