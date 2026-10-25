# A bounded exceptional correction for a mixed HN determinant

Date: 2026-10-25. Status: a new deduction from the actual HN Chern identity, the minimum-selector prime-degree floor, and the transverse ADE budget; pending separate mathematical review. The result controls the exceptional coefficients relative to the numerical pullback of the positive part. It does not bound the numerical pullback itself or prove the weight-three cutoff for divisorial contractions.

## Result

Let $X$ be a smooth strict projective Calabi–Yau threefold with no fibred smooth birational model. Let $H$ attain the actual minimum positive integral movable volume, with

$$
V=H^3\ge730,\qquad 0\le c=c_2(X)H<2V,
\qquad r=h^0(X,H)=\frac{2V+c}{12}.
$$

Write $f:X\to Y$, $H=f^*A$, for its full-ring ample-model contraction. Suppose $m\ge3$ and $0\ne\xi\in H^1(X,T_X(-mH))$. Let $D$ be its actual HN annihilator from [the nef-big HN theorem](nef-big-negative-tangent-annihilator.md), and assume its positive-degree branch:

$$
0<e=H^2D<V.
$$

Decompose $D=D_++N$, where $D_+$ contains no exceptional prime and $N$ is exceptional. There is a unique rational divisor

$$
D^{\mathrm{num}}=D_++\sum_E a_EE,
\qquad a_E\ge0,
\qquad HD^{\mathrm{num}}E=0
\quad\text{for every exceptional prime }E.
\tag{1}
$$

It is the numerical pullback of $f_*D_+$ along the generic singular curve strata. If $n_E=\operatorname{mult}_E D$, then

$$
\boxed{|n_E-a_E|<4.}
\tag{2}
$$

More precisely, before identifying nodes under monodromy, the sum of the absolute coefficient differences is less than $\sqrt{156}<25/2$. Round each $a_E$ to a nearest integer and denote the resulting integral effective divisor by $D^{\mathrm{near}}$. Then

$$
\boxed{
|\operatorname{mult}_E(D-D^{\mathrm{near}})|\le4,
\qquad
\sum_E|\operatorname{mult}_E(D-D^{\mathrm{near}})|\le14.
}
\tag{3}
$$

The total bound fourteen holds for the full geometric ADE coefficients as well. If instead

$$
D^{\mathrm{ceil}}=D_++\sum_E\lceil a_E\rceil E,
\qquad E_{\mathrm{red}}=\sum_EE,
$$

then the integral one-sided bounds are

$$
\boxed{
D^{\mathrm{ceil}}-4E_{\mathrm{red}}
\le D\le D^{\mathrm{ceil}}+3E_{\mathrm{red}}.
}
\tag{4}
$$

In particular the section defining $D^{\mathrm{ceil}}+3E_{\mathrm{red}}$ annihilates the actual class $\xi$. This divisor depends on its positive part $D_+$; it is not one fixed annihilator for all negative classes. No bounded canonical-moving defect, freeness of $H$, or exceptional-divisor irregularity assumption is used.

## Retaining the HN Hodge defect

For any rational divisor $B$ on $X$, put

$$
\delta_H(B)=\frac{(H^2B)^2}{V}-HB^2\ge0.
$$

