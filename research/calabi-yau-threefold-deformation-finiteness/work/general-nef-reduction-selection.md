# Rational selection from a nef reduction

Date: 2026-10-25. Status: derived geometric selection theorem, including an almost-holomorphic reduction; independent mathematical review remains pending. The unrestricted deformation-finiteness problem and the attainment of the irrational movable radical ray remain unresolved.

Continuation: [selection through an auxiliary surface class](general-square-zero-surface-selection.md) treats an irrational square-zero class without assuming nef dimension two when its rational envelope has identically zero cubic, the third Chern number is nonzero, and no prime is fully null. It selects a rational nef span and hence forces nef dimension at most two under the accepted semiampleness input; it also gives an actual obstruction to automatic smooth semipositivity in the remaining geometry.

The [square-zero canonical reduction](general-square-zero-null-contraction.md) also contracts all fully null primes of an attained irrational ray, preserving the exact envelope and its nef cone. With identically zero restricted cubic, a nonzero fixed symmetric tensor index or local Ext defect on that target supplies selection and again forces nef dimension at most two.

## Result

Let \(X\) be a smooth projective complex threefold with \(K_X\equiv0\), and let

\[
0\ne D\in\operatorname{Nef}(X),
\qquad c_2(X)D=0.
\tag{1}
\]

Write \(n(D)\) for the dimension of its nef reduction and \(\nu(D)\) for its numerical dimension.

**Theorem.** Suppose \(n(D)=2\). If either \(\nu(D)=2\), or \(\nu(D)=1\) and the ray of \(D\) is irrational, there is a rational nef class \(M\) on the original smooth threefold \(X\) such that

\[
M^3=0,
\qquad M^2\ne0,
\qquad c_2(X)M=0.
\tag{2}
\]

The conclusion requires neither finiteness of the birational automorphism group nor a holomorphic nef reduction on \(X\). It selects another class: it does not assert that the irrational ray becomes rational. In particular, it applies even when the smallest rational envelope of \(D\) contains no other nef ray.

For the square-zero problem, a rational ray already supplies the desired rational Chern-zero class, and \(n(D)=1\) forces the ray to be rational. Consequently, failure of rational selection for a nef class satisfying (1) and \(\nu(D)=1\) can occur only when

\[
n(D)=3.
\tag{3}
\]

Under the unit's accepted semiampleness input for a rational non-big nef divisor on a strict Calabi–Yau threefold, the class in (2) gives a genus-one fibration. That accepted input is used only for this final consequence, not in the selection theorem.

## A graph with null exceptional image

