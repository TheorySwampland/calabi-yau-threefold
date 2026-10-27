# A finite symmetric detector for a hypersurface cover

Date: 2026-10-27. Status: an explicit equivariant presentation argument, with a finite degree bound and a cumulative defect bound. Independent mathematical review remains pending. The result applies to an entire local geometric class; it does not assume that the group is abelian, that the defining equation is weighted homogeneous, or that the quotient is Gorenstein.

The [rigid hyperquotient family](general-cotangent-rigid-hyperquotient.md) shows that first cotangent depth and a smooth projective crepant resolution do not force a smooth quotient. This note proves that the full symmetric cotangent tower does detect every genuinely singular isolated hypersurface cover. The key point is the fiber of the dual presentation at the singular point: its character content cannot disappear in every symmetric degree.

## Result

Let \((Z,z)\) be a normal isolated complex hypersurface germ of dimension three. Let a finite group \(G\) act faithfully on it, fixing \(z\), and assume that the action is free on \(Z\setminus\{z\}\). Set

\[
(X,x)=(Z,z)/G,
\qquad
E_m=\operatorname{Sym}^{[m]}\Omega_X^{[1]}.
\tag{HD1}
\]

If \(Z\) is singular, then some \(m\) with

\[
\boxed{1\leq m\leq |G|}
\tag{HD2}
\]

has \(E_m\) non-MCM. Consequently

\[
\boxed{
E_m\text{ is MCM for every }1\leq m\leq |G|
\quad\Longleftrightarrow\quad
Z\text{ is smooth}.
}
\tag{HD3}
\]

When \(Z\) is smooth, all reflexive cotangent Schur modules of \(X\) are MCM. Thus in this class the all-Schur quotient criterion is completely settled by symmetric powers alone.

There is a more precise bound. In an equivariant minimal hypersurface presentation, let \(V\) be the four-dimensional cotangent representation at \(z\), let \(\eta\) be the character of the defining equation, and put

\[
\delta=\det(V)\eta^{-1},
\qquad
\theta=\eta\delta^{-1}.
\tag{HD4}
\]

Here \(\delta\) is the character of a residue generator of the canonical module. Define the depth defect

\[
\epsilon_m(X)=
\dim_{\mathbf C}H^1(X\setminus\{x\},E_m).
\tag{HD5}
\]

The group is finite-dimensional, and

\[
\boxed{
\epsilon_m(X)\geq
\dim\operatorname{Hom}_G
\bigl(\theta,\operatorname{Sym}^{m-1}V^*\bigr).
}
\tag{HD6}
\]

If \(X\) is Gorenstein, its pulled-back canonical generator is invariant, so \(\delta=1\), and local duality identifies \(\epsilon_m(X)\) with the previously used defect \(d_{m,0}(X)\).

In addition,

\[
\sum_{m=1}^{M}\epsilon_m(X)
\geq\frac1{|G|}\binom{M+3}{4}+O(M^3),
\qquad
\liminf_{M\to\infty}\frac{24}{M^4}
\sum_{m=1}^{M}\epsilon_m(X)\geq\frac1{|G|}.
\tag{HD7}
\]

The constant in the error term depends on the fixed representation. This is a lower bound for cumulative local depth defect, not a Chern-class positivity assertion.

## Equivariant minimal presentation

Suppose \(Z\) is singular and write \(A=\mathcal O_{Z,z}\), with maximal ideal \(\mathfrak m\). The representation

\[
V=\mathfrak m/\mathfrak m^2
\tag{HD8}
\]

has dimension four. Averaging lifts of a basis gives a \(G\)-stable space of minimal analytic generators of \(\mathfrak m\). Consequently the germ has a presentation

\[
A\simeq\mathbf C\{V\}/(f),
\qquad f\in(V)^2,
\tag{HD9}
\]

with linear \(G\)-action on the generators. The principal kernel has a one-dimensional fiber, of some character \(\eta\). Applying the corresponding character projector to any defining generator changes that generator by a unit and produces a generator satisfying

\[
g(f)=\eta(g)f.
\tag{HD10}
\]

The representation \(V\) is faithful. Indeed, the chosen lift is equivariantly isomorphic to \(V\); a group element trivial on \(V\) fixes all the chosen generators and hence all of \(A\).

The conormal presentation is

\[
0\longrightarrow A\otimes\eta
\xrightarrow{\,df\,}A\otimes V
\longrightarrow\Omega_A^1\longrightarrow0.
\tag{HD11}
\]

