# Rational normalization and the sign of a crossing transition

## Result and scope

Let

\[
f:X\longrightarrow Y\rightsquigarrow Z
\]

be an actual projective Calabi–Yau threefold transition. Assume that \(X\) and \(Z\) are smooth with \(K=0\) and \(H^1(\mathcal O)=H^2(\mathcal O)=0\), that \(f\) is crepant, and that the entire singular locus of \(Y\) is a connected reduced nodal curve \(C\). Assume transverse \(A_1\) singularities on the smooth stratum of \(C\), and precisely the local analytic equation

\[
xy=z^2w^2
\]

at its nodes. There are no additional isolated singularities or exceptional divisors over points in this statement.

Write

\[
v=\#\pi_0(\widetilde C),\qquad
q=\sum_i g(\widetilde C_i),\qquad
\delta=\#\operatorname{Sing}C,\qquad
p=p_a(C)=q+\delta-v+1,
\]

and

\[
\ell=h^{1,1}(X)-h^{1,1}(Z),\qquad
G=h^{2,1}(Z)-h^{2,1}(X).
\]

**Proposition.** If \(q=0\), then every actual smoothing component satisfies

\[
\boxed{G\geq0.}
\tag{1}
\]

This covers rational trees, rational cycles, and more general nodal curves with rational normalization. It does not assume a first-order smoothing, a deformation of the contraction, or a simultaneous resolution of the smoothing.

Combining (1) with the previously established intrinsic Euler identity gives

\[
\boxed{\ell\leq 2(p+\delta-1).}
\tag{2}
\]

In particular, for a rational tree,

\[
\ell\leq2\delta-2,
\tag{3}
\]

improving the elementary bound \(\ell\leq v+\delta=2\delta+1\) by three.

The proof does not exclude equality. A second result below examines a concrete candidate for equality: a modified double-cover construction has \(h^{1,1}(X)=9\), but its constructed smooth double-cover branch necessarily has \(h^{1,1}(Z)\geq4\), so \(G\geq1\). The extra target class is proved by a deformation calculation for both blowup centres together.

The established local geometry, Euler identity, and quartic K3 star used as inputs are recorded in [the intrinsic crossing note](nodal-a1-curve-intrinsic-cost.md) and [the rational-tree construction](rational-tree-double-cover-smoothing.md). This note adds the support argument and the two-centre construction; it does not re-audit those inputs.

## Cohomology supported on the exceptional divisor

Use the adapted crepant resolution from the intrinsic crossing calculation. It differs from any given smooth projective crepant resolution by flops, so its Hodge numbers are unchanged. Let \(E=f^{-1}(C)\). The normalization of each irreducible surface in \(E\) is a ruled surface over a component of \(\widetilde C\), modified by point blowups. Thus all these normalizations are rational when \(q=0\). Intersections and conductor curves lie over the finitely many crossing points; the local resolution is toric there.

Consider the mixed Hodge structure on \(H^3(E,\mathbf Q)\). A proper hyperresolution computes its weight-three part from degree-three cohomology of smooth models of the surface components. Terms coming from curves and points cannot supply weight three in total degree three. Consequently

\[
\operatorname{Gr}^W_3H^3(E,\mathbf Q)=0
\qquad(q=0).
\tag{4}
\]

This argument allows a surface component to be nonnormal along a conductor curve. It does not replace the exceptional divisor by a disjoint union or discard the lower-weight cohomology of its incidence pattern.

Since \(E\) is proper, the weights of \(H^3(E)\) are at most three. Alexander duality, with its mixed Hodge structure, identifies

\[
H^3_E(X,\mathbf Q)
\simeq H_3(E,\mathbf Q)(-3).
\tag{5}
\]

By (4), the left side has no weight-three part; all its weights are greater than three. Since \(H^3(X)\) is pure of weight three, strictness gives

\[
\operatorname{im}\bigl(H^3_E(X)\longrightarrow H^3(X)\bigr)=0.
\tag{6}
\]

