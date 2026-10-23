# Finite realization from a bounded base defect

Date: 2026-10-23. Status: a derived finite-realization theorem for complete primitive maps, and algebraic boundedness of the entire degree-three branch. The argument uses the whole image and numerical primitivity, rather than classifying possible rational hyperplane surfaces. Independent review remains pending. Degree one and degree two still obstruct the unrestricted deformation-finiteness conclusion.

The [canonical-surface continuation](general-birational-primitive-selection.md) gives a uniform finite-order algebraization criterion for a homogeneous canonical-ring extension: length \(65\) in general and length \(7\) for a projectively normal canonical embedding. Smoothness of the resulting affine chart is a separate condition, and the coefficient spaces remain unbounded with surface volume.

Let \(X\) be a smooth strict projective Calabi–Yau threefold with \(\rho(X)=1\), and let \(H\) be numerically primitive and ample. Suppose its complete map is generically finite. Use the notation

\[
\varphi_H:X\dashrightarrow V\subset\mathbb P^{s-1},
\qquad s=h^0(X,H),\qquad \delta=\deg\varphi_H,
\]

\[
d=H^3=6s-c/2,\qquad c=c_2(X)H\ge0,
\qquad a=\deg V,\qquad \ell=d-\delta a.
\tag{1}
\]

Let \(Y\) be the normalization of \(V\), with ample Cartier hyperplane pullback \(A\). On a smooth resolution of the base ideal,

\[
p:W\longrightarrow X,\qquad g:W\longrightarrow Y,
\qquad P=p^*H=M+F,\qquad M=g^*A,
\tag{2}
\]

where \(F\ge0\) is exceptional and \(M\) is free. Choose the resolution to be an isomorphism outside the base locus. Set

\[
u=PFM,\qquad b=FM^2=\ell-u\le\ell.
\tag{3}
\]

