# A spherical bundle at a common source point

Date: 2026-10-27. Status: new consequences of full Fourier–Mukai faithfulness in the common-point case. The deduction includes the full possibly nonreduced exceptional scheme. It proves an exact Chern relation, global generation of the square of a geometric line bundle, and an upper bound on exceptional embedded deformations. It does not yet bound the line-bundle volume or the number of distinct partner components. The mathematical deduction awaits independent review.

## Setting and result

Retain the [common-point setting](general-curve-kernel-common-point.md): \(X,Y\) are smooth projective strict Calabi–Yau threefolds, and an equivalence

\[
\Phi=\Phi_{I_{\mathcal Z}}:D^b(Y)\xrightarrow{\sim}D^b(X)
\tag{1}
\]

is defined by a flat family \(f:\mathcal Z\to Y\) of connected reduced nodal curves, with smooth general member. Fix a point \(x\in X\) belonging to every member, and let \(s:Y\to\mathcal Z\) be its constant section. Define bundles on \(Y\)

\[
N=s^*N_{\mathcal Z/(X\times Y)},\qquad
E=N^\vee,\qquad
L=\det N=s^*\omega_f.
\tag{2}
\]

The relative gradient is

\[
d:E\longrightarrow T_x^*X\otimes\mathcal O_Y.
\tag{3}
\]

In this note \(B=D_1(d)\) denotes the **full maximal-minor scheme**, rather than its reduction. Assume

\[
\operatorname{codim}_Y B=2.
\tag{4}
\]

Thus the node-at-\(x\) locus has no divisorial component. No reducedness, smoothness, irreducibility, or disjointness of \(B\) is assumed.

The earlier theorem gives a nef, big, semiample, nonample \(L\) and a birational contraction \(\varphi:Y\to T\) taking \(B_{\mathrm{red}}\) to finitely many points. Full faithfulness now gives the following stronger result.

**Theorem.** Put \(b=h^0(B,\mathcal O_B)\). Then

\[
\boxed{\quad
L|_B\simeq\mathcal O_B,\qquad
H^1(B,\mathcal O_B)=0,\qquad
N\text{ is spherical},\qquad
(h^0,h^1,h^2,h^3)(N)=(3,1,0,0).
\quad}
\tag{5}
\]

In particular,

\[
\boxed{\qquad
L^3=2b,\qquad
c_2(Y)\cdot L=4L^3+24,\qquad
h^0(Y,L)=b+2.
\qquad}
\tag{6}
\]

Moreover,

\[
\boxed{\qquad
L^{\otimes2}\text{ is globally generated},\qquad
h^0(B,N_{B/Y})\le3.
\qquad}
\tag{7}
\]

Here \(b\) counts all global functions on the exceptional scheme, including nilpotents. It cannot be replaced without proof by the number of reduced components.

The normal bundle of every smooth reduced connected component of \(B\) is either

\[
\mathcal O_{\mathbf P^1}(-1)^{\oplus2}
\quad\text{or}\quad
\mathcal O_{\mathbf P^1}\oplus\mathcal O_{\mathbf P^1}(-2).
\tag{8}
\]

These are consequences of the actual gradient and node Hessian, not assumptions on a contraction format.

## The full exceptional scheme

At every point of \(B\), the gradient has rank exactly one; rank zero would give embedding dimension three for the fiber singularity, whereas a node has embedding dimension two. After invertible row and column operations, its local matrix has the form

\[
\begin{pmatrix}
1&0\\
0&a\\
0&b'
\end{pmatrix}.
\tag{9}
\]

