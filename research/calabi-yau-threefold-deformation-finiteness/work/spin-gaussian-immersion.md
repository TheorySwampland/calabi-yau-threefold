# The spin Gaussian map and Calabi–Yau completions

Date: 2026-10-12. Status: an unconditional corank bound and a local immersion theorem for the actual complete-intersection curve. No upper bound on the primitive degree is proved.

## Setting and result

Retain the setting of [rank-one-positive-module.md](rank-one-positive-module.md) and [rank-one-curve.md](rank-one-curve.md). Thus \(X\) is a smooth strict Calabi–Yau threefold, \(H\) is very ample, its image in \(\operatorname{Pic}(X)/\mathrm{torsion}\) is primitive, and

\[
\rho(X)=1,\qquad c_2(X)H=12,\qquad d=H^3>36.
\]

Put \(q=h^{2,1}(X)\); no upper bound on \(q\) is needed for this note.

Choose a very general smooth \(S\in|H|\), a smooth complete intersection \(C=S\cap T\), and put

\[
A=H|_C,\qquad g(C)=d+1,\qquad A^2=K_C,
\qquad n=h^0(A)=d/6-1.
\]

The spin Gaussian map is

\[
\psi_A:\bigwedge^2H^0(A)\longrightarrow H^0(K_C\otimes A^2)
=H^0(K_C^2),
\qquad s\wedge t\longmapsto s\,dt-t\,ds.
\tag{1}
\]

The new bound is

\[
\boxed{\quad
\operatorname{corank}\psi_A\ge2n+q=d/3-2+q.
\quad}
\tag{2}
\]

More precisely, on local deformation bases the family of complete intersections in deformations of the polarized threefold maps immersively to the moduli of spin curves. Its image is a smooth local subgerm of dimension \(2n+q\) in the spin Brill–Noether locus where the theta characteristic has at least \(n\) sections. This refers to the particular completion \(C\subset X\); it does not assert uniqueness among all global Calabi–Yau completions of the abstract curve.

## A vanishing for the ideal of the curve

Write \(V=T_X|_S\) and \(K=K_S=H|_S\). The two established vanishings needed here are

\[
H^1(X,T_X(-H))=0,
\qquad H^1(S,V(-K))=0.
\tag{3}
\]

They were proved in the negative tangent and surface vanishing sections of [rank-one-positive-module.md](rank-one-positive-module.md). Since \(C\in|K|\) on \(S\), the ideal sequence, tensored with the locally free sheaf \(T_X\), is

\[
0\longrightarrow T_X(-H)
\longrightarrow T_X\otimes I_C
\longrightarrow i_*V(-K)\longrightarrow0,
\tag{4}
\]

where \(i:S\hookrightarrow X\). Therefore

\[
\boxed{H^1(X,T_X\otimes I_C)=0.}
\tag{5}
\]

This argument does not require projective normality or an additional multiplication-map assertion.

## The deformation map is immersive

Let

\[
\mathcal T_{X,C}
=\ker\bigl[T_X\longrightarrow j_*N_{C/X}\bigr],
\]

where \(j:C\hookrightarrow X\). This is the sheaf of vector fields preserving the ideal of \(C\). Since \(X\) and \(C\) are smooth, local coordinates give an exact sequence

\[
0\longrightarrow T_X\otimes I_C
\longrightarrow\mathcal T_{X,C}
\longrightarrow j_*T_C\longrightarrow0.
\tag{6}
\]

For example, in coordinates with \(I_C=(x,y)\), restriction sends an ideal-preserving vector field to its coefficient along the remaining coordinate; its kernel consists exactly of vector fields whose coefficients lie in \(I_C\).

The differential of the forgetful map from deformations of the smooth pair \((X,C)\) to deformations of \(C\) is

\[
H^1(X,\mathcal T_{X,C})\longrightarrow H^1(C,T_C).
\tag{7}
\]

By (5) and (6), this map is injective.

Its source has dimension \(q+2n\). Indeed, the normal bundle is \(N_{C/X}=A^{\oplus2}\), and \(H^0(T_X)=0\). Moreover, every first-order deformation of \(X\) admits a deformation of the complete intersection: \(H\) extends because \(H^2(\mathcal O_X)=0\), and the two defining sections extend because \(H^1(H)=0\). Thus the pair-deformation sequence gives

\[
0\longrightarrow H^0(A)^{\oplus2}
\longrightarrow H^1(\mathcal T_{X,C})
\longrightarrow H^1(T_X)\longrightarrow0.
\tag{8}
\]

For the actual local family, the Bogomolov–Tian–Todorov theorem supplies a smooth Calabi–Yau deformation base \(B\), of dimension \(q\). Extend \(H\) over it. The spaces of sections form a vector bundle of rank

\[
h^0(X,H)=d/6+1=n+2.
\]

The open part of its relative Grassmannian of two-dimensional subspaces that defines smooth complete intersections is smooth over \(B\), of relative dimension \(2n\). Its tangent map into (7) is an isomorphism by (8): the vertical differential is the isomorphism

