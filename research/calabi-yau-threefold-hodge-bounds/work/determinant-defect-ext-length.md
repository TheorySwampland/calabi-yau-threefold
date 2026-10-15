# Determinant defect and Ext length

Status: complete deductions under the stated hypotheses, pending separate independent review.

## Result

Let \(E\) be a rank-two reflexive sheaf on a smooth complex threefold \(X\), and put

\[
\mathcal T=\mathcal E xt^1(E,\mathcal O_X),
\qquad \lambda_x=\operatorname{length}_{\mathcal O_{X,x}}\mathcal T_x,
\qquad \lambda=\sum_x\lambda_x.
\]

The sheaf \(\mathcal T\) has finite support. For an integral curve \(B\subset X\), let \(\nu:\widetilde B\to B\) be its normalization and define

\[
E_B=\nu^*E/\mathrm{torsion},
\qquad
\det E_B=\nu^*\det E(-\Delta_B).
\]

For \(b\in\widetilde B\) over \(x\), set \(D=\mathcal O_{\widetilde B,b}\), with uniformizer \(s\), and write

\[
\delta_b=\operatorname{coeff}_b\Delta_B,
\qquad
\mathfrak m_xD=(s^{e_b}).
\]

Then

\[
\boxed{
\delta_b
=\operatorname{ord}_b\operatorname{Fitt}_0(\mathcal T_x)
=\operatorname{length}_D\operatorname{tors}(E_x\otimes D)
=\operatorname{length}_D(\mathcal T_x\otimes D).
}
\tag{1}
\]

If \(r_x=\mu(\mathcal T_x)=\mu(E_x)-2\), then

\[
\boxed{r_xe_b\le\delta_b\le\lambda_xe_b.}
\tag{2}
\]

