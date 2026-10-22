# Rational cover and exceptional canonical divisor

Date: 2026-10-22. Status: derived discrepancy formula and two concrete obstructions to extending the finite-cover argument to rational maps. A primitive complete-system example shows that the geometric obstruction occurs inside the remaining rank-one branch. Independent review remains pending. The unrestricted deformation-finiteness question remains unresolved.

The class is exactly the smooth strict projective Calabi–Yau threefold class of the [input](../input/56-calabi-yau-threefold-deformation-finiteness.md). The [finite-cover theorem](general-primitive-map.md#finite-cover-theorem) proves algebraic boundedness when a finite morphism from such a threefold has bounded degree and big ramification. The [primitive base-locus theorem](general-primitive-base-locus.md) reduces an unbounded primitive-volume sequence to generically finite complete linear maps of bounded degree. The distinction between these two conclusions is substantive: resolving a rational map introduces a negative boundary, and its finite Stein model need not have trivial canonical class.

## Signed trace formula

Let \(X\) be smooth with \(K_X\sim0\), and let

\[
f:X\dashrightarrow Y
\]

be a dominant generically finite rational map of degree \(\delta\), where \(Y\) is normal and projective. Take a smooth resolution

\[
p:W\longrightarrow X,
\qquad
g:W\longrightarrow Y,
\qquad
E_p=K_W-p^*K_X\ge0.
\tag{1}
\]

The relative canonical divisor \(E_p\) is integral, and its support is the full exceptional divisorial locus of \(p\). The pair corresponding crepantly to \((X,0)\) is the subpair \((W,-E_p)\). Let \(R_g\) be the closure of the effective ramification divisor over the smooth locus of \(Y\). This definition does not assume that \(K_Y\) itself is \(\mathbb Q\)-Cartier. Terms contracted by \(g\) do not affect its pushforward.

[Han–Liu, *On a generalized canonical bundle formula for generically finite morphisms*, Theorem 4.5 and equations (4.4)–(4.5)](https://arxiv.org/pdf/1905.12542v3#page=21) give the boundary

\[
\Delta=\frac1\delta g_*(R_g-E_p),
\qquad
K_Y+\Delta\sim_{\mathbb Q}0.
\tag{2}
\]

Their constructed nef part is zero here. The theorem permits a signed initial boundary and preserves sub-klt singularities; its effectivity assertion requires an effective initial boundary. Thus (2) gives a sub-klt subpair, not automatically a klt pair with an effective boundary.

There is an exact valuation formula that quantifies this difference. Let \(B\) be a prime divisor on any normal birational model \(Y'\to Y\). Let \(F_i\) be its extensions to divisorial valuations of \(k(X)\), with ramification indices \(e_i\), residue degrees \(f_i\), and log discrepancies \(A_X(F_i)\). Then

\[
\sum_i e_if_i=\delta,
\qquad
A_{Y,\Delta}(B)=\frac1\delta\sum_i f_iA_X(F_i).
\tag{3}
\]

In particular,

\[
A_{Y,\Delta}(B)\ge\frac1\delta,
\qquad
\operatorname{coeff}_B\Delta_{Y'}
=1-\frac1\delta\sum_i f_iA_X(F_i),
\tag{4}
\]

where \(\Delta_{Y'}\) is the crepant transform of (2). All discrepancies on the smooth \(X\) are positive integers. Consequently \(\Delta\) is effective precisely when

\[
\sum_i f_iA_X(F_i)\le\delta
\quad\text{for every prime }B\subset Y.
\tag{5}
\]

For \(\delta\le D\), every nonnegative coefficient belongs to the finite set

\[
I_D=\bigcup_{1\le q\le D}
\left\{\frac jq:0\le j\le q-1\right\}.
\tag{6}
\]

The negative coefficients need not be bounded below, even for a fixed source and \(\delta=2\).

**Derivation of (3).** Fix a nowhere-vanishing top form \(\Omega_X\), and a nonzero rational top form \(\eta\) on \(Y\). Put \(u=g^*\eta/p^*\Omega_X\). If \(k_B=\operatorname{ord}_B\eta\), the different formula in characteristic zero gives

\[
\operatorname{ord}_{F_i}u
=e_i k_B+e_i-A_X(F_i).
\tag{7}
\]

Taking the field norm and using \(\operatorname{ord}_B\operatorname{Norm}(u)=\sum_i f_i\operatorname{ord}_{F_i}u\), we obtain

\[
\delta(K_Y+\Delta)
=\operatorname{div}\operatorname{Norm}_{k(X)/k(Y)}(u).
\tag{8}
\]

The same identity on \(Y'\), using the same rational forms and field norm, shows that its boundary is the crepant transform. Formula (7) then gives (3). This argument also proves directly the \(\mathbb Q\)-Cartier assertion about \(K_Y+\Delta\); no separate \(\mathbb Q\)-Cartier assertion about \(K_Y\) or \(\Delta\) is needed.

## Obstruction on the finite Stein model

The failure to retain a Calabi–Yau finite source occurs for every genuinely nonfree movable nef linear system defining a generically finite map.

**Proposition.** Let \(L\) be a nef line bundle on a smooth projective variety \(X\) with \(K_X\sim0\). Let \(V\subset H^0(X,L)\) have no fixed divisor and define a generically finite rational map onto its image \(Y\). Let \(T\) be the normalization of \(Y\) in \(k(X)\). If \(V\) has a nonempty base locus, then the canonical divisor of \(T\) determined by \(\Omega_X\) is a nonzero effective Weil divisor. In particular, \(K_T\not\sim_{\mathbb Q}0\).

**Proof.** Principalize the base ideal and take the Stein factorization:

\[
p:W\longrightarrow X,
\qquad
h:W\longrightarrow T,
\qquad
\nu:T\longrightarrow Y,
\]

\[
p^*L=M+F,
\qquad
F\ge0,
\qquad
M=h^*A_T,
\tag{9}
\]

where \(F\) is \(p\)-exceptional, \(h\) is birational, \(\nu\) is finite, and \(A_T=\nu^*\mathcal O_Y(1)\) is ample Cartier. The canonical divisor defined by \(\Omega_X\) is

\[
K_T=h_*E_p\ge0.
\tag{10}
\]

Suppose that this divisor is zero. Since every \(p\)-exceptional prime occurs in \(E_p\) with positive coefficient, every such prime is \(h\)-exceptional. In particular, \(F\) is \(h\)-exceptional. For any curve \(C\) contracted by \(h\),

\[
F\cdot C=p^*L\cdot C\ge0.
\tag{11}
\]

Thus \(F\) is both effective and relatively nef and exceptional. The negativity lemma forces \(F=0\), which says that the original base ideal was the unit ideal. This contradicts the nonempty base locus.

Finally, a nonzero effective Weil divisor on a normal projective variety cannot be \(\mathbb Q\)-linearly equivalent to zero: a positive principal multiple would be the divisor of a rational function without poles, hence of a constant. This proves the proposition without assuming that \(K_T\) is separately \(\mathbb Q\)-Cartier. \(\square\)

The normalization in a fixed function-field extension is unique. Therefore no other normal finite source over the same \(Y\), inducing this extension, can replace \(T\) by a \(K\)-trivial variety. Contracting the exceptional canonical divisor on a resolution can recover a minimal model birational to \(X\), but cannot simultaneously retain this finite map to \(Y\).

## Primitive complete-system example

This obstruction occurs for a numerically primitive ample class, rather than only for a selected subsystem of a high multiple. Let \(\zeta\) be a primitive fifth root of unity, and let the projective transformations

\[
S(x_i)=\zeta^i x_i,
\qquad
T(x_i)=x_{i-1}
\quad(i\in\mathbb Z/5\mathbb Z)
\tag{12}
\]

generate \(G\simeq(\mathbb Z/5\mathbb Z)^2\) on \(\mathbb P^4\). Their linear lifts generate the order-125 Heisenberg group. The center acts trivially on \(\mathcal O_{\mathbb P^4}(5)\), so its linearization factors through \(G\).

[Candelas–Mishra, *Highly Symmetric Quintic Quotients*, §2, equations (2.1)–(2.2)](https://arxiv.org/pdf/1709.01081#page=4) give the six-dimensional space of invariant quintic forms and the associated family of free smooth quotients. Smoothness and freeness are nonempty open conditions: the Fermat quintic is a witness. Indeed, a nonidentity element with no shift has only coordinate eigenpoints; an element with a nonzero shift has eigenvectors with all fifth powers equal. Neither type of fixed point lies on \(\sum_i x_i^5=0\).

Choose a general invariant smooth quintic \(Q\subset\mathbb P^4\), and put \(X=Q/G\). The action preserves its residue three-form because the linear lifts have determinant one and preserve the defining equation. Hence \(X\) is smooth with \(K_X\sim0\); its \(H^1(\mathcal O)\) and \(H^2(\mathcal O)\) vanish by finite étale pullback. Lefschetz and étale pullback give \(\rho(X)=1\).

Let \(H\) be the descent of \(\mathcal O_Q(5)\). Then

\[
H^3=\frac{5^3\cdot5}{25}=25,
\qquad
c_2(X)H=\frac{5\cdot50}{25}=10,
\qquad
h^0(X,H)=5.
\tag{13}
\]

The last equality follows either from Riemann–Roch or by quotienting the six invariant forms by the equation of \(Q\). The class \(H\) is numerically primitive: if \(H\equiv mH_0\) for an integral class and \(m\ge2\), then \(m^3\) would divide 25.

[Bogomolov–Halle–Pazuki–Tanimoto, *Abelian Calabi–Yau threefolds: Néron models and rational points*, §6, pp. 10–11](https://arxiv.org/pdf/1610.02541#page=10) identify the common base locus of these six forms as the orbit of the line

\[
\ell=\{x_0=x_1+x_4=x_2+x_3=0\},
\tag{14}
\]

consisting of 25 lines, and state that their rational map

\[
\xi:\mathbb P^4\dashrightarrow\Omega\subset\mathbb P^5
\tag{15}
\]

has degree 100, with \(\Omega\simeq\operatorname{Gr}(2,4)\) a smooth quadric fourfold. A general invariant quintic is the inverse image of a general hyperplane section of \(\Omega\). Restricting (15) to this inverse image retains degree 100. Factoring through the free degree-25 quotient gives the complete map

\[
\varphi_{|H|}:X\dashrightarrow Q^3\subset\mathbb P^4,
\qquad
\deg\varphi_{|H|}=4,
\tag{16}
\]

where \(Q^3\) is a smooth quadric threefold. The invariant base lines lie on every invariant quintic, so \(|H|\) has a nonempty base locus. They have codimension two on \(Q\), so there is no fixed divisor. The preceding proposition applies and proves that its finite Stein model has a nonzero effective canonical divisor.

This argument uses the stated rational-map degree and the set-theoretic base locus. It makes no claim that the base ideal is reduced or that one blowup resolves the map. The source discussion also considers special decomposable invariant forms defining nodal Horrocks–Mumford quintics; here \(Q\) is a general smooth invariant quintic, not that special subfamily.

The example has \(H^3=25>24\), so it lies immediately beyond the small-volume cutoff in the primitive base-locus theorem. It exhibits the exact remaining geometric phenomenon, but supplies no unbounded family.

## Fixed-source failure of an effective trace

For a second, numerically unbounded obstruction, fix a smooth double octic

\[
q:X\longrightarrow\mathbb P^3,
\qquad
t^2=F_8(x,y,z,w),
\tag{17}
\]

with \(F_8\) general, or take the Fermat octic. This \(X\) is strict Calabi–Yau, and \(H=q^*\mathcal O(1)\) satisfies \(H^3=2\). On the affine chart \(w=1\), consider the polynomial automorphism

\[
\psi_N(x,y,z)=(x,y,z+x^N),
\qquad N\ge2.
\tag{18}
\]

Its extension to \(\mathbb P^3\) is

\[
[x:y:z:w]\longmapsto
[xw^{N-1}:yw^{N-1}:zw^{N-1}+x^N:w^N].
\tag{19}
\]

Thus \(f_N=\psi_N\circ q\) is a degree-two rational map from the same \(X\) to the same \(\mathbb P^3\). Its four defining sections form a movable subsystem of \(|NH|\), whose underlying divisor has volume \(2N^3\).

Let \(B_N\) be the projective closure of

\[
F_8(x,y,z-x^N,1)=0,
\]

and let \(H_\infty=\{w=0\}\) in the target. For the stated choices of \(F_8\), \(B_N\) is irreducible of degree \(8N\) and does not contain \(H_\infty\). Since the Jacobian of (18) is one, the norm computation with \(\eta=dx\wedge dy\wedge dz\) and \(\Omega_X=q^*\eta/t\) gives

\[
\Delta_N=\frac12B_N-4(N-1)H_\infty,
\qquad
K_{\mathbb P^3}+\Delta_N\sim_{\mathbb Q}0.
\tag{20}
\]

In fact \(\operatorname{Norm}(t)=-F_8(x,y,z-x^N,1)\), whose divisor is \(B_N-8NH_\infty\). Formula (20) follows at once from (8) and \(K_{\mathbb P^3}=\operatorname{div}(\eta)=-4H_\infty\).

Although all \((\mathbb P^3,\Delta_N)\) are sub-\(\frac12\)-lc by (4), their negative coefficients tend to \(-\infty\), and

\[
\operatorname{vol}(\Delta_N^+)=(4N)^3\longrightarrow\infty.
\tag{21}
\]

Discarding the negative part does not preserve log Calabi–Yau structure:

\[
K_{\mathbb P^3}+\Delta_N^+
\sim_{\mathbb Q}4(N-1)H_\infty
\]

is ample. More strongly, no effective boundary \(B\ge\Delta_N^+\) and globally b-nef part \(\mathbf M\) can satisfy

\[
K_{\mathbb P^3}+B+\mathbf M_{\mathbb P^3}\equiv0.
\tag{22}
\]

Indeed, the trace of a globally nef divisor from a higher projective model is pseudoeffective, while the first two terms in (22) already have positive degree against \(H_\infty^2\). Thus the negative exceptional correction cannot be replaced by such a nef part while retaining all positive ramification coefficients.

One can also see the failure upstairs. If \(p_N:W_N\to X\) resolves \(f_N\), the pushed ramification divisor of the resolved morphism satisfies

\[
(p_N)_*R_{g_N}
=R_q+4(N-1)q^*H_\infty
\sim4NH,
\]

\[
\operatorname{vol}_X((p_N)_*R_{g_N})=128N^3.
\tag{23}
\]

The extra term records the Jacobian along a divisor contracted by the rational target change. It is not new intrinsic divisorial inertia of the original quadratic function-field extension: that extension is unchanged by the target birational automorphism.

This example tests a chosen rational presentation. It does not contradict boundedness of Calabi–Yau sources or of the minimum movable volume: the source is fixed and \(\beta(X)\le H^3=2\) throughout. In particular, replacing a supplied rational polarization by a minimum-volume primitive polarization is a substantive selection step.

## Remaining selection problem

For a complete primitive ample system \(|H|\) on a rank-one \(X\), put \(d=H^3\) and \(s=h^0(X,H)\). The [primitive base-locus theorem](general-primitive-base-locus.md#consequence-for-the-remaining-rational-map) proves

\[
d>24\quad\Longrightarrow\quad
\dim\varphi_{|H|}(X)=3,
\qquad
\deg\varphi_{|H|}\le15,
\tag{24}
\]

and \(d>126\) improves the degree bound to six. Freeness is unnecessary for these conclusions: on a resolution \(p^*H=M+F\), one has

\[
\delta\deg Y=M^3\le d\le6s,
\qquad
\deg Y\ge s-3.
\tag{25}
\]

They provide a bounded-degree rational map, but neither an effective averaged boundary nor a finite Calabi–Yau source. The primitive quotient example proves the latter obstruction inside this complete-system branch. The fixed-source Cremona example separately rules out a universal ramification-volume bound for arbitrary bounded-degree rational presentations.

Even boundedness of the target would require a further divisor-selection argument. If \(A\) is an ample divisor downstairs and \(D_X\) is its rational pullback, resolution gives

\[
g^*A=p^*D_X-F.
\tag{26}
\]

In the nef setup the immediate volume comparison is \(\delta A^3\le D_X^3\), which is a lower bound on the chosen source volume, in the wrong direction for bounding \(\beta(X)\). Formula (19) realizes an arbitrarily large gap with fixed target and fixed degree.

The existing finite-group theorem still handles a rational Galois presentation when its intrinsic ramification on the source is big; in rank one, birational selfmaps of a smooth Calabi–Yau are regular. The unresolved branch therefore requires control of the exceptional canonical correction or a different bounded-volume selection, especially for non-Galois primitive maps. The formulas above isolate that requirement without asserting that the signed-boundary obstruction itself produces an unbounded Calabi–Yau family.