Thus the maximal-minor ideal is locally \((a,b')\). Assumption (4) makes this a regular sequence. Consequently \(B\) is a projective Gorenstein local complete intersection curve, possibly nonreduced.

The gradient kernel and image are line bundles on the full \(B\):

\[
K=\ker(d|_B),\qquad J=\operatorname{im}(d|_B),\qquad
Q=(T_x^*X\otimes\mathcal O_B)/J.
\tag{10}
\]

The node Hessian is nondegenerate after reduction, hence is an isomorphism also over the possibly nonreduced \(B\):

\[
Q^\vee\xrightarrow{\sim}Q\otimes K^\vee.
\tag{11}
\]

Taking determinants as in the preceding note gives the stronger scheme-level statement

\[
L^{\otimes2}|_B\simeq\mathcal O_B.
\tag{12}
\]

The three gradient minors give the Hilbert–Burch sequence

\[
\boxed{\quad
0\longrightarrow E\longrightarrow\mathcal O_Y^{\oplus3}
\longrightarrow I_B\otimes L\longrightarrow0.
\quad}
\tag{13}
\]

This can also be checked directly from (9); the local two-generator Koszul relation identifies its first map with the gradient.

The support of \(B\) is a union of whole fibers of \(\varphi\). Indeed, choose an even \(m\) with \(L^{\otimes m}=\varphi^*H\). The \(m\)-th powers of the three minors descend to sections of \(H\), since \(\varphi_*\mathcal O_Y=\mathcal O_T\). They vanish at every point of \(\varphi(B)\), so all minors vanish throughout each corresponding fiber. Therefore those fibers have dimension one by (4).

Since \(\varphi\) is birational and \(K_Y\simeq\mathcal O_Y\), Grauert–Riemenschneider vanishing gives

\[
R^i\varphi_*\mathcal O_Y=0\quad(i>0).
\tag{14}
\]

One may use the relative vanishing theorem [Murayama, *Relative vanishing theorems for \(\mathbf Q\)-schemes*, Theorem A(i)](https://api.algebraicgeometry.nl/Article/20827/2025-1-003.pdf#page=2), with zero relative divisor; relative bigness is automatic for a birational morphism. The same familiar relative statement is explained in [de Fernex–Ein–Mustaţă, *Vanishing theorems and singularities in birational geometry*, Theorem 2.6.1 and Remark 2.6.2](https://homepages.math.uic.edu/~ein/DFEM.pdf).

At each point of \(\varphi(B)\), the fiber dimension also gives

\[
(R^2\varphi_*I_B)_t=0;
\tag{15}
\]

see [Stacks, Lemma 69.22.9](https://stacks.math.columbia.edu/tag/0A4T). The exact sequence of \(I_B\subset\mathcal O_Y\), together with (14)–(15), implies

\[
H^1(B,\mathcal O_B)=0.
\tag{16}
\]

This argument includes every scheme thickening appearing in \(B\).

Finally, \(\operatorname{Pic}(B)\) has no torsion. Analytically, the exponential sequence and (16) inject \(\operatorname{Pic}(B)\) into \(H^2(B,\mathbf Z)\). Nilpotents do not change this topological group. Normalizing the reduced curve and using that the discrepancy of constant sheaves is supported at finitely many points shows that

\[
H^2(B,\mathbf Z)\simeq
\bigoplus_{\Gamma\ \mathrm{irreducible\ component\ of}\ B_{\mathrm{red}}}\mathbf Z.
\tag{17}
\]

Thus (12) implies \(L|_B\simeq\mathcal O_B\). In particular,

\[
h^0(B,L|_B)=h^0(B,\mathcal O_B)=
\chi(\mathcal O_B)=b.
\tag{18}
\]

## Gradient section and simplicity

The [inverse-point calculation](general-curve-kernel-common-point.md#what-the-inverse-point-object-says-without-nodality) gives

\[
F_x=\Phi^{-1}(\mathcal O_x)[-2]\otimes L^{-1},
\qquad
E[1]\longrightarrow F_x\longrightarrow\mathcal O_Y
\xrightarrow{\alpha}E[2],
\tag{19}
\]

where

\[
\alpha\ne0,\qquad H^0(Y,E)=H^1(Y,E)=0.
\tag{20}
\]

In particular, (13) gives

\[
h^0(Y,I_B\otimes L)=3.
\tag{21}
\]

Dualizing (13), using local complete intersection duality for \(B\), gives

\[
0\longrightarrow L^{-1}\longrightarrow\mathcal O_Y^{\oplus3}
\longrightarrow N\longrightarrow\omega_B\otimes L^{-1}
\longrightarrow0.
\tag{22}
\]

Kawamata–Viehweg vanishing for the nef and big \(L\), and Serre duality, give

\[
H^1(Y,L^{-1})=H^2(Y,L^{-1})=0.
\tag{23}
\]

Also \(H^0(\omega_B\otimes L^{-1})=H^1(L|_B)^\vee=0\). Splitting (22) into two short exact sequences therefore proves

\[
H^0(Y,N)\simeq T_xX,\qquad h^0(Y,N)=3.
\tag{24}
\]

This is the isomorphism supplied by the three gradient sections, not merely a dimension count.

Every endomorphism of \(N\) acts on \(H^0(N)=\mathbf C^3\). Since these sections generate \(N\) away from \(B\), the action is faithful. The resulting matrix preserves the one-dimensional kernel of evaluation at every \(y\notin B\), which is the tangent line \(T_xC_y\).

The closure of this tangent image in \(\mathbf P(T_xX)\) is irreducible and spans \(\mathbf P^2\): a linear relation on its coordinates would be a linear relation among the three minors, contradicting (21). If a matrix preserves every line in an irreducible nondegenerate projective subset, that subset lies in one of its eigenspaces, so the matrix is scalar. Hence

\[
\operatorname{End}(N)=\operatorname{End}(E)=\mathbf C.
\tag{25}
\]

Dominance of the tangent map onto \(\mathbf P^2\) is not needed.

## The spherical normal bundle

The family \(z\mapsto\Phi^{-1}(\mathcal O_z)\) has Kodaira–Spencer isomorphism

\[
T_xX\xrightarrow{\sim}\operatorname{Ext}^1(F_x,F_x).
\tag{26}
\]

The edge map of the cohomology-sheaf hyper-Ext spectral sequence is

\[
\operatorname{Ext}^1(F_x,F_x)
\longrightarrow
\operatorname{Hom}(E,\mathcal O_Y)=H^0(Y,N).
\tag{27}
\]

The composite of (26)–(27) is exactly (24), up to the fixed rank-two alternating identification. To see this locally, resolve \(I_{\mathcal Z}\) by the two equations defining the regular immersion. At the common section the Koszul differential vanishes. Moving the source point in direction \(v\in T_xX\) changes that differential to first order by the two directional derivatives of the equations. These are the gradient section associated to \(v\). Dualizing and applying the shift and twist in (19) gives (27).

Thus (27) is an isomorphism. All three dimensions of \(\operatorname{Ext}^1(F_x,F_x)\) already occur in the spectral-sequence term \(H^0(N)\).

The term \(H^2(E)\) contributes in total degree one modulo the differential

\[
\mathbf C\oplus\operatorname{End}(E)\longrightarrow H^2(E),
\qquad (a,b')\longmapsto a\alpha-\alpha b'.
\tag{28}
\]

By (25), its image is the line \(\mathbf C\alpha\). Since no additional contribution to \(\operatorname{Ext}^1(F_x,F_x)\) is possible, its cokernel vanishes:

\[
h^2(Y,E)=1.
\tag{29}
\]

The differential leaving \(H^0(N)\) is zero because all its classes survive (27). By the Calabi–Yau Serre pairing, its adjoint is the differential

\[
H^1(Y,\mathcal End(E))\longrightarrow H^3(Y,E).
\tag{30}
\]

The adjointness is also immediate from cyclicity of trace applied to the compositions with \(\alpha\). Hence (30) is zero. Its domain would likewise survive in total degree one, so

\[
H^1(Y,\mathcal End(E))=0.
\tag{31}
\]

Serre duality gives \(H^2(\mathcal End(E))=0\), and (25) gives one-dimensional groups in degrees zero and three. Thus \(E\) and \(N\) are spherical. Equations (20), (24), (29), and Serre duality give the cohomology dimensions in (5).

This is the step that uses the full deformation algebra of the actual point object; simplicity alone would not imply (29) or (31).

## Numerical constraint and generation of the square

Let \(\ell=c_1(L)\). From (13),

\[
c_1(E)=-\ell,\qquad
c_2(E)=\ell^2-[B].
\tag{32}
\]

Since \(E\) has rank two, \(c_3(E)=0\). Comparing \(\operatorname{ch}_3\) in (13) gives

\[
\operatorname{ch}_3(\mathcal O_B)
=\frac12\ell^3-\frac32\ell[B].
\tag{33}
\]

The restriction \(L|_B\) is trivial, so \(\ell[B]=0\). Riemann–Roch for \(\mathcal O_B\) on the Calabi–Yau threefold, together with (18), gives

\[
L^3=2\chi(\mathcal O_B)=2b.
\tag{34}
\]

The cohomology of (13) and \(H^1(L)=0\) give

\[
h^1(I_B\otimes L)=h^2(E)=1,\qquad
h^0(L)=3+b-1=b+2.
\tag{35}
\]

Kawamata–Viehweg vanishing and threefold Riemann–Roch now yield

\[
b+2=\chi(L)=\frac{L^3}{6}+\frac{c_2(Y)\cdot L}{12},
\tag{36}
\]

which proves the second identity in (6).

There is a uniform generation result without resolving the base locus of \(|L|\). Tensor (13) by \(L\), and use the rank-two identity \(E\otimes L\simeq N\):

\[
0\longrightarrow N\longrightarrow L^{\oplus3}
\longrightarrow I_B\otimes L^{\otimes2}\longrightarrow0.
\tag{37}
\]

Since \(H^1(L)=0\) and \(H^2(N)=0\), one has \(H^1(I_B\otimes L^{\otimes2})=0\). Hence

\[
H^0(Y,L^{\otimes2})
\twoheadrightarrow H^0(B,L^{\otimes2}|_B)
=H^0(B,\mathcal O_B).
\tag{38}
\]

A lift of \(1\) generates along \(B\). Away from \(B\), the squares of the three minors generate. This proves that \(L^{\otimes2}\) is globally generated, with no reduction of \(B\).

## Exceptional deformation bound

Set

\[
\mathcal C=\operatorname{Cone}
\bigl(\mathcal O_Y^{\oplus3}\longrightarrow N\bigr).
\tag{39}
\]

Its cohomology is \(L^{-1}\) in degree \(-1\) and \(\omega_B\otimes L^{-1}\) in degree zero. After tensoring by \(L\), the associated two-extension is the fundamental class

\[
1\in\operatorname{Ext}^2_Y(\omega_B,\mathcal O_Y)
=H^0(B,\mathcal O_B).
\tag{40}
\]

This is the dual of the local Hilbert–Burch resolution.

In the hyper-Ext spectral sequence for \(\mathcal C\), the degree-zero endomorphism terms \(\mathbf C\oplus H^0(\mathcal O_B)\) map onto the term \(H^0(\mathcal O_B)\) in total degree one by \((a,b')\mapsto a-b'\). The other off-diagonal contribution in total degree one is \(H^0(\omega_B)=0\). Also

\[
\operatorname{Ext}^1_Y(\omega_B,\omega_B)
\simeq H^0(B,N_{B/Y}),
\tag{41}
\]

because \(H^1(\mathcal O_B)=0\). No differential can kill this term, since \(\operatorname{Ext}^3_Y(\omega_B,\mathcal O_Y)=H^1(\mathcal O_B)=0\). Thus

\[
\operatorname{Ext}^1_Y(\mathcal C,\mathcal C)
\simeq H^0(B,N_{B/Y}).
\tag{42}
\]

On the other hand, (5), (24), and the triangle in (39) give

\[
\operatorname{Hom}(\mathcal O_Y,\mathcal C)=0,\qquad
\operatorname{Ext}^1(N,\mathcal C)\simeq\mathbf C^3.
\tag{43}
\]

Applying \(\operatorname{RHom}(-,\mathcal C)\) to that triangle gives an injection

\[
\operatorname{Ext}^1(\mathcal C,\mathcal C)
\hookrightarrow\operatorname{Ext}^1(N,\mathcal C).
\tag{44}
\]

Equations (42)–(44) prove \(h^0(N_{B/Y})\le3\).

For completeness, the degeneracy normal sequence is

\[
N_{B/Y}\simeq K^\vee\otimes Q.
\tag{45}
\]

Adjunction and (12) identify the gradient-image line \(J\) with \(\omega_B\). In particular \(\omega_B^{-1}\) is globally generated. If a connected component of \(B\) is smooth and reduced, (16) makes it \(\mathbf P^1\). On it \(J=\mathcal O(-2)\), \(K=\mathcal O(2)\), and \(Q\) is a globally generated rank-two bundle of degree two. It is either \(\mathcal O(1)^{\oplus2}\) or \(\mathcal O\oplus\mathcal O(2)\). Equation (45) then gives (8).

The bound (7) limits embedded infinitesimal deformations of the whole exceptional scheme. It does not bound the number of disjoint rigid reduced components.

## The resulting object on the fixed source

There is also an exact constraint directly on \(D^b(X)\). Define

\[
P_x=\Phi(N),\qquad Q_x=\Phi(L).
\tag{46}
\]

Both are spherical. The cohomology triangle of \(\Phi^{-1}(\mathcal O_x)\) gives

\[
P_x[3]\longrightarrow\mathcal O_x
\longrightarrow Q_x[2]\longrightarrow P_x[4].
\tag{47}
\]

They have rank two, and their local form at \(x\) is fixed. Let \(A_x=Lj_x^*I_{\mathcal Z}\), where \(j_x:Y\to X\times Y\). Its two cohomology bundles are \(L^{-1}\) in degree \(-1\) and \(E\) in degree zero. Base change gives

\[
Li_x^*Q_x=R\Gamma(Y,A_x\otimes L),\qquad
Li_x^*P_x=R\Gamma(Y,A_x\otimes N).
\tag{48}
\]

Using (5) and the nonzero class in (19), the first complex has dimensions \(1,3\) in degrees \(-1,0\), and the second has dimensions \(3,1\) in degrees \(2,3\). The one-dimensional connecting maps are isomorphisms by Serre duality, or by applying the extension class to the identity of \(N\).

Consequently, near \(x\), \(Q_x\) has a minimal free complex in degrees \(-1,0\) with ranks \(1,3\), while \(P_x[2]\) has one in degrees \(0,1\) with ranks \(3,1\). Rotate (47) to

\[
Q_x\longrightarrow P_x[2]\longrightarrow
\mathcal O_x[-1]\longrightarrow Q_x[1].
\tag{49}
\]

Its cohomology forces \(Q_x\) to be a sheaf near \(x\), and \(P_x[2]\) to have that same sheaf in degree zero and \(\mathcal O_x\) in degree one. Thus the differential in the latter minimal complex,
\(\mathcal O^{\oplus3}\to\mathcal O\), has image the maximal ideal of \(x\). Its entries are a regular system of parameters \(z_1,z_2,z_3\). The Koszul resolution identifies \(Q_x\), locally at \(x\), with the rank-two reflexive module

\[
\boxed{\qquad
Q_x|_{\operatorname{Spec}\mathcal O_{X,x}}
\simeq
\ker\!\left(\mathcal O_{X,x}^{\oplus3}
\xrightarrow{(z_1,z_2,z_3)}
\mathcal O_{X,x}\right).
\qquad}
\tag{50}
\]

Equivalently it has a length-one free resolution \(0\to\mathcal O\to\mathcal O^3\to Q_x\to0\), with parameter entries. The local rank is two, hence the global ranks of the perfect objects in (46) are two.

No assertion that \(Q_x\) is a sheaf globally on \(X\) is made. The result selects a concrete pair of spherical rank-two objects on the fixed source, differing by one point as in (47), but does not bound their remaining Chern data.

## The precise generation obstruction for \(L\)

The restriction map

\[
H^0(Y,L)\longrightarrow A:=H^0(B,\mathcal O_B)
\tag{51}
\]

has hyperplane image by (35). Let \(\lambda_B\in A^\vee\setminus\{0\}\) span its annihilator. It is tempting to call this a nondegenerate trace on \(A\), but that does not follow merely from its being nonzero.

There is a concrete equivalent condition. The gradient normal sequence gives \(J=\omega_B\), so \(\omega_B^{-1}\) is globally generated. Since \(H^0(\omega_B)=0\), one also has \(H^0(\omega_B^{\otimes3})=0\). Thus the rank-two restriction splits:

\[
N|_B\simeq\omega_B^{-1}\oplus\omega_B.
\tag{52}
\]

The unique nonzero class in \(H^1(N)\) restricts to \(\lambda_B\in H^1(\omega_B)=A^\vee\), through the dual sequence (22). Form its universal extension

\[
0\longrightarrow N\longrightarrow M\longrightarrow\mathcal O_Y
\longrightarrow0.
\tag{53}
\]

On \(B\) it is the direct sum of \(\omega_B^{-1}\) and the rank-two extension

\[
0\longrightarrow\omega_B\longrightarrow M_{\lambda_B}
\longrightarrow\mathcal O_B\longrightarrow0.
\tag{54}
\]

The connecting homomorphism for (54) is

\[
A\longrightarrow A^\vee,\qquad
a\longmapsto a\lambda_B.
\tag{55}
\]

Hence \(\lambda_B\) is a nondegenerate Frobenius functional precisely when \(M_{\lambda_B}\) is acyclic. Local freeness of (53) does not imply this: its restriction may split on a component and remain locally free.

This identifies the missing geometric step rather than hiding it in a trace convention. The established theorem gives global generation of \(2L\), but not yet of \(L\), and \(b=L^3/2\) remains unbounded by the present argument. Bounding the remaining spherical rank-two pairs on the fixed \(X\), or proving the additional acyclicity in (54), would supply information not contained in the local source normal form or the exceptional deformation bound alone.
