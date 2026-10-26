# The closed Chern-null cone of a conic quotient

Date: 2026-10-27. Status: an explicit Chern lower bound on the entire closed movable cone of an \(A_1/V_4\) quotient target, and equality-to-nef for real classes with nonnegative singular-curve degrees. The argument permits arbitrary base genus and self-incidence. It uses ambient rational movable approximation, not approximation inside a constrained face. The deductions await independent mathematical review. Existence of a nonzero rational point in an arbitrary irrational null face and unrestricted deformation finiteness remain unresolved.

## Result

Let \(Y\) be a projective Gorenstein canonical threefold with trivial canonical bundle and a smooth strict projective Calabi–Yau crepant resolution. Assume that its singular germs are transverse \(A_1\) curves and \(V_4\) enhancements, as in the [global conic-resolution theorem](general-conic-resolution-boundary.md). Use its smooth projective Hilbert resolution

\[
f:X\longrightarrow Y.
\]

Let \(C_1,\ldots,C_r\) be the irreducible singular curves, with their normalization understood when taking genus. Write \(E_i\) for the corresponding exceptional prime, \(g_i\) for the normalization genus, and \(d_i\) for the number of enhancement branches on the normalized curve. Branches are counted separately at a self-incidence. Put

\[
c_Y(D)=c_2(X)f^*D,\qquad
V=\bigcap_{i=1}^r C_i^\perp,
\qquad
\varepsilon(D)=\sum_i\max\{-DC_i,0\}.
\tag{CN1}
\]

Curve degree here is degree against the actual image curve cycle; normalization has degree one over that curve.

**Closed-cone theorem.** For every real class \(D\in\overline{\operatorname{Mov}}(Y)\),

\[
\boxed{c_Y(D)\ge-\varepsilon(D).}
\tag{CN2}
\]

If additionally \(DC_i\ge0\) for every singular curve, then

\[
\boxed{c_Y(D)=0\Longrightarrow D\text{ is nef}.}
\tag{CN3}
\]

Consequently the full constrained closed cone satisfies

\[
\boxed{
\overline{\operatorname{Mov}}(Y)\cap V\cap c_Y^\perp
=\operatorname{Nef}(Y)\cap c_Y^\perp.
}
\tag{CN4}
\]