In particular, \(\lambda_x=1\) implies \(\delta_b=e_b\) on every branch through \(x\). For an effective curve cycle \(C'=\sum_B\mu_B[B]\),

\[
\boxed{
\sum_B\mu_B\deg\Delta_B
\le\sum_x\lambda_x\operatorname{mult}_x(C')
\le\deg_H(C')\,\lambda,
}
\tag{3}
\]

where the last inequality assumes \(X\) projective and \(H\) very ample. These statements do not require integrability or canonicity. In the canonical foliation setting, the existing bound \(r_x\le2\) gives additional content to the lower bound in (2), but is not needed for the exact formula or upper bound.

The bounds are sharp already for rank-two reflexive modules with a one-column presentation. They convert the determinant penalty in [The punctual correction in reflexive foliation incidence](reflexive-incidence-euler-correction.md) into a curve-multiplicity-weighted Ext length. The local argument does not itself bound that length from second-Chern data. In the full global residual, the accepted Euler-based estimate in [Serre target budget](serre-target-budget.md) already does so; the cross-synthesis below gives unconditional fixed-Chern bounds for both corrections. [Canonical determinant defect and curve multiplicity](canonical-determinant-defect-multiplicity.md) shows that the multiplicity factor is necessary even for canonical foliations, and [Charging the determinant defect to a surface Chern class](determinant-defect-surface-charge.md) isolates a different conditional geometric bound independent of the full punctual length.

## Local presentation and determinant

Fix \(x\), put \(R=\mathcal O_{X,x}\), and write a minimal free resolution

\[
0\longrightarrow R^r\xrightarrow{A}R^{r+2}
\longrightarrow E_x\longrightarrow0.
\tag{4}
\]

Reflexivity on the regular three-dimensional local ring supplies projective dimension at most one. Dualizing (4) gives

\[
R^{r+2}\xrightarrow{A^{\mathsf t}}R^r
\longrightarrow T\longrightarrow0,
\qquad T=\operatorname{Ext}^1_R(E_x,R).
\tag{5}
\]

Consequently

\[
\operatorname{Fitt}_0(T)=I_r(A),
\qquad
\operatorname{Fitt}_2(E_x)=I_r(A),
\tag{6}
\]

where \(I_r(A)\) is the ideal of maximal minors and \(I_0(A)=R\). The ideal is independent of the presentation. The presentation definition and arbitrary base change for Fitting ideals are [Stacks Project, Lemma 15.8.2 and Lemma 15.8.4(3)](https://stacks.math.columbia.edu/tag/07Z6).

Here is an explicit determinant map that also fixes the sign of the defect. If \(a_1,\ldots,a_r\) are the columns of \(A\), send the wedge of the classes of \(v,w\in R^{r+2}\) to

\[
a_1\wedge\cdots\wedge a_r\wedge v\wedge w
\in\det(R^{r+2})\otimes\det(R^r)^{-1}.
\tag{7}
\]

The map factors through \(\bigwedge^2E_x\), because changing either lift by an element of \(\operatorname{im}A\) gives a repeated column. On the free locus it is the determinant isomorphism from (4). Its target identifies with \(\det E_x=(\bigwedge^2E_x)^{**}\), since the two invertible determinant lines agree off the isolated nonfree point. The image ideal of (7) is exactly \(I_r(A)\).

## Smith form on the branch

The generic point of the normalized branch lies outside the finite nonfree locus. Thus \(A_D\) has rank \(r\) over the fraction field of \(D\). As \(D^r\) is torsion-free, the map \(A_D:D^r\to D^{r+2}\) is injective. In particular,

\[
\operatorname{Tor}_1^R(E_x,D)=0.
\]

Smith normal form gives bases in which

\[
A_D=
\begin{pmatrix}
s^{a_1}&&0\\
&\ddots&\\
0&&s^{a_r}\\
0&\cdots&0\\
0&\cdots&0
\end{pmatrix},
\qquad a_i\ge0.
\tag{8}
\]

It follows simultaneously that

\[
E_x\otimes_R D
\simeq D^2\oplus\bigoplus_{i=1}^rD/(s^{a_i}),
\qquad
T\otimes_R D
\simeq\bigoplus_{i=1}^rD/(s^{a_i}).
\tag{9}
\]

The second identity uses the right-exact tensor product of (5); it is an ordinary tensor product, not a derived-length assertion. The displayed isomorphisms depend on the chosen Smith bases, but the lengths do not.

The free quotient in (9) has basis given by the last two coordinate vectors. Formula (7) sends their wedge to \(s^{a_1+\cdots+a_r}\) times a unit. Hence

\[
\delta_b=\sum_i a_i.
\tag{10}
\]

The maximal-minor ideal in (8) is \((s^{\sum_i a_i})\), and both torsion modules in (9) have length \(\sum_i a_i\). This proves every equality in (1). It also proves that the determinant defect is the pullback divisor of the single coherent ideal \(\operatorname{Fitt}_0(\mathcal T)\), rather than an unrelated correction chosen separately for each curve.

## Length bound

Write \(\ell=\operatorname{length}_R T\). Choose a composition series

\[
0=T_0\subset T_1\subset\cdots\subset T_\ell=T,
\qquad T_j/T_{j-1}\simeq k(x).
\]

Tensoring its successive short exact sequences with \(D\) gives right-exact sequences

\[
T_{j-1}\otimes D\longrightarrow T_j\otimes D
\longrightarrow D/\mathfrak m_xD\longrightarrow0.
\]

Every module here has finite \(D\)-length, and \(\operatorname{length}_D(D/\mathfrak m_xD)=e_b\). Therefore

\[
\operatorname{length}_D(T_j\otimes D)
\le\operatorname{length}_D(T_{j-1}\otimes D)+e_b.
\]

Induction and (1) give \(\delta_b\le\ell e_b\). No unjustified left exactness of tensor product has been used.

For the lower bound, minimality of (4) means that every entry of \(A\) lies in \(\mathfrak m_x\). Hence (5) gives \(T/\mathfrak m_xT\simeq k(x)^r\), so \(r=\mu(T)=\mu(E_x)-2\). Tensoring the resulting surjection \(T\twoheadrightarrow k(x)^r\) yields

\[
T\otimes D\twoheadrightarrow(D/\mathfrak m_xD)^r.
\]

Its target has length \(re_b\), proving (2). Equivalently, all entries of (8) are divisible by \(s^{e_b}\), so every \(a_i\ge e_b\) in a minimal presentation at a nonfree point.

If \(\lambda_x=1\), then \(T\simeq k(x)\), and directly

\[
\delta_b=e_b.
\tag{11}
\]

Thus, at such a point, the weighted total defect on any selected curve subcycle is exactly its local multiplicity.

## Weighted global consequence

For an effective curve cycle \(C'=\sum_B\mu_B[B]\), its local multiplicity over \(\mathbb C\) is

\[
\operatorname{mult}_x(C')
=\sum_B\mu_B\sum_{b\in\widetilde B,\,\nu(b)=x}e_b.
\tag{12}
\]

One can see (12) by choosing a general local linear function through \(x\): its order on each normalized branch is \(e_b\), and the local intersection multiplicity is the sum of those orders with the cycle weights. Applying (2) branch by branch proves the first inequality in (3).

For a very ample divisor \(H\), choose a general member of \(|H|\) through \(x\) that contains no component of \(C'\). Its local intersection at \(x\) is at least \(\operatorname{mult}_x(C')\), while its total intersection is \(H\cdot C'\). Thus

\[
\operatorname{mult}_x(C')\le H\cdot C'=\deg_H(C').
\]

This proves the second inequality in (3). The corresponding lower bound is

\[
\sum_x r_x\operatorname{mult}_x(C')
\le\sum_B\mu_B\deg\Delta_B.
\tag{13}
\]

In the notation of [The punctual correction in reflexive foliation incidence](reflexive-incidence-euler-correction.md), let \(C_{\mathrm{tr}}\) be the effective subcycle consisting of the generically trace-zero components, retaining their original weights. The existing isotropy and Kupka estimates give

\[
e(X)+\lambda+\sum_{B\subset C_{\mathrm{tr}}}\mu_B\deg\Delta_B
\ge\#\Xi.
\]

Formula (3) supplies the explicit, but still length-dependent, consequence

\[
\boxed{
e(X)
\ge\#\Xi-\lambda-\sum_x\lambda_x\operatorname{mult}_x(C_{\mathrm{tr}})
\ge\#\Xi-\bigl(1+\deg_H(C_{\mathrm{tr}})\bigr)\lambda.
}
\tag{14}
\]

One may replace \(C_{\mathrm{tr}}\) by the full singular curve cycle for a weaker bound. Equation (14) is not an Euler-sign theorem: it still requires control of the punctual lengths and the curve degree, or a separate compensating positive term.

## Full-residual fixed-Chern consequence

Assume now the full smooth simply connected canonical nonabundant residual setting of [Serre target budget](serre-target-budget.md), and let \(H\) be very ample. Put

\[
c=c_2(X)H,\qquad d=H[C],\qquad
\mathfrak D=\sum_B\mu_B\deg\Delta_B.
\]

The accepted global inputs are

\[
0\le\lambda\le c^2+c+2,
\qquad
\lambda>0\Longrightarrow d\le c-1.
\tag{15a}
\]

The first uses the full-curve genus bound together with the external polarized Euler inequality \(e(X)>-6c\), as recorded in the cited note. It is available without tangent or Serre-target semistability. If \(\lambda=0\), formula (3) gives \(\mathfrak D=0\). If \(\lambda>0\), the same formula and the strict curve budget give

\[
\mathfrak D\le d\lambda\le(c-1)\lambda.
\]

Consequently, in all cases,

\[
\boxed{
\mathfrak D\le(c-1)(c^2+c+2),
\qquad
\lambda+\mathfrak D\le c(c^2+c+2).
}
\tag{15b}
\]

These are unconditional within the stated full residual; they are not conclusions for arbitrary local reflexive modules. They extend the established fixed-\(c\) bound on the punctual defect to the actual horizontal determinant correction, retaining the canonical pinch-point obstruction.

Equation (15b) bounds magnitudes, not the comparison in the exact incidence formula. It does not show that the positive kernel and vertical terms dominate \(\lambda+\mathfrak D\), and therefore does not restore the Euler sign. The remaining issue is that comparison or a bound on the relevant polarized Chern pairing across the entire Calabi–Yau class, rather than fixed-\(c\) boundedness of these two corrections.

## Sharp module model

Let \(R=\mathbb C[[x,y,t]]\) and, for \(m\ge1\), set

\[
E_m=\operatorname{coker}\left(
R\xrightarrow{(x,y,t^m)^{\mathsf t}}R^3
\right).
\tag{15}
\]

The regular sequence \((x,y,t^m)\) has an exact Koszul complex. Its next differential embeds this cokernel in a free module, so \(E_m\) is torsion-free. The depth lemma applied to (15) gives depth at least two, and \(E_m\) is free away from the closed point. Hence it is reflexive. It has rank two, trivial determinant, and a minimal one-column presentation for every \(m\).

Dualizing (15) gives

\[
T_m=\operatorname{Ext}^1_R(E_m,R)
\simeq R/(x,y,t^m),
\qquad\lambda_m=m.
\tag{16}
\]

On the smooth \(t\)-axis, \(D=\mathbb C[[t]]\),

\[
E_m\otimes_R D\simeq D^2\oplus D/(t^m),
\qquad \delta=m=\lambda_m.
\tag{17}
\]

Thus the upper bound is attained with \(e_b=1\), and neither the fixed generator number nor the fixed nonfree support bounds the defect. For every \(m\), the nonfree locus is the same closed point, with no codimension-two component.

The multiplicity factor is also sharp within the same model. For \(e\ge1\), take the normalized irreducible plane branch

\[
t=s^e,\qquad x=s^{em+1},\qquad y=0.
\]

Its parametrization is primitive because \(\gcd(e,em+1)=1\), and its multiplicity is \(e\). Pulling back \(\operatorname{Fitt}_0(T_m)=(x,y,t^m)\) gives \((s^{em})\), so

\[
\delta=em=\lambda_m e.
\tag{18}
\]

These are local module examples. No foliation anchor, canonical foliation realization, or compact projective Calabi–Yau realization is asserted. Their purpose is to show that the algebraic comparison (2) is sharp and that the presentation bound alone does not bound \(\lambda\).

The resulting local limitation is precise: a bound for the weighted curve cycle controls only the multiplicity factor in (3), and a separate estimate for \(\operatorname{length}\mathcal E xt^1(E,\mathcal O_X)\) is needed to bound the determinant defect. In the full residual that separate estimate is already available and gives (15b); for arbitrary local modules it is not. Neither statement supplies the missing Euler-sign comparison.