This is the positive semidefinite quadratic form supplied by nef Hodge index. The exact HN identity in [the annihilator theorem](nef-big-negative-tangent-annihilator.md#the-final-rank-and-the-degree-budget) is

$$
c=\frac V2\left(m^2-\sum_jr_jx_j^2\right)
 +\frac12\sum_j\frac{\delta_H(B_j)+\Delta(G_j)H}{r_j},
\tag{5}
$$

where $G_j$ are the HN factors, $r_j$ their ranks, $B_j=c_1(G_j)$, and $x_j=-\mu_H(G_j)/V\ge0$. Their Bogomolov terms are nonnegative. The last rank is one, its determinant is $D-mH$, and the preceding factors have total rank three and total determinant $-D$.

Weighted Cauchy–Schwarz for the semidefinite quadratic form gives

$$
\sum_{j<\ell}\frac{\delta_H(B_j)}{r_j}
\ge\frac{\delta_H(D)}3,
\qquad
\delta_H(D-mH)=\delta_H(D).
$$

Writing $t=e/V$, the scalar estimate $\sum_{j<\ell}r_jx_j^2\le t^2$ used in the original theorem now yields the stronger retained budget

$$
\boxed{
c\ge me-\frac{e^2}{V}+\frac23\delta_H(D).
}
\tag{6}
$$

The assumptions $m\ge3$ and $c<2V$ ensure both $c<m^2V/4$ and $c<(m-1)V$, so the required actual HN quotient exists and has $e<V$. Nothing in (6) assumes that its rank-three prefix is semistable. That prefix's individual factors are precisely what the weighted quadratic estimate handles.

## Numerical pullback on the root configuration

The [minimum-selector exceptional-curve theorem](minimum-selector-exceptional-curve-rank.md) gives no point-centred exceptional divisor, total geometric transverse ADE rank at most five, and

$$
a_i^{\mathrm{base}}:=A\Gamma_i\ge r-2
\tag{7}
$$

for each singular curve centre $\Gamma_i$. Its possible irreducible root systems are $A_1,\ldots,A_5,D_4,D_5$.

At a general point of $\Gamma_i$, let $C_{i,v}$ be the exceptional curves in a transverse minimal resolution and $\mathsf C_i$ the positive Cartan matrix. Write

$$
n_i=(n_{i,v}),\qquad
\ell_i=(D_+\cdot C_{i,v}),\qquad
a_i=\mathsf C_i^{-1}\ell_i.
\tag{8}
$$

The entries of $\ell_i$ are nonnegative integers: $D_+$ contains no exceptional divisor, so it does not contain a general fibre component. The inverse Cartan matrix has nonnegative entries, hence $a_i\ge0$. The equations $\mathsf C_ia_i=\ell_i$ make $D^{\mathrm{num}}$ orthogonal to every exceptional fibre. The data are invariant under diagram monodromy, so the coefficients descend to the global exceptional primes and define (1).

Let $z_i=n_i-a_i$ and $Z=D-D^{\mathrm{num}}$. A general sufficiently ample slice avoids the finitely many nongeneric points of the centres. Its root intersection matrices give

$$
HD^{\mathrm{num}}Z=0,
\qquad
-HZ^2=\sum_i a_i^{\mathrm{base}}z_i^t\mathsf C_i z_i.
$$

Since $H^2Z=0$, one obtains the exact orthogonal decomposition

$$
\boxed{
\delta_H(D)
=\delta_H(D^{\mathrm{num}})
 +\sum_i a_i^{\mathrm{base}}z_i^t\mathsf C_i z_i.
}
\tag{9}
$$

The first term is nonnegative by Hodge index. This is why the Chern budget controls $n_i-a_i$, rather than $n_i$. Dropping the cross terms with $D_+$ would give an incorrect absolute estimate on the mixed exceptional part.

Combining (6), (7), and (9) gives the quantitative estimate

$$
\boxed{
\sum_i z_i^t\mathsf C_i z_i
\le\frac{3}{2(r-2)}\left(c-me+\frac{e^2}{V}\right).
}
\tag{10}
$$

## An absolute radius around the numerical pullback

The [positive-prime degree floor](minimum-selector-positive-prime-degree.md) gives $e\ge r-3$. On $0<e<V$ and for $m\ge3$, the expression $c-me+e^2/V$ decreases with $e$, and it decreases with $m$. Put $b=r-2$. The right side of (10) is therefore at most

$$
\frac{3}{2b}\left(c-3(b-1)+\frac{(b-1)^2}{V}\right)
=\frac32\left(9-\frac2V+\frac bV+
\frac{-2V+27+1/V}{b}\right).
\tag{11}
$$

For $V\ge730$ this last expression increases with $b$. Since $c<2V$ implies $b<V/3-2$, substitution of that upper endpoint yields

$$
\sum_i z_i^t\mathsf C_i z_i
<5+\frac{123V+81}{2V(V-6)}
<\frac{26}{5}.
\tag{12}
$$

The root estimates used next were explicitly calculated in [the pure-exceptional thickening theorem](exceptional-annihilator-finite-thickening.md#the-coefficient-and-total-height-bound): for the allowed diagrams,

$$
(\mathsf C_i^{-1})_{vv}\le3,
\qquad
\sum_i\mathbf1^t\mathsf C_i^{-1}\mathbf1\le30.
$$

Thus

$$
|z_{i,v}|^2
\le(\mathsf C_i^{-1})_{vv}\,z_i^t\mathsf C_i z_i
<\frac{78}{5}<16,
$$

proving (2). To handle the absolute coefficient sum, note that the Cartan off-diagonal entries are nonpositive, so

$$
|z_i|^t\mathsf C_i|z_i|\le z_i^t\mathsf C_i z_i.
$$

Cauchy–Schwarz for the direct sum of root forms consequently gives

$$
\left(\sum_{i,v}|z_{i,v}|\right)^2
\le30\sum_i z_i^t\mathsf C_i z_i<156.
\tag{13}
$$

Nearest-integer rounding changes each of the at most five geometric coefficients by at most $1/2$. Its total distance from the integral $n$ is therefore less than $25/2+5/2=15$, hence at most fourteen. Each individual rounded difference is an integer of absolute value less than $4+1/2$, hence at most four. This proves (3).

For ceiling rounding, the strict inequality $-4<n_E-a_E<4$ and integrality give

$$
\lceil a_E\rceil-4\le n_E\le\lceil a_E\rceil+3.
$$

This proves (4). Because the original defining section of $D$ annihilates $\xi$ and $D^{\mathrm{ceil}}+3E_{\mathrm{red}}-D$ is effective, multiplication by its defining section proves the stated annihilator consequence. It is a consequence for the original nonzero cohomology class, not merely for a root-lattice vector.

## What remains in the free-slice correction

On a sufficiently general free slice $S\in|2H|$, write $P=H|_S$ and $B=D|_S$. The null multiplicity appearing in [the free-slice estimate](free-slice-negative-tangent-cutoff.md#the-null-curve-correction) is exactly

$$
\ell_0(B)=2\sum_i a_i^{\mathrm{base}}\sum_vn_{i,v}.
\tag{14}
$$

Thus the exceptional correction is not solely the bounded radius in (12): it also contains the numerical-pullback coefficients $a_{i,v}=\mathsf C_i^{-1}\ell_i$. The ordinary local intersections $\ell_i=D_+\cdot C_{i,v}$ have not been bounded by this argument.

For example, (4) implies the valid comparison

$$
\ell_0(D|_S)
\le\ell_0(D^{\mathrm{ceil}}|_S)
 +6\sum_i a_i^{\mathrm{base}}N_i
\le\ell_0(D^{\mathrm{ceil}}|_S)+6c,
$$

where the final inequality follows from the orbifold Chern localization budget, whose charge at each centre exceeds its ADE rank. The first term is still present. Consequently this comparison does not contradict the necessary weight-three inequality $\ell_0(B)\ge e(1-e/V)$.

The semismall direct-image exclusion already handles a wholly exceptional annihilator on the established general representative. It does not remove the varying positive divisor $f_*D_+$ in the mixed branch. A new control on its numerical pullback, or a descent argument that eliminates its exceptional correction, is still required to obtain the whole source cutoff at weight three. The present result supplies a bounded exceptional neighbourhood around that precise remaining divisor and no longer leaves arbitrary excess HN multiplicity as an independent unknown.
