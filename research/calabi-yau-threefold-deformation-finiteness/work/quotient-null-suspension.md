# A projective suspension with bounded mean incidence and injective plaque restriction

Date: 2026-10-13. Status: explicit derived countermodel to a proposed analytic-to-algebraic bridge, with a complete construction. It is not a Calabi–Yau threefold and does not settle residual nonvanishing. Independent review remains pending.

The mean-incidence estimate in [quotient-null-moderate.md](quotient-null-moderate.md) cannot by itself yield a section-uniform zero estimate, even after adding projectivity, an integral nef line bundle, a smooth rank-two null metric, full transverse support, quadratic section growth, and a current whose class is a positive multiple of the second Chern class. All these properties occur in the suspension below. Almost every horizontal plaque is Zariski dense, so restriction of every global linear system to that plaque is injective.

The example makes the failed quantifier exchange quantitative. With \(N_m\asymp m^2\),
\[
\sup_{s\ne0}\int Z_m(s,w)\,d\nu(w)\le b,
\qquad
\int\sup_{s\ne0}Z_m(s,w)\,d\nu(w)\ge N_m-1.
\tag{1}
\]
Here \(Z_m\) counts zeros on a fixed local horizontal disk, including multiplicity, and the transversal has total measure one. Thus the gap persists within a finite-dimensional algebraic linear system, rather than only in an abstract family of measurable functions.

## Construction

Let
\[
C=\mathbb C/(\mathbb Z+\tau\mathbb Z),\qquad \operatorname{Im}\tau>0,
\]
be an elliptic curve. Choose real numbers \(\alpha_1,\alpha_2,\alpha_3\) such that
\[
1,\alpha_1,\alpha_2,\alpha_3
\quad\text{are linearly independent over }\mathbb Q.
\tag{2}
\]
Let \(L_j\) be the unitary flat line bundle with characters
\[
\chi_j(1)=e^{2\pi i\alpha_j},\qquad \chi_j(\tau)=1.
\tag{3}
\]
Put
\[
E=L_1\oplus L_2\oplus L_3,
\qquad \pi:X=\mathbb P(E)\longrightarrow C,
\qquad D=\mathcal O_{\mathbb P(E)}(1).
\tag{4}
\]
The projectivization in this note parametrizes lines, so
\[
\pi_*\mathcal O_X(kD)=\operatorname{Sym}^kE^*\qquad(k\ge0).
\tag{5}
\]
The holomorphic bundles \(L_j\) are algebraic because \(C\) is projective; consequently \(X\) is a smooth projective threefold.

No nonzero integral combination \(\bigotimes_jL_j^{n_j}\) is holomorphically trivial. Indeed, if a unitary flat line bundle on a compact curve has a nonzero holomorphic section, integration of the flat Bochner identity makes that section parallel. Its unitary character is therefore trivial. Equations (2)–(3) exclude this for every nonzero \((n_1,n_2,n_3)\in\mathbb Z^3\).

