# Ordinary initial spinor charge

Batch-thirty-nine extension: [finite reduced initial base schemes](reduced-initial-base-spinor-charge-bound.md) are now allowed. Residual ideals after the first blowup are parameter ideals, all later Rees images are planar, and the first nonplane charge is h(h²−b). The m≥2h−2 inequality and total charge 1728 persist. Nonreduced initial base schemes require another argument.

## Status

This note bounds the exceptional charge when the leading Plücker forms have no common zero on the ordinary exceptional plane. It allows both local spinor hulls to be nonfree and allows arbitrary higher-order terms. Its argument uses the delta invariant of linked curve germs and graded duality, rather than a free two-by-four matrix presentation.

The conclusion complements the free-spinor valuation theorem developed in the same research batch. An explicit example has two nonfree hulls at the smallest possible zero-Jacobian non-CI intersection length, namely two. Thus automatic local freeness is not a way to remove that theorem's remaining hypothesis.

These are new research deductions pending independent mathematical review. The accepted [arbitrary finite-vertex linkage identity](arbitrary-finite-vertex-spinor-linkage-bound.md), [primitive finite-base projection theorem](finite-base-primitive-projection-dimension.md), and [finite-center numerical envelope](finite-center-numerical-envelope-bound.md) are inputs. This note does not prove the absolute Hodge-number proposition.

## Local statement

Let \(R=\mathbb C[[x,y,z]]\), with maximal ideal \(\mathfrak m\). Let six elements \(p_{ij}\in\mathfrak m^h\), for an integer \(h\ge1\), satisfy the Plücker relation

\[
p_{12}p_{34}-p_{13}p_{24}+p_{14}p_{23}=0.
\tag{1}
\]

Assume their degree-\(h\) initial forms have no common zero on \(\mathbb P^2\). Zero initial forms among the six are allowed. They define a morphism

\[
\phi:\mathbb P^2\longrightarrow Q^4=\operatorname{Gr}(2,4),
\qquad \phi^*\mathcal O_{Q^4}(1)=\mathcal O_{\mathbb P^2}(h).
\tag{2}
\]

Write \(I=(p_{ij})\). The hypothesis makes \(I\) primary. For a general compatible pair of spinor sections, let \(C,D\) be the linked Cohen–Macaulay curve germs and put

\[
m=\ell_R R/(I_C+I_D).
\tag{3}
\]

**Theorem.** The ordinary point blowup is the normalized blowup of \(I\). It has one exceptional prime, of ideal order \(h\), and

\[
e(I,R)=h^3.
\tag{4}
\]

If the exceptional image \(\phi(\mathbb P^2)\) is not a plane, then

\[
\boxed{m\ge2h-2,\qquad
h\le\left\lfloor\frac m2\right\rfloor+1,\qquad
\mu_{\mathrm{np}}=h^3.}
\tag{5}
\]

In this nonplane case \(h\ge2\) and \(m\ge2\). No local freeness of either spinor hull is assumed.

## Ordinary blowup

On \(Y=\operatorname{Bl}_{\mathfrak m}\operatorname{Spec}R\), divide the six generators by the local equation of \(hE\). Their restrictions to the exceptional plane are the initial forms. Since those have no common zero,

\[
I\mathcal O_Y=\mathcal O_Y(-hE).
\tag{6}
\]

The resulting morphism from \(Y\) to \(\operatorname{Bl}_I\operatorname{Spec}R\) is an isomorphism off the exceptional fibre. On \(E\), its pullback of the projective hyperplane bundle is \(\mathcal O_E(h)\), so it is finite there. The whole map is proper and quasi-finite, hence finite. As \(Y\) is normal and the map is birational, it is the normalization of the latter blowup.

The multiplicity formula consequently gives

\[
e(I,R)=h\bigl(c_1(\mathcal O_E(h))^2\bigr)=h^3.
\tag{7}
\]

This proof only uses the leading forms and therefore includes higher-order perturbations of the six generators.

## Two nonempty tangent sets

The pullbacks of the two globally generated spinor bundles to \(E=\mathbb P^2\) are rank-two vector bundles, both of determinant \(\mathcal O_E(h)\). If one has second Chern class zero, a general section has no zero. It gives an exact sequence

