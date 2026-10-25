# Primitive volume under dominant affine morphisms

Date: 2026-10-23. Status: a derived degree–volume inequality, an equality criterion, and a positive volume defect for nonproper morphisms. Independent mathematical review remains pending. These results bound targets of a bounded collection of source charts; they do not supply such sources for all primitive Calabi–Yau extensions.

Continuation: [differential presentation selection](general-differential-presentation-selection.md) gives seven affine coordinate generators and a cyclic Weyl-module presentation with at most twenty-nine relations of differential order at most one. The remaining missing bound is the ordinary polynomial degree of the coefficients; the presentation counts alone do not produce bounded source charts or a uniform primitive-volume bound.

## Result

Let \(X,Z\) be smooth connected projective threefolds with trivial canonical bundle, and let \(S\subset X\), \(D\subset Z\) be smooth irreducible ample divisors. Put

\[
U=X\setminus S,\qquad V=Z\setminus D.
\tag{1}
\]

Suppose

\[
g:V\longrightarrow U
\tag{2}
\]

is any dominant algebraic morphism. Finiteness, properness and preservation of the pole filtration are not assumed. Write

\[
e=[\mathbf C(V):\mathbf C(U)],\qquad
d_X=S^3,\qquad d_Z=D^3.
\]

**Theorem.** The morphism \(g\) is étale and quasi-finite, and preserves exact pole orders along the two boundaries. Its degree satisfies

\[
\boxed{e\,d_X\le d_Z.}
\tag{3}
\]

Moreover,

\[
\boxed{d_Z=e\,d_X
\quad\Longleftrightarrow\quad
g\text{ is finite}
\quad\Longleftrightarrow\quad
g\text{ extends to a finite étale }Z\to X.}
\tag{4}
\]

If \(U\) is factorial and \(g\) is not proper, the stronger inequality is

\[
\boxed{d_Z\ge(e+1)d_X.}
\tag{5}
\]

A degree-one morphism in (2) is an isomorphism of affine charts and of their polarized compactifications. Consequently every nonisomorphism has \(e\ge2\); every nonproper morphism into a factorial target has

\[
d_Z\ge3d_X.
\tag{6}
\]

For strict Calabi–Yau charts, factoriality identifies the boundary with the primitive ample generator. Thus (3) is an actual bound on the target primitive cube for all dominant affine-map constructions from a fixed source, including maps between unrelated completions. It extends the preceding [finite étale cover result](general-zero-order-affine-selection.md) in a different direction: that result bounded sources of finite covers from a fixed target; (3) bounds targets from a fixed source.

## Volume preservation on the affine domain

Resolve the graph of the induced rational map \(Z\dashrightarrow X\):

\[
\begin{array}{ccc}
&W&\\[-2mm]
p\swarrow&&\searrow q\\[-2mm]
Z&&X.
\end{array}
\tag{7}
\]

Choose the resolution unchanged over \(V\). Then \(p\) is birational, \(q\) is generically finite of degree \(e\), and \(q|_V=g\). Unlike the finite case, it is not assumed that \(q^{-1}(U)=V\).

Let \(\Omega_X,\Omega_Z\) be nowhere-vanishing holomorphic volume forms. The pullback \(q^*\Omega_X\) is a nonzero holomorphic three-form on \(W\), and birational invariance gives

\[
H^0(W,K_W)=\mathbf C\,p^*\Omega_Z.
\]

Hence

\[
q^*\Omega_X=\lambda p^*\Omega_Z,
\qquad \lambda\in\mathbf C^\times.
\tag{8}
\]

On \(V\), equation (8) says that the Jacobian of \(g\) is everywhere invertible. Thus \(g\) is étale, and in particular quasi-finite.

This also settles finite branched maps: a finite dominant morphism between charts of the form (1) cannot branch anywhere in the affine source. The preceding finite étale extension theorem therefore applies to every finite dominant affine morphism, without any initial ramification or pole-order hypothesis.

## The boundary and the nef comparison

Let \(\widetilde D\) be the strict transform of \(D\), and put

\[
P=p^*D,\qquad Q=q^*S.
\tag{9}
\]

Both \(P\) and \(Q\) are nef and big. Since \(g(V)\subset U\), the support of \(Q\) is contained in \(W\setminus V\), namely \(\widetilde D\) and \(p\)-exceptional divisors.

