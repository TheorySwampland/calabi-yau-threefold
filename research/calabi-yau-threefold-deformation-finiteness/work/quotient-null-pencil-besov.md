# A weighted fractional estimate for the Green pencil

Date: 2026-10-16. Status: a new estimate for the actual absolutely continuous Green pencil. Hölder potentials and the zero squares of three positive rank-one members give a quantitative translation defect. On each nondegenerate truncation this controls the projective pencil, including its relative coefficients, in a weighted fractional seminorm of every order \(s<\alpha/2\). The common scalar amplitude remains uncontrolled.

## Setting

Assume that the continuous potential quotient is a point, and use the accepted absolute-continuity and conic classification in [quotient-null-pencil-ellipticity.md](quotient-null-pencil-ellipticity.md). Work in a holomorphic coordinate ball with the constant Kähler form
\[
h_0=i\sum_{k=1}^3dz_k\wedge d\bar z_k,
\qquad dV_0=h_0^3/6.
\]
The coefficient density of the closed pencil is, almost everywhere,
\[
\ell(x)(M)=A(x)MA(x)^*,
\qquad M\in\operatorname{Sym}_2(\mathbf R),
\tag{1}
\]
where either \(A(x)=0\) or \(\operatorname{rank}_{\mathbf C}A(x)=2\). Its common phase is immaterial. All densities and integrals below are relative to the fixed coordinates and smooth volume; no new regularity of \(A\) is assumed.

Put
\[
q_1=(1,0)^{\mathsf T},\qquad
q_2=(0,1)^{\mathsf T},\qquad
q_3=(1,1)^{\mathsf T},
\qquad U_j=L(q_jq_j^{\mathsf T}).
\tag{2}
\]
The full positive cone of the accepted pencil makes each \(U_j\) positive and closed, with a local plurisubharmonic potential \(u_j\in C^\alpha\) for one common \(0<\alpha\le1\). The pencil wedge identities give
\[
U_j^2=0
\tag{3}
\]
as Bedford–Taylor currents. The coefficient matrix of \(U_j\) is \((Aq_j)(Aq_j)^*\).

## The translation defect of one member

Let \(U=dd^cu\ge0\) have absolutely continuous coefficients, \(u\in C^\alpha\), and \(U^2=0\). Write \(U_h(x)=U(x+h)\) for translation in the fixed coordinates. If \(B_{4r}\) lies in the coordinate ball and \(|h|<r\), then
\[
\boxed{\displaystyle
\int_{B_r}\bigl(U(x)\wedge U(x+h)\wedge h_0\bigr)_{\mathrm{pt}}
\le C r^{-2}[u]_{C^\alpha(B_{4r})}|h|^\alpha
\int_{B_{3r}}U\wedge h_0^2.}
\tag{4}
\]
The subscript denotes the algebraic wedge of coefficient densities. Its equality with the Bedford–Taylor product is not asserted.

**Proof.** Choose \(0\le\chi\le1\), equal to one on \(B_r\), supported in \(B_{2r}\), with \(-Cr^{-2}h_0\le dd^c\chi\le Cr^{-2}h_0\). The bounded-potential product is positive. Its integration by parts gives
\[
\begin{aligned}
0\le\int\chi\,U\wedge U_h\wedge h_0
&=\int\chi\,U\wedge dd^c(u(\,\cdot+h)-u)\wedge h_0\\
&=\int(u(\,\cdot+h)-u)\,U\wedge dd^c\chi\wedge h_0.
\end{aligned}
\tag{5}
\]
Here the first equality uses \(U^2=0\). The last expression has absolute value bounded by the right side of (4).