The nef reduction exists for real nef classes: [Bauer–Campana–Eckl–Kebekus–Peternell–Rams–Szemberg–Wotzlaw, Theorem 2.6](https://arxiv.org/pdf/math/0106147) gives an almost-holomorphic map with connected fibers. When its base has dimension two, a general compact fiber \(F\) is a smooth curve. Its normal bundle in the locus where the map is smooth is trivial of rank two, so adjunction and \(K_X\equiv0\) give \(g(F)=1\).

Let \(T_0\) be the normalization of the closure in the Chow variety of these general compact fibers, and let \(I_0\subset X\times T_0\) be the corresponding reduced incidence. Resolve the base, \(T\to T_0\), and normalize the main component of \(I_0\times_{T_0}T\). Denote the result by \(U\), with maps

\[
p_0:U\longrightarrow X,
\qquad q:U\longrightarrow T.
\tag{4}
\]

The surface \(T\) is smooth and projective. The map \((p_0,q):U\to X\times T\) is finite onto its incidence image, \(p_0\) is birational, and every fiber of \(q\) has pure dimension one. Indeed, the fibers of the universal incidence are supports of one-dimensional Chow cycles; base change and finite normalization do not introduce higher-dimensional fibers. A main component dominating a surface also cannot have an isolated zero-dimensional fiber component. The map \(q\) has connected fibers by Stein factorization, since its general fiber is connected and \(T\) is normal.

The \(D\)-degree of every cycle parametrized by \(T_0\) is zero. Since \(D\) is nef, every component of every such cycle has degree zero. Thus

\[
p_0^*D\cdot C=0
\quad\text{for every curve }C\text{ contracted by }q.
\tag{5}
\]

The numerical descent theorem [Lehmann, Theorem 1.2](https://sites.bc.edu/lehmann/wp-content/uploads/sites/36/2019/12/trivmorph.pdf), which permits an integral source and a normal \(\mathbb Q\)-factorial base, now gives

\[
p_0^*D\equiv q^*L
\tag{6}
\]

for a real divisor class \(L\) on \(T\). Surjectivity makes \(L\) nef. Pullback preserves the numerical dimension of a nef class, so \(L^2>0\) if \(\nu(D)=2\), while \(L^2=0\) if \(\nu(D)=1\). If the ray of \(D\) is irrational, so is the ray of \(L\), because both pullback maps in (6) are injective maps of rational numerical spaces.

The indeterminacy of the original reduction is controlled by the following additional fact:

\[
D\cdot B=0
\quad\text{for every curve }B\subset X
\text{ in the nonisomorphism image of }p_0.
\tag{7}
\]

To prove (7), take a \(p_0\)-exceptional divisor \(E\) dominating \(B\). Such a divisor exists over the generic point of every curve in the nonisomorphism image: a projective birational morphism to the smooth \(X\) cannot be small there. The image \(q(E)\) is proper in \(T\), because a general compact reduction fiber lies in the open set where the incidence map to \(X\) is an isomorphism. Also \(q(E)\) cannot be a point: otherwise the finite incidence map would send the surface \(E\) into \(B\times\{t\}\). Therefore \(q(E)=C\) is a curve, and the finite map

\[
E\longrightarrow B\times C
\tag{8}
\]

is surjective. A component of a general fiber of \(E\to C\) maps onto \(B\). Equation (5) and the projection formula give \(DB=0\).

Choose an elimination of indeterminacy

\[
p:R\longrightarrow X,
\qquad R\longrightarrow U,
\qquad f:R\longrightarrow T,
\tag{9}
\]

where \(R\) is smooth and \(p\) is a composition of blowups of smooth centers, all supported over the nonisomorphism image of \(p_0\). This can be obtained by resolving the rational inverse \(X\dashrightarrow U\), leaving its regular locus unchanged. Every nontrivial center is a point or a smooth curve; its image in \(X\) is a point or one of the curves in (7). Equations (6)–(7) therefore give

\[
p^*D\equiv f^*L,
\qquad p^*D|_E\equiv0
\quad\text{for every }p\text{-exceptional prime }E.
\tag{10}
\]

Every such \(E\) has proper image in \(T\). In particular, if \(f(E)\) is a curve, then

\[
L\cdot f(E)=0.
\tag{11}
\]

## Chern degree on the resolved reduction

For a blowup \(\pi:Y'\to Y\) of a smooth threefold along a smooth curve \(\Gamma\), the relevant numerical identity is

\[
c_2(Y')\,\pi^*A=c_2(Y)A+A\Gamma.
\tag{12}
\]

For a point center the correction is zero. One can derive (12) directly: a general sufficiently ample surface \(S\) meets \(\Gamma\) transversely, and \(\pi^*S\) is its blowup at \(S\Gamma\) points. Surface adjunction gives

\[
e(S)=c_2(Y)S+K_YS^2+S^3.
\]

The cube is unchanged by pullback, and the extra exceptional canonical term has zero intersection with \((\pi^*S)^2\). Hence the change in the Chern intersection equals the change in the surface Euler number, namely \(S\Gamma\). Linearity extends the formula to all real divisor classes.

Every curve center used in (9) has zero degree against the corresponding pullback of \(D\), by (7). Iterating (12) proves

\[
c_2(R)f^*L=c_2(R)p^*D=c_2(X)D=0.
\tag{13}
\]

There is an effective divisor \(\Delta_R\) on the smooth base \(T\) such that

\[
f_*c_2(R)\equiv\Delta_R.
\tag{14}
\]

Here its coefficient along a base curve is the topological Euler number of the generic fiber above that curve, viewed as a fiber of a transverse genus-one surface. To see (14), choose a general smooth \(C\in|H|\), avoiding the finitely many points where the fiber dimension or generic topological type changes. Bertini makes \(S=f^{-1}(C)\) a smooth genus-one surface. Adjunction gives

\[
e(S)=c_2(R)f^*H+K_R(f^*H)^2+(f^*H)^3
=c_2(R)f^*H.
\tag{15}
\]

The cube vanishes because the base is a surface. The canonical term vanishes because the canonical divisor has degree zero on a general genus-one fiber; equivalently, \(K_R\equiv K_{R/X}\) is exceptional and its image in \(T\) is proper. Additivity of the topological Euler number now gives (14), first against sufficiently ample classes and then against every numerical divisor class on \(T\).

The coefficients in (14) are nonnegative. [Kodaira, *On Compact Analytic Surfaces: II*, §6, Theorems 6.1–6.2, pp. 563–566](https://doi.org/10.2307/1970131) treats genus-one fibrations without a section, contracts vertical \((-1)\)-curves, and classifies the relatively minimal fibers, including multiple fibers. Their reduced topological Euler numbers are nonnegative; smooth multiple fibers contribute zero. Passing to a nonminimal smooth surface adds one to the fiber Euler number for every blowup. Fiber multiplicity does not change the underlying topological Euler number. Thus neither a section nor relative minimality is required here.

Combining (13)–(14) gives

\[
L\Delta_R=0.
\tag{16}
\]

## A finite surface calculation

Let \(C_1,\ldots,C_r\) be the distinct curves consisting of the components of \(\Delta_R\) and the one-dimensional images \(f(E)\) of all \(p\)-exceptional prime divisors. Equations (11) and (16), together with nefness, give

\[
LC_i=0\qquad(1\le i\le r).
\tag{17}
\]

Their intersection matrix \(Q=(C_iC_j)\) is negative definite in each of the two cases of the theorem.

If \(L\) is nef and big, this is the usual negative definiteness of a finite collection of curves in its null locus. Here is also an argument covering the irrational square-zero case. Hodge index makes the form on \(L^\perp\) negative semidefinite, with radical \(\mathbb RL\) when \(L^2=0\). The matrix \(Q\) is rational and has nonnegative off-diagonal entries. If a connected block were singular, its kernel would have a nonzero nonnegative rational vector: this follows, for example, by applying Perron–Frobenius to \(aI+Q\) for sufficiently large \(a\). The resulting nonzero effective rational divisor \(Z\) would satisfy \(Z^2=LZ=0\). Hodge index would make \(Z\) proportional to \(L\), contradicting the irrational ray. In the big case, it would instead force \(Z\equiv0\), contradicting positive ample degree. Thus \(Q\) is negative definite.

Fix a rational ample divisor \(H\) on \(T\), and solve

\[
Q\mathbf a=-\bigl(HC_1,\ldots,HC_r\bigr)^{\mathsf t}.
\tag{18}
\]

Since \(-Q\) is positive definite with nonpositive off-diagonal entries, its inverse has nonnegative entries. Thus \(a_i>0\), and all \(a_i\) are rational. Set

\[
P=H+\sum_i a_iC_i.
\tag{19}
\]

Then \(PC_i=0\). Every other irreducible curve has positive intersection with \(H\) and nonnegative intersection with the effective sum in (19). Therefore \(P\) is rational and nef. Moreover

\[
P^2=PH=H^2+\sum_i a_iHC_i>0,
\tag{20}
\]

so it is big. If the collection is empty, simply take \(P=H\). By construction,

\[
P\Delta_R=0,
\qquad f^*P|_E\equiv0
\quad\text{for every }p\text{-exceptional prime }E.
\tag{21}
\]

## Descent to the original smooth threefold

Every curve contracted by \(p\) is contained in its exceptional locus. Its image under \(f\) is a point or one of the curves included in (17). Hence \(f^*P\) is \(p\)-numerically trivial. Apply Lehmann's numerical descent theorem again, now to \(p:R\to X\), to obtain

\[
f^*P\equiv p^*M.
\tag{22}
\]

The class \(M\) is nef. It is rational because \(p^*\) is an injective rational linear map and \(f^*P\) is rational. Since \(P\) is nef and big on a surface, (22) gives \(M^3=0\) and \(M^2\ne0\).

Equation (21) also implies that \(M\) has degree zero on every curve in the image of an exceptional divisor of \(p\). In particular, every curve center in the chosen factorization of \(p\) has zero degree against the corresponding pullback of \(M\). Applying (12) a second time and using (14), (21), and (22), we conclude

\[
c_2(X)M=c_2(R)p^*M=c_2(R)f^*P=\Delta_RP=0.
\tag{23}
\]

This proves the theorem on \(X\) itself. No Chern-class comparison on a singular minimal model is needed. \(\square\)

## Consequence for a square-zero ray

For completeness, if a nef class has \(n(D)=1\), its almost-holomorphic reduction to a smooth projective curve is a morphism. Indeed, a resolution has no exceptional component dominating that curve, since its general compact fibers avoid the indeterminacy locus. The map is consequently constant on every connected exceptional fiber and descends to the normal \(X\). Nefness and specialization from a general fiber make \(D\) numerically trivial on every fiber. Numerical descent then writes \(D\) as the pullback of a positive real degree on the curve, so its ray is rational.

Thus a nef irrational class with \(\nu(D)=1\) and \(c_2D=0\) either gives (2), or has \(n(D)=3\). In the latter case there is no covering family of \(D\)-null curves. The present argument does not rule out that case.

The distinction between this theorem and the movable problem is essential. The finite-energy, zero-inward-slope analysis in [the movable-lift note](general-movable-lift-attainment.md) gives a unique irrational movable radical ray. It does not supply nefness or a nef reduction. If that ray is attained on a smooth model and retains zero inward slope, the volume polynomial forces numerical dimension one, as recorded in [the deformation-attainment note](general-deformation-ray-attainment.md). The theorem above then handles its two-dimensional nef-reduction branch, provided its actual Chern degree on that model is zero. Neither nef attainment nor that Chern comparison on a singular contraction target is inferred here.
