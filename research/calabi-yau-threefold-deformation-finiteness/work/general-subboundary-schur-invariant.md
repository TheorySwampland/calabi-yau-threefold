# A Schur correction centered on a subboundary

Date: 2026-10-27. Status: a general construction of one reflexive bundle with a prescribed quadratic correction to the full logarithmic discriminant, and its application to a mixed plane and rational-conic support. The transport and endpoint signs follow from the existing general results. The actual negative part has a positive-semidefinite exceptional intersection form, so the correction cannot improve its initial pairing above the uncorrected full-boundary discriminant. These deductions await independent mathematical review. No unconditional initial sign or equality-to-nef theorem is asserted.

## Result

Let \(X\) be a smooth projective threefold with \(K_X\equiv0\), and let \(E\) be a reduced divisor. For any reduced subcollection \(A\subseteq E\), write \(B=E-A\). Use the intrinsic rank-three reflexive logarithmic sheaf

\[
\mathcal F_E=
\left(\Omega_X^1+\mathcal O_X\frac{df_E}{f_E}\right)^{**},
\qquad
\Theta_E=\mathfrak d_3(\mathcal F_E)
=c_2(X)+\frac23E^2-[Z_E],
\tag{SS1}
\]

where \(\mathfrak d_r(\mathcal V)=c_1(\mathcal V)^2/(2r)-\operatorname{ch}_2(\mathcal V)\). Define

\[
\boxed{
I_{E,A}=\Theta_E-\frac1{15}B^2
=c_2(X)+\frac23A^2+\frac43AB+\frac35B^2-[Z_E].
}
\tag{SS2}
\]

There is an explicit rank-twenty-five reflexive sheaf \(\mathcal H_{E,A}\) with

\[
I_{E,A}=\frac1{30}\mathfrak d_{25}(\mathcal H_{E,A}).
\tag{SS3}
\]

Consequently every directed smooth-flop cost of \(I_{E,A}\) is nonnegative, with no normal-crossings assumption on the transported boundary. In the exact rational setup

\[
L=P_0+N_0,\qquad N_0=N_\sigma(L)\ge0,
\qquad E=\operatorname{Supp}N_0,\qquad L|_E\equiv0,
\tag{SS4}
\]

with the finite directed history and simultaneous crepant endpoint of the [canonical compensation construction](general-canonical-compensation-selection.md), its endpoint pairing is nonnegative and

\[
\boxed{c_2(X)L\ge N_0 I_{E,A}.}
\tag{SS5}
\]

The cross term \(4AB/3\) in (SS2) is retained on every model. An initially disjoint decomposition is not assumed to remain disjoint through the flops.

## The rank-twenty-five certificate

Set

\[
\mathcal W_{E,A}
=\operatorname{Sym}^{[3]}(\mathcal F_E)\otimes\mathcal O_X(-A),
\qquad
\mathcal H_{E,A}=
\mathcal W_{E,A}^{\oplus2}\oplus\mathcal O_X^{\oplus5}.
\tag{SS6}
\]

Here \(\operatorname{Sym}^{[3]}\) means the reflexive hull of the symmetric cube. A reflexive sheaf on a smooth threefold is locally free outside finitely many points. The symmetric cube and its hull therefore have the same first and second Chern characters, which can be computed by the splitting principle on the common locally free locus.

For a rank-three sheaf \(\mathcal F\), direct summation of the ten degree-three Chern-root weights gives

\[
\operatorname{rk}\operatorname{Sym}^{[3]}\mathcal F=10,
\qquad
c_1(\operatorname{Sym}^{[3]}\mathcal F)=10c_1(\mathcal F),
\]
\[
\operatorname{ch}_2(\operatorname{Sym}^{[3]}\mathcal F)
=15\operatorname{ch}_2(\mathcal F)+\frac52c_1(\mathcal F)^2.
\tag{SS7}
\]

Thus

\[
c_1(\mathcal W_{E,A})=10B,
\qquad
\mathfrak d_{10}(\mathcal W_{E,A})=15\Theta_E.
\tag{SS8}
\]

The second equality also uses the invariance of \(\mathfrak d_r\) under tensoring by a line bundle. More generally, for integers \(a>0\), \(b\ge0\), let

\[
\mathcal H_{a,b}=\mathcal W_{E,A}^{\oplus a}\oplus\mathcal O_X^{\oplus b},
\qquad R=10a+b.
\]

Since \(\operatorname{ch}_2(\mathcal W_{E,A})=5B^2-15\Theta_E\), additivity gives

\[
\boxed{
\frac1{15a}\mathfrak d_R(\mathcal H_{a,b})
=\Theta_E-\frac{b}{3(10a+b)}B^2.
}
\tag{SS9}
\]