The intersection identity is the [base-volume formula](general-rational-base-volume.md#exact-base-curve-contribution). Every member of \(|H|\) is integral: each effective prime divisor has positive integral numerical class in \(\mathbb Z[H]\).

## Finite realization theorem

**Theorem.** If

\[
\boxed{s>b+3,}
\tag{4}
\]

then the function-field extension of \(\varphi_H\) can be realized by an actual finite morphism

\[
r:X\longrightarrow Y_0,
\qquad \deg r=\delta,
\tag{5}
\]

where \(Y_0\) is a normal projective variety birational to \(Y\). If the normal closure over \(X\) is branched, then \(r\) has nonzero divisorial ramification. Consequently, for fixed \(\delta\), all such branched sources are algebraically bounded by the [finite-cover theorem](general-primitive-map.md#finite-cover-theorem).

In particular, \(s>\ell+3\) suffices. The theorem does not claim that the original rational map \(\varphi_H\) is a morphism: the finite target \(Y_0\) may differ birationally from its projective image.

### Exceptional image

Let \(B=\sum_i B_i\) be the reduced union of the divisorial images on \(Y\) of the components of \(F\). Projection formula gives

\[
\sum_i A^2B_i\le FM^2=b.
\tag{6}
\]

Indeed, every component contributing a divisor downstairs has positive integral base coefficient and positive integral generic mapping degree.

Put \(U=Y\setminus\operatorname{Supp}B\). All of \(F\), including components whose image has dimension at most one, disappears over \(U\). To prove this, use the Stein factorization

\[
W\xrightarrow{h}T\xrightarrow{\nu}Y,
\qquad M=h^*\nu^*A.
\]

The divisor \(F=P-M\) is \(h\)-nef, since \(P\) is nef and \(M\) is pulled back from \(T\). Over \(T_U=\nu^{-1}(U)\), every component of \(F\) is \(h\)-exceptional: a divisor on \(T_U\) has divisorial image under the finite \(\nu\), and all such images have been removed. The relative negativity lemma forces

\[
F|_{g^{-1}(U)}=0.
\tag{7}
\]

This is the same negativity mechanism used in the [finite-Stein obstruction](general-rational-cover.md#obstruction-on-the-finite-stein-model), applied after deleting only the divisorial exceptional image.

The support of \(F\) is the inverse image of the base locus. Thus \(p\) identifies \(g^{-1}(U)\) with an open subset \(X_U\subset X\). The proper map \(g^{-1}(U)\to U\) is finite. Otherwise a positive-dimensional fiber would contain a complete curve \(C\); on that open subset \(P=M\), giving \(P C=M C=0\), contrary to ampleness of \(H\) and the fact that \(p\) is an isomorphism there. Hence

\[
X_U\longrightarrow U
\quad\text{is finite of degree }\delta.
\tag{8}
\]

### Primitivity removes the divisorial complement

For each \(B_i\), its projective image \(\overline B_i\subset V\) has degree at most \(A^2B_i\le b\). An integral surface of degree \(e\) spans a projective space of dimension at most \(e+1\), by the elementary degree-codimension bound. Under (4), at least two independent hyperplanes of \(\mathbb P^{s-1}\) contain \(\overline B_i\).

Suppose that a prime divisor \(D\subset X\) lay outside \(X_U\). Its generic point is outside the base locus, since \(|H|\) has no fixed divisor. The image of that generic point lies in some \(B_i\). Every hyperplane containing \(\overline B_i\) therefore pulls back to a member of \(|H|\) containing \(D\). This holds even when \(D\) maps to a curve or a point properly contained in \(B_i\). Integrality of every member forces all such sections to be proportional. The two independent hyperplanes contradict that conclusion.

Consequently

\[
\operatorname{codim}_X(X\setminus X_U)\ge2.
\tag{9}
\]

This is stronger than excluding source divisors that dominate an exceptional image surface. It excludes every source divisor whose image is contained anywhere in that surface.

### The normal closure has a small action

Let \(L\) be the normal closure of \(k(X)/k(Y)\), and write

\[
G=\operatorname{Gal}(L/k(Y)),\qquad
K=\operatorname{Gal}(L/k(X)),\qquad
q:Z\longrightarrow X
\tag{10}
\]

for the normalization of \(X\) in \(L\). Thus \(q\) is finite Galois with group \(K\), and \(G\) acts birationally on \(Z\).

The inverse image \(Z_U=q^{-1}(X_U)\) is the normalization of \(U\) in \(L\), because (8) is finite. Therefore \(G\) acts regularly on \(Z_U\). Its complement has codimension at least two by (9) and finiteness of \(q\). Every element of \(G\) consequently acts on \(Z\) by a small birational map, with the common invariant open subset \(Z_U\).

Suppose first that \(q\) has a nonzero branch divisor. Since \(X\) is smooth and \(q\) is Galois, its codimension-one canonical formula is

\[
K_Z=q^*\!\left(K_X+\Delta_q\right),
\qquad
\Delta_q=\sum_j(1-1/e_j)D_j>0,
\tag{11}
\]

where the \(D_j\) are the reduced branch components and \(e_j\ge2\) their ramification indices. In particular \(K_Z\) is \(\mathbb Q\)-Cartier. Every nonzero effective divisor on the rank-one \(X\) is ample, so \(\Delta_q\), and hence \(K_Z\), is ample.

No canonical-singularity assumption on \(Z\) is needed at this step. A small birational map preserves the reflexive pluricanonical section ring, because its sections are determined at codimension-one points. Thus \(G\) acts on

\[
R(Z,K_Z)=\bigoplus_{m\ge0}H^0(Z,\omega_Z^{[m]}).
\]

A Cartier Veronese of this ring recovers the normal projective \(Z\), since \(K_Z\) is ample. Taking Proj makes the \(G\)-action regular on \(Z\), with the prescribed action on its function field.

If \(q\) has no branch divisor, purity over the smooth \(X\) makes it étale. Then \(Z\) is smooth with \(K_Z\sim0\). The [étale-closure regularity lemma](general-primitive-rational-selection.md#étale-closure-gives-a-finite-quotient-of-the-original-source) makes the whole \(G\)-action regular: a small regularization followed by the \(K\)-quotient is a small modification of the rank-one \(X\), hence is \(X\) itself, and uniqueness of normalization recovers \(Z\).

In both cases, the finite quotient

\[
X=Z/K\longrightarrow Z/G=:Y_0
\tag{12}
\]

proves (5). If \(q\) is branched, (12) cannot be quasi-étale. Otherwise every codimension-one inertia subgroup would act trivially on all cosets \(G/K\). The core of \(K\) is trivial because \(L\) is the normal closure, so that inertia subgroup would be trivial. This contradicts ramification of \(q\). The ramification divisor of (12) is therefore nonzero, and hence ample on \(X\). The finite-cover theorem proves the stated boundedness.

## The étale non-Galois triple closure

The degree-three application needs a separate observation when the normal closure is étale. Assume \(\delta=3\), the extension is non-Galois, and \(q:Z\to X\) is étale. Then

\[
G\simeq S_3,\qquad K\simeq C_2,\qquad \deg q=2.
\tag{13}
\]

The regularity lemma just used applies without (4). Since \(q\) is étale, a nowhere-vanishing three-form \(\Omega_X\) pulls back to a nowhere-vanishing form \(\Omega_Z\). Its character under \(G\) is trivial on \(K\). Every transposition is conjugate to \(K\), and transpositions generate \(S_3\); hence the character is trivial on all of \(G\). In particular the finite quotient \(Z\to Z/G\) has no divisorial inertia.

Let \(W_H\subset H^0(Z,q^*H)\) be the pullback of the complete source section space. Its section ratios belong to \(k(Y)=L^G\). Moreover, \(W_H\) has no fixed divisor. These two facts give a \(G\)-linearization of \(q^*H\) in which every element of \(W_H\) is invariant. Indeed, choose a nonzero section \(v_0\). For every other section \(v_i\), invariance of \(v_i/v_0\) shows that \(g^*\operatorname{div}(v_i)-\operatorname{div}(v_i)\) is independent of \(i\). Taking the minimum coefficient over all sections makes this common difference zero. Thus \(\operatorname{div}(v_0)\) is invariant; its natural divisor linearization fixes \(v_0\), and then fixes every \(v_i\).

Resolve equivariantly and take a general member of this invariant system. Its free moving part is big, so the general member is smooth by Bertini and connected by Kawamata–Viehweg vanishing applied to the divisor sequence. The canonical forms on the resolved general source section are represented by adjunction residues

\[
\operatorname{Res}\!\left(\Omega_X\frac{v}{v_0}\right),
\qquad v\in H^0(X,H)/\mathbb C v_0.
\tag{14}
\]

By the [ambient canonical-section theorem](general-conductor-volume-selection.md#regularity-of-the-resolved-section), these are all its \(s-1\) independent canonical forms, including when the original section is nonnormal. Their pullbacks to the resolved section upstairs are \(G\)-invariant, because both \(\Omega_Z\) and the section ratios are invariant. They descend to regular canonical forms on a resolution \(T\) of the image hyperplane surface: a finite quotient of a smooth surface has rational singularities, so invariant canonical forms extend to its resolution. Conversely, pullback through the degree-three map injects \(H^0(T,K_T)\) into the source canonical forms. Therefore

\[
p_g(T)=s-1.
\tag{15}
\]

The canonical-image theorem and image-degree inequality used in the [degree-two argument](general-primitive-section-pencil.md#canonical-image-and-bounded-defect) now give

\[
a\ge3s-10.
\]

Since \(3a=d-\ell\le6s\), this proves

\[
\boxed{s\le10,\qquad d\le60.}
\tag{16}
\]

This bound uses the non-Galois group \(S_3\) and its transposition subgroup. It does not assert that every étale normal closure in every degree has a symplectic full Galois action.

## Boundedness of every triple map

The [moving-degree theorem](general-low-degree-pencil.md#main-conclusion) gives

\[
c+2\ell\le168
\qquad\text{when }\delta=3.
\tag{17}
\]

**Corollary.** The smooth rank-one strict Calabi–Yau threefolds whose complete numerically primitive ample map has degree three form an algebraically bounded collection. Their smooth projective deformation saturation is also algebraically bounded.

If the function-field extension is cyclic, use the [cyclic triple-map theorem](general-cyclic-primitive-map.md#boundedness-theorem): divisorial inertia gives bounded finite ramified covers; without it the primitive cube is at most 198.

Suppose the extension is non-Galois. If \(s\le b+3\), then \(b\le\ell\) and (17) imply

\[
s\le87-c/2,
\qquad
\boxed{d\le522-\frac72c\le522.}
\tag{18}
\]

If \(s>b+3\), the finite-realization theorem applies. A branched normal closure gives an actual finite ramified degree-three map from \(X\), and the finite-cover theorem bounds the sources. An étale normal closure gives (16). These alternatives exhaust the non-Galois case, proving the corollary by the [bounded-volume lemma](numerical-route.md#bounded-volume-lemma). Primitive volume is invariant under the specified smooth deformation relation, so the deformation saturation has the same bound.

One can express the resulting cube bound as \(\max\{522,V_3\}\), where \(V_3\) is the ramification-volume constant from the finite-cover theorem: on a rank-one source, the nonzero integral ramification divisor has cube at least \(H^3\). No numerical value for \(V_3\) is supplied.

Combining this corollary with the previously bounded map degrees at least four, an unbounded primitive rank-one sequence must eventually have complete map degree **one or two**. Rational image hyperplane surfaces no longer form an additional degree-three residual. Their lack of a uniformly small pencil was a genuine obstruction to the surface method, but the exceptional-image and primitivity argument bypasses that method.

## A local interpretation of the closure obstruction

The following additional result identifies the geometric obstruction when (4) is not available. It is not needed for the finite-realization proof above.

**Proposition.** The normal closure of a finite non-Galois triple morphism from a smooth complex threefold to a normal variety has canonical singularities. In fact every singular point of the closure is locally of compound \(A\) type.

Let \(Z\to Y_0\) be that closure, with regular \(S_3\)-action and smooth quotient \(X=Z/K\) for a transposition subgroup \(K\). A singular point \(z\in Z\) must be fixed by \(K\): otherwise the quotient is étale near \(z\), contrary to smoothness of \(X\). The same holds for every translate \(gz\). Thus the stabilizer of \(z\) contains every conjugate of \(K\), and equals \(S_3\).

The finite double map \(Z\to X\) is locally a flat hypersurface cover of a smooth threefold. Its completed local ring has the form

\[
\widehat{\mathcal O}_{Z,z}
\simeq\mathbb C[[x_1,x_2,x_3,w]]/(w^2-f(x_1,x_2,x_3)).
\tag{19}
\]

Here the transposition fixes the three \(x_i\) and negates \(w\). At a singular point the cotangent representation therefore has transposition eigenmultiplicities \((+3,-1)\). The action of the stabilizer on the cotangent space is faithful: a finite-order automorphism trivial to first order is trivial on the completed local ring, and hence on the variety. Representation theory of \(S_3\) now forces this four-dimensional representation to be its two-dimensional standard representation plus two trivial representations.

Choose equivariant formal coordinates \((w,t,z_1,z_2)\), with \((w,t)\) standard and \(z_i\) trivial. The defining hypersurface relation can be chosen semi-invariant. Its transposition character is positive by the double-cover presentation, so its \(S_3\)-character is trivial. Smoothness of the transposition quotient implies that its coefficient of \(w^2\) is nonzero: in the invariant ambient ring \(\mathbb C[[w^2,t,z_1,z_2]]\), this is the only possible linear term, since the original hypersurface is singular. Invariance under all of \(S_3\) forces a nonzero multiple of the nondegenerate standard quadratic form on \((w,t)\). The formal, or analytic, splitting lemma therefore puts (19) in the form

\[
uv+g(z_1,z_2)=0.
\tag{20}
\]

The function \(g\) is not identically zero, because \(Z\) is normal. This is a normal compound \(A\) hypersurface, hence canonical; the primary reference is [Johnson–Kollár, *Arc spaces of cA-type singularities*, §10](https://www.journalofsing.org/volume7/johnson-kollar.pdf#page=5), citing Reid's canonical-threefold theorem.

For an arbitrary rational non-Galois triple map from the rank-one \(X\), its closure \(q:Z\to X\) is a flat double cover. Indeed, the anti-invariant rank-one summand in \(q_*\mathcal O_Z\) is reflexive and hence a line bundle on the smooth \(X\). Write

\[
q_*\mathcal O_Z=\mathcal O_X\oplus L^{-1},
\qquad B_q\in|2L|
\tag{21}
\]

for its reduced branch divisor. It is Gorenstein, and the finite discrepancy formula gives

\[
Z\text{ canonical}
\Longleftrightarrow Z\text{ klt}
\Longleftrightarrow (X,\tfrac12B_q)\text{ klt}.
\tag{22}
\]

The first equivalence uses integral discrepancies for a Gorenstein variety. If \(B_q\ne0\) and these equivalent conditions hold, then \(K_Z=q^*L\) is ample and \(Z\) is its birationally invariant canonical model. Thus the whole \(S_3\)-action is regular, even without (4), and an actual finite target model exists. The étale case is covered by the regularity lemma. Conversely, the proposition proves that any such finite target realization forces (22).

Consequently a noncanonical closure is exactly an obstruction to finite realization for this rank-one degree-three extension. When \(B_q\ne0\), it is equivalent to

\[
\operatorname{lct}_X(B_q)\le\tfrac12,
\tag{23}
\]

and hence to the existence of a divisorial valuation \(v\) with \(v(B_q)\ge2A_X(v)\). The bounded-defect theorem proves that this obstruction can occur only when \(s\le b+3\), and (18) bounds that entire primitive degree-three range. No assertion that all noncanonical centers lie in the original base locus is needed.