The ingredients about proper hyperresolutions, weights, strictness, and Alexander duality are the standard mixed Hodge formalism of Deligne; see [*Théorie de Hodge III*, §8 and its introduction](https://www.numdam.org/item/PMIHES_1974__44__5_0.pdf), with the strictness theorem in [*Théorie de Hodge II*, §2.3](https://www.numdam.org/item/PMIHES_1971__40__5_0.pdf). Equations (4)–(6) are the application to this exceptional divisor.

The support sequence now shows that

\[
H^3(X,\mathbf Q)\longrightarrow H^3(X\setminus E,\mathbf Q)
\]

is injective. Dualizing over \(\mathbf Q\), every class in \(H_3(X,\mathbf Q)\) is represented by a compact cycle in \(X\setminus E\).

## The common exterior preserves the intersection pairing

Choose compact representatives in \(X\setminus E\) for a symplectic basis of \(H_3(X,\mathbf Q)\). The contraction identifies their neighborhood with a compact subset of \(Y\setminus C\). An actual smoothing is a smooth submersion near this compact subset, so this neighborhood embeds in nearby \(Z\). This uses only the smooth exterior; the total smoothing space is allowed to be singular along the central curve.

The intersection numbers of the chosen cycles are unchanged. If a linear combination became zero in \(H_3(Z,\mathbf Q)\), its intersection with every chosen cycle would vanish. The original intersection matrix is nondegenerate, so the combination was already zero. Hence

\[
b_3(Z)\geq b_3(X).
\]

For the strict Calabi–Yau threefolds under consideration, \(b_3=2+2h^{2,1}\), proving (1). The earlier Euler identity

\[
\chi(X)-\chi(Z)=4(p+\delta-1),
\qquad
\ell+G=2(p+\delta-1)
\]

then proves (2) and (3).

There is a useful necessary condition for equality. If \(G=0\), the exterior cycles span all of \(H_3(Z,\mathbf Q)\). A three-cycle supported in the complementary local smoothing neighborhood has zero intersection with every exterior cycle and therefore maps to zero in \(H_3(Z,\mathbf Q)\). In particular, all its periods of the global holomorphic three-form vanish. Thus a single nonzero such period would prove \(G\geq1\). No general nonvanishing theorem for these local periods is asserted here.

The same support argument cannot simply be applied when \(q>0\): a ruled surface over a positive-genus curve has weight-three cohomology. In particular, the genus-one-normalization case remains outside (1).

## A split-residual double-cover construction

Take a smooth quartic K3 surface \(S\subset\mathbf P^3\) with a five-line star

\[
C=L+L_1+L_2+L_3+L_4.
\]

The central line \(L\) meets the four pairwise skew leaves at distinct points. Let \(H\) be the hyperplane class. As in the earlier construction,

\[
C^2=-2,\qquad
F=2L+L_1+L_2+L_3+L_4,
\qquad
|2C|=L_1+L_2+L_3+L_4+|F|,
\tag{7}
\]

where \(|F|\) is a primitive elliptic pencil. Its general member is disjoint from all five lines.

Let \(P\) be the plane spanned by \(L\) and \(L_1\). For a general such quartic star,

\[
P\cap S=L+L_1+\Gamma_1,
\qquad
\Gamma_1\sim H-L-L_1,
\]

with \(\Gamma_1\) a smooth plane conic. Choose a general smooth cubic surface \(Q\) containing \(L_2,L_3,L_4\), and put

\[
Q\cap S=L_2+L_3+L_4+\Gamma_2,
\qquad
\Gamma_2\sim3H-L_2-L_3-L_4.
\]

The residual curve \(\Gamma_2\) is smooth of degree nine and genus seven. The two residual curves meet transversely in six points, avoid the four nodes of \(C\), and satisfy

\[
\Gamma_1+\Gamma_2=4H-C.
\tag{8}
\]

For existence of the generic choices, the ideal of three skew lines is 3-regular: its unique quadric gives \(H^1(\mathcal I(2))=0\), and the other required vanishings follow from the cohomology of the lines. Cubics through the three lines therefore generate the residual line bundle on \(S\); Bertini applies. The smoothness and transversality conditions above are open conditions on the choices already used to construct the quartic star.

Blow up \(\Gamma_1\), then the strict transform of \(\Gamma_2\), and call the resulting smooth rational threefold \(B\). Its strict transform of \(S\) is still a K3 surface and

\[
A=-K_B=S,\qquad \mathcal O_S(A)=\mathcal O_S(C),
\qquad \rho(B)=3,\qquad \chi(B)=-6.
\tag{9}
\]

Here \(\chi(B)=4+\chi(\Gamma_1)+\chi(\Gamma_2)=4+2-12\). The six intersections of the centres do not change the genera of their strict transforms.

The anticanonical system is a pencil with base curve \(C\). It contains the reducible member given by the strict transforms of \(P\) and \(Q\). Blow up the central line and then the four disjoint strict transforms of the leaves to resolve this pencil:

\[
\pi:B'\longrightarrow\mathbf P^1,
\qquad
-K_{B'}=\pi^*\mathcal O_{\mathbf P^1}(1),
\qquad
\rho(B')=8,\qquad \chi(B')=4.
\tag{10}
\]

Choose two regular K3 fibres of this pencil. The double cover of \(B\) branched over the corresponding two anticanonical members is \(Y\); its smooth crepant resolution \(X\) is the degree-two base change of \(B'\) branched at those two regular values. The singularities of \(Y\) are exactly transverse \(A_1\) along \(C_{\rm sm}\) and \(xy=z^2w^2\) at the four nodes.

There is an actual smoothing obtained by replacing the branch divisor by a general \(D\in|2A|\). Indeed,

\[
H^1(B,A)=H^2(B,A)=0,
\]

and the restriction to \(S\) is onto. Equation (7) shows that \(|2A|\) has exactly the four leaves as base locus. A general restriction is their union with a disjoint smooth elliptic fibre, so the derivative of \(D\) in \(S\) is nonzero along each leaf. Bertini handles the complement. Thus \(D\) is smooth, and the resulting double cover \(Z\to B\) is smooth with trivial canonical bundle and \(H^1(\mathcal O_Z)=H^2(\mathcal O_Z)=0\).

## The source has Picard rank nine

The K3 pencil has exactly one reducible fibre. To see this on \(\mathbf P^3\), \(\Gamma_2\) is contained in no quadric and in the unique cubic \(Q\). On \(Q\), its divisor class is

\[
D_Q=4H_Q-L_2-L_3-L_4.
\]

For quadrics the residual class has negative hyperplane degree; for cubics it is \(-H_Q+L_2+L_3+L_4\), of degree zero and nontrivial, so it has no nonzero section. Therefore a reducible quartic containing \(\Gamma_2\) must have \(Q\) as a cubic factor. Containment of the conic \(\Gamma_1\not\subset Q\) forces its other factor to be \(P\).

Every blowup centre has multiplicity one for a general pencil member, and the exceptional divisors are horizontal. Hence no additional fibre component is introduced in resolving the pencil. The unique reducible fibre has two components.

For a smooth projective K3 fibration over \(\mathbf P^1\), let \(s\) be the sum over fibres of the number of components minus one, and let \(d\) be the dimension of the invariant part of \(H^2\) of a smooth fibre. The invariant-cycle theorem and cohomology with support in the singular fibres give

\[
b_2=1+s+d.
\tag{11}
\]

Here \(s=1\), so \(d=6\). After the double base change, the reducible fibre has two preimages and \(s=2\). The monodromy image is unchanged: a loop around a regular branch value acts trivially on the K3 cohomology and changes the parity of a lift to the double cover. Thus \(d\) remains six, and

\[
\rho(X)=b_2(X)=1+2+6=9.
\tag{12}
\]

The invariant-cycle input is [Deligne, *Théorie de Hodge II*, Corollary 4.1.2](https://www.numdam.org/item/PMIHES_1971__40__5_0.pdf). The kernel in (11) is generated by the fibre components: over the punctured base the K3 fibres have \(H^1=0\), and degree-two cohomology with support in the omitted fibres is generated by their divisor classes.

The double-cover Euler formula gives

\[
\chi(X)=2\chi(B')-2\chi(S)=-40,
\qquad h^{2,1}(X)=29.
\tag{13}
\]

Also \(A^3=C^2=-2\), \(A\cdot c_2(B)=24\), and a smooth \(D\in|2A|\) has \(\chi(D)=40\). Thus

\[
\chi(Z)=2\chi(B)-\chi(D)=-52,
\qquad
h^{2,1}(Z)=\rho(Z)+26,
\qquad
G=\rho(Z)-3.
\tag{14}
\]

Consequently, equality would require \(\rho(Z)=3\). The following calculation excludes it for the constructed double-cover branch.

## The smoothing gains an additional Picard class

Let \(r\) be the rank of the obstruction map

\[
H^1(T_B)\longrightarrow H^1(\mathcal O_D(D)).
\tag{15}
\]

The cover involution splits the cotangent sheaf as

\[
p_*\Omega_Z^1
=\Omega_B^1\oplus\Omega_B^1(\log D)\otimes K_B.
\tag{16}
\]

Locally this follows from \(u^2=d\) and \(du=(u/2)\,d\log d\). Serre duality and the normal sequence of \(D\subset B\) therefore give

\[
\rho(Z)-\rho(B)
=h^2(T_B(-\log D))
=h^2(T_B)+4-r.
\tag{17}
\]

The number four is intrinsic to this construction. The sequences on \(B\) and \(S\), together with (7), give natural isomorphisms

\[
H^1(\mathcal O_D(D))
\simeq H^1(B,2A)
\simeq H^1(S,2C)
\simeq\bigoplus_{i=1}^4H^1(L_i,\mathcal O_{L_i}(-2)).
\tag{18}
\]

For the last isomorphism use \(2C-\sum L_i=F\) and \(H^1(S,F)=H^2(S,F)=0\). The same sequences give \(H^2(\mathcal O_D(D))=0\), as needed in (17).

Each leaf is a \((-1)\)-curve on \(D\). Its normal bundle in \(B\) is

\[
N_{L_i/B}\simeq\mathcal O(-1)\oplus\mathcal O(-2),
\]

because the normal sequence has quotient \(\mathcal O_D(D)|_{L_i}=\mathcal O(-2)\) and the extension splits. Under (18), a deformation of \(B\) which carries \(L_i\) has zero \(i\)-th obstruction coordinate in (15).

It remains to bound these four obstruction coordinates using deformations of the actual pair of blowup centres, including their six intersection points.

Choose a smooth cubic \(Q\), three ordered skew lines \(L_2,L_3,L_4\) on it, and a plane conic \(\Gamma_1\) disjoint from these lines. There are 19 parameters for \(Q\), a finite choice of the lines, and eight parameters for the conic. Let \(W=Q\cap\Gamma_1\), a reduced set of six points. Choose

\[
\Gamma_2\in|D_Q|,\qquad W\subset\Gamma_2.
\]

These six conditions are independent, and \(h^0(Q,D_Q)=16\). For an explicit verification, the Koszul sequence for the plane conic, twisted by \(D_Q\), is

\[
0\longrightarrow\mathcal O_Q(H_Q-\Sigma L_i)
\longrightarrow
\mathcal O_Q(3H_Q-\Sigma L_i)\oplus
\mathcal O_Q(2H_Q-\Sigma L_i)
\longrightarrow\mathcal I_W(D_Q)\longrightarrow0.
\]

The first term has \(H^2=0\). The two middle terms have \(H^1=0\): for \(3H_Q-\Sigma L_i\) use Kodaira vanishing after adding \(-K_Q=H_Q\); the divisor \(2H_Q-\Sigma L_i\) is the sum of the three disjoint residual lines cut out by the unique quadric through \(L_2,L_3,L_4\), and has \(h^0=1\), \(\chi=1\), \(h^2=0\). Thus \(H^1(\mathcal I_W(D_Q))=0\).

The resulting smooth family of pairs of centres has dimension

\[
19+8+(16-6-1)=36.
\tag{19}
\]

The centres meet at exactly the six points \(W\). All three lines \(L_2,L_3,L_4\) persist after the successive blowups: they avoid \(\Gamma_1\) and are 5-secant to \(\Gamma_2\). Modulo \(\operatorname{PGL}_4\), the tangent image of this family in \(\operatorname{Def}(B)\) has dimension

\[
21+h^0(T_B).
\tag{20}
\]

There is no extra infinitesimal identification in (20). In a trivial deformation of \(B\), the pullback of \(\mathcal O_{\mathbf P^3}(1)\) is uniquely fixed since \(H^1(\mathcal O_B)=0\), and its four sections recover the blowdown to \(\mathbf P^3\) up to projective coordinates. The labelled exceptional divisors then recover both centres.

For a blowup of a smooth curve \(\Gamma\) in a smooth threefold \(V\), the tangent-sheaf Euler characteristic changes by \(-\chi(N_{\Gamma/V})\). This follows by pushing forward vector fields tangent to the centre; the higher direct image of the tangent sheaf vanishes. Here the two normal Euler characteristics are

\[
\chi(N_{\Gamma_1/\mathbf P^3})=8,
\qquad
\chi(N_{\Gamma_2'/\operatorname{Bl}_{\Gamma_1}\mathbf P^3})
=-K_{\operatorname{Bl}_{\Gamma_1}\mathbf P^3}\cdot\Gamma_2'
=36-6=30.
\]

Therefore \(\chi(T_B)=15-8-30=-23\). Moreover \(H^3(T_B)=0\), since its Serre dual injects into \(H^0(\Omega_B^1)=0\) using the effective anticanonical divisor. Hence

\[
h^1(T_B)=23+h^0(T_B)+h^2(T_B).
\tag{21}
\]

The subspace (20) kills the three obstruction coordinates for \(L_2,L_3,L_4\). Equations (20) and (21) bound their rank by \(2+h^2(T_B)\). The fourth coordinate adds at most one. Thus

\[
r\leq3+h^2(T_B).
\]

Substitution in (17) proves

\[
\boxed{\rho(Z)\geq4,\qquad G=\rho(Z)-3\geq1}
\tag{22}
\]

for the actual smooth double covers constructed above, and therefore for the smooth deformation components containing them. No equality \(\rho(Z)=4\) is needed or claimed.

## What remains open

The support argument proves nonnegative gain on **every** actual smoothing component when \(q=0\). The extra-Picard-class argument proves positive gain on the **constructed double-cover component** of the split-residual example. It does not establish that arbitrary abstract smoothings of its singular \(Y\) preserve the cover involution or arise by changing its branch divisor on \(B\).

Thus this batch does not exhibit a neutral rational-tree crossing transition and does not prove that none exists. The equality problem has been reduced to a concrete issue: all local smoothing three-cycles would have to vanish in global homology. The separate case \(p=1,q=1\), where the normalization has an elliptic component, also remains unresolved by the general sign argument.
