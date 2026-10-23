# Stratified orbifold selection and a symmetric Euler detector

Date: 2026-10-23. Status: extension of the orbifold selection argument to quotient targets with singular curves, and a second selection criterion using an ordinary symmetric-power Euler characteristic. The new deductions await independent mathematical review. General nonquotient targets, the remaining Euler-zero geometry and unrestricted deformation finiteness are unresolved.

## Result

Let \(Y\) be a normal projective Gorenstein threefold with quotient singularities and \(K_Y\simeq\mathcal O_Y\). Suppose it has a smooth strict projective Calabi–Yau crepant resolution \(f:X\to Y\). Let \(\mathcal Y\) be its smooth canonical orbifold, and write

\[
c_Y(D)=c_2(X)f^*D,
\qquad
\eta_Y=\int_{\mathcal Y}c_3(T_{\mathcal Y}).
\tag{1}
\]

Let \(\beta\ne0\) be nef of numerical dimension two with \(c_Y(\beta)=0\), and let \(W\) be its minimal rational linear envelope. Choose a general sufficiently ample Cartier divisor \(S\subset Y\), avoiding the finitely many exceptional points of the quotient stratification and transverse to its one-dimensional strata. Its orbifold pullback \(\mathcal S\) is smooth. Assume

\[
\beta|_S\text{ is ample}.
\tag{2}
\]

The surface \(S\) may have Du Val singularities; it need not avoid the singular curves of \(Y\).

**Theorem.** Rational nef Chern-zero classes span \(W\) if either of the following conditions holds:

* \(\eta_Y\ne0\).
* The cubic vanishes identically on \(W\), and for some integer \(m\ge1\),

\[
q_m(Y):=\chi(\mathcal Y,\operatorname{Sym}^mT_{\mathcal Y})\ne0.
\tag{3}
\]

Every selected class annihilates every \(\beta\)-null curve. Its pullback annihilates every \(f^*\beta\)-null curve, including all constraints retained from preceding null flops. If \(\beta^2W=0\), the selected nonzero rational class gives a fibration under the accepted semiampleness input, and that fibration transports through the entire preceding smooth null-flop history.

There is no isolated-singularity assumption in this theorem. The condition in its second alternative is an ordinary coherent Euler characteristic on the orbifold, not its weighted topological Euler number. In particular,

\[
q_1(Y)=\frac{e(Y)}2,
\tag{4}
\]

where \(e(Y)\) is the ordinary Euler characteristic of the coarse space. Thus \(e(Y)\ne0\) is a sufficient detector when \(W^3\equiv0\), even if \(\eta_Y=0\).

If the singular set is nonempty and consists only of quotient points, the theorem therefore needs no Euler hypothesis when \(W^3\equiv0\). In particular this applies to a tangent rational envelope of dimension two. It retains the ample-section hypothesis (2).

The first alternative extends [the isolated-quotient theorem](general-orbifold-euler-selection.md). The new mechanisms are that the Chern-zero condition kills every singular-curve degree, and that ordinary klt vanishing applies to the reflexive Weil sheaves descending from every symmetric degree.

The detector in (3) is governed by the finite stabilizer formula proved below. In particular, the presence of any local scalar element of order three guarantees a nonzero detector. If \(\eta_Y=0\) and \(N\ge2\) is the least common multiple of the local stabilizer exponents, it suffices to test the finite range \(1\le m\le3N-4\).

## Singular-curve annihilation