This construction belongs to the standard unitary-flat source of nef, nonsemiample bundles; see [Catanese–Dettweiler, *Vector bundles on curves coming from variation of Hodge structures*, Theorem 1.2](https://www.mathe8.uni-bayreuth.de/de/team/prof-fabrizio-catanese-old/pdf/148.pdf#page=5). The explicit calculations below do not require a semiampleness criterion.

## Smooth null metric and second Chern class

The flat unitary metric on \(E\) induces a smooth semipositive metric on \(D\). Let \(P\) be its first Chern form, normalized by
\[
\int_{\mathbb P^2}\omega_{\mathrm{FS}}^2=1.
\]
In a flat local trivialization \(X|_U\simeq U\times\mathbb P^2\),
\[
P=\operatorname{pr}_{\mathbb P^2}^*\omega_{\mathrm{FS}}.
\tag{6}
\]
It has rank two everywhere, and its kernel is the horizontal holomorphic line field. In particular,
\[
D\text{ is nef},\qquad D^3=0,\qquad D^2\ne0.
\tag{7}
\]
Set \(R=P^2\). This is a nonzero smooth positive closed curve current. Its trace against any Kähler form is a smooth positive volume form, so it is locally moderate.

In the same local trivialization,
\[
R|_{X|_U}
=\int_{\mathbb P^2}[U\times\{w\}]\,d\nu(w),
\qquad d\nu=\omega_{\mathrm{FS}}^2.
\tag{8}
\]
Thus \(R\) is woven, indeed directed by a regular holomorphic foliation, and its transverse measure has full support. Equation (8) is an equality of currents tested on compactly supported forms over \(U\).

The relative Euler sequence is
\[
0\longrightarrow\mathcal O_X
\longrightarrow\pi^*E\otimes\mathcal O_X(D)
\longrightarrow T_{X/C}\longrightarrow0.
\tag{9}
\]
All \(c_1(L_j)\) vanish in integral cohomology, and \(T_C\) is trivial. Hence
\[
c_1(X)=3D,\qquad c_2(X)=3D^2,
\qquad [R]=D^2=\frac13c_2(X).
\tag{10}
\]
Here and below a divisor symbol in a cohomological equality denotes its first Chern class. In particular,
\[
c_2(X)\cdot D=0,
\qquad K_X\cdot[R]=0.
\tag{11}
\]
The last equality does not make \(K_X\) trivial: its restriction to a fiber is \(\mathcal O_{\mathbb P^2}(-3)\).

Every positive closed \((1,1)\)-current \(Q\) with \([Q]\cdot D^2=0\) satisfies \(Q\wedge R=0\). Since \(R\) is smooth, this product is unproblematic; it is positive and has zero total mass. Thus the common-null-current property also holds in this example, including for currents with singular potentials.

## No untwisted section and quadratic twisted growth

For every \(m>0\), equation (5) splits \(H^0(X,mD)\) into the spaces of sections of
\[
L_1^{-k_1}\otimes L_2^{-k_2}\otimes L_3^{-k_3},
\qquad k_1+k_2+k_3=m,\quad k_j\ge0.
\]
Each is a nontrivial degree-zero line bundle. Therefore
\[
H^0(X,mD)=0\qquad(m>0).
\tag{12}
\]

Choose a line bundle \(B\) on \(C\) of degree \(b>0\), an integer \(a\ge1\), and put
\[
A=aD+\pi^*B,
\qquad M_m=mD+A=(m+a)D+\pi^*B.
\tag{13}
\]
A positive metric on \(B\), together with (6), gives \(A\) a positive curvature form, so \(A\) is ample. Every \(M_m\) is ample as well.

The pushforward of \(M_m\) is a sum of
\[
\binom{m+a+2}{2}
\]
line bundles of degree \(b\) on the elliptic curve. Each has \(H^1=0\) and exactly \(b\) sections by Serre duality and Riemann–Roch. Thus
\[
N_m:=h^0(X,M_m)
=b\binom{m+a+2}{2}
=\frac b2m^2+O(m).
\tag{14}
\]
Since \(D^2A=b\), the leading coefficient is precisely \(D^2A/2\), as in the residual Calabi–Yau calculation. No genus-dependent loss in this leading coefficient explains the failure of the proposed bridge.

For every effective \(E_m\in|M_m|\), cohomology and Poincaré–Lelong give
\[
\int_X[E_m]\wedge R
=M_mD^2=b,
\tag{15}
\]
independently of both \(m\) and the divisor. The logarithmic potentials are integrable for the smooth trace measure of \(R\). Fubini and (8) therefore identify this product locally with the averaged plaque intersection.

## Almost every plaque is Zariski dense

In homogeneous fiber coordinates, projective monodromy around the first generator acts by
\[
[w_1:w_2:w_3]\longmapsto
[e^{2\pi i\alpha_1}w_1:e^{2\pi i\alpha_2}w_2:e^{2\pi i\alpha_3}w_3].
\tag{16}
\]
By (2), the numbers \(1,\alpha_1-\alpha_3,\alpha_2-\alpha_3\) are rationally independent. Its cyclic subgroup is consequently dense in the compact real two-torus acting diagonally on \(\mathbb P^2\).

For \(w_1w_2w_3\ne0\), the orbit of that real torus is Zariski dense in the fiber. To see this in the affine chart \(w_3=1\), a polynomial vanishing on the orbit restricts to a finite Fourier series on \((S^1)^2\). All its coefficients must vanish. The same reasoning applies to homogeneous equations.

Let \(\Gamma_w=U\times\{w\}\) be a horizontal plaque with all three coordinates nonzero. If an algebraic subset of \(X\) contains \(\Gamma_w\), analytic continuation along the horizontal leaf makes it contain that whole leaf. The leaf projects surjectively onto \(C\); in every fiber it contains the projective monodromy orbit of one point with nonzero coordinates. Its algebraic closure therefore contains every fiber and equals \(X\).

Thus every such plaque is Zariski dense. The omitted three coordinate lines have zero Fubini–Study transverse measure. In particular, for almost every plaque, restriction
\[
H^0(X,M_m)\longrightarrow H^0(\Gamma_w,M_m|_{\Gamma_w})
\tag{17}
\]
is injective for every \(m\ge0\). This is simultaneous for the whole sequence of linear systems.

## Exact separation of the two quantifiers

Fix \(z_0\in U'\Subset U\), and write
\[
Z_m(s,w)=\#\{s|_{U'\times\{w\}}=0\},
\tag{18}
\]
with multiplicity. For nonzero \(s\in H^0(X,M_m)\), plaques contained in its divisor have transverse measure zero, and (15) gives
\[
\int_{\mathbb P^2}Z_m(s,w)\,d\nu(w)\le b.
\tag{19}
\]

Now fix any \(w\) with nonzero coordinates. Vanishing to order at least \(N_m-1\) at \((z_0,w)\) imposes at most \(N_m-1\) linear conditions on the \(N_m\)-dimensional space \(H^0(X,M_m)\). A nonzero section \(s_{m,w}\) satisfying them therefore exists. Injectivity of (17) ensures that its plaque restriction is not identically zero. Consequently,
\[
Z_m(s_{m,w},w)\ge N_m-1.
\tag{20}
\]
Integrating the pointwise supremum proves (1).

The supremum in (1) can be taken over a fixed countable dense subset of the projective space of sections. For any section satisfying (20), take a small circle around \(z_0\) that avoids its zeros and lies inside \(U'\). Sufficiently close sections have the same number of zeros inside that circle by Rouché's theorem. Hence the countable dense family attains at least the same integer lower bound. This also supplies measurability and shows that passing from an uncountable family to a countable dense family does not repair the estimate.

In particular, a measurable field of high-order jet kernels need not produce a nonzero kernel of full plaque restriction. The jet kernels here exist everywhere on the full-measure set, while the latter restriction kernel is always zero there.

## What the Wronskian records

The horizontal foliation \(\mathcal F\) is isomorphic to \(\pi^*T_C\), so it has a global nowhere-zero holomorphic generator \(v\) and \(K_{\mathcal F}\simeq\mathcal O_X\). For a basis \(s_1,\ldots,s_{N_m}\) of \(H^0(X,M_m)\), write \(s_i=f_i e\) in a local frame \(e\). Form the determinant
\[
W_m=\det\bigl(v^j(f_i)\bigr)_{
0\le j\le N_m-1,\ 1\le i\le N_m}.
\tag{21}
\]
Under a change of frame, the extra derivative terms are lower triangular row operations, and the determinant transforms as a section of \(M_m^{\otimes N_m}\). The Wronskian criterion for holomorphic functions and (17) show that this global section is nonzero. Therefore its divisor has
\[
\int_X[\operatorname{div}(W_m)]\wedge R=N_m b.
\tag{22}
\]
The determinant acquires a factor \(N_m\) in its line-bundle degree. It therefore has no uniform mean bound analogous to (19). A section with the ordinary interpolation order \(N_m-1\) exists even where \(W_m\ne0\); the Wronskian detects the next order of excess contact. This is the usual extactic-divisor construction; see [Pereira, *Vector fields, invariant varieties and linear systems*, §6.2–6.3](https://www.numdam.org/article/AIF_2001__51_5_1385_0.pdf#page=13).

More generally, for a regular rank-one foliation and \(r\) sections whose restrictions are independent on a leaf, the corresponding nonzero Wronskian is a section of
\[
M^{\otimes r}\otimes K_{\mathcal F}^{\otimes r(r-1)/2}.
\tag{23}
\]
If a positive closed curve current \(T\) can be paired with its divisor, positivity gives
\[
0\le r\,c_1(M)\cdot[T]
+\frac{r(r-1)}2c_1(K_{\mathcal F})\cdot[T].
\tag{24}
\]
For example, a strictly negative value of \(c_1(K_{\mathcal F})\cdot[T]\) would bound \(r\) in terms of \(c_1(M)\cdot[T]\). In the present suspension that canonical pairing is zero, and (24) gives no rank bound. In the residual problem a coherent foliation is itself unavailable, so applying (23) there would first require an additional geometric theorem.

## Scope for the residual problem

This example simultaneously realizes an integral non-effective nef class of numerical dimension two, smooth common null geometry, a moderate woven current with full transverse support, the second-Chern ray, the expected quadratic leading coefficient, and the constant incidence pairing. It therefore excludes an argument from those ingredients alone using jet interpolation, measurable kernel selection, random hyperplanes, or Wronskian determinants.

The example has
\[
\pi_1(X)=\pi_1(C)\simeq\mathbb Z^2,
\qquad K_X|_{\mathbb P^2}=\mathcal O_{\mathbb P^2}(-3),
\]
and it does not supply the residual hyperbolic automorphism or its cohomological action. The three coordinate sections are elliptic null curves, and the three coordinate hyperplanes are effective prime divisors numerically equivalent to \(D\). Thus the residual rational-null-curve theorem, absence of effective null divisors, and vanishing of all Lelong numbers also fail here; for instance a coordinate-hyperplane current has positive divisorial Lelong number. It is consequently not a counterexample to the Calabi–Yau research problem. A successful section-uniform estimate must use additional information that rules out this suspension mechanism, such as the actual Calabi–Yau structure, finite fundamental group, or the special hyperbolic dynamics. Improving the regularity or transverse support of the averaged current alone is insufficient.