\[
0\longrightarrow\mathcal O_E\longrightarrow\mathcal V
\longrightarrow\mathcal O_E(h)\longrightarrow0.
\tag{8}
\]

Since \(H^1(\mathbb P^2,\mathcal O(-h))=0\), the sequence splits. The quotient to its trivial summand is induced by a fixed linear functional on the four-dimensional space of canonical sections. The Grassmannian image is therefore contained in a ruling plane. Its dimension is two because (2) is finite onto its image, so its image is that plane. The same argument applies to the other chirality.

Consequently, a nonplane image has positive second Chern number for both spinor bundles. A general compatible pair of ruling planes meets the image in two disjoint, nonempty finite sets. Their common line can be chosen to avoid the image surface. The inverse-image sets on \(E\) are reduced: choose the planes to avoid the images of the ramification and singular loci and to meet the smooth surface transversely. Denote these two disjoint sets by \(Z_C,Z_D\).

Choose compatible Plücker coordinates as in the linkage theorem. The linked union

\[
W=C\cup D=V(a,b),\qquad a=p_{12},\quad b=p_{13},
\tag{9}
\]

has tangent cone

\[
W_0=V(a_h,b_h)\subset\mathbb A^3,
\qquad Z_W=Z_C\sqcup Z_D\subset\mathbb P^2.
\tag{10}
\]

Here \(a_h,b_h\) are a regular sequence of degree \(h\), and \(Z_W\) is their reduced complete intersection of length \(h^2\). The initial forms form a regular sequence, so

\[
\operatorname{gr}_{\mathfrak m}\mathcal O_W
\simeq\mathbb C[x,y,z]/(a_h,b_h).
\tag{11}
\]

The ordinary strict transform of \(W\) is smooth and transverse to \(E\) at each point of \(Z_W\). Thus \(W\) has \(h^2\) smooth branches with distinct tangent directions. The two linked curve germs are the corresponding unions of branches indexed by \(Z_C,Z_D\).

## Delta comparison

For a reduced curve germ \(A\), write \(\delta(A)=\ell(\overline{\mathcal O}_A/\mathcal O_A)\). We need a comparison that remains valid when higher-order terms change the individual linked curves.

Let \(A\) have \(r\) smooth branches with distinct tangent directions \(Z_A\). Choose a general linear function \(\ell\), nonzero on all those directions, and use \(t_i=\ell|_{A_i}\) as the parameter of its \(i\)-th normalized branch. Then

\[
\overline{\mathcal O}_A=\bigoplus_{i=1}^r\mathbb C[[t_i]].
\]

Filter \(\mathcal O_A\) by intersection with \(\bigoplus_i t_i^n\mathbb C[[t_i]]\), and let \(G_n(A)\subset\mathbb C^r\) be the space of degree-\(n\) leading coefficient vectors. The conductor makes the quotient zero for large \(n\), and filtered lengths give

\[
\delta(A)=\sum_{n\ge0}\bigl(r-\dim G_n(A)\bigr).
\tag{12}
\]

Evaluating homogeneous degree-\(n\) polynomials in the ambient coordinates on the branches gives, to leading order, their evaluations on \(Z_A\), with the representatives normalized by \(\ell=1\). Hence

\[
\dim G_n(A)\ge H_{Z_A}(n),
\tag{13}
\]

where \(H_{Z_A}\) is the Hilbert function of the reduced projective point set. For its homogeneous affine cone \(A_0\), equality holds. Therefore

\[
\delta(A)\le\delta(A_0).
\tag{14}
\]

For the full union \(W\), equality holds in (14). Indeed, the associated graded ring in (11) is reduced. A nonzero homogeneous initial term is nonzero on at least one tangent line. Thus an element of \(\mathcal O_W\) of maximal-ideal order \(n\) has normalized branch order exactly \(n\) on at least one branch. Its maximal-ideal filtration agrees with the filtration in (12), and (11) gives

\[
\delta(W)=\delta(W_0).
\tag{15}
\]

Let \(C_0,D_0\) be the homogeneous cones over \(Z_C,Z_D\), and write \(m_0=\ell S/(I_{C_0}+I_{D_0})\), where \(S=\mathbb C[x,y,z]\). The reduced-union exact sequence, together with the direct-sum normalization, gives

