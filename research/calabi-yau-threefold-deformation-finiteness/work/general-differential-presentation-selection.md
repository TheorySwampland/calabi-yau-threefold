# Primitive volume and differential presentation degree

Date: 2026-10-25. Status: a uniform presentation theorem for actual affine charts and a conditional volume bound from its coefficient degree. Independent mathematical review remains pending. No uniform coefficient-degree bound, bounded collection of sources, or unbounded family of primitive strict Calabi–Yau threefolds is constructed.

Continuation: [Hamiltonian growth and boundary obstruction](general-hamiltonian-boundary-obstruction.md) proves nonexactness of the volume classes arising from nonzero \(F_1A\), but also gives actual coordinate Hamiltonians with unbounded iterated brackets. Its projected-ideal regularity and boundary-conductor examples obstruct further proposed degree arguments; no bound on optimized polynomial coefficient degree is obtained.

## Result

Let \(X\) be a smooth connected strict projective Calabi–Yau threefold, let \(S\subset X\) be a smooth irreducible ample divisor, and put

\[
U=X\setminus S,\qquad A=\Gamma(U,\mathcal O_U),\qquad d=S^3.
\tag{1}
\]

Fix a nowhere-vanishing volume form \(\Omega\) on \(X\). The order-zero extension of this particular form is retained throughout. The affine algebra and every operator below are those of the actual smooth chart; no formal Hilbert function is substituted for multiplication.

**Theorem.** There is a closed embedding \(i:U\hookrightarrow\mathbf A^7\) with the following properties.

* Seven coordinate functions generate \(A\) and have pole order at most eight along \(S\).
* Twenty-one volume-preserving derivations generate \(\operatorname{Der}_{\mathbf C}(A)\) as an \(A\)-module. Each increases pole order by at most seventeen. These derivations and the seven multiplication operators generate \(D(A)\).
* The actual holonomic right Weyl module \(M=i_+\omega_U\) is cyclic and has a presentation by at most twenty-nine relations: eight equations of differential order zero and twenty-one operators of differential order one.

Thus generator count, relation count and differential order are already uniformly bounded. The remaining presentation datum is the **ordinary polynomial degree of the coefficients**.

For any closed embedding of \(U\) in \(\mathbf A^7\), let \(\delta\) be the degree of its projective closure and let \(b(M)\) be the Bernstein multiplicity of \(i_+\omega_U\). Then

\[
\boxed{5\le\delta\le b(M),\qquad
d\le\delta(\delta-4)^3\le b(M)(b(M)-4)^3.}
\tag{2}
\]

Consequently a uniform Bernstein-degree bound on the twenty-nine presentation relations would bound the primitive cube on factorial charts and hence their deformation classes. The same implication applies to all rank-one threefolds by taking a smooth boundary in a fixed very ample multiple of the primitive polarization.

There is also a purely commutative version: if the defining ideal in seven variables has generators of degree at most \(D\), then

\[
\boxed{d\le D^4(D^4-4)^3\le D^{16}.}
\tag{3}
\]

The hypothesis in (3) is not proved uniformly. The presentation theorem does not supply it.

## Coordinate generation with bounded poles

Write

\[
F_nA=H^0(X,\mathcal O_X(nS)),
\tag{4}
\]