To compare with the pointwise wedge, simultaneously mollify \(u\) and \(u(\,\cdot+h)\) by nonnegative radial kernels on a slightly larger ball. The smooth positive forms converge coefficientwise almost everywhere to \(U(x)\) and \(U(x+h)\), because those coefficients are \(L^1\). Their potentials converge uniformly; they may also be chosen decreasing by radial convolution. Their mixed products consequently converge weakly to the mixed Bedford–Taylor product, by [Bedford–Taylor, *A new capacity for plurisubharmonic functions*, Theorem 2.1](https://www.math.stonybrook.edu/~ebedford/PapersForM655/BTNewCapacity.pdf).

The smooth wedge densities are nonnegative. Fatou's lemma, with the fixed nonnegative cutoff \(\chi\), therefore gives
\[
\int\chi\,(U\wedge U_h\wedge h_0)_{\mathrm{pt}}
\le\int\chi\,U\wedge U_h\wedge h_0.
\tag{6}
\]
This proves both the needed integrability and (4). It uses only a lower bound for the Bedford–Taylor product, not an identification of arbitrary absolutely continuous products. \(\square\)

For vectors \(a,b\in\mathbf C^3\), the rank-one forms satisfy the algebraic identity
\[
(ia\wedge\bar a)\wedge(ib\wedge\bar b)\wedge h_0
=|a\wedge b|^2dV_0,
\qquad |a\wedge b|^2=|a|^2|b|^2-|a^*b|^2,
\tag{7}
\]
where vectors are identified with their coordinate \((1,0)\)-covectors. Thus (4) controls an actual angle defect of the rank-one densities.

## Algebraic coercivity modulo a scalar

For matrices \(A,B\in\operatorname{Mat}_{3\times2}(\mathbf C)\), define
\[
\Gamma(A,B)=\sum_{j=1}^3|Aq_j\wedge Bq_j|^2,
\qquad \ell_A(M)=AMA^*.
\tag{8}
\]
Fix any Euclidean norm on the finite-dimensional pencil space.

**Lemma.** For each \(\kappa>0\), there is \(C_\kappa<\infty\) such that
\[
\boxed{\displaystyle
|\ell_A-\ell_B|^2\le C_\kappa\Gamma(A,B)}
\tag{9}
\]
whenever \(\|A\|_F=\|B\|_F=1\) and the smaller singular value of \(A\) is at least \(\kappa\). No lower singular-value bound on \(B\) is required.

**Proof.** Write \(A=(a,b)\), with \(a,b\) independent. If \(\Gamma(A,B)=0\), its first two terms give \(B=(z_1a,z_2b)\). The third term then gives \((z_2-z_1)a\wedge b=0\), so \(B=zA\). The norm condition makes \(|z|=1\), and \(\ell_B=\ell_A\).

The same computation for an arbitrary matrix \(C\) shows that the complex-linear map
\[
C\longmapsto(Aq_j\wedge Cq_j)_{j=1}^3
\tag{10}
\]
has kernel exactly \(\mathbf C A\). Uniformly for unit matrices with smaller singular value at least \(\kappa\), this map is bounded below on the complex orthogonal complement of \(A\), by compactness. In particular, writing \(B=zA+C\) with \(C\perp A\), one has
\[
\Gamma(A,B)\ge c_\kappa\|C\|_F^2,
\qquad |z|^2+\|C\|_F^2=1.
\]
Choose the phase \(e^{i\theta}=z/|z|\) when \(z\ne0\), and any phase otherwise. Then
\[
\|B-e^{i\theta}A\|_F^2
=2(1-|z|)\le2(1-|z|^2)=2\|C\|_F^2.
\]
The map \(A\mapsto\ell_A\) is Lipschitz on the unit sphere and invariant under the common phase. These two bounds prove (9). \(\square\)

The normalization is essential. Without it, \(B=zA\) has zero defect for every scalar \(z\), even when \(\ell_B\ne\ell_A\).

## The weighted translation estimate

Define the scalar density and normalized shape by
\[
\tau(x)=\operatorname{tr}\ell(x)(I)=\|A(x)\|_F^2,
\qquad
F(x)=\frac{\ell(x)}{\tau(x)}\quad\text{when }\tau(x)>0,
\tag{11}
\]
and set \(F=0\) where \(\tau=0\). The normalized shapes are uniformly bounded, and \(\tau\in L^1_{\mathrm{loc}}\). Put
\[
E_\kappa=
\left\{x:\tau(x)>0,\quad
s_{\min}(A(x))\ge\kappa\sqrt{\tau(x)}\right\}.
\tag{12}
\]
These are gauge-independent measurable sets, and their union as \(\kappa\downarrow0\) is the nonzero carrier, up to null sets.

Apply (9) to \(A(x)/\sqrt{\tau(x)}\) and \(A(x+h)/\sqrt{\tau(x+h)}\). If the latter density is zero, both sides below are zero. Combining (4), (7), and (9) gives
\[
\boxed{\displaystyle
\int_{B_r\cap E_\kappa}
\tau(x)\tau(x+h)|F(x+h)-F(x)|^2\,dV_0(x)
\le C_\kappa\,\mathcal H_r\,r^{-2}|h|^\alpha,
\quad |h|<r,}
\tag{13}
\]
where the finite local quantity is
\[
\mathcal H_r=
\sum_{j=1}^3 [u_j]_{C^\alpha(B_{4r})}
\int_{B_{3r}}U_j\wedge h_0^2.
\tag{14}
\]
Only the first endpoint in (13) needs the nondegeneracy bound. This is a weighted translation estimate of Besov order \(\alpha/2\) for the projective pencil.

## The fractional seminorm

**Theorem.** For every \(0<s<\alpha/2\),
\[
\boxed{\displaystyle
\int_{B_r\cap E_\kappa}\int_{B_r}
\frac{\tau(x)\tau(y)|F(x)-F(y)|^2}
{|x-y|^{6+2s}}\,dV_0(y)\,dV_0(x)<\infty.}
\tag{15}
\]

**Proof.** For \(|x-y|<r\), set \(h=y-x\), apply (13), and integrate in \(h\). The radial integral is
\[
\int_0^r \rho^{\alpha-2s-1}\,d\rho
=\frac{r^{\alpha-2s}}{\alpha-2s}<\infty.
\]
For \(|x-y|\ge r\), boundedness of \(F\) and \(\tau\in L^1(B_r)\) give a bound by \(Cr^{-6-2s}(\int_{B_r}\tau)^2\). In particular, the left side of (15) is bounded by
\[
\frac{C_\kappa}{\alpha-2s}\mathcal H_r r^{\alpha-2s-2}
+Cr^{-6-2s}\left(\int_{B_r}\tau\,dV_0\right)^2.
\tag{16}
\]
\(\square\)

For \(m>0\), let \(E_{\kappa,m}=E_\kappa\cap\{\tau\ge m\}\). Removing the two density weights on pairs in this set gives the genuine unweighted consequence
\[
\int_{B_r\cap E_{\kappa,m}}\int_{B_r\cap E_{\kappa,m}}
\frac{|F(x)-F(y)|^2}{|x-y|^{6+2s}}\,dV_0(y)\,dV_0(x)<\infty.
\tag{17}
\]
This is a Gagliardo seminorm on the indicated measurable set. It does not assert that extension by zero belongs to an ambient fractional Sobolev space: pairs crossing the boundary of the set are not controlled by (17).

**Corollary.** Fix \(0<s<\alpha/2\). At almost every point \(x\) of the nonzero carrier, the normalized shape has the weighted quadratic-mean rate
\[
\frac{\displaystyle\int_{B_\rho(x)}
 \tau(y)|F(y)-F(x)|^2\,dV_0(y)}
{\displaystyle\int_{B_\rho(x)}\tau(y)\,dV_0(y)}
\le C_x\rho^{2s}
\tag{18}
\]
for all sufficiently small \(\rho>0\), with a finite point-dependent constant.

**Proof.** Apply Fubini to (15), then exhaust the carrier by the sets \(E_\kappa\) and coordinate balls. At almost every carrier point \(x\), one obtains
\[
J_s(x):=\int
\frac{\tau(y)|F(y)-F(x)|^2}{|x-y|^{6+2s}}\,dV_0(y)<\infty
\]
over some fixed neighborhood of \(x\). The numerator of (18) is at most \(J_s(x)\rho^{6+2s}\). At a Lebesgue point of the positive finite density \(\tau(x)\), the denominator is at least \(c\,\tau(x)\rho^6\) for all sufficiently small \(\rho\). These two estimates give (18). \(\square\)

The center-dependent rate (18) is an approximate regularity statement on the carrier. Its constants are not uniform on a neighborhood, and it does not bound the scalar density.

## Scope of the gain

The estimate uses the actual closed currents, their Hölder potentials, and their zero Bedford–Taylor squares. It controls both the rank-one directions and the relative coefficients of the finite pencil after removing one common scalar. It is stronger than the separate assertion that the coefficient densities have Lebesgue values almost everywhere.

The scalar \(\tau\) remains only \(L^1\), and (8) vanishes on scalar multiples. The nondegenerate sets in (12) and (17) are measurable; no neighborhood is shown to lie inside one of them. Consequently (15) does not provide unweighted VMO for the full coefficient pencil, an essential-oscillation bound, an open carrier, or continuity. No ambient extension or amplitude estimate is implicit in the weighted fractional conclusion.