The same equality holds if \(V\) on the left is replaced by the larger cone \(\{D:DC_i\ge0\text{ for all }i\}\). A nef Chern-null class automatically annihilates all singular curves by the [intrinsic Chern comparison](general-canonical-null-selection.md#the-singular-curve-correction).

In particular, a rational class in the left side of (CN4) is nef without an initial \(\mathbb Q\)-effectivity assumption. The accepted numerical-semiampleness input then makes a positive Cartier multiple semiample. This supplies a rational effective class whenever a nonzero rational point of that closed cone is already available; it does not assert that such a point exists.

## Keeping the initial curve correction

Start with a rational effective movable class \(D\) on \(Y\). There is no assumption that \(DC_i=0\). Its pullback has the exact decomposition

\[
L=f^*D=P+N,\qquad
N=N_\sigma(L)=\sum_{i\in I}n_iE_i,
\qquad n_i>0.
\tag{CN5}
\]

All fixed prime components are exceptional, because \(D\) is movable downstairs. The [effective-rational history theorem](general-canonical-compensation-selection.md#obtaining-the-finite-history-for-an-effective-rational-class) makes \(P,N\) rational and gives a finite directed smooth-flop history for \(P\) to a nef model. The common endpoint construction applies to the whole exact negative part. Nonordinary steps and reducible fibers are allowed by [general reflexive compensation](general-reflexive-flop-compensation.md).

Set

\[
E_I=\sum_{i\in I}E_i,\qquad
Q_{\alpha,I}=\alpha E_I^2-Z_{E_I},\qquad
\Psi_{\alpha,I}=c_2(X)+Q_{\alpha,I},
\qquad\frac12\le\alpha\le\frac23.
\tag{CN6}
\]

The initial numerical calculation on \(X\) is

\[
\boxed{
f_*E_I^2=-2\sum_{i\in I}[C_i],\qquad
f_*Z_{E_I}=0.
}
\tag{CN7}
\]

Indeed, a general transverse \(A_1\) resolution has one exceptional curve of square \(-2\). This gives the generic coefficient of each \(E_i^2\). Pairwise intersections of distinct exceptional primes, and all self-intersection residue curves of one prime, lie over enhancement points and push forward to zero as curve cycles. This includes repeated global labels of the three local branches at a \(V_4\) point.

Let \(R_\alpha\ge0\) be the sum of the nonnegative common-endpoint term and all directed costs for \(\Psi_\alpha\). Telescoping the moving part, without dropping its initial correction, gives

\[
\begin{aligned}
c_Y(D)
&=\Psi_{\alpha,I}L-LQ_{\alpha,I}\\
&=N\Psi_{\alpha,I}+R_\alpha
+2\alpha\sum_{i\in I}DC_i.
\end{aligned}
\tag{CN8}
\]

The only additional term compared with the annihilator theorem is the last displayed sum. It depends on a subset of a fixed finite collection of actual curves. In particular,

\[
\left|2\alpha\sum_{i\in I}DC_i\right|
\le2\alpha\sum_i|DC_i|.
\tag{CN9}
\]

No assertion about rational approximation inside \(V\) is needed to make this error tend to zero.

## Two initial estimates

The [selected-boundary formula](general-conic-resolution-boundary.md#an-arbitrary-selected-exceptional-support) gives

\[
\Psi_{1/2,I}E_i\ge\frac{d_i}{2},
\qquad
\Psi_{3/5,I}E_i\ge\frac45(1-g_i)
\quad(i\in I).
\tag{CN10}
\]

There is also a useful ordinary Chern formula, including self-incidences:

\[
\boxed{c_2(X)E_i=4(g_i-1)+2d_i.}
\tag{CN11}
\]

To prove it, let \(\nu_i:S_i\to E_i\subset X\) be the normalization. The boundary is normal crossings in the étale topology, so \(\nu_i\) is an immersion locally on each selected branch. Its differential gives an exact sequence of vector bundles

\[
0\longrightarrow T_{S_i}\longrightarrow\nu_i^*T_X
\longrightarrow N_{\nu_i}\longrightarrow0.
\]

Since \(K_X\simeq\mathcal O_X\), the normal line is \(N_{\nu_i}\simeq K_{S_i}\). Thus

\[
c_2(X)E_i=e(S_i)-K_{S_i}^2.
\]

The smooth conic normalization has \(e(S_i)=4(1-g_i)+d_i\) and \(K_{S_i}^2=8(1-g_i)-d_i\), proving (CN11). This argument uses the normal bundle of the immersion, not the generally different divisor restriction \(\nu_i^*\mathcal O_X(E_i)\).

Combining the full selected-boundary formula with (CN11) gives two uniform coefficient inequalities:

\[
\boxed{
c_2(X)E_i+3\Theta_{E_I}E_i\ge d_i\ge0,
\qquad
c_2(X)E_i+5\Psi_{3/5,I}E_i\ge2d_i\ge0.
}
\tag{CN12}
\]

For the full boundary, the first equality is \(4(g_i-1)+2d_i+4(1-g_i)-d_i=d_i\). Removing selected boundary components only increases the logarithmic pairing. Both inequalities hold for every selected support \(I\), in every genus. They are concrete finite-support certificates; the [abstract limit theorem](general-finite-support-limit-selection.md) gives the corresponding general framework. The rank-three certificate gives the stronger Chern bound below.

## A bound for the smooth moving-part Chern degree

Write

\[
s_I(D)=\sum_{i\in I}DC_i,
\qquad
d_N=\sum_i n_i d_i.
\]

The rank-three specialization of (CN8) says

\[
N\Theta_{E_I}\le c_Y(D)-\frac43s_I(D).
\tag{CN13}
\]

Multiply the first inequality in (CN12) by \(n_i\) and sum. Since \(c_Y(D)=c_2(X)P+c_2(X)N\), one obtains

\[
\boxed{
0\le c_2(X)P
\le4\bigl(c_Y(D)-s_I(D)\bigr)-d_N
\le4\bigl(c_Y(D)+\varepsilon(D)\bigr).
}
\tag{CN14}
\]

The first inequality is smooth movable Chern nonnegativity. In particular, the corrected canonical Chern degree controls the Chern degree of the actual smooth movable part of the crepant pullback, uniformly over all possible exceptional supports and coefficients.

For the lower bound itself, the limiting invariant in (CN8) also gives the sharper enhancement-mass estimate

\[
\boxed{c_Y(D)\ge s_I(D)+\frac{d_N}{2}\ge-\varepsilon(D).}
\tag{CN15}
\]

When every included base curve is rational, the rank-five initial sign additionally gives

\[
\sum_i n_i
\le\frac54c_Y(D)-\frac32s_I(D)
\le\frac54c_Y(D)+\frac32\varepsilon(D).
\tag{CN16}
\]

The all-genus equality proof needs only (CN14), not the total-mass estimate (CN16).

## Ambient approximation and real equality

Let \(D\in\overline{\operatorname{Mov}}(Y)\). Choose rational effective movable classes

\[
D_m\longrightarrow D
\tag{CN17}
\]

in the ambient divisor space. Such an approximation is part of the definition of the closed movable cone. These classes are not required to satisfy any singular-curve or retained-curve equation. Continuity of the piecewise-linear function \(\varepsilon\) and of \(c_Y\), together with (CN15), proves (CN2).

Now suppose \(c_Y(D)=0\) and \(DC_i\ge0\) for every \(i\). Then \(\varepsilon(D)=0\), so (CN14) gives

\[
c_2(X)P_m\longrightarrow0,
\qquad
L_m=f^*D_m=P_m+N_m.
\tag{CN18}
\]

The fixed coefficients are bounded. For a fixed ample divisor \(H\) on \(X\), pseudoeffectivity of \(P_m\) gives

\[
0\le H^2N_m\le H^2L_m.
\tag{CN19}
\]

The right side stays bounded, while every \(H^2E_i>0\). Passing to a subsequence therefore gives

\[
N_m\longrightarrow N_\infty=\sum_i n_{i,\infty}E_i\ge0,
\qquad
P_m\longrightarrow P_\infty=L-N_\infty,
\qquad L=f^*D.
\tag{CN20}
\]

The closed movable cone on the smooth \(X\) contains \(P_\infty\). By (CN18), \(c_2(X)P_\infty=0\); the [smooth real movable Chern-zero theorem](general-chern-null-boundary.md#a-movable-chern-zero-class-is-nef) makes \(P_\infty\) nef.

There are only finitely many possible supports \(I_m\). Pass to a further subsequence with one support \(I\). The first upper bound in (CN14) implies

\[
s_I(D_m)\le c_Y(D_m).
\]

In the limit, \(\sum_{i\in I}DC_i\le0\). Every summand is nonnegative by assumption, so

\[
DC_i=0\quad(i\in I).
\tag{CN21}
\]

Therefore \(L\) is numerically trivial on every component of \(N_\infty\). For a curve contained in that support, its \(L\)-degree is zero. For every other curve,

\[
L\Gamma=P_\infty\Gamma+N_\infty\Gamma\ge0.
\]

Thus \(L\) is nef, and nefness descends through \(f\) to \(D\). This proves (CN3).

The proof neither assumes nor needs \(N_\infty=N_\sigma(L)\). No semicontinuity assertion about \(\sigma\) is used. Exactness is needed for each rational approximation in the finite-history input; the limiting argument uses only effectiveness, finite support, and the retained numerical nullity.

For a nef Chern-null class, the intrinsic comparison is

\[
0=c_Y(D)=\widehat c_2(Y)D+\frac32\sum_i DC_i,
\tag{CN22}
\]

because every generic transverse group is \(C_2\). All terms are nonnegative. Thus \(DC_i=0\) for every singular curve, proving the equality of cones in (CN4).

## Rational class and retained constraint

Let \(W\) be the minimal rational envelope of a real nef Chern-null class \(\beta\), and retain any additional rational curve functionals \(\Gamma_\lambda\) with \(\beta\Gamma_\lambda=0\). Rationality gives

\[
W\subseteq c_Y^\perp\cap V\cap\bigcap_\lambda\Gamma_\lambda^\perp.
\tag{CN23}
\]

The closed-cone theorem therefore gives the exact identity

\[
\boxed{W\cap\overline{\operatorname{Mov}}(Y)
=W\cap\operatorname{Nef}(Y).}
\tag{CN24}
\]

In particular, any nonzero rational class in the left side is already a rational nef selector on the original target. It may lie on the boundary of the movable cone and need not have an effective representative when first presented. For a rational nef class, apply accepted numerical semiampleness to its pullback on the strict smooth \(X\); numerical equivalence differs from rational linear equivalence only by torsion. A further Cartier multiple is basepoint free, and projection formula with \(f_*\mathcal O_X=\mathcal O_Y\) descends its sections. Thus the selected class is semiample on \(Y\).

The [exact envelope transport](general-full-null-contraction.md#exact-transport-of-the-rational-envelope), or the earlier [retained-face transport](general-canonical-face-descent.md), returns a selector satisfying the retained equations through the preceding null-flop history. This step uses the same original class and equations; the approximation (CN17) does not replace them.

The new conclusion is stronger than rational effective equality-to-nef: it removes effectivity and constrained approximation from the equality theorem itself. It does not establish the nonemptiness of

\[
\bigl(W_{\mathbb Q}\setminus\{0\}\bigr)
\cap\overline{\operatorname{Mov}}(Y).
\tag{CN25}
\]

Semiampleness begins after a rational nef point has been found. Finiteness of the birational automorphism group supplies no rational-polyhedral cone statement by itself. Likewise, the available deformation transport preserves the numerical selection problem but does not rationalize the coordinates of an irrational ray. A rational point may have to lie outside the minimal envelope while still satisfying every curve constraint needed to return to the original source.

## The fixed-prime boundary

The [full-Chern-hyperplane selector](general-square-zero-chern-hyperplane.md#fixed-displacement-and-a-moving-part) starts with integral effective total classes and removes their fixed prime divisors. The theorem above controls a movable class whose singular-curve degrees are prescribed; it does not imply the same degree constraints for the moving part of an arbitrary effective total class.

There is an exact partial bound in the full-null-free setup. Suppose \(\beta\) is nef and Chern-null on \(Y\), and no prime of \(Y\) is fully \(\beta\)-null. For a prime \(A\subset Y\), write its total pullback

\[
f^*A=\widetilde A+\sum_i m_i(A)E_i,
\qquad m_i(A)\ge0.
\tag{CN26}
\]

The strict transform \(\widetilde A\) is not fully \(f^*\beta\)-null. The [negative-Chern-prime nullity theorem](general-full-chern-face-selection.md#every-negative-chern-prime-is-null) therefore gives \(c_2(X)\widetilde A\ge0\). Using (CN11),

\[
\boxed{
c_Y(A)\ge
\sum_i m_i(A)\bigl(4(g_i-1)+2d_i\bigr).
}
\tag{CN27}
\]

Thus a possible negative fixed-prime correction is carried only by rational conic components with \(d_i=0\) or \(1\). The coefficients in (CN27) are the actual exceptional pullback orders. No estimate controlling them by the signed curve degrees \(AC_i\) has been proved here. Consequently (CN27) does not yet cancel the movable error in (CN2) when an effective total class in \(V\) is split as a moving part plus a fixed part.

This is the remaining issue in applying the earlier fixed-displacement selector: positivity and real equality are now settled on the constrained closed movable cone, while production of a rational class there from an arbitrary effective total class remains separate.

There is a stronger geometric restriction in numerical dimension two. Suppose \(\nu(\beta)=2\) and every exceptional prime has nonnegative Chern degree. The same strict-transform argument shows that no prime of \(X\) has negative Chern degree. If \(c_2(X)\ne0\), the [full-face product theorem](general-full-chern-face-selection.md#the-full-face-product-structure) gives \((f^*\beta)^2=\kappa c_2(X)\) with \(\kappa>0\). Since \(f^*\beta\) is numerically trivial on every exceptional prime, all \(c_2(X)E_i\) must then be zero. This conclusion is immediate as well if \(c_2(X)\equiv0\). Thus

\[
\left.
\begin{array}{c}
\nu(\beta)=2,\quad\text{no fully }\beta\text{-null prime on }Y,\\
c_2(X)E_i\ge0\text{ for every }i
\end{array}
\right\}
\Longrightarrow c_2(X)E_i=0\text{ for every }i.
\tag{CN27a}
\]

In the nonempty rational-base, all-zero-representation-index graph, the [inertia identity](general-rational-inertia-graph.md#setup-and-result) is \(\sum_i d_i=4r\). Equation (CN11) makes \(c_2E_i=0\) equivalent to \(d_i=2\) there, contradicting that identity. Consequently any such numerical-dimension-two residual necessarily contains a component with \(d_i=0\) or \(1\). The low-valence sector is therefore forced by the actual Chern-null geometry in this residual, not merely left open by the index calculation. No corresponding assertion in numerical dimension one is made.

## Mixed point and curve support

There is a further positivity consequence of the [mixed logarithmic invariant](general-mixed-initial-invariant.md#the-mixed-ambient-error) when the exceptional support is a disjoint union of point-exceptional planes and the rational-base conic sector. Put \(E=A+B\), where \(A\) is the selected plane support and \(B\) the selected conic support. The [rank-twenty-five Schur construction](general-subboundary-schur-invariant.md) realizes

\[
\mathcal J=\Theta_E-\frac1{15}B^2
\]

as a normalized discriminant of the actual reflexive sheaf

\[
\left(\operatorname{Sym}^{[3]}\mathcal F_E\otimes\mathcal O_X(-A)\right)^{\oplus2}
\oplus\mathcal O_X^{\oplus5}.
\]

Its initial pairing is zero on every selected plane and at least \(4/5\) on every selected rational conic prime. Moreover,

\[
f_*(\mathcal J-c_2)
=-\frac65\sum_{E_i\subset B}[C_i].
\tag{CN28}
\]

The same ambient approximation therefore gives

\[
c_Y(D)\ge-\frac65\sum_i\max\{-DC_i,0\}
\quad\bigl(D\in\overline{\operatorname{Mov}}(Y)\bigr).
\tag{CN29}
\]

This last assertion is only a positivity extension. A zero-Chern constrained limit loses its conic fixed coefficients, but can retain point-exceptional plane coefficients of negative Chern degree. The pure-conic estimate (CN12) does not control them, so no mixed real equality-to-nef conclusion is asserted here.

Continuation on 2026-10-27: [the conic deformation-sheaf calculation](general-conic-rational-face-geometry.md) supplies the missing rational selector in the marked ν=2 A₁/V₄ branch under its retained ample-section and all-index-zero hypotheses. An enhancement, a rational singular component, or an unstable elliptic inertia normal bundle makes rational nef classes span the same minimal rational envelope. The [single-fiber certificate](general-single-fiber-chern-selection.md) also combines this note's all-genus real equality theorem with initially disjoint nonplane isolated point fibers, using the same two global coefficient rows. General canonical geometry and the smooth Euler-zero residual remain.