using the boundary section to view these spaces as rational functions. The already recorded [uniform very-ampleness theorem](general-primitive-volume.md#uniform-realization-of-the-primitive-problem) makes \(8S\) very ample. Embed \(X\) by its complete linear system, including the coordinate \(s^8\), where \(s\) cuts out \(S\). Restricting to \(s^8\ne0\) embeds \(U\) as a closed subvariety of an affine space. Its coordinate functions belong to \(F_8A\) and generate \(A\).

A generic linear projection of a smooth affine threefold to \(\mathbf A^7\) is a closed embedding. This can be seen directly: generic projection avoids tangent and secant directions, giving an injective immersion, while a center avoiding the projective closure at infinity makes the projection finite. A finite injective immersion in characteristic zero is a closed embedding. Therefore seven linear combinations of the original affine coordinates still generate \(A\). Denote them by

\[
f_1,\ldots,f_7\in F_8A.
\tag{5}
\]

More generally, if \(mS\) is very ample, the same construction gives seven generators in \(F_mA\). The constants below then become \(2m+1\) and \(3m+1\). In particular, for a very ample boundary they are three and four.

## Hamiltonian generation

For \(1\le i<j\le7\), define a regular vector field \(v_{ij}\) on \(U\) by

\[
\iota_{v_{ij}}\Omega=df_i\wedge df_j.
\tag{6}
\]

The differentials \(df_i\) generate \(\Omega_U^1\). Their pairwise wedges therefore generate \(\Omega_U^2\), and contraction with \(\Omega\) is an isomorphism \(T_U\simeq\Omega_U^2\). Thus the twenty-one fields in (6) generate \(T_U\) as an \(A\)-module.

Cartan's formula gives

\[
\mathcal L_{v_{ij}}\Omega
=d(\iota_{v_{ij}}\Omega)=0.
\tag{7}
\]

These are actual divergence-free derivations, not complete vector fields or algebraic group actions. No integration of them is asserted.

For functions of pole orders at most \(a,b,c\), respectively, local coordinates with \(S=(t=0)\) show

\[
\operatorname{pole}(df\wedge dg\wedge dh)\le a+b+c+1.
\tag{8}
\]

Indeed write each differential as \(t^{-a}(d\widetilde f-a\widetilde f\,dt/t)\), and similarly for the other factors. At most one factor \(dt/t\) survives in the wedge. The volume form has order zero along \(S\), so division by \(\Omega\) adds no pole. Hence

\[
v_{ij}(F_nA)\subset F_{n+17}A,
\qquad
v_{ij}(f_k)\in F_{25}A.
\tag{9}
\]

For a smooth algebra in characteristic zero, the order filtration gives \(\operatorname{gr}D(A)\simeq\operatorname{Sym}_A\operatorname{Der}(A)\). Induction on differential order now proves that the seven multiplication operators and twenty-one derivations generate \(D(A)\) as a \(\mathbf C\)-algebra.

Equation (9) controls pole order. It does not control the degree of a polynomial in the seven \(f_i\) representing the indicated element.

## A cyclic module with twenty-nine relations

Set

\[
P=\mathbf C[z_1,\ldots,z_7],\qquad A=P/I,
\qquad W_7=D(\mathbf A^7),
\tag{10}
\]

where \(z_i|_U=f_i\). Choose polynomials \(P_{ijk}\in P\) representing \(v_{ij}(f_k)\), and put

\[
V_{ij}=\sum_{k=1}^7P_{ijk}(z)\partial_k.
\tag{11}
\]

These are ambient lifts of the tangent fields \(v_{ij}\). The right-module direct image of the canonical module has the exact presentation

\[
\boxed{
i_+\omega_U\simeq
W_7\Big/\left(IW_7+\sum_{i<j}V_{ij}W_7\right).
}
\tag{12}
\]

The class of one maps to the volume generator \(\eta=\Omega|_U\) in the transfer module. This is the standard local presentation of direct image under a smooth closed embedding: equations cut out the support, and tangent fields impose the right action on the canonical module. It also follows in coordinates adapted to the embedding, where the quotient is generated by the volume in tangent directions and arbitrary derivatives in the four normal directions.

The right-ideal convention matters. If \(v=\sum a_{ij}v_{ij}\), then the right action on the volume is \(\eta\cdot v=-\operatorname{div}_{\Omega}(v)\eta\), and its relation is

\[
v+\operatorname{div}_{\Omega}(v)
=\sum_{i<j}V_{ij}a_{ij}
\quad\bmod IW_7.
\tag{13}
\]

Here (7) was used. Thus twenty-one module generators of the tangent bundle suffice as right-ideal generators; arbitrary polynomial multiples do not require additional relations.

Eight equations suffice to generate \(I\). To see this, start with any finite generating set and take eight generic constant linear combinations. Outside \(U\), simultaneous vanishing imposes eight independent conditions on the coefficients, while the ambient affine space has dimension seven. A generic choice therefore has no extra common zero. Along \(U\), the conormal bundle has rank four. Failure of eight chosen sections to span it has determinantal codimension five, larger than \(\dim U=3\), so generic choices span everywhere. Nakayama's lemma gives equality with \(I\) at points of \(U\), and the absence of extra common zeros gives equality elsewhere.

This proves the asserted count of twenty-nine relations. Their Bernstein degrees are controlled by

\[
\deg q_\ell,
\qquad
1+\deg P_{ijk},
\tag{14}
\]

where the \(q_\ell\) are the eight equations. No uniform bound on either quantity follows from (5) or (9).

## Intrinsic log volume from affine degree

This argument applies to any closed affine embedding of the chart, without a pole bound on its coordinates. Let \(\overline U\subset\mathbf P^7\) be its projective closure of degree \(\delta\). A generic linear projection, with center at infinity, gives a finite birational map

\[
U\longrightarrow Y\cap\mathbf A^4,
\tag{15}
\]

where \(Y\subset\mathbf P^4\) is an integral hypersurface of degree \(\delta\). The map on projective closures is finite and generically one-to-one, so it preserves degree. Normality of \(U\) says that it is the normalization over the affine part.

Let \(\nu:Z\to Y\) be the normalization, let \(H_\infty\) be the hyperplane at infinity, and let

\[
D=(\nu^{-1}H_\infty)_{\mathrm{red}}.
\tag{16}
\]

The normalization can be singular at infinity. No log-canonicity assertion is made. Since \(Y\) is Gorenstein, finite duality identifies

\[
\nu_*\omega_Z
=\mathcal Hom_Y(\nu_*\mathcal O_Z,\omega_Y)
=\mathfrak c\,\omega_Y,
\tag{17}
\]

where \(\mathfrak c\) is the conductor. The finite-duality construction is recalled in [Stacks, dualizing modules for quasi-finite maps](https://stacks.math.columbia.edu/tag/0BUK). In the common function field, every homomorphism in (17) is multiplication by an element whose product with the normalization lies in \(\mathcal O_Y\), which is exactly the conductor condition.

Viewed as a module on the normal variety \(Z\), the conductor is reflexive of rank one. Write it as \(\mathcal O_Z(-C)\), with \(C\ge0\). Then, as Weil divisors,

\[
K_Z=\nu^*K_Y-C,
\qquad
K_Z+D\le\nu^*(K_Y+H_\infty)-C.
\tag{18}
\]

Take a common smooth log resolution of \((X,S)\) and \((Z,D)\), unchanged over \(U\), and denote its reduced boundary by \(B\). Log pluricanonical sections are unchanged by passing from the smooth pair \((X,S)\) to this resolution. Pushing them to \(Z\) gives an inclusion, checked at its codimension-one points,

\[
H^0(X,m(K_X+S))
\hookrightarrow H^0(Z,\mathcal O_Z(m(K_Z+D))).
\tag{19}
\]

Exceptional divisors can impose additional conditions; no reverse inclusion is used. Equations (18) and \(\mathcal O_Z(-mC)\subset\mathcal O_Z(-C)\) for \(m\ge1\) then give conductor descent into

\[
H^0(Y,\mathcal O_Y(m(K_Y+H_\infty)))
=H^0(Y,\mathcal O_Y(m(\delta-4))).
\tag{20}
\]

The left side of (19) grows as \(dm^3/6\). If \(\delta\le4\), the final space has no cubic growth, a contradiction. Otherwise its leading coefficient is \(\delta(\delta-4)^3/6\). This proves

\[
\delta\ge5,\qquad d\le\delta(\delta-4)^3.
\tag{21}
\]

This is an intrinsic log-volume comparison, not a branch-locus estimate for a Noether projection. The conductor is essential: the projected hypersurface need not be normal.

Define \(\alpha(U)\) to be the minimum projective-closure degree among closed embeddings \(U\hookrightarrow\mathbf A^7\). The embedding constructed from \(8S\) has degree \(512d\): its affine projection extends to a finite birational projection of the projective closure. Therefore

\[
\boxed{d\le\alpha(U)(\alpha(U)-4)^3,
\qquad \alpha(U)\le512d.}
\tag{22}
\]

Uniform boundedness of this minimal affine degree is consequently equivalent to uniform boundedness of the boundary volume for the charts under consideration.

If \(I\) has generators of degree at most \(D\), four generic linear combinations cut out \(U\) as an irreducible component. Componentwise affine Bézout gives \(\delta\le D^4\). Extra components at infinity do not affect this upper bound. Combining with (21) proves (3).

## Bernstein multiplicity detects the affine degree

Give \(W_7\) its Bernstein filtration, in which every \(z_i\) and every \(\partial_i\) has degree one. For a good induced filtration on the holonomic module \(M=i_+\omega_U\), write

\[
\dim F_nM=\frac{b(M)}{7!}n^7+O(n^6).
\tag{23}
\]

Choose four constant ambient vector fields whose classes form a basis of the normal bundle over the function field of \(U\). Call their corresponding operators \(Q_1,\ldots,Q_4\). Under the differential-order filtration of the transfer module, their monomials have independent normal symbols. Consequently

\[
\{\eta Q_1^{a_1}\cdots Q_4^{a_4}:a_i\ge0\}
\tag{24}
\]

is linearly independent over \(A\): use highest differential order and then descend. A basis at the generic point suffices, since \(A\) is a domain.

Let \(A_{\le r}\) denote the image of polynomials of ordinary degree at most \(r\) in the chosen affine coordinates. Its dimension is

\[
\dim A_{\le r}=\frac{\delta}{6}r^3+O(r^2).
\tag{25}
\]

The elements \(\eta aQ^{\mathbf a}\), with \(a\in A_{\le n-|\mathbf a|}\), lie in a fixed shift of Bernstein degree \(n\). By (24), their span has dimension

\[
\sum_{\ell=0}^n\binom{\ell+3}{3}\dim A_{\le n-\ell}
=\frac{\delta}{7!}n^7+O(n^6).
\tag{26}
\]

Comparison with (23) proves \(\delta\le b(M)\), completing (2).

## What bounded differential coefficients would prove

Suppose the presentations (12) can be chosen with a universal bound \(B\) on the Bernstein degrees of their at most twenty-nine relations. Their coefficient vectors then lie in a fixed finite-dimensional parameter space. The cokernels form a coherent family of modules over the fixed Weyl algebra \(W_7\).

[Aizenbud–Gourevitch–Minchenko, Theorem 3.3.3](https://arxiv.org/pdf/1501.01479#page=12), bounds Bernstein degree in such a family. Its proof uses a good filtration, generic flatness of the associated graded family, and induction on the parameter space. Applied to this universal presentation family it gives a constant \(C(B)\) such that

\[
b(M)\le C(B),\qquad
S^3\le C(B)(C(B)-4)^3.
\tag{27}
\]

Thus this is a conditional bound using actual global differential modules and actual source geometry. Differential order one alone does not meet its hypothesis: coefficients of a first-order operator can have arbitrarily large polynomial degree.

If \(A\) is factorial, the previous [Picard calculation](general-smooth-affine-extension.md) gives \(\operatorname{Pic}(X)=\mathbf Z[S]\), so (27) bounds the primitive cube. Without assuming a smooth primitive boundary exists, take a smooth \(S\in|8H|\) for a primitive ample \(H\). Then \(S^3=512H^3\), and (27) still bounds \(H^3\). The [bounded-volume lemma](numerical-route.md#bounded-volume-lemma) converts either bound into the required finiteness conclusion for those underlying threefolds.

## Stabilization does not supply new sources

There is a direct geometric obstruction to obtaining a bounded source collection merely by adjoining polynomial variables. Let \(V\) be a smooth affine threefold and suppose

\[
F:V\times\mathbf A^r\longrightarrow U
\tag{28}
\]

is dominant. It factors through the projection to \(V\).

Choose a smooth projective compactification \(\overline V\). Pullback of \(\Omega\) under the induced rational map from \(\overline V\times\mathbf P^r\) extends as a holomorphic three-form, by resolution and birational invariance. Since projective space has no positive-degree holomorphic forms, this pullback comes from \(\overline V\). Its contraction with every vertical tangent vector is zero. At a generic point where \(dF\) is surjective, nondegeneracy of \(\Omega\) then implies that \(dF\) kills every vertical tangent vector. Characteristic zero gives constancy on the generic affine-space fiber. The equality

\[
F(v,t)=F(v,0)
\tag{29}
\]

extends everywhere by separatedness. In particular, stable isomorphisms between two such charts descend to isomorphisms of the charts. For dominant maps of cylinders, the [previous volume inequality](general-primitive-affine-selection.md) applies to the factored map of threefolds; the total cylinder degree may be arbitrarily larger.

## Remaining global gap

The order-zero volume form has produced uniform low-order operators, a cyclic presentation, an explicit comparison with affine degree, and a Bernstein-degree route to primitive volume. It has not controlled the polynomial coefficient degrees in (14). In particular, the pole statement \(v_{ij}(f_k)\in F_{25}A\) supplies no uniform word-length expression in the seven generators.

The presentation and log-volume arguments do not use factoriality. Taking larger smooth ample boundaries on one fixed Calabi–Yau already makes \(S^3\) unbounded while retaining their conclusions. Therefore any uniform coefficient theorem for the primitive problem must use the primitive or factorial condition in an additional substantive way. No such theorem is proved here.

The next useful input would be a bound on the coefficient degree of the actual cyclic Weyl presentation, or on the minimal affine degree in (22), for primitive charts. Replacing it by bounded generator count, bounded differential order, or affine-space stabilization loses precisely the datum that remains unbounded in the present argument.
