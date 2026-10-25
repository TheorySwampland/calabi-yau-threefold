# Hamiltonian growth and boundary obstruction

Date: 2026-10-25. Status: geometric restrictions and actual obstructions to proposed coefficient-degree arguments. Independent mathematical review remains pending. No uniform coefficient-degree or primitive-volume bound is proved.

## Result

Retain the actual chart

\[
U=X\setminus S,\qquad A=\Gamma(U,\mathcal O_U),\qquad
F_nA=H^0(X,nS),
\tag{1}
\]

where \(X\) is a smooth strict projective Calabi–Yau threefold, \(S\) is smooth irreducible and ample, and \(\Omega\) is a nowhere-vanishing volume form on \(X\). The preceding [differential presentation](general-differential-presentation-selection.md) reduced one sufficient volume mechanism to polynomial coefficient degree. This note tests additional geometric constraints on that degree, keeping the actual smooth completion.

The boundary imposes the positive restriction

\[
\boxed{
F_1A\cap\operatorname{div}_{\Omega}\operatorname{Der}(A)=0.
}
\tag{2}
\]

Thus every nonzero function with at most a simple pole gives a nonzero top de Rham class after multiplication by \(\Omega\). Nevertheless, three proposed ways of turning the differential presentation into a bounded-degree presentation fail geometrically.

* On the smooth factorial Fermat quintic chart with primitive boundary, iterated brackets of two coordinate Hamiltonians have exact degrees \(3n+4\), and exact pole growth. Volume preservation and the full Nambu identities do not give bounded Lie closure.
* A seven-coordinate projection of that same primitive chart can have smooth projective completion with \(\operatorname{reg}\mathcal O_X=4\) but \(\operatorname{reg}\mathcal I_X\ge33\). Regularity of the intrinsic structure sheaf does not transfer to the projected homogeneous ideal.
* For the generic projection retaining the prescribed coordinate \(s^8\), the source conductor necessarily has eight local branches along a nonempty boundary curve. Smooth completion does not provide a normal conductor for this construction.

These are obstructions to the stated mechanisms. The Fermat example has primitive cube five and already has a low-degree presentation. Its growing Lie brackets are not an unbounded family of primitive Calabi–Yau threefolds, nor a counterexample to existence of optimized bounded presentations.

## The first pole piece survives in cohomology

Let \(f_1,\ldots,f_N\) be any finite algebra-generating set of \(A\), and define its volume Hamiltonians by

\[
\iota_{v_{ij}}\Omega=df_i\wedge df_j.
\tag{3}
\]

Since the \(df_i\) generate \(\Omega_A^1\), their pairwise wedges generate \(\Omega_A^2\). Consequently

\[
d\Omega_A^2
=\left(\sum_{i<j}v_{ij}(A)\right)\Omega
=\left(\operatorname{div}_{\Omega}\operatorname{Der}(A)\right)\Omega.
\tag{4}
\]

These are vector-space images, not ideals of \(A\). Affineness gives

\[
H^3_{\mathrm{dR}}(U)
\simeq A\Big/\sum_{i<j}v_{ij}(A).
\tag{5}
\]

On the smooth compactification,

\[
F_1A\cdot\Omega
=H^0(X,K_X+S)
=H^0(X,\Omega_X^3(\log S)).
\tag{6}
\]