\[
\delta(W)=\delta(C)+\delta(D)+m,
\qquad
\delta(W_0)=\delta(C_0)+\delta(D_0)+m_0.
\tag{16}
\]

Equations (14)–(16) imply the useful direction

\[
\boxed{m\ge m_0.}
\tag{17}
\]

This is not an assertion that the intersection ideal is a flat deformation of its homogeneous counterpart. The delta comparison avoids that additional hypothesis.

## Graded intersection algebra

The cones \(C_0,D_0\) are Cohen–Macaulay and geometrically linked by the complete intersection \((a_h,b_h)\). Put

\[
A_0=S/(a_h,b_h),\qquad B_0=S/(I_{C_0}+I_{D_0}).
\]

Both point sets are nonempty, so \(B_0\ne0\). Apply \(\operatorname{Ext}_S^\bullet(-,S(-3))\) to the reduced-union sequence. The complete-intersection canonical module is \(A_0(2h-3)\). The two curve canonical modules map to the residual ideals, with the same shift. Consequently

\[
\omega_{B_0}\simeq B_0(2h-3).
\tag{18}
\]

Thus \(B_0\) is an Artin graded Gorenstein algebra of socle degree \(2h-3\). This is the graded refinement of the [Artin linkage argument](artinian-linkage-nonplane-truncation.md#gorenstein-intersection-algebra); the shift is essential here.

A nonzero standard graded algebra with socle degree \(s\) has a nonzero piece in every degree from zero to \(s\). Otherwise generation in degree one would make every later piece zero. Therefore

\[
m_0\ge (2h-3)+1=2h-2.
\tag{19}
\]

For \(h=1\), the complete-intersection point set has only one point and cannot have the two nonempty parts required above. Thus the nonplane case has \(h\ge2\). Equations (7), (17), and (19) prove (5).

## Global consequence

Return to the primitive Picard-one Calabi–Yau setting of the finite-vertex linkage theorem, with \(c_2(X)H\ge2H^3\). Suppose each finite vertex is either an arbitrary complete intersection or has the ordinary initial-form property above. A vertex whose exceptional image is a plane contributes no nonplane charge. Every other vertex has \(m_p\ge2\), and the accepted global budget is

\[
\sum_p m_p\le22,\qquad 0<L^3\le48.
\tag{20}
\]

For positive real \(x,y\ge2\), the function \(g(x)=(x/2+1)^3\) satisfies \(g(x+y)\ge g(x)+g(y)\). For example, putting \(a=x/2,b=y/2\), the difference is \(3ab(a+b+2)-1>0\). It follows from (5) and (20) that

\[
\boxed{\sum_p\mu_{\mathrm{np},p}\le(22/2+1)^3=1728.}
\tag{21}
\]

The numerical envelope gives

\[
H^3\le C(48,1728),\qquad
h^{1,1}(X)+h^{2,1}(X)\le38C(48,1728)
\tag{22}
\]

for this subclass. This includes ordinary initial systems with two nonfree spinor hulls. It does not control an arbitrary sequence of infinitely near base loci.

One can also mix these vertices with arbitrary vertices covered by the [free-spinor valuation theorem](free-spinor-nonplane-valuation-bound.md). At every nonplane point in either subclass the charge is at most \((2m_p+1)^3\). Its superadditivity and (20) give total nonplane charge at most \(45^3=91\,125\), hence degree at most \(C(48,91\,125)\) for this larger mixed class.

## Two nonfree hulls at intersection length two

Here is an explicit example over \(R=\mathbb C[[x,y,z]]\). Put \(u=y^2+z^2\) and take

\[
(a,b,c,d,e,f)=(x^2,xy,u,0,xz,yz),
\qquad af-be+cd=0.
\tag{23}
\]

The alternating matrices are

\[
P=\begin{pmatrix}
0&a&b&c\\-a&0&d&e\\-b&-d&0&f\\-c&-e&-f&0
\end{pmatrix},\qquad
P^\#=\begin{pmatrix}
0&f&-e&d\\-f&0&c&-b\\e&-c&0&a\\-d&b&-a&0
\end{pmatrix}.
\tag{24}
\]

They have \(PP^\#=0\). Directly solving \(Pv=0\) gives

\[
\ker P\simeq\operatorname{Syz}_R(x,y,u).
\tag{25}
\]

Indeed, write \(v=(A,B,C,D)\). The second equation gives \(xA=zD\), hence \(A=zt,D=xt\). The other equations reduce to \(xB+yC+ut=0\). The sequence \((x,y,u)\) is regular, and its Koszul syzygy module has minimal presentation

\[
0\longrightarrow R
\xrightarrow{(u,x,-y)^{\mathsf T}}R^3
\longrightarrow\ker P\longrightarrow0.
\tag{26}
\]

Its displayed kernel generators in \(R^4\) are

\[
(0,-y,x,0),\quad(yz,0,-u,xy),\quad(xz,-u,0,x^2).
\]

Likewise, \(P^\#v=0\) gives \(A=xt,D=-zt\) and the single equation \(xB-zC-ut=0\). Hence

\[
\ker P^\#\simeq\operatorname{Syz}_R(x,z,u),
\qquad
0\longrightarrow R
\xrightarrow{(u,-x,z)^{\mathsf T}}R^3
\longrightarrow\ker P^\#\longrightarrow0.
\tag{27}
\]

Both presentations are minimal and both hulls are nonfree. Their defect lengths are

\[
\ell\operatorname{Ext}^1_R(\ker P,R)
=\ell R/(x,y,u)=2,
\qquad
\ell\operatorname{Ext}^1_R(\ker P^\#,R)
=\ell R/(x,z,u)=2.
\tag{28}
\]

The ideal is

\[
I=(x^2,xy,xz,yz,y^2+z^2).
\tag{29}
\]

Its quadrics have no common projective zero. Thus \(\mu=8\), while (28) gives \(N=4\); the linkage identity gives \(m=(\mu-N)/2=2\). The exceptional map has coordinates

\[
[x:y:z]\longmapsto[x^2:xy:y^2+z^2:0:xz:yz].
\tag{30}
\]

It is generically one-to-one on \(x\ne0\), since \(y/x\) and \(z/x\) are recovered from the second and fifth coordinates divided by the first. Its image has degree four and is not a plane. Both hulls therefore fail to be free in a genuine nonplane example at the minimum zero-Jacobian non-CI intersection length.

The identically zero fourth coordinate in (23) is not needed. Make the invertible local congruence \(P'=(1+xE_{31})P(1+xE_{31})^{\mathsf T}\). Its Plücker coordinates are

\[
(x^2,xy,y^2+z^2,-x^3,xz,yz+x(y^2+z^2)).
\tag{31}
\]

These six functions are linearly independent over \(\mathbb C\). The congruence preserves the ideal and the two hull isomorphism types; its value at the closed point is the identity, so it also preserves the exceptional image. It supplies an example without a constant linear dependence among the six coordinate germs. This is local data, not a claim of a global Calabi–Yau realization.

The descriptions of finite plane morphisms and their two Schubert Chern numbers are also compatible with [El Mazouni–Laytimi–Nagaraj, Sections 2–3](https://arxiv.org/abs/0911.5211). The proof and the explicit modules above are derived here and do not require a classification of these morphisms.

## Computation and remaining case

Fresh Macaulay2 calculations in `tmp/batch38-two-nonfree.m2` and `tmp/batch38-two-nonfree-detail.m2` produced the minimal Betti ranks \((3,1)\) for each hull, the two defect lengths \(2\), the two relation columns, and the congruence (31). They also verified \(\mathfrak m^3\subset I\) and \(\ell R/I=5\); the latter is distinct from its Samuel multiplicity \(8\). The programs used `M2 -q --read-only-files` with unit-local input. An initial command-line ordering error and a later print-precedence error were corrected; neither failed invocation supplied a mathematical result. The hand derivation above supplies the proof.

The local charge problem now has two complementary mechanisms: the same-batch free-spinor theorem controls arbitrarily deep valuations if one hull is free, and this note controls ordinary initial systems even when neither hull is free. The unresolved local case can therefore be restricted to two nonfree hulls with residual base points on the first ordinary exceptional plane. Positive-dimensional vertex schemes and obtaining a useful rank-six quadric remain separate global tasks.