Let \(C_i\) be the irreducible singular curves, with transverse ADE rank \(r_i\) and finite surface group \(G_i\subset\mathrm{SL}_2\). The established [canonical Chern comparison](general-canonical-null-selection.md#the-singular-curve-correction) is

\[
c_Y=\widehat c_2(Y)+
\sum_i\left(r_i+1-\frac1{|G_i|}\right)[C_i].
\tag{5}
\]

Orbifold Chern nonnegativity and nefness of \(\beta\) make every term on the right nonnegative. Hence

\[
\widehat c_2(Y)\beta=0,
\qquad \beta C_i=0\quad\text{for every }i.
\tag{6}
\]

All the functionals are rational. Minimality of \(W\) therefore gives

\[
\widehat c_2(Y)|_W=0,
\qquad W\subseteq\bigcap_i C_i^\perp.
\tag{7}
\]

In particular, \(c_Y\) and \(\widehat c_2(Y)\) agree on \(W\). Every Cartier class used below has degree zero on every curve inertia sector, since that sector maps finitely onto one of the \(C_i\).

## Vanishing in every symmetric degree

Let \(E=T_{\mathcal Y}\) or \(\Omega^1_{\mathcal Y}\). Suppose Cartier classes satisfy

\[
L_j=t_j\beta+\delta_j,
\qquad t_j\to+\infty,
\qquad \delta_j\text{ in a fixed compact set}.
\tag{8}
\]

For any positive integers \(m_j=o(t_j)\), including a fixed integer \(m_j=m\), one has

\[
H^q(\mathcal Y,\operatorname{Sym}^{m_j}E\otimes L_j)=0
\quad(q\ge2,\ j\gg0).
\tag{9}
\]

Here is the extension of the preceding projective-bundle proof. Let \(\mathcal P=\mathbb P(E)\), and let \(V\) be its coarse space with projection \(\pi:V\to Y\). The stabilizer locus of \(\mathcal P\) lies over a subset of dimension at most one in the base; its dimension is at most three in the fivefold \(\mathcal P\). Thus it has no divisorial component. The coarse space is projective with quotient, hence klt, singularities.

The pushforward of \(\mathcal O_{\mathcal P}(1)\) is a rank-one reflexive sheaf \(\mathcal O_V(\tau)\) for an integral \(\mathbb Q\)-Cartier Weil divisor \(\tau\). One can see reflexivity on finite quotient charts by taking invariants of the equivariant line bundle. Off codimension two it is a line bundle, and the invariant sheaf is reflexive. A common multiple of the finite stabilizer orders makes its corresponding orbifold power descend to a Cartier line bundle. The same argument identifies the pushforward of \(\mathcal O_{\mathcal P}(m)\) with \(\mathcal O_V(m\tau)\), for every integer \(m\).

There is no ramification in codimension one. The canonical bundle formula therefore gives

\[
K_V\sim_{\mathbb Q}-3\tau.
\tag{10}
\]

Put \(H=[S]\). Choose positive integers \(a,b\), valid for both bundles, such that \(\tau+a\pi^*H\) is ample and every \(\delta_j+bH\) is ample. Set

\[
g_j=a(m_j+3)+b.
\tag{11}
\]

The integral \(\mathbb Q\)-Cartier Weil divisor \(m_j\tau+\pi^*(L_j+g_jH)\) has ample adjoint difference

\[
(m_j+3)(\tau+a\pi^*H)+\pi^*(L_j+bH).
\tag{12}
\]

Kawamata–Viehweg vanishing applies to precisely such Weil targets; see [Fujino, Theorem 1.2](https://www.math.kyoto-u.ac.jp/~fujino/memo-on-kv2.pdf). Exactness of coarse pushforward in characteristic zero and the orbifold projective-bundle formula yield

\[
H^q(\mathcal Y,\operatorname{Sym}^{m_j}E\otimes(L_j+g_jH))=0
\quad(q>0).
\tag{13}
\]

The same argument works on \(\mathbb P(E|_{\mathcal S})\). By the choice of \(S\), its stacky locus lies over finitely many points of the surface, so again there is no divisorial stabilizer. Its coarse space is a klt fourfold with canonical class

\[
-3\tau+\pi_S^*(H|_S).
\tag{14}
\]

Since \(m_j=o(t_j)\) and \(\beta|_S\) is ample, the classes \(L_j|_S-a(m_j+3)H|_S\) are ample for large \(j\). Applying the same Weil-divisor vanishing to every twist by \(kH|_S\), \(k\ge1\), gives

\[
H^q(\mathcal S,\operatorname{Sym}^{m_j}(E|_{\mathcal S})
\otimes(L_j|_S+kH|_S))=0
\quad(q>0).
\tag{15}
\]

The filtration on the thickened orbifold divisor \(g_j\mathcal S\) has these layers for \(1\le k\le g_j\). The restriction sequence and (13) prove (9). In contrast to the preceding Cartier-only implementation, no divisibility condition on \(m_j\) is needed.

Condition (2) holds if no family of \(\beta\)-null curves covers \(Y\) and no prime divisor has numerically trivial restriction of \(\beta\). The [Hilbert-incidence proof](general-irrational-euler-selection.md#when-a-general-ample-section-suffices) applies to the chosen normal surface as well: its big nef restriction is nonample only if it has an actual null curve; a dominating incidence family would have dimension at least two and force a fully null prime after normalization and resolution.

## The curve-sector bound

Put

\[
r_m=\binom{m+2}{2},
\qquad B_m=\frac{m(m+3)(2m+3)}{120}.
\tag{16}
\]

For every Cartier \(L\in W\), the untwisted Riemann–Roch term is

\[
\frac{L^3}{6}\pm B_m\eta_Y
\tag{17}
\]

after division by \(r_m\), with the signs for tangent and cotangent symmetric powers. The second-Chern term vanishes by (7).

All nontrivial inertia sectors have dimension zero or one. On a curve sector \(F\), split the eigenbundles formally into roots \(x_1,x_2,x_3\) with finite-order eigenvalues \(\lambda_1,\lambda_2,\lambda_3\). Through degree one, the equivariant Chern character is

\[
\sum_{a_1+a_2+a_3=m}
\lambda_1^{a_1}\lambda_2^{a_2}\lambda_3^{a_3}
\left(1+\sum_i a_ix_i\right).
\tag{18}
\]

The constant coefficient has absolute value at most \(r_m\), and each linear coefficient has absolute value at most \(mr_m\). The normal Euler denominator is invertible on the sector: its moving normal eigenvalues are not one. Its inverse and the Todd factor have fixed coefficients independent of \(m\) and \(L\).

Twisting by the coarse Cartier bundle contributes \(1+c_1(L|_F)\). Its degree is zero by (7), so its only possible contribution to the integral vanishes. The normalized contribution of \(F\) is therefore \(O(m+1)\), uniformly in \(L\in W\). Point sectors contribute \(O(1)\) by the trace bound from the preceding note. There are finitely many sectors. Orbifold Riemann–Roch thus gives

\[
\frac{\chi(\mathcal Y,\operatorname{Sym}^mE\otimes L)}{r_m}
=\frac{L^3}{6}\pm B_m\eta_Y+O(m+1).
\tag{19}
\]

The implied constant depends only on \(Y\). More precisely, the complete twisted-sector correction is independent of \(L\in W\). The inertia formula used here is [Toën, §4 and Corollary 4.13](https://arxiv.org/pdf/math/9803076#page=37); see also [Edidin, Theorem 4.19](https://arxiv.org/pdf/1205.4742#page=22). The estimate uses the actual degree-zero constraint on each singular curve and does not discard its inertia sector.

In fact independence of that correction gives the exact identities

\[
\begin{aligned}
\chi(\mathcal Y,\operatorname{Sym}^mT_{\mathcal Y}\otimes L)
 &=r_m\frac{L^3}{6}+q_m(Y),\\
\chi(\mathcal Y,\operatorname{Sym}^m\Omega^1_{\mathcal Y}\otimes L)
 &=r_m\frac{L^3}{6}-q_m(Y).
\end{aligned}
\tag{19a}
\]

The finite stabilizer calculation below strengthens the normalized error in (19) to \(O(1)\). The weaker estimate already suffices for the first selection argument.

## Selection from nonzero orbifold Euler number

Let \(V_0\subset W\) be the rational span of its rational pseudoeffective classes. If it is proper, then \(\beta\notin V_0\). Bounded-error Cartier lattice rounding gives (8) with \(L_j\in W\setminus V_0\) for large \(j\). These classes are not pseudoeffective.

The [exceptional-pole section argument](general-orbifold-euler-selection.md#a-tensor-section-forces-pseudoeffectivity-downstairs) applies unchanged: a nonzero orbifold tensor section can be pulled to \(X\), cleared of poles by exceptional divisors, and tested by the pseudoeffective quotient determinant there. Pushing back to \(Y\) would make \(L_j\) pseudoeffective. Thus degree zero vanishes for both bundles.

Take \(m_j=\lfloor t_j^{3/4}\rfloor\). Equation (9) kills cohomology of degree at least two, so both Euler characteristics are nonpositive. Equation (19) implies

\[
\frac{L_j^3}{6}+B_{m_j}|\eta_Y|\le O(m_j+1).
\tag{20}
\]

But \(L_j^3=O(t_j^2)\), while the positive middle term has order \(t_j^{9/4}\). This is impossible if \(\eta_Y\ne0\). Hence rational pseudoeffective classes span all of \(W\).

Pullback to \(X\) and the existing integral small-fixed-part lemma make that span a span of rational nef classes. Minimality of the rational envelope makes them annihilate every null curve. The [selection and transport argument](general-orbifold-euler-selection.md#smooth-selection-and-retained-null-constraint) then proves all the stated endpoint conclusions.

## Selection from a fixed symmetric Euler characteristic

Suppose now that \(W^3\equiv0\). For any Cartier \(L\in W\), the untwisted Riemann–Roch contribution is unchanged by twisting: both \(L^3\) and \(\widehat c_2(Y)L\) vanish. Every twisted contribution is also unchanged, by the curve-degree calculation above. Therefore, for each fixed \(m\),

\[
\chi(\mathcal Y,\operatorname{Sym}^mT_{\mathcal Y}\otimes L)=q_m(Y).
\tag{21}
\]

Since \(K_{\mathcal Y}\simeq\mathcal O_{\mathcal Y}\), Serre duality gives

\[
\chi(\mathcal Y,\operatorname{Sym}^m\Omega^1_{\mathcal Y}\otimes L)
=-q_m(Y).
\tag{22}
\]

If \(V_0\) were proper, use the same nonpseudoeffective lattice approximants and keep this \(m\) fixed. The section obstruction and (9) make both (21) and (22) nonpositive. Thus \(q_m(Y)=0\), a contradiction. This proves the second alternative of the theorem.

To obtain (4), the de Rham Euler characteristic of the smooth orbifold equals the ordinary Euler characteristic of its coarse space: locally this is the finite-group invariant de Rham resolution, and taking invariants is exact. Equivalently this is the coarse-space Euler characteristic in [Toën, Corollary 4.14](https://arxiv.org/pdf/math/9803076#page=37). Triviality of the canonical bundle gives \(T_{\mathcal Y}\simeq\Omega^2_{\mathcal Y}\), while Serre duality gives \(\chi(\Omega^1)=-\chi(\Omega^2)\) and \(\chi(\mathcal O)=\chi(\Omega^3)=0\). Hence

\[
e(Y)=\sum_{p=0}^3(-1)^p\chi(\Omega^p_{\mathcal Y})
=2\chi(T_{\mathcal Y}).
\tag{23}
\]

For isolated quotient points, weighted Gauss–Bonnet says

\[
e(Y)-\eta_Y=
\sum_{p\in\operatorname{Sing}Y}\left(1-\frac1{|G_p|}\right).
\tag{24}
\]

If the singular set is nonempty and \(\eta_Y=0\), the right side is strictly positive, so \(q_1(Y)\ne0\). Together with the first alternative this proves the Euler-free isolated-point corollary when \(W^3\equiv0\). The [binary cubic argument](general-tangent-cubic-selection.md#rank-two-boundary) supplies \(W^3\equiv0\) for a tangent envelope of dimension two.

## The finite stabilizer index

Stratify the coarse space into finitely many smooth locally closed strata \(S\) on which the full stabilizer \(H_S\) and its three-dimensional tangent representation \(V_S\) have constant type. Write \(e(S)\) for the compactly supported Euler characteristic of the stratum. Define its Molien series by

\[
M_S(z)=\sum_{k\ge0}
\dim\bigl(\operatorname{Sym}^k(V_S\oplus V_S^*)^{H_S}\bigr)z^k
=\frac1{|H_S|}\sum_{h\in H_S}
\frac1{\det(1-zh\mid V_S\oplus V_S^*)}.
\tag{25}
\]

The last equality follows by averaging the finite-group character of each symmetric power. Then the exact generating function of the symmetric Euler detector is

\[
\boxed{
\sum_{m\ge0}q_m(Y)z^m
=\frac{z(1+z)}2\sum_S e(S)M_S(z).
}
\tag{26}
\]

To prove it, put \(T=T_{\mathcal Y}\), \(\Omega=T^*\), and \(E=T\oplus\Omega\). The trivial determinant and rank three give the representation-ring identity

\[
\operatorname{Sym}^mT-\operatorname{Sym}^m\Omega
=(T-\Omega)Q_m,
\qquad
Q_m=\operatorname{Sym}^{m-1}E+
\operatorname{Sym}^{m-2}E,
\tag{27}
\]

where negative symmetric degrees are zero. For example, subtract the two generating functions with denominators \(1-Tz+\Omega z^2-z^3\) and \(1-\Omega z+Tz^2-z^3\); their numerator difference is \((T-\Omega)z(1+z)\).

Moreover \(T-\Omega=\lambda_{-1}\Omega\). In orbifold Riemann–Roch for \((\lambda_{-1}\Omega)Q_m\), the moving-normal factor cancels the inertia denominator. The remaining tangent factor times the Todd class is the top Chern class of the fixed sector. Only the degree-zero equivariant character of \(Q_m\) can contribute; no flatness of that bundle is assumed. Stratified orbifold Gauss–Bonnet and character averaging therefore give

\[
2q_m(Y)
=\sum_S\frac{e(S)}{|H_S|}
\sum_{h\in H_S}\operatorname{Tr}(h\mid Q_m(V_S))
=\sum_S e(S)\dim Q_m(V_S)^{H_S}.
\tag{28}
\]

Serre duality supplies the factor two on the left. Summing (28) proves (26). Thus the detector depends on the actual stabilizer strata and tangent representations; it does not require individual normal-bundle degrees along singular curves.

There are two immediate refinements. Let \(S_1\) be the union of the one-dimensional full-stabilizer strata, whose invariant tangent space has dimension one, and let \(S_0\) be the finite union with invariant tangent space zero. The smooth stratum has invariant dimension three. The first two coefficients of (26) are

\[
q_1(Y)=\frac{e(Y)}2,
\qquad
q_2(Y)=\frac{7e(Y)}2-2e(S_1)-3\#S_0.
\tag{29}
\]

Thus the second symmetric power can detect a target on which both ordinary and orbifold Euler numbers vanish. For example, if \(e(Y)=0\) and \(\#S_0\) is odd, then \(q_2(Y)\ne0\). This is a criterion on an actual quotient target, not an assertion that arbitrary numerical strata can be realized by one.

Next, the identity elements in (25) contribute exactly

\[
\eta_Y\frac{z(1+z)}{2(1-z)^6},
\tag{30}
\]

because \(\eta_Y=\sum_S e(S)/|H_S|\). Its coefficient is \(r_mB_m\eta_Y\). For any nonidentity \(h\in\mathrm{SL}_3\), the remaining rational summand, including the numerator \(z(1+z)\), has poles of order at most three. Indeed, an eigenvalue can occur four times in \(V\oplus V^*\) only for an involution with eigenvalues \((1,-1,-1)\); its order-four pole at \(-1\) is reduced by the factor \(1+z\). All other multiplicities are at most three. Consequently

\[
q_m(Y)=r_mB_m\eta_Y+O(m^2),
\qquad
\frac{q_m(Y)}{r_m}=B_m\eta_Y+O(1).
\tag{31}
\]

If \(\eta_Y=0\), let \(N\ge2\) be the least common multiple of the finite stabilizer exponents. All remaining poles are \(N\)-th roots of unity and have order at most three. Hence \((1-z^N)^3\sum_m q_mz^m\) is a polynomial. Each summand of (26) is \(O(z^{-4})\) at infinity, so its degree is at most \(3N-4\). It follows that

\[
\bigl(q_m(Y)=0\text{ for }1\le m\le3N-4\bigr)
\quad\Longleftrightarrow\quad
q_m(Y)=0\text{ for every }m.
\tag{32}
\]

Finally, suppose some local stabilizer contains a nonidentity scalar \(h=\zeta I\), where \(\zeta^3=1\). Such an element can occur only over a zero-dimensional stratum. Its term has a pole of order three at each primitive cube root. A non-scalar element cannot give a pole of that order at those roots: that would require all three eigenvalues of \(V\) to lie in \(\{\zeta,\zeta^{-1}\}\), and determinant one then makes the element scalar. The scalar terms all have the same denominator and positive coefficients \(1/|H_S|\), since their strata are points. They cannot cancel. The numerator in (26) is nonzero at the primitive cube roots. Thus the series is nonzero, and some fixed symmetric Euler detector exists, even when \(\eta_Y=e(Y)=0\).

## Remaining boundary

The subsequent [representation-index theorem](general-representation-orbifold-selection.md) extends fixed-degree selection to every algebraic tangent representation. Four actual bundle indices detect any local stabilizer element with no eigenvalue one, by a sum of nonnegative squared determinants. A finite list of symmetric indices together with one rank-fifteen Schur index tests vanishing of every representation index. An actual even-sign quotient of three elliptic curves shows that total vanishing can coexist with point strata; their local representations are then orthogonal. This refines the undetected branch below without supplying its missing global geometry.

The nonzero-orbifold-Euler result now permits all quotient strata in dimension three, and the fixed symmetric Euler detector covers an additional branch where the cubic vanishes on the rational envelope. Neither criterion supplies the ample-section hypothesis in every case.

The uncovered Euler-zero branch has either a nonzero restricted cubic on \(W\), or vanishing of every symmetric Euler detector. Formula (32) makes the latter a finite condition on the actual stabilizer data, but does not show that it forces a product cover or a rational nef class. Singular-curve contributions cannot be replaced by the smooth resolution's Euler number. A nonquotient canonical point has no smooth canonical orbifold chart, so the projective-bundle and inertia arguments here do not apply to it. Finally, all statements begin with a nef class: the unique irrational movable ray obtained by the preceding radical reduction still requires an attainment theorem before these selectors can be used.