Equation (8) has order zero along \(\widetilde D\). Thus \(q\) is étale at the generic point of \(\widetilde D\), so \(q(\widetilde D)\) is a divisor. It must be \(S\). Otherwise \(Q\) would be a nonzero effective \(p\)-exceptional divisor that is \(p\)-nef, contrary to the negativity lemma.

Its ramification index above \(S\) is one, again by (8). Therefore

\[
\operatorname{coeff}_{\widetilde D}(Q)=1,\qquad p_*Q=D.
\tag{10}
\]

The divisor \(Q-P\) is \(p\)-exceptional and \(p\)-nef. Applying the negativity lemma once more gives

\[
\boxed{F:=P-Q\ge0,\qquad F\text{ is }p\text{-exceptional}.}
\tag{11}
\]

The version used here is: an exceptional divisor that is nef over a proper birational morphism has nonpositive coefficients. See [Kollár, *Families of varieties of general type*, Lemma 11.60](https://web.math.princeton.edu/~kollar/FromMyHomePage/modbook-final.pdf#page=436), which recalls Kollár–Mori, Lemma 3.39.

Since the restriction of nef divisors to every component of the effective divisor \(F\) remains nef,

\[
d_Z-e\,d_X
=P^3-Q^3
=F(P^2+PQ+Q^2)\ge0.
\tag{12}
\]

This proves (3).

## The same bound from filtered multiplication

The boundary calculation also gives a direct algebraic proof that uses the actual multiplication of the affine rings. Let

\[
A_U=\Gamma(U,\mathcal O_U),\qquad
F_nA_U=H^0(X,\mathcal O_X(nS)),
\]

and define \(A_V,F_nA_V\) similarly. These section spaces are viewed as rational functions using the boundary sections.

Because \(\widetilde D\) dominates \(S\) with ramification index one, every nonzero \(a\in\mathbf C(U)\) satisfies

\[
\operatorname{ord}_D(g^*a)=\operatorname{ord}_S(a).
\tag{13}
\]

Since pullbacks of regular functions on \(U\) are regular on \(V\), this gives a strict filtered injection

\[
g^*(F_nA_U)
=g^*A_U\cap F_nA_V.
\tag{14}
\]

It induces injective maps on the Rees algebras and their associated graded rings, with the boundary parameter preserved. In the strict Calabi–Yau setting, the associated graded rings are the full canonical rings of \(S\) and \(D\).

Choose \(e\) elements \(a_1,\ldots,a_e\in A_V\) linearly independent over \(\mathbf C(U)\). Such elements exist by clearing a common denominator from a field basis. Choose integers \(m_i\) such that \(a_i\in F_{m_i}A_V\). Multiplication gives, for every sufficiently large \(n\), an injective linear map

\[
\bigoplus_{i=1}^e F_{n-m_i}A_U
\longrightarrow F_nA_V,\qquad
(u_i)\longmapsto\sum_i a_i g^*u_i.
\tag{15}
\]

The leading terms of the two Hilbert functions are \(d_Xn^3/6\) and \(d_Zn^3/6\). Comparing them in (15) proves \(e\,d_X\le d_Z\).

No uniform bound on generator number, Frobenius rank or syzygy count is used. The decisive input is that the geometric order-zero volume forces the strict pole comparison (13), after which ordinary multiplication and field degree give the numerical inequality.

## No exceptional divisor lies over the boundary divisor

For a \(p\)-exceptional prime \(E\), write

\[
b_E=\operatorname{ord}_E(p^*D),\qquad
k_E=\operatorname{ord}_E(p^*\Omega_Z).
\tag{16}
\]

Every such center lies in \(D\), because \(p\) is an isomorphism over \(V\). Smoothness of \((Z,D)\) gives

\[
1\le b_E\le k_E.
\tag{17}
\]

Indeed the discrepancy \(k_E-b_E\) of the smooth pair \((Z,D)\) is a nonnegative integer for an exceptional divisor.

Suppose \(E\) mapped dominantly to \(S\), with ramification index \(a_E\). Its coefficient in \(Q\) would be \(a_E\), and (11) would give \(a_E\le b_E\). On the other hand, the Jacobian order in (8) gives

\[
k_E=a_E-1,
\]

contradicting \(a_E\le b_E\le k_E\). Thus

\[
\boxed{\text{No }p\text{-exceptional divisor dominates }S.}
\tag{18}
\]

In the normalization of \(X\) in \(\mathbf C(V)\), there is exactly one prime divisor above \(S\); it is represented by \(D\), and has ramification index one. Potential extra ramification is confined to divisors mapping into \(U\), whose centers on \(Z\) lie in codimension at least two inside \(D\).

## The cubic defect measures missing branches

Let \(\mathcal E\) be the set of \(p\)-exceptional primes \(E\) such that

\[
T_E=q(E)
\]

is a divisor in \(X\) distinct from \(S\). Put \(r_E=\deg(E\to T_E)\). Since \(Q\) has coefficient zero along \(E\), its coefficient in \(F=P-Q\) is \(b_E\). Projection formula gives

\[
Q^2E=r_E(S^2T_E)>0.
\]

Equation (12) consequently yields the more precise bound

\[
\boxed{\Delta:=d_Z-e\,d_X
\ge\sum_{E\in\mathcal E} b_Er_E(S^2T_E).}
\tag{19}
\]

If \(\mathcal E\) is empty, normalize \(X\) in \(\mathbf C(V)\), obtaining a finite normal map \(Y\to X\). It is unramified in codimension one: primes represented on \(Z\) are unramified by (8), there is no exceptional prime over \(S\) by (18), and no exceptional prime dominates a divisor inside \(U\). Purity therefore makes \(Y\to X\) finite étale.

The pullback of \(S\) is then a smooth connected ample divisor \(S_Y\), hence irreducible. Both \(Y\) and \(Z\) are smooth projective minimal models with trivial canonical bundle, so their birational correspondence is small. The corresponding prime divisors \(S_Y,D\) give identical boundary section rings; taking \(\operatorname{Proj}\) identifies \(Z\) with \(Y\). This argument does not presume that the original \(V\) already equals all of \(Y\setminus S_Y\); the identification proves that equality. Thus \(g\) is finite.

It follows that nonproperness forces \(\mathcal E\ne\varnothing\), and then (19) gives \(\Delta>0\). Conversely a finite \(g\) extends étale by the preceding theorem and has \(d_Z=e\,d_X\). This proves (4).

If \(U\) is factorial, then \(\operatorname{Pic}(X)=\mathbf Z[S]\). Write

\[
T_E\sim n_ES,\qquad n_E\in\mathbf Z_{>0}.
\]

Equation (19) becomes

\[
\boxed{\frac{d_Z}{d_X}-e
\ge\sum_{E\in\mathcal E}b_Er_En_E.}
\tag{20}
\]

For a nonproper map the sum is a positive integer, proving (5). This is a lower bound on the actual cubic cost of a missing ramified branch, not an assertion that all quasi-finite maps are proper.

## Consequence for primitive selection

If \(e=1\), the induced birational map \(Z\dashrightarrow X\) is small and takes \(D\) to \(S\). The section-ring reconstruction just used shows that it is an isomorphism of pairs. Hence every dominant nonisomorphism has \(e\ge2\).

In particular, every dominant endomorphism of one affine chart is an automorphism. One can also see this directly from (14): it induces an injective endomorphism of every finite-dimensional \(F_nA_U\), hence a bijection on each filtration step and on their union \(A_U\).

For a chain of dominant nonisomorphisms between factorial charts, let \(k_{\mathrm{proper}}\) and \(k_{\mathrm{nonproper}}\) count the proper and nonproper steps. Iterating (3) and (5) gives

\[
2^{k_{\mathrm{proper}}}3^{k_{\mathrm{nonproper}}}
\le\frac{d_{\mathrm{initial}}}{d_{\mathrm{final}}}.
\tag{21}
\]

Even without factoriality, a chain of dominant nonisomorphisms has length at most \(\lfloor\log_2 d_{\mathrm{initial}}\rfloor\), since every boundary cube is a positive integer.

More broadly, suppose every member of a collection of strict Calabi–Yau charts is dominated by a chart \(Z\setminus D\) with \(D^3\le M\). Then (3) supplies an ample boundary cube at most \(M\) on every target. The [bounded-volume lemma](numerical-route.md#bounded-volume-lemma) gives finitely many deformation classes of the target threefolds. If the target chart is factorial, the bounded boundary cube is its primitive ample cube.

The missing global input is now explicit: no bounded-volume collection of source charts dominating all primitive canonical extensions has been constructed. Arbitrarily many unrelated charts could be incomparable under dominant affine morphisms. The inequality and the termination of strict domination chains do not exclude that possibility and therefore do not settle unrestricted deformation finiteness.