Taking \((a,b)=(2,5)\) proves (SS3). The construction clears the fractional determinant shift needed to center the correction on \(E-A\); no fractional line bundle is used.

Under a flop, the strict transforms of \(E,A,B\) and the corresponding reflexive sheaves agree away from the flopping loci. The [general reflexive compensation theorem](general-reflexive-flop-compensation.md#result), applied to \(\mathcal H_{E,A}\), therefore gives

\[
I_{E_j,A_j}P_j-I_{E_{j+1},A_{j+1}}P_{j+1}\ge0.
\tag{SS10}
\]

This uses that theorem for arbitrary reflexive sheaves, including its isolated nonfree and curve-torsion corrections. It does not require a separate splitting calculation for each flop type.

## The quadratic correction cone

The same mechanism admits a simpler formulation which is stronger than the single bundle construction. For every integral divisor \(D\),

\[
\mathfrak d_2(\mathcal O_X\oplus\mathcal O_X(D))=-\frac14D^2.
\tag{SS11}
\]

It follows from the same transport theorem that \(-D^2\) has nonnegative cost along every directed smooth flop. Hence, for any reduced subboundary \(A\subseteq E\), any divisors \(D_k\) supported on \(E\), and any \(\lambda_k\ge0\),

\[
\boxed{J=\Theta_A-\sum_k\lambda_kD_k^2}
\tag{SS12}
\]

has nonnegative directed costs. Integral divisors give actual line bundles, rational coefficients follow by clearing denominators, and real coefficients follow by continuity. Formula (SS2) is the special case with \(A\) in (SS12) replaced by the full boundary \(E\), \(D_1=E-A\), and \(\lambda_1=1/15\).

At the [simultaneous endpoint](general-shared-exceptional-selection.md), write \(g:X_r\to Y\), \(P_r=g^*\beta\), with \(\beta\) nef and \(E_r\) the full reduced exceptional divisor. The [subcollection endpoint calculation](general-partitioned-log-bundle.md#the-endpoint-for-an-arbitrary-subcollection) proves \(\Theta_{A_r}g^*\beta\ge0\) for every subcollection. Also

\[
D_{k,r}^2g^*\beta\le0.
\tag{SS13}
\]

Indeed, the intersection form on the geometric generic transverse ADE resolution of every singular curve is negative definite. Divisors centered at points contribute zero after pairing with \(g^*\beta\). Monodromy does not change the sign: one computes on the geometric vertices before taking orbit coefficients. Thus \(J_rP_r\ge0\). Appended \(P\)-trivial flops preserve the pairing.

Every correction to \(c_2(X)\) in (SS12) is supported on \(E\), so (SS4) gives \(J_0L=c_2(X)L\). The exact identity is

\[
\boxed{
c_2(X)L=N_0J_0+J_rP_r
+\sum_j\bigl(J_jP_j-J_{j+1}P_{j+1}\bigr).
}
\tag{SS14}
\]

All terms except the initial pairing have a proved nonnegative sign. This proves (SS5) and its counterpart for every functional (SS12).

## The restriction from the actual negative part

The quadratic corrections do not improve the initial score in the exact setup (SS4). The [actual-weight intersection theorem](general-partitioned-log-bundle.md#the-intersection-form-of-the-actual-negative-part) gives

\[
\boxed{N_0D^2\ge0\quad\text{for every real divisor }D\text{ supported on }E.}
\tag{SS15}
\]

For completeness, apply (SS11) along the history. Its endpoint is nonnegative by (SS13), hence \(-P_0D^2\ge0\). Since \(LD^2=0\), this is exactly \(N_0D^2\ge0\). Therefore

\[
N_0J\le N_0\Theta_A,
\qquad
N_0I_{E,A}\le N_0\Theta_E.
\tag{SS16}
\]

The matrix \((N_0E_iE_j)\) is positive semidefinite. This condition rules out arbitrary choices of numerical weights which fail (SS15), but it does not prove that some subboundary has a nonnegative initial score. The [realized relative obstruction](general-relative-initial-defect-obstruction.md) below the projective compact setting has a positive-definite matrix and strictly negative scores for every subboundary.

## A mixed plane and rational-conic support

Suppose initially \(E=A\sqcup B\), where the components of \(A\) are pairwise disjoint exceptional planes with normal bundle \(\mathcal O_{\mathbb P^2}(-3)\), and the components of \(B\) have the normalized rational-conic geometry of [the global conic resolution](general-conic-resolution-boundary.md). The selected conic support may be a proper subcollection, and global self-incidences are allowed.

For a plane component \(Q\subset A\), adjunction gives \(c_2(X)Q=-6\), \(Q^3=9\), while \(Z_EQ=B^2Q=0\). Hence

\[
I_{E,A}Q=-6+\frac23\cdot9=0.
\tag{SS17}
\]

For a component \(B_i\subset B\), disjointness from \(A\) makes (SS2) equal to the conic functional with coefficient \(3/5\). In the notation of the selected-boundary calculation, let \(n_{i,0},n_{i,1}\) count singular conic fibers with zero or one selected boundary component. Its exact value is

\[
\boxed{I_{E,A}B_i=\frac45+\frac75n_{i,0}+\frac35n_{i,1}\ge\frac45.}
\tag{SS18}
\]

Thus, for the actual coefficients of \(N_0\),

\[
N_0I_{E,A}\ge\frac45\sum_{B_i\subset B}n_i.
\tag{SS19}
\]

This is a uniform certificate for the mixed sector, and (SS16) shows that the uncorrected \(N_0\Theta_E\) already satisfies the same lower bound once the actual-weight constraint is used. For the full conic boundary, \(N_0B^2\ge0\) is precisely the weighted-valence inequality that makes this possible. The correction exposes a componentwise formula; it is not an improvement over the best subset score on the actual weights.

If the lower bound vanishes, a protected plane sector can remain. Normalized-discriminant equality allows a common exceptional line twist, so (SS10) alone does not force all centers to avoid that sector or make \(L\) nef. The [second-Chern-character strictness theorem](general-reflexive-flop-compensation.md#logarithmic-strictness) uses a different functional and cannot be inserted into (SS14) without also changing its initial and endpoint terms.

## The tautological comparison

The original orbifold construction offers a natural candidate bundle, but its basic abelian local model does not supply a different degree-two Chern invariant. Let \(G\subset\mathrm{SL}_3\) be finite abelian, let \(X=G\text{-Hilb}(\mathbb A^3)\) be the distinguished smooth crepant component, and let \(R_\chi\) be the tautological line bundle with fiber the character-\(\chi\) part of the coordinate ring of a cluster. Write \(\chi_i\) for the character of the coordinate function \(x_i\), and \(D_i\) for the strict transform of its coordinate plane.

On the toric model,

\[
R_{\chi_i}\simeq\mathcal O_X(D_i).
\tag{SS20}
\]

To see the coefficient along an exceptional junior ray \(v=(a_1,a_2,a_3)/r\), all monomials of character \(\chi_i\) have nonnegative \(v\)-weight congruent to \(a_i/r\) modulo \(\mathbb Z\). Since \(0\le a_i/r<1\), the coordinate \(x_i\) realizes the smallest possible weight, so its tautological section has no exceptional zero. Along the original coordinate ray, the minimum exponent of \(x_i\) among monomials of its character is zero: if \(h=\operatorname{ord}\chi_i\), then \((x_jx_k)^{h-1}\) has character \(\chi_i\), using \(\chi_1\chi_2\chi_3=1\). The coordinate section therefore has coefficient one on \(D_i\), and none on the other original rays. The description of tautological line bundles by monomials is given in [Craw, *An explicit construction of the McKay correspondence for A-Hilb C³*, §5](https://arxiv.org/abs/math/0010053).

Let \(E_{\rm exc}\) be the reduced exceptional divisor. The full toric logarithmic cotangent bundle is trivial of rank three. Taking residues along the three nonexceptional coordinate divisors gives

\[
[\Omega_X^1(\log E_{\rm exc})]
=3[\mathcal O_X]-\sum_{i=1}^3[\mathcal O_{D_i}]
=\sum_{i=1}^3[\mathcal O_X(-D_i)]
=\sum_{i=1}^3[R_{\chi_i}^*]
\tag{SS21}
\]

in \(K_0(X)\). For the transform defined by taking invariants of the universal-cluster pushforward, the tangent representation has the characters dual to the coordinate-function characters, so its transform is \(\bigoplus_iR_{\chi_i}\). Its dual therefore has the logarithmic class in this abelian local model.

A global quotient presentation is unnecessary for constructing the tautological transform: the universal cluster on the canonical smooth stack supplies it on the normalized distinguished Hilbert component, by [Chen–Tseng, *A note on derived McKay correspondence*, Lemma 2.2 and Proposition 2.3](https://arxiv.org/abs/math/0609737). Nevertheless, (SS21) is only the proved local toric comparison. It does not establish a global \(K\)-theory equality on an arbitrary compact stack resolution, nor a new global initial-sign theorem. The general Schur construction above is the usable consequence that does not require such an identification.
