# A crepant plt root and the logarithmic Hessian obstruction

Date: 2026-10-27 UTC. Status: proposed general theorems with complete arguments, pending independent mathematical review. The construction allows arbitrary triple intersections on an SNC crepant fiber. No cotangent MCM property is transferred to a birational model or to a finite cover.

The [orbifold-root theorem](general-crepant-triple-connection.md#result) identifies an actual smooth Fano stack root once its canonical Atiyah identity is available. The new [root pole theorem](general-crepant-weighted-residue.md) obtains a logarithmic connection on the quotient locus of a crepant plt extraction. This note constructs that extraction from an arbitrary SNC fiber and removes the finitely many missing pair charts by a local differential relation.

## Result

Let \((X,x)\) be an isolated locally algebraic Gorenstein canonical complex threefold germ, and put \(U=X\setminus\{x\}\).

**Crepant-root theorem.** Suppose that \(X\) admits a projective crepant plt blowup

\[
g:(Z,S)\longrightarrow(X,x),
\qquad
K_Z=g^*K_X,
\qquad
-(K_Z+S)\text{ is }g\text{-ample},
\tag{PR1}
\]

with a single exceptional prime \(S\). If \(T_U\) has an actual algebraic connection, then

\[
\boxed{(X,x)\simeq(\mathbf C^3/G,0)}
\tag{PR2}
\]

for a finite \(G\subset\mathrm{SL}_3(\mathbf C)\) acting freely away from the origin.

Here plt means purely log terminal. No MCM condition on \(Z\), on its Cartier-index covers, or on their cotangent tensor modules is a premise.

**SNC consequence.** Suppose instead that there is a smooth projective crepant resolution \(f:Y\to X\) whose entire reduced exceptional fiber \(E\) is an SNC divisor. Triple points are allowed. If

\[
\Omega_X^{[1]}\text{ is MCM},
\qquad T_U\text{ has an actual algebraic connection},
\tag{PR3}
\]

then (PR2) holds. In particular, under this geometric premise,

\[
\boxed{d_{1,0}=d_{2,1}=0\quad\Longrightarrow\quad X\text{ is a quotient}.}
\tag{PR4}
\]

The [connection construction](general-schur-defect-connection.md#local-connection) supplies the second condition in (PR3) from \(d_{2,1}=0\). This removes the no-triple hypothesis from the earlier [good-tree theorem](general-cotangent-tree-quotient.md#result). It does not claim that an arbitrary singular or nonnormal exceptional fiber can be made SNC by crepant operations.

**Normal single-component consequence.** The same quotient conclusion holds under (PR3) when the entire reduced exceptional fiber of a smooth projective crepant resolution is a normal prime divisor. It need not initially be smooth. In this case the existing conductor theorem makes the divisor Du Val, so the original model itself is a crepant plt root; the local Hessian argument below then forces the divisor to be smooth.

## A maximum exceptional coefficient

First assume that \(X\) is \(\mathbf Q\)-factorial and that \(f:Y\to X\) is as in the SNC consequence. The cotangent Picard theorem supplies this \(\mathbf Q\)-factoriality under the first condition in (PR3).

There is an effective exceptional rational divisor

\[
Z_0=\sum_i z_iE_i,
\qquad z_i>0,
\qquad -Z_0\text{ is }f\text{-ample}.
\tag{PR5}
\]

For completeness, start with a relative ample line bundle. Its restriction to \(U\) is a rank-one reflexive class on the local \(\mathbf Q\)-factorial target, hence a positive power is trivial there. That power is the line bundle of an exceptional divisor \(D\). Relative negativity gives \(D\leq0\). If a coefficient of \(-D\) were zero, restriction to a general contracted curve on the corresponding prime would contradict ampleness. Thus \(-D\) has strictly positive coefficients, giving (PR5). This is the same construction used in the [arbitrary-boundary argument](general-cotangent-conductor-detector.md#negativity-and-conductor).

The relatively ample cone is open. Perturb the rational coefficients slightly, preserving positivity and ampleness, so that one coefficient is strictly largest. Relabel it as

\[
z_0>z_i\qquad(i\ne0).
\tag{PR6}
\]

For sufficiently divisible \(n\), the invertible sheaf \(\mathcal O_Y(-nZ_0)\) is generated over a small affine representative of \(X\). Choose a general section. Its residual zero divisor \(F\) is smooth near \(E\) and transverse to every stratum of \(E\). In particular, \(E+F\) is SNC. The section corresponds to a regular function on \(X\); if \(D_X\) is its divisor, then

\[
f^*D_X=F+nZ_0.
\tag{PR7}
\]

There is no extra exceptional coefficient in (PR7), since a general generating section is nonzero at the generic point of every \(E_i\) after removing its prescribed \(nZ_0\) factor. Take \(n\) large enough that \(1/(nz_0)<1\), and set

\[
\Delta_X=\frac{1}{nz_0}D_X.
\tag{PR8}
\]

Crepancy gives the actual pullback formula

\[
f^*(K_X+\Delta_X)
=K_Y+E_0+\sum_{i\ne0}\frac{z_i}{z_0}E_i
+\frac{1}{nz_0}F.
\tag{PR9}
\]

The right-hand pair is plt: its support is SNC, \(E_0\) is its only component of coefficient one, and every other coefficient is strictly below one. Its only lc place is \(E_0\). Consequently \((X,\Delta_X)\) is lc but not plt, with that same unique lc place.

Apply [Prokhorov, Proposition 2.9](https://arxiv.org/pdf/math/9810097#page=5). It produces a projective plt extraction with a single exceptional prime. That prime must be the unique lc place \(E_0\). Its discrepancy with respect to the underlying \(X\) is zero, because it was a divisor on the original crepant resolution. Hence the extraction is crepant and satisfies (PR1).

This argument constructs the new model through an actual boundary on \(X\). It does not require a sequence of smooth leaf contractions, an elimination of triple points, or a claim that the original \(Y\) maps to the extraction without further birational modifications.

Since \(-S\) is relatively ample, the entire reduced fiber of the extraction is \(S\). Indeed, a contracted curve outside \(S\) would have nonnegative intersection with the effective \(\mathbf Q\)-Cartier divisor \(S\), contradicting ampleness of \(-S\). A nontrivial proper birational fiber cannot consist of an extra isolated point outside its divisorial part.

## Cartier-index chart of a plt root

We next work with an arbitrary extraction (PR1), independently of its construction. Shrink the base so that its local canonical line is trivial. Thus \(K_Z\) is Cartier and trivial near the compact root.

The root is normal, and adjunction gives

\[
(K_Z+S)|_S=K_S+\operatorname{Diff}_S(0).
\tag{PR10}
\]

The different has standard coefficients \(1-1/m\), and this is a klt log del Pezzo pair. These assertions are [Prokhorov, Theorem 1.3, Theorem 1.4 and Remark 2.3](https://arxiv.org/pdf/math/9810097#page=2). Its smooth effective orbifold surface will be denoted \(\mathcal S\).

The pair \((Z,S)\) is a quotient of a smooth threefold with a smooth coordinate divisor outside a finite subset of \(S\). The finite excluded set may include a singular point of \(S\) inside a smooth ambient \(Z\); it is not merely the set of nonquotient ambient points.

Fix an excluded point and take the local cyclic index cover which makes \(S\) Cartier:

\[
q:(V,D)\longrightarrow(Z,S).
\tag{PR11}
\]

This is the index cover of the divisor \(S\), not of \(K_Z\), which is already Cartier. It is finite and quasi-étale. The pair \((V,D)\) is plt, \(K_V\) is Cartier, and \(D=q^*S\) is a reduced Cartier divisor.

The ambient \(V\) is terminal near \(D\). To see this, let \(F\) be an exceptional valuation with center contained in \(D\). Since \(D\) is Cartier,

\[
\operatorname{ord}_F(D)\geq1,
\qquad
a(F,V)-\operatorname{ord}_F(D)>-1.
\tag{PR12}
\]

The discrepancy is integral, so \(a(F,V)\geq1\). Outside \(D\) the cover is étale over the smooth puncture. A valuation with center not contained in \(D\) is therefore also terminal at its generic center. This proves the assertion.

A Gorenstein terminal threefold is smooth or an isolated cDV hypersurface; see [Reid, Main Theorem 0.6(I)](https://scispace.com/pdf/minimal-models-of-canonical-3-folds-3ae4q7zekq.pdf#page=4). By adjunction, \(D\) is a Gorenstein klt surface, hence smooth or Du Val.

If \(D\) is smooth, then \(V\) is smooth as well: quotienting its local ring by the Cartier equation of \(D\) shows that its embedding dimension is at most three. A finite group preserving a smooth divisor can be linearized with that divisor a coordinate hyperplane. Thus this case already supplies a good quotient pair chart.

Suppose instead that \(D\) is singular. We may write

\[
B=\mathbf C\{x_1,x_2,x_3,t\}/(F),
\qquad
D=(t=0),
\qquad
g(x_1,x_2,x_3)=F(x_1,x_2,x_3,0),
\tag{PR13}
\]

where \(g\) is a Du Val equation. If \(V\) is singular, the Cartier equation \(t\) is part of a minimal generating set: otherwise \(D\) would have the same embedding dimension four as \(V\), whereas a Du Val surface has embedding dimension three. If \(V\) is smooth, use the presentation \(F=t-g(x_1,x_2,x_3)\). Both cases have the form (PR13).

The pair is smooth with a smooth divisor off the marked point. Every singular Du Val equation has a nonzero quadratic part. The following lemma uses exactly that fact.

## Local logarithmic Hessian

**Lemma.** Let (PR13) be a normal three-dimensional hypersurface domain, smooth off its closed point, such that \(D=(t=0)\) is smooth off that point and \(g\) is singular with nonzero quadratic part. Then its punctured logarithmic tangent bundle admits no torsion-free logarithmic connection.

The ambient hypersurface is allowed to be smooth at the closed point. The claim concerns logarithmic poles only along \(D\).

**Proof.** Introduce the four closed logarithmic generators

\[
\omega_1=dx_1,\quad\omega_2=dx_2,\quad
\omega_3=dx_3,\quad\omega_4=d\log t,
\tag{PR14}
\]

and the coefficient vector

\[
a=(a_1,a_2,a_3,a_4)
=(F_{x_1},F_{x_2},F_{x_3},tF_t).
\tag{PR15}
\]

The logarithmic cotangent module is the reflexive extension of the punctured bundle, with presentation

\[
0\longrightarrow B
\xrightarrow{\ a\ }B^4
\longrightarrow M\longrightarrow0.
\tag{PR16}
\]

Indeed, this is the logarithmic conormal presentation on the puncture. The first arrow is injective because \(B\) is a domain and \(a\neq0\). Its cokernel has depth at least two and is free off the closed point. Any torsion would then have finite support and is excluded by depth. The resulting module is reflexive.

There is a similarly simple presentation for its ordinary symmetric square:

\[
0\longrightarrow B^4
\xrightarrow{\ a\cdot\ }\operatorname{Sym}^2B^4
\longrightarrow\operatorname{Sym}^2M
\longrightarrow0.
\tag{PR17}
\]

Multiplication by the nonzero linear polynomial \(\sum_i a_i\omega_i\) is injective in the polynomial algebra over the domain \(B\). Thus (PR17) is exact. It again proves depth at least two and local freeness off the point. Therefore

\[
\operatorname{Sym}^2M
=\operatorname{Sym}^{[2]}M.
\tag{PR18}
\]

This equality is proved from the one-relation presentation. It is not an MCM assumption, and it is not being transferred from the original singularity \(X\).

Suppose a torsion-free logarithmic connection exists on the puncture. Its dual connection satisfies

\[
\nabla\omega_i\in
H^0\bigl(V\setminus\{p\},\operatorname{Sym}^2M\bigr),
\tag{PR19}
\]

because the exterior derivative of each generator (PR14) is zero. Reflexivity and Hartogs extend these sections to elements \(\Gamma_i\in\operatorname{Sym}^2M\).

Differentiate the actual relation \(\sum_i a_i\omega_i=0\). The Leibniz rule gives

\[
\sum_i da_i\otimes\omega_i
+\sum_i a_i\Gamma_i=0
\quad\text{in }\operatorname{Sym}^2M.
\tag{PR20}
\]

The first term is the logarithmic Hessian. In the commuting differential operators

\[
\partial_{x_1},\quad\partial_{x_2},\quad
\partial_{x_3},\quad t\partial_t,
\tag{PR21}
\]

its matrix is symmetric. Its upper-left three-by-three block is \((F_{x_ix_j})\); every entry involving the fourth direction contains a factor of \(t\).

All \(a_i\) lie in the maximal ideal \(\mathfrak m\), because \(g\) is singular and \(t=0\) at the marked point. Consequently (PR17) gives

\[
\operatorname{Sym}^2M/\mathfrak m\operatorname{Sym}^2M
\simeq\operatorname{Sym}^2\mathbf C^4.
\tag{PR22}
\]

Reducing (PR20) modulo \(\mathfrak m\) kills the second sum. It therefore forces

\[
\sum_{i,j\leq3}g_{x_ix_j}(0)\,
\overline\omega_i\overline\omega_j=0
\quad\text{in }\operatorname{Sym}^2\mathbf C^4.
\tag{PR23}
\]

Over characteristic zero this says that the quadratic part of \(g\) vanishes, contrary to the hypothesis. This proves the lemma. \(\square\)

In particular, the lemma rules out every singular Du Val surface chart in (PR13). It also rules out a Du Val divisor sitting inside a smooth threefold; allowing a smooth ambient space does not avoid the obstruction.

## Completion of the root theorem

Start with the actual algebraic connection on \(T_U\). Subtract half its torsion, obtaining a torsion-free connection. This operation is algebraic and requires no integrability or curvature assumption.

Let \(W\subset Z\) be the locus where the pair \((Z,S)\) is a quotient of a smooth threefold with a smooth coordinate divisor. Its complement is finite. On its canonical smooth stack, the [root pole theorem](general-crepant-weighted-residue.md) extends the punctured connection uniquely to a logarithmic connection on the logarithmic tangent bundle. The mechanism uses the complete adjunction orbifold \(\mathcal S\):

\[
A=\operatorname{At}(K_{\mathcal S}),
\qquad
\mu_{\min}(A)>0,
\tag{PR24}
\]

and the possible leading coefficient of a pole of order \(k\geq1\) is a section of

\[
A^*\otimes\operatorname{End}(A)\otimes K_{\mathcal S}^{k}.
\tag{PR25}
\]

It extends across the finitely many omitted root points by Hartogs, while its maximum slope is negative. Thus no such pole exists. The companion note supplies the detailed positivity and affine-connection gluing argument.

The logarithmic extension is torsion-free by density. Pull it to the punctured Cartier-index chart (PR11) at a missing point. If its boundary \(D\) were singular, (PR13) and the local logarithmic Hessian lemma would give a contradiction. Hence \(D\) is smooth, and so is \(V\). Every missing point therefore also has a smooth quotient pair chart.

We have obtained an actual smooth stack pair

\[
(\mathcal Z,\mathcal S),
\qquad
K_{\mathcal Z}\simeq\mathcal O,
\qquad
N_{\mathcal S/\mathcal Z}\simeq K_{\mathcal S},
\tag{PR26}
\]

over the entire root, with a logarithmic tangent connection. The coefficients of that connection extend across the formerly omitted codimension-three points in each smooth chart by Hartogs. The stack complement is the original smooth puncture \(U\).

All hypotheses of the [actual one-root quotient corollary](general-crepant-triple-connection.md#an-actual-crepant-application) now hold. Its finite weighted-root cover extends through an actual orbifold tubular neighborhood; weighted cohomology determines the formal normal neighborhood, and the analytic argument gives a finite smooth quasi-étale cover of \(X\). This proves (PR2).

The order of these steps matters. The finite weighted cover of an abstract root need not extend into a singular ambient pair. Here the local Hessian lemma first makes the entire ambient pair a smooth quotient pair, and only then is the tubular-cover argument used.

Combining this theorem with the maximum-coefficient extraction proves the SNC consequence and (PR4).

## Beyond the SNC premise

The extraction construction has a useful form that does not mention SNC. Suppose a smooth crepant model has an effective exceptional divisor \(Z_0\) with \(-Z_0\) relatively ample, and that for one coefficient \(z_0\) the boundary

\[
\left(Y,\frac{1}{z_0}Z_0\right)
\tag{PR27}
\]

is plt with unique coefficient-one component \(E_0\). The same general-section construction produces a crepant plt extraction, and an actual tangent connection then forces a quotient. Thus (PR27) is a sufficient weighted condition for an arbitrary exceptional fiber.

For SNC support, a unique largest coefficient guarantees (PR27). It does not do so for a singular or nonnormal boundary. A nonnormal coefficient-one component cannot occur in a plt pair. When \(E_0\) is normal, the [conductor theorem](general-cotangent-conductor-detector.md#rational-normalization) makes it Du Val under cotangent MCM, and inversion of adjunction reduces the plt condition near \(E_0\) to klt of

\[
\left(E_0,
\sum_{i\ne0}\frac{z_i}{z_0}(E_i|_{E_0})\right).
\tag{PR28}
\]

One must also check klt away from \(E_0\); coefficients below one do not ensure it for a non-SNC boundary. Intersection multiplicities cannot be dropped from (PR28). For example, if two smooth components meet with contact order \(m\) along a curve, the generic klt inequality is \(mz_1<z_0\), stronger than \(z_1<z_0\). The [conductor-connection calculation](general-cotangent-conductor-connection.md) retains these local multiplicities and shows why a local flat logarithmic connection alone does not make them vanish.

In particular, if the entire reduced exceptional fiber is a single normal prime \(E_0\), the conductor theorem makes \(E_0\) Du Val. Since \(Y\) is smooth, inversion of adjunction says that \((Y,E_0)\) is plt. The antiample exceptional cycle (PR5) is a positive multiple of \(E_0\), so \(-E_0\) is relatively ample. Thus the original morphism \(f:(Y,E_0)\to X\) already satisfies (PR1). This proves the normal single-component consequence, without an SNC assumption or an additional extraction. The Hessian lemma excludes the possible Du Val points, so \(E_0\) is in fact smooth.

The remaining general problem is therefore to obtain a crepant plt extraction, for example by finding a cycle satisfying (PR27), from a reducible non-SNC or nonnormal crepant fiber under the full cotangent hypotheses. The SNC sector, including its genuine triple points, and the normal single-component sector no longer carry that gap. No conclusion about global Calabi–Yau deformation finiteness is asserted here.
