# Orbifold Euler selection on an isolated quotient target

Date: 2026-10-23. Status: new conditional selection theorem with a complete proposed argument, pending independent mathematical review. The isolated-quotient, nonzero-orbifold-Euler, and ample-section hypotheses are retained. Unrestricted deformation finiteness remains unresolved.

## Result

Let \(Y\) be a normal projective Gorenstein threefold with \(K_Y\simeq\mathcal O_Y\), having only isolated quotient singularities. Suppose there is a smooth strict projective Calabi–Yau crepant resolution

\[
f:X\longrightarrow Y.
\tag{1}
\]

Let \(\mathcal Y\) be the smooth canonical orbifold of \(Y\). Write

\[
\eta_Y=\int_{\mathcal Y}c_3(T_{\mathcal Y}),
\qquad
c_Y(D)=c_2(X)f^*D.
\tag{2}
\]

The second functional is the intrinsic Cartier Riemann–Roch functional. Since the singular set is finite, the [singular-curve correction](general-canonical-null-selection.md#the-singular-curve-correction) is absent, and

\[
c_Y(D)=\widehat c_2(Y)D
=\int_{\mathcal Y}c_2(T_{\mathcal Y})D.
\tag{3}
\]

Let \(\beta\ne0\) be nef with \(\nu(\beta)=2\), \(c_Y(\beta)=0\), and let \(W\) be its minimal rational linear envelope in \(N^1(Y)_{\mathbb R}\). Assume

\[
\eta_Y\ne0,
\qquad
\beta|_S\text{ is ample for some smooth ample Cartier divisor }
S\subset Y\setminus\operatorname{Sing}Y.
\tag{4}
\]

**Theorem.** The space \(W\) is spanned by rational nef Chern-zero classes. Each of these classes annihilates every \(\beta\)-null curve. Their pullbacks to \(X\) annihilate every \(f^*\beta\)-null curve.

If additionally \(\beta^2W=0\), the cubic vanishes identically on \(W\), and a nonzero rational class selected by the theorem gives a fibration under the accepted semiampleness input. This fibration can be transported through every preceding smooth \(f^*\beta\)-null flop, preserving all the original null-curve constraints.

There is no restriction on \(\dim W\), no assumed finite global smooth cover of \(Y\), and no assumption that crepant pullback preserves movability. The pullback used below needs only pseudoeffectivity. Without \(\beta^2W=0\), the conclusion still gives a rational nef Chern-zero endpoint, which may be big.

The argument extends [smooth symmetric-power selection](general-symmetric-euler-selection.md). It also removes the tangency assumption from the pseudoeffective-span step: the exponent \(3/4\) below controls a general quadratic approximation error.

The ample-section hypothesis in (4) holds if no family of \(\beta\)-null curves covers \(Y\) and no prime divisor \(F\subset Y\) has \(\beta|_F\equiv0\). Indeed, choose a very general hyperplane avoiding the finite singular set. If its big nef restriction were not ample, it would contain a null curve. Countability of Hilbert components and the fact that containment of a curve imposes at least two hyperplane conditions would produce a family of dimension at least two covering a prime \(F\). On a resolution of the normalization of \(F\), a nonzero nef class has either finitely many null curves when it is big, or at most a one-dimensional moving null-curve family when it has square zero. Thus its restriction would have to vanish. This is the [ample-section incidence proof](general-irrational-euler-selection.md#when-a-general-ample-section-suffices), which is unchanged for a normal threefold once the chosen hyperplane avoids its finite singular set.

## A tensor section forces pseudoeffectivity downstairs

For \(E=T_{\mathcal Y}\) or \(E=\Omega^1_{\mathcal Y}\), suppose that a Cartier line bundle \(L\) on \(Y\) satisfies

\[
H^0(\mathcal Y,\operatorname{Sym}^mE\otimes L)\ne0,
\qquad m\ge1.
\tag{5}
\]

Restrict a nonzero section to \(Y_{\rm reg}\), and pull it back to the corresponding open subset of \(X\). It is a rational tensor on \(X\). All its divisorial poles are exceptional over \(Y\), so some effective exceptional divisor \(D_m\) clears them. No uniform bound on \(D_m\) is required. Saturation gives a line subsheaf

\[
\mathcal O_X(-f^*L-D_m+B)
\lhook\joinrel\longrightarrow\operatorname{Sym}^mE_X,
\qquad B\ge0,
\tag{6}
\]

where \(E_X=T_X\) or \(\Omega_X^1\). Its torsion-free quotient has determinant class \(f^*L+D_m-B\). A trivialization of \(K_X\) identifies \(T_X\simeq\Omega_X^2\), so in both cases that quotient is a quotient of a cotangent tensor power. Its determinant is pseudoeffective by [Campana–Păun, Theorem 1.3](https://arxiv.org/pdf/1508.02456#page=3).

Quotient singularities make \(Y\) \(\mathbb Q\)-factorial, so numerical pushforward of divisors is defined. It preserves pseudoeffectivity. Pushing (6)'s determinant down kills \(D_m\) and gives the pseudoeffective class \(L-f_*B\). Adding the effective class \(f_*B\) proves that \(L\) is pseudoeffective.

Consequently, a nonpseudoeffective Cartier class has no sections in (5), for either choice of \(E\). This argument does not assert holomorphic extension of all symmetric differentials across the resolution.

## Uniform vanishing through the coarse projective bundle

Put \(H=[S]\). Consider Cartier classes

\[
L_j=t_j\beta+\delta_j,
\qquad t_j\longrightarrow+\infty,
\qquad \delta_j\in K,
\tag{7}
\]

where \(K\) is a fixed compact subset of \(N^1(Y)_{\mathbb R}\). There is a positive integer \(N\), depending only on the finite local stabilizers, such that the following holds for integers \(m_j\in N\mathbb Z_{>0}\) with \(m_j=o(t_j)\):

\[
H^q(\mathcal Y,\operatorname{Sym}^{m_j}E\otimes L_j)=0
\quad(q\ge2,\ j\gg0).
\tag{8}
\]

Here and below coarse line bundles are also denoted by their pullbacks to the orbifold.

To prove this, let \(\mathcal P=\mathbb P(E)\) use the quotient convention, and let \(V\) be its coarse space, with projection \(\pi:V\to Y\). The orbifold projective-bundle direct-image formula gives \(\operatorname{Sym}^mE\) and no higher direct images for \(m\ge0\).

Choose \(N\) divisible by every stabilizer order. Then \(\mathcal O_{\mathcal P}(N)\) descends to a relatively ample Cartier line bundle on \(V\); denote its class divided by \(N\) by \(\tau\). In particular \(V\) is projective. It has quotient, hence klt, singularities. The stacky locus lies over the finitely many singular points of \(Y\) and has dimension at most two in the fivefold \(V\). There are no divisorial stabilizers. Since \(\det E\) and \(K_{\mathcal Y}\) are trivial, the projective-bundle formula therefore descends to

\[
K_V\sim_{\mathbb Q}-3\tau.
\tag{9}
\]

Choose a positive integer \(a\), valid for both bundles, such that \(\tau+a\pi^*H\) is ample. Choose a positive integer \(b\) with \(\delta+bH\) ample for every \(\delta\in K\). Put

\[
g_j=a(m_j+3)+b.
\tag{10}
\]

The Cartier target \(m_j\tau+\pi^*(L_j+g_jH)\) has ample adjoint difference

\[
(m_j+3)(\tau+a\pi^*H)+\pi^*(L_j+bH).
\tag{11}
\]

Kawamata–Viehweg vanishing on the klt projective variety \(V\) applies; the precise version for a Cartier target is included in [Fujino, Theorem 1.2](https://www.math.kyoto-u.ac.jp/~fujino/memo-on-kv2.pdf). Coarse pushforward for a tame orbifold is exact, and the descended target pulls back to the required line bundle on \(\mathcal P\). Hence

\[
H^q(\mathcal Y,\operatorname{Sym}^{m_j}E\otimes(L_j+g_jH))=0
\quad(q>0).
\tag{12}
\]

The divisor \(S\) avoids the stacky locus. On the ordinary smooth projective bundle \(\mathbb P(E|_S)\), adjunction gives

\[
K_{\mathbb P(E|_S)}=-3\tau+\pi_S^*(H|_S).
\tag{13}
\]

The classes \(L_j|_S-a(m_j+3)H|_S\) are ample for large \(j\), because \(\beta|_S\) is ample and \(m_j=o(t_j)\). For every \(k\ge1\), the adjoint difference for \(m_j\tau+\pi_S^*(L_j|_S+kH|_S)\) is consequently ample. Kodaira vanishing gives

\[
H^q(S,\operatorname{Sym}^{m_j}(E|_S)\otimes(L_j|_S+kH|_S))=0
\quad(q>0,\ k\ge1).
\tag{14}
\]

The restriction of the bundle in (12) to \(g_jS\) has a filtration by (14)'s bundles, for \(1\le k\le g_j\). Its positive-degree cohomology vanishes. The exact sequence for restriction to \(g_jS\), together with (12), proves (8).

The use of the coarse fivefold supplies ordinary klt vanishing; it requires neither an unproved orbifold Kodaira assertion nor a finite global smooth cover.

## The bounded local Riemann–Roch correction

The previously calculated symmetric-power coefficients are

\[
r_m=\binom{m+2}{2},
\qquad A_m=\frac{m(m+3)}{12},
\qquad B_m=\frac{m(m+3)(2m+3)}{120}.
\tag{15}
\]

On the untwisted sector of \(\mathcal Y\), the normalized Chern characters are

\[
\frac{\operatorname{ch}(\operatorname{Sym}^mT_{\mathcal Y})}{r_m}
=1-A_mc_2+B_mc_3,
\qquad
\frac{\operatorname{ch}(\operatorname{Sym}^m\Omega^1_{\mathcal Y})}{r_m}
=1-A_mc_2-B_mc_3.
\tag{16}
\]

For \(c_Y(L)=0\), their untwisted Riemann–Roch contributions are \(L^3/6\pm B_m\eta_Y\).

All remaining inertia sectors are supported at points. More explicitly, at a singular point \(p\), use its local group \(G_p\subset\mathrm{SL}_3(\mathbb C)\), with no nonidentity element fixing a nonzero tangent vector. This follows from the isolated singularity and the absence of pseudoreflections. Its contribution has the local form

\[
\frac1{|G_p|}\sum_{1\ne g\in G_p}
\frac{\operatorname{Tr}(g\mid\operatorname{Sym}^mE_p)}
{\det(1-g\mid T_p^*)}.
\tag{17}
\]

This is the point-sector form of orbifold Riemann–Roch; see [Toën, §4](https://arxiv.org/pdf/math/9803076), and [Edidin, Theorem 4.19](https://arxiv.org/pdf/1205.4742#page=22) for the inertia formula. The coarse Cartier bundle \(L\) has trivial local stabilizer action and introduces no extra character.

Each denominator in (17) is fixed and nonzero. A finite-group representation is unitary after averaging a Hermitian metric, so its trace has absolute value at most its dimension \(r_m\). There are finitely many terms. It follows that

\[
\begin{aligned}
\frac{\chi(\mathcal Y,\operatorname{Sym}^mT_{\mathcal Y}\otimes L)}{r_m}
&=\frac{L^3}{6}+B_m\eta_Y+\epsilon_m^+,\\
\frac{\chi(\mathcal Y,\operatorname{Sym}^m\Omega^1_{\mathcal Y}\otimes L)}{r_m}
&=\frac{L^3}{6}-B_m\eta_Y+\epsilon_m^-,
\end{aligned}
\qquad |\epsilon_m^\pm|\le C_Y.
\tag{18}
\]

The bound is independent of \(m\) and \(L\). It is sufficient to bound the characters; no periodic character calculation is needed. The invariant \(\eta_Y\) in this formula is the orbifold third Chern number, not the Euler characteristic of the resolution.

## Full rational pseudoeffective span

Let \(V_0\) be the rational span of the rational pseudoeffective classes in \(W\). Suppose \(V_0\ne W\). Minimality of \(W\) gives \(\beta\notin V_0\). Choose Cartier lattice approximations (7) by bounded-error rounding in \(W\). They lie outside \(V_0\) for all large \(j\), and therefore are not pseudoeffective. The rational functional \(c_Y\) vanishes on \(W\), so \(c_Y(L_j)=0\).

Take

\[
m_j=N\left\lfloor\frac{t_j^{3/4}}N\right\rfloor.
\tag{19}
\]

Then \(m_j=o(t_j)\). The section criterion excludes degree-zero cohomology for both bundles, and (8) excludes degrees at least two. Both Euler characteristics in (18) are nonpositive. Choosing the sign of \(\eta_Y\) gives

\[
\frac{L_j^3}{6}+B_{m_j}|\eta_Y|\le C_Y.
\tag{20}
\]

But \(\beta^3=0\) and boundedness of \(\delta_j\) imply

\[
L_j^3=3t_j^2\beta^2\delta_j
+3t_j\beta\delta_j^2+\delta_j^3=O(t_j^2),
\tag{21}
\]

whereas \(B_{m_j}|\eta_Y|\) has positive order \(t_j^{9/4}\). This contradicts (20). Thus rational pseudoeffective classes span all of \(W\).

## Smooth selection and retained null constraint

Pullback is a rational injection \(f^*:N^1(Y)\to N^1(X)\), takes pseudoeffective classes to pseudoeffective classes, and identifies \(W\) with the minimal rational envelope \(W_X\) of \(\alpha=f^*\beta\). By (3), \(c_2(X)\) vanishes on \(W_X\).

The [small-fixed-part selection argument](general-symmetric-euler-selection.md#from-full-span-to-a-rational-nef-cone) now applies on the smooth threefold \(X\). Briefly, finitely many rational pseudoeffective generators, together with \(\alpha\), supply a relatively open pseudoeffective set in \(W_X\). Torus-density approximation produces integral pseudoeffective Chern-zero classes whose negative parts tend to zero on one finite support. The [integral small-fixed-part lemma](general-rank-two-null-selection.md#small-fixed-part-for-a-pseudoeffective-integral-class) makes them nef, and minimality makes their span all of \(W_X\). Since they belong to \(f^*W\), their corresponding classes on \(Y\) are nef as well. This proves the theorem's span assertion.

For any actual curve \(C\subset X\) with \(\alpha C=0\), the rational linear functional \(D\mapsto DC\) vanishes on \(\alpha\), hence on its entire minimal rational envelope \(W_X\). Every selected class therefore annihilates \(C\). The identical argument on \(Y\) proves the downstairs assertion, even for an infinite collection of null curves.

If \(\beta^2W=0\), the nonzero functional \(\alpha^2\) is nonnegative on the pseudoeffective cone and vanishes on \(W_X\). Consequently \(W_X\) contains no big class. Its rational nef spanning classes all have cube zero; their finite positive cone has relative interior in \(W_X\), so the restricted cubic vanishes identically. Accepted semiampleness gives a nonconstant fibration from any nonzero selected class. A multiple descends to \(Y\): it is numerically a pullback of a rational Cartier class, and numerical triviality on strict \(X\) is torsion, since \(\operatorname{Pic}^0(X)=0\).

Finally, the selected semiample class annihilates every \(\alpha\)-null curve, so its morphism factors through any \(\alpha\)-null small contraction. Its transform is semiample on the other side. The [all-null-curve transport argument](general-product-cover-selection.md#transport-through-a-null-flop) preserves this property, the Chern degree, and numerical dimension inductively through the entire earlier smooth null-flop history.

## Automatic nonvanishing with one quotient point

The orbifold Euler hypothesis has a useful arithmetic criterion. Orbifold Gauss–Bonnet, in [Toën, Corollary 4.16](https://arxiv.org/pdf/math/9803076#page=38), gives

\[
\eta_Y=e(Y_{\rm reg})+
\sum_{p\in\operatorname{Sing}Y}\frac1{|G_p|}.
\tag{22}
\]

Additivity of the ordinary Euler characteristic for the resolution gives equivalently

\[
\eta_Y=e(X)-\sum_p e(f^{-1}(p))
+\sum_p\frac1{|G_p|}.
\tag{23}
\]

Thus \(\sum_p1/|G_p|\notin\mathbb Z\) implies \(\eta_Y\ne0\). In particular, if \(Y\) has exactly one singular point and it is a nontrivial isolated quotient, the nonzero-Euler hypothesis is automatic, regardless of \(c_3(X)\).

For a contraction of \(r\) disjoint exceptional planes with no other singularity, each point has scalar type \(\frac13(1,1,1)\), and

\[
\eta_Y=c_3(X)-\frac{8r}{3}.
\tag{24}
\]

Hence \(3\nmid r\) is a sufficient condition. A single-plane target simultaneously has this automatic orbifold nonvanishing and the [new movable Chern nonnegativity theorem](general-canonical-compensation-selection.md#positivity-on-the-canonical-movable-cone). Under the ample-section and tangency assumptions of the present theorem, its constrained rational fibration selector therefore needs no separate Euler condition on the smooth source. Neither this observation nor (24) supplies the ample-section hypothesis in the presence of a covering null family or a fully null prime.

## Remaining boundary

The subsequent [stratified selection theorem](general-stratified-orbifold-selection.md) removes the isolated-singularity restriction. It annihilates every singular-curve degree, proves vanishing in every symmetric degree, and adds a finite symmetric-Euler detector when the rational-envelope cubic vanishes. In particular, nonempty isolated quotient targets in that cubic-zero branch no longer require an Euler hypothesis. The limitations below describe the scope of the present argument before that extension.

The theorem covers isolated quotient targets with nonzero \(\eta_Y\) and an ample surface restriction. It does not establish those hypotheses for every canonical target. In particular, \(c_3(X)\ne0\) does not imply \(\eta_Y\ne0\), and singular curves introduce positive-dimensional inertia contributions that the point estimate (17) does not control.

The separate [product-cover theorem](general-product-cover-selection.md) handles targets with the required abelian or K3–elliptic cover, including cases where \(\eta_Y=0\). A general cover theorem in the remaining Euler-zero situation, an extension to nonquotient singularities, and actual nef attainment after an infinite sequence of chambers remain open. The present result supplies a constrained rational endpoint in the stated branch; it does not close those alternatives or the deformation-finiteness problem.