[Deligne, *Théorie de Hodge II*, Corollaries 3.2.13(ii) and 3.2.14](https://www.numdam.org/item/PMIHES_1971__40__5_0.pdf#page=36) imply that a global logarithmic form with zero cohomology class is zero. Equivalently, the logarithmic Hodge–de Rham spectral sequence degenerates at its first page. Its top edge identifies the space in (6) with \(F^3H^3(U,\mathbf C)\), giving the injection

\[
F_1A\longhookrightarrow H^3_{\mathrm{dR}}(U),
\qquad f\longmapsto[f\Omega].
\tag{7}
\]

This proves (2). Writing \(d=S^3\) and \(c=c_2(X)S\), the injected space has dimension

\[
\dim F_1A=h^0(X,S)=\frac d6+\frac c{12}.
\tag{8}
\]

In particular, a nonzero divergence of a regular vector field cannot have pole order zero or one. This strengthens the earlier exclusion of \(\operatorname{div}_{\Omega}(v)=1\). It is still a restriction on the image of a differential, not an upper bound on polynomial expression degree.

## No finite invariant generating space

There is a general obstruction to replacing the polynomial coefficient problem by a finite-dimensional linear action. No finite-dimensional subspace \(E\subset A\) that generates \(A\) as an algebra can be invariant under a nonzero locally finite derivation of \(A\). In particular, such an \(E\) cannot be invariant under all the Hamiltonians (3).

Indeed, suppose a nonzero derivation \(v\) preserves \(E\), adjoining the constant function if necessary. The induced operator on \(E\) exponentiates to linear automorphisms. Its exponential preserves the ideal of the embedding \(U\hookrightarrow E^*\): each bounded-degree part of that ideal is a finite-dimensional invariant space. The Zariski closure of the exponential therefore gives a positive-dimensional algebraic subgroup acting on \(U\). This contradicts the established [finiteness of algebraic automorphisms](general-smooth-affine-extension.md) for these charts.

A locally finite derivation supplies such an \(E\) by taking finite orbit spans of finitely many algebra generators. Thus every nonzero derivation on \(A\) is non-locally-finite. Since the Hamiltonians span \(T_U\), at least one is nonzero.

In particular, no choice of affine algebra generators can make all their Hamiltonian coefficient functions affine-linear in those generators. That would make the span of the generators and the constant function invariant. This statement concerns invariant function spaces; a finite-dimensional Lie algebra need not itself act locally finitely, so those two assertions must not be conflated.

## Exact Lie growth on a primitive factorial chart

Consider

\[
X=\{X_0^5+X_1^5+X_2^5+X_3^5+X_4^5=0\}\subset\mathbf P^4,
\qquad S=X\cap\{X_0=0\}.
\tag{9}
\]

Both are smooth. Adjunction gives \(K_X\simeq\mathcal O_X\); the hypersurface sequence gives the strict cohomology vanishings; integral Lefschetz gives \(\operatorname{Pic}(X)=\mathbf Z[H]\), with \(S\sim H\) primitive. Localization therefore gives \(\operatorname{Pic}(U)=0\), and the smooth affine coordinate ring is factorial. Here \(H^3=5\).

On \(X_0\ne0\), write

\[
U=\{1+x^5+y^5+z^5+w^5=0\}\subset\mathbf A^4.
\tag{10}
\]

The residue volume, locally \(dx\wedge dy\wedge dz/(5w^4)\), is the restriction of the nowhere-vanishing form on \(X\). In particular its order along the smooth primitive boundary is zero.

Two coordinate Hamiltonians are

\[
D_y=5(w^4\partial_z-z^4\partial_w),
\qquad
D_z=5(-w^4\partial_y+y^4\partial_w).
\tag{11}
\]

They preserve the defining equation, satisfy \(\iota_{D_y}\Omega=dx\wedge dy\) and \(\iota_{D_z}\Omega=dx\wedge dz\), and preserve \(\Omega\). Put

\[
\delta=w^4\partial_z-z^4\partial_w,
\qquad T_n=\operatorname{ad}(D_y)^n(D_z).
\tag{12}
\]

Because \(D_y(y)=0\),

\[
T_n(y)=-5^{n+1}\delta^{n+1}z.
\tag{13}
\]

The polynomial \(\delta^n z\) is nonzero and homogeneous of degree \(3n+1\) for every \(n\). Here is a direct noncancellation proof. After \(n\) differentiations, a monomial reached using the second summand of \(\delta\) exactly \(r\) times has exponents

\[
z^{1-n+5r}w^{4n-5r}.
\tag{14}
\]

Every path reaching these exponents has the same sign \((-1)^r\) and positive absolute coefficient. Distinct values of \(r\) give distinct monomials, so no cancellation occurs. A nonzero monomial always admits another differentiation, since its total degree is \(3n+1>0\). This proves the claim inductively.

Each commutator raises the ambient coefficient-degree upper bound by three. Equation (13) attains that upper bound, and therefore

\[
\boxed{\deg T_n=3n+4.}
\tag{15}
\]

This degree cannot be lowered using the hypersurface relation. The leading form of that relation is \(x^5+y^5+z^5+w^5\), which is monic of positive degree in \(x\). No nonzero polynomial in \(z,w\) is divisible by it. Thus the nonzero leading form in (13) survives in the associated graded ring of the ordinary degree filtration. That filtration is precisely the boundary-pole filtration of the projectively normal quintic embedding. Hence

\[
\operatorname{pole}_S(T_n(y))=3n+4,
\tag{16}
\]

and the pole increase of \(T_n\) is exactly \(3n+3\).

All the fields in this infinite sequence preserve the actual volume form. Their identities are the identities of the actual Nambu bracket on (10). Smoothness, factoriality, primitive boundary, finite algebraic automorphism group and order-zero volume therefore coexist with unbounded Lie-bracket growth. The initial coefficient degree remains four; (15) does not assert that the chart requires high-degree presentation generators.

## Intrinsic regularity does not control the projected ideal

The same pair gives an explicit obstruction to another possible conversion argument. Embed \(X\) by \(L=8H\), retaining \(X_0^8\) as a coordinate, and project generically to \(\mathbf P^7\) while retaining that coordinate. The center can avoid all secant and tangent directions, so the projective image is still smooth and isomorphic to \(X\). Its affine part is a seven-coordinate embedding of the same factorial chart, with pole orders at most eight.

On \(\mathbf P^7\), the sheaf \(\mathcal O_X\) has Castelnuovo–Mumford regularity exactly four. Kodaira vanishing proves four-regularity, while \(H^3(X,\mathcal O_X)\ne0\) excludes three-regularity.

Nevertheless the ideal sheaf is not thirty-two-regular. Since \(c_2(X)=10H^2\), Riemann–Roch gives

\[
h^0(X,L^n)=\frac{1280n^3+100n}{3}.
\tag{17}
\]

At \(n=31\),

\[
h^0(X,L^{31})=12{,}711{,}860
>\binom{38}{7}=12{,}620{,}256
=h^0(\mathbf P^7,\mathcal O(31)).
\tag{18}
\]

The ideal sequence therefore gives

\[
h^1(\mathbf P^7,\mathcal I_X(31))\ge91{,}604,
\qquad
\boxed{\operatorname{reg}\mathcal I_X\ge33.}
\tag{19}
\]

In degree one the same deficiency already has dimension at least \(460-8=452\). The projected homogeneous coordinate ring is not the full section ring, although the projective variety and its Calabi–Yau completion are smooth. This is precisely the missing surjectivity that prevents using a naive regularity inequality in the ideal sequence. The bound (19) is an ideal-regularity statement; it is not a claim that a minimal equation must have degree thirty-three.

## The prescribed projection forces a nonnormal conductor

There is a general boundary obstruction for the particular projection used to compare affine degree with log volume. Return to (1), let \(L=8S\), and choose general sections \(t_0,\ldots,t_3\) of \(L\). Write \(s\) for the boundary section. Consider

\[
\phi=[t_0:t_1:t_2:t_3]:X\longrightarrow\mathbf P^3,
\qquad
f=[s^8:t_0:t_1:t_2:t_3]:X\longrightarrow Y\subset\mathbf P^4.
\tag{20}
\]

The first map is finite and the second finite birational. Let \(\Gamma\) be the source conductor of the normalization \(f\). Then \(\Gamma\) has eight smooth branches along a nonempty curve in \(S\), and in particular is not normal.

Restriction of sections to \(S\) is surjective because \(H^1(X,7S)=0\). Thus

\[
g=\phi|_S:S\longrightarrow D\subset\mathbf P^3
\tag{21}
\]

is a general projection of the embedding by \(8K_S\). It is birational, and its image has ordinary surface singularities. The generic-projection input is [Mather, *Generic projections*](https://annals.math.princeton.edu/1973/98-2/p03); the relevant transverse double-point model is recalled in [Sasajima–Ohmoto, §3.1](https://www.rimath.saitama-u.ac.jp/research/pdf/smj31-9.pdf#page=7).

Put \(d=S^3=K_S^2\). The degree of \(D\) is \(q=64d\). Its source double curve \(B\) is the conductor divisor of the smooth normalization \(S\), so adjunction gives

\[
B\sim g^*K_D-K_S
=\bigl(8(q-4)-1\bigr)K_S
=\boxed{(512d-33)K_S}.
\tag{22}
\]

Hence \(B\ne0\).

At a general double point of (21), the map \(\phi\) is unramified at its two source points. One can verify this within the projection parameter space. For distinct \(p,q\in S\), the equation \(\phi(p)=\phi(q)\) has codimension three. If \(q\notin T_pX\), imposing ramification at \(p\) adds a condition. The exceptional pairs with \(q\in T_pX\) have dimension at most three: \(S\) cannot lie in the projective tangent three-plane, since an embedding in \(\mathbf P^3\) with hyperplane bundle \(8K_S\) would give \(K_S=8(q-4)K_S\), contradicting hypersurface adjunction. Thus both bad incidences contribute at most finitely many points of the general double curve.

Use common analytic coordinates \(y\) on \(\mathbf P^3\) near a general target double point. Since \(\phi\) is unramified on each source branch, the corresponding two germs of \(Y\) are graphs

\[
z=u_1(y)^8,
\qquad z=u_2(y)^8,
\tag{23}
\]

where \(u_1,u_2\) are local boundary equations. Their differentials are independent by transversality of the surface double point. The conductor on either normalization branch is therefore cut out by

\[
\boxed{
u_1^8-u_2^8
=\prod_{\zeta^8=1}(u_1-\zeta u_2).
}
\tag{24}
\]

These are eight distinct smooth branches meeting along \(u_1=u_2=0\). This proves the asserted nonnormality within the constrained family that retains \(s^8\); it does not assume that this family has the ordinary singularities of an unrestricted generic threefold projection.

For comparison of classes, the threefold conductor satisfies

\[
\Gamma\sim(512d-5)8S,
\qquad
\Gamma|_S\ge8B,
\qquad
\Gamma|_S-8B\sim224K_S.
\tag{25}
\]

The local multiplicity in (24) explains the coefficient eight. The result excludes a normal source conductor for the generic projection (20). It does not exclude every specially chosen nongeneric projection.

## Remaining coefficient problem

The simple-pole subspace in (7) is a genuine geometric obstruction to differential reduction. It does not bound its own dimension. The actual Lie calculation shows why volume-preserving brackets cannot be made into a finite invariant reduction space, while (19) and (24) prevent two automatic regularity assumptions at infinity.

None of these statements rules out optimized bounded polynomial coefficients. Obtaining such a bound still requires a new use of the primitive or factorial condition that controls the nonlinear relations themselves. The present branch has not produced that input or an unbounded primitive rank-one Calabi–Yau family.