It is injective on the left because \(A\) is a domain and \(df\ne0\). The symmetric algebra of the cokernel is the polynomial algebra \(A\otimes\operatorname{Sym}V\) modulo the nonzero linear polynomial \(df\). Multiplication by that polynomial is injective. In degree \(m\geq1\) this gives

\[
0\longrightarrow
A\otimes\eta\otimes\operatorname{Sym}^{m-1}V
\xrightarrow{\,df\,}
A\otimes\operatorname{Sym}^{m}V
\longrightarrow M_m\longrightarrow0,
\qquad M_m=\operatorname{Sym}^{m}\Omega_A^1.
\tag{HD12}
\]

The module \(M_m\) has depth at least two and is locally free off \(z\). Any torsion would therefore be supported only at \(z\), contrary to positive depth. Thus it is torsion-free and satisfies \(S_2\), so it is reflexive. We use the standard equivalence for normal domains in [Stacks, Lemma 0AVB](https://stacks.math.columbia.edu/tag/0AVB). In particular,

\[
M_m=\operatorname{Sym}^{[m]}\Omega_A^{[1]}.
\tag{HD13}
\]

The isolated hypothesis and dimension at least three are essential to this reflexivity step. In dimension two every reflexive module is already MCM, so the statement would be false there.

## Fiber of the dual presentation

Set

\[
Q_m=\operatorname{Ext}^1_A(M_m,A).
\tag{HD14}
\]

Dualizing (HD12) gives an explicit cokernel

\[
A\otimes\operatorname{Sym}^{m}V^*
\xrightarrow{\,(df)^*\,}
A\otimes\eta^{-1}\otimes\operatorname{Sym}^{m-1}V^*
\longrightarrow Q_m\longrightarrow0.
\tag{HD15}
\]

Every entry of the first map lies in \(\mathfrak m\), because the embedding is minimal and \(f\in(V)^2\). Therefore reduction modulo \(\mathfrak m\) gives the exact identity

\[
\boxed{
Q_m/\mathfrak mQ_m
\simeq\eta^{-1}\otimes\operatorname{Sym}^{m-1}V^*.
}
\tag{HD16}
\]

The module \(Q_m\) is supported only at \(z\), since \(M_m\) is free elsewhere; hence it has finite length. The right side of (HD16) is a quotient of an actual local Ext module. No exactness of a residual tensor fiber functor is assumed.

The residue description of the canonical module gives an equivariant isomorphism

\[
\omega_A\simeq A\otimes\delta,
\qquad\delta=\det(V)\eta^{-1}.
\tag{HD17}
\]

Equivariant local duality identifies the finite-dimensional vector space dual of \(H^2_{\mathfrak m}(M_m)\) with

\[
\operatorname{Ext}^1_A(M_m,\omega_A)
\simeq Q_m\otimes\delta.
\tag{HD18}
\]

The canonical-module version and its functoriality are the usual local duality theorem; see [Hochster, Theorem 14.2](https://www.math.lsa.umich.edu/~hochster/615W11/loc.pdf#page=48). The residue pairing makes (HD18) equivariant. Keeping \(\delta\) is necessary when the quotient is not Gorenstein.

The finite étale puncture map \(U_Z\to U_X\) identifies the pullback of \(E_m|_{U_X}\) with \(M_m|_{U_Z}\). Finite pushforward and the Reynolds projector therefore give

\[
H^1(U_X,E_m)
\simeq H^1(U_Z,M_m)^G
\simeq H^2_{\mathfrak m}(M_m)^G.
\tag{HD19}
\]

Taking invariant parts in (HD18), then using (HD16) and exactness of invariants, yields a surjection

\[
(Q_m\otimes\delta)^G
\twoheadrightarrow
\bigl(\delta\eta^{-1}\otimes
\operatorname{Sym}^{m-1}V^*\bigr)^G.
\tag{HD20}
\]

Equations (HD18)–(HD20) prove (HD6). In particular any nonzero vector on the right forces a genuine depth defect downstairs. The argument does not claim that MCM generally ascends through finite covers.

## Finite character bound

Here is an elementary version of the finite-group representation input. If a finite group acts faithfully on a complex vector space \(V\), then for every one-dimensional character \(\theta\) there is an integer

\[
0\leq t\leq |G|-1
\tag{HD21}
\]

such that \(\theta\) occurs in \(\operatorname{Sym}^{t}V^*\).

Choose \(p\in V\) outside the fixed subspaces of all nonidentity group elements. Its orbit has \(|G|\) distinct points. For each \(g\ne1\), choose an affine linear function \(\ell_g\) that is one at \(p\) and zero at \(gp\), and put

\[
b=\prod_{g\ne1}\ell_g.
\tag{HD22}
\]

This polynomial has degree at most \(|G|-1\); on the orbit it is the delta function at \(p\). Its \(\theta\)-character projection

\[
b_\theta=\frac1{|G|}\sum_{g\in G}\theta(g)^{-1}g\cdot b
\tag{HD23}
\]

is nonzero: its value at \(p\) is \(1/|G|\). Since the action is linear, each homogeneous component of \(b_\theta\) has the same character. At least one nonzero component has a degree \(t\) in (HD21). This proves the representation claim.

Apply it with \(\theta=\eta\delta^{-1}\) from (HD4), and set \(m=t+1\). Equations (HD6) and (HD21) prove (HD2). Since \(E_m\) is reflexive on the three-dimensional normal quotient, its depth is already at least two; the nonzero group in (HD5) makes its depth exactly two.

If \(Z\) is smooth, finite-group linearization identifies it with a linear representation germ. Every reflexive cotangent Schur module downstairs is then a module of covariants of a free module upstairs. The smooth local ring is MCM as a finite module over its invariant ring, and the Reynolds projector makes each covariant module a direct summand. This proves the converse in (HD3) and the assertion for all Schur modules.

## Cumulative character bound

The same fiber calculation provides more than one detecting degree. Let

\[
a_t=\dim\operatorname{Hom}_G(\theta,\operatorname{Sym}^{t}V^*).
\tag{HD24}
\]

The character projector and the symmetric-algebra identity give

\[
\sum_{t\geq0}a_tz^t
=\frac1{|G|}\sum_{g\in G}
\frac{\theta(g)^{-1}}{\det(1-zg|_{V^*})}.
\tag{HD25}
\]

The identity element contributes \(|G|^{-1}(1-z)^{-4}\). To obtain the cumulative sum \(\sum_{t=0}^{M-1}a_t\), multiply the generating function by \((1-z)^{-1}\). The identity contribution is \(|G|^{-1}\binom{M+3}{4}\).

For a nonidentity element, faithfulness ensures that the eigenvalue one has multiplicity at most three. After multiplication by \((1-z)^{-1}\), every pole has order at most four: at one this uses that multiplicity bound, and at any other root of unity the determinant already has degree four. All nonidentity contributions consequently have coefficients \(O(M^3)\). Therefore

\[
\sum_{t=0}^{M-1}a_t
=\frac1{|G|}\binom{M+3}{4}+O(M^3).
\tag{HD26}
\]

Summing (HD6) proves (HD7). Scalar group elements can cause periodic vanishing in individual degrees, but they cannot remove this leading cumulative term.

## Geometric consequence and limit

The group need not be supplied as part of the input if one is instead given a finite isolated hypersurface cover \((Z,z)\to(X,x)\), étale on the puncture. An isolated complex hypersurface of dimension three has simply connected puncture by [Milnor, Theorem 5.2](https://djvu.online/file/kCFrJq27uCPRi). Hence this finite cover is the universal punctured cover and is Galois there. Its deck action extends across the isolated point by normality, giving the situation of (HD1), with \(|G|=\deg(Z/X)\).

In particular an isolated terminal threefold germ has an index-one cover that is either smooth or an isolated cDV hypersurface; this is [Reid, Main Theorem 0.6(I), with Definition 0.5](https://scispace.com/pdf/minimal-models-of-canonical-3-folds-3ae4q7zekq.pdf#page=4). Applying the result to that cover shows that the first \(r\) symmetric cotangent modules, where \(r\) is the canonical index, already distinguish the smooth-cover quotient case from the genuinely singular index-one cover. In the Gorenstein terminal case \(r=1\), the ordinary cotangent defect alone detects every singular germ.

The [rigid family](general-cotangent-rigid-hyperquotient.md) has \(\delta=1\), equation character \(\eta=\chi_{2k}\), and \(V=\chi_k^{\oplus3}\oplus\chi_2\). The square of the dual \(w\)-coordinate has character \(\eta\), so (HD6) already ensures a nonzero defect at degree three. The explicit module calculation improves that coarse bound to degree two, with exact defect three.

This result complements the [actual relation-compensation calculation](general-cotangent-relation-compensation.md#the-hypersurface-quotient-presentation): a singular hypersurface quotient can satisfy the latter Chern positivity conclusion while still necessarily carrying a nonzero symmetric cotangent depth defect. These are different invariants, and neither argument substitutes for the other.

The unresolved all-Schur problem is now confined, in particular, to germs whose universal punctured cover is not an isolated hypersurface. A passage from an arbitrary crepant exceptional configuration to such a cover has not been proved. Nothing here identifies a birational partial extraction with a finite cover or supplies MCM ascent through it.