\[
\operatorname{Hom}\bigl(W,H^0(H)/W\bigr)
\cong H^0(N_{C/X}),
\]

where \(W\subset H^0(H)\) is the defining pencil. Consequently its forgetful differential to the deformation space of \(C\) is injective. After shrinking local analytic deformation bases, the resulting map is an immersion. Finite automorphisms can instead be removed by using marked local bases; no assertion about coarse-moduli singularities is needed.

Adjunction supplies a theta characteristic \(A_b=H_b|_{C_b}\) throughout this family. The same Koszul sequence and line-bundle vanishings show \(h^0(A_b)=n\). Its image therefore lies in the spin Brill–Noether locus

\[
\mathcal S_{d+1}^{\,n-1}
=\{(D,L):L^2=K_D,\ h^0(L)\ge n,
\ h^0(L)\equiv n\pmod2\}.
\tag{9}
\]

Nagaraj's tangent-space formula identifies its tangent space at a point with exactly \(n\) sections with

\[
T_{[C,A]}\mathcal S_{d+1}^{\,n-1}
=\bigl(\operatorname{im}\psi_A\bigr)^\perp
\subset H^1(T_C)=H^0(K_C^2)^*.
\tag{10}
\]

The formula is stated explicitly in [Farkas, *Gaussian maps, Gieseker–Petri loci and large theta-characteristics*, §3, preprint p.6](https://arxiv.org/pdf/math/0402042), citing Nagaraj, Theorem 1. Combining (7), (8), and (10) proves (2) and the claimed smooth local subgerm. The tangent space of the entire spin locus may be larger, and the locus itself may be singular.

## The original extension plane inside the spin tangent space

The first \(2n\) directions have an explicit description in terms of the actual extension plane from [conormal-extension-pencil.md](conormal-extension-pencil.md). Write

\[
\Xi=\langle\xi_1,\xi_2\rangle
\subset H^1(A^{-3})=H^0(A^5)^*.
\]

Untwisting the dual of the conormal extension gives the tangent-normal sequence

\[
0\longrightarrow T_C=A^{-2}
\longrightarrow T_X|_C
\longrightarrow A^{\oplus2}\longrightarrow0.
\tag{11}
\]

Its connecting map is multiplication by the two extension classes, up to the harmless choice of sign in the dual extension:

\[
H^0(A)^{\oplus2}\longrightarrow H^1(A^{-2}),
\qquad (s,t)\longmapsto s\xi_1+t\xi_2.
\tag{12}
\]

The restriction sequence and \(H^0(T_X)=H^1(T_X\otimes I_C)=0\) give \(H^0(T_X|_C)=0\). Hence (12) is injective. Its image is precisely the tangent space obtained by varying the complete intersection inside fixed \(X\).

The Gaussian annihilation can also be seen directly. For \(u,v,w\in H^0(A)\), the tensor

\[
u\otimes(vw)-v\otimes(uw)
\]

lies in the kernel of \(H^0(A)\otimes H^0(A^2)\to H^0(A^3)\), and its mixed Gaussian image is, up to sign, \(w\psi_A(u\wedge v)\). Since every \(\xi\in\Xi\) annihilates the mixed Gaussian image, the class \(w\xi\in H^1(A^{-2})\) annihilates \(\operatorname{im}\psi_A\). Thus

\[
\boxed{\quad
\Xi\otimes H^0(A)\hookrightarrow
(\operatorname{coker}\psi_A)^*.
\quad}
\tag{13}
\]

Formula (8) identifies the additional \(q\) independent tangent directions as those coming from deformations of \(X\). This keeps the differential condition attached to the actual Calabi–Yau extension rather than replacing \(\Xi\) by an arbitrary extension pencil.

## Numerical consequence and remaining gap

Since \(h^0(K_C^2)=3d=18n+18\), (2) gives

\[
\operatorname{rank}\psi_A\le16n+18-q,
\]

and therefore

\[
\boxed{\quad
\dim\ker\psi_A\ge
\frac{n^2-33n-36}{2}+q.
\quad}
\tag{14}
\]

For the remaining research candidates one additionally has \(d\ge210\) and \(q\le36\). At \(d=210\), the lower bound (14) is \(q-1\). At \(d=216\), it is \(17+q\), and it increases thereafter. Consequently an independent injectivity theorem for the actual spin Gaussian map would force \(d\le210\), with \(q\le1\) in degree \(210\).

Such injectivity has not been proved here. Farkas's general-curve injectivity theorem applies to a general point of the full curve moduli space, not to these special complete-intersection curves. His homogeneous-variety constructions likewise require additional geometric hypotheses. Neither may be used to eliminate the positive kernel in (14).

The proved conclusion is the corank bound (2), the explicit subspace (13), and the immersion of the smooth completion family. Controlling the additional Gaussian kernel, or proving that the resulting special spin curves cannot occur in large primitive degree, remains open in this exploration.
