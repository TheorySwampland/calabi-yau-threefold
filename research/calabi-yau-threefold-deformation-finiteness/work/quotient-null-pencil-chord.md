# Quantitative chord coercivity for the congruence pencil

Date: 2026-10-16. Status: a new pointwise algebraic estimate for the closed-pencil symbol. Two rank-conditioned endpoints admit a uniform chord bound with arbitrary nonnegative amplitudes, including zero. The proof gives an explicit \(\kappa^4\) lower bound and works uniformly as the endpoints coincide. Conditioning only one endpoint requires control of the other endpoint's relative amplitude. The power four is not asserted optimal.

## Norm and symbol

For \(A\in\operatorname{Mat}_{3\times2}(\mathbf C)\), write
\[
P_A(M)=AMA^*,
\qquad M\in\operatorname{Sym}_2(\mathbf R).
\]
Use the fixed source basis
\[
M_1=E_{11},\qquad M_2=E_{22},\qquad
M_3=E_{12}+E_{21}
\]
and the coefficient norm
\[
|P|^2=\sum_{i=1}^3\|P(M_i)\|_F^2.
\tag{1}
\]
The target Hermitian matrix \(H\) represents the real form
\[
\omega_H=i\sum_{j,k=1}^3H_{j\bar k}\,dz_j\wedge d\bar z_k.
\]
Real forms and real covectors are measured with the Euclidean metric \(\sum_j(dx_j^2+dy_j^2)\). Thus
\[
|\sigma_{\mathscr D}(\xi)P|^2
=\sum_{i=1}^3|\xi\wedge\omega_{P(M_i)}|^2,
\tag{2}
\]
where \(\mathscr D\) applies the exterior derivative to each pencil member.

For a nonzero real covector \(\xi\), let \(\zeta\in\mathbf C^3\) be the unit coefficient vector in its complex \((1,0)\) direction. Define the orthogonal projection
\[
\mathcal T_\zeta H
=H-(\zeta^*H\zeta)\zeta\zeta^*,
\tag{3}
\]
and apply it componentwise to pencils. A unitary coordinate change reduces the calculation to \(\xi=|\xi|dx_1\), \(\zeta=e_1\). The entries with both indices greater than one contribute their full form norm to (2); an off-diagonal entry with one index equal to one contributes half its full form norm. Consequently
\[
\boxed{\displaystyle
\sqrt2\,|\xi|\,|\mathcal T_\zeta P|
\le |\sigma_{\mathscr D}(\xi)P|
\le2|\xi|\,|\mathcal T_\zeta P|.}
\tag{4}
\]
In particular, the scalar \(\zeta\zeta^*\) component of each member is exactly the symbol kernel.

## An explicit factor estimate

Put
\[
q_1=e_1,\quad q_2=e_2,\quad q_3=e_1+e_2,
\qquad
\Gamma(A,B)=\sum_{j=1}^3|Aq_j\wedge Bq_j|^2.
\tag{5}
\]
All distances between factor matrices below use the Frobenius norm.

**Lemma.** If \(A\) has complex rank two, then for every \(B\),
\[
\boxed{\displaystyle
\Gamma(A,B)\ge\frac25\,s_{\min}(A)^2
\operatorname{dist}(B,\mathbf C A)^2.}
\tag{6}
\]

**Proof.** Write \(B=AT+N\), with every column of \(N\) orthogonal to \(\operatorname{im}A\). For each real \(q\), the two summands
\[
Aq\wedge ATq,\qquad Aq\wedge Nq
\]
lie in orthogonal subspaces of \(\Lambda^2\mathbf C^3\). The normal contribution satisfies
\[
\sum_j|Aq_j\wedge Nq_j|^2
=\sum_j|Aq_j|^2|Nq_j|^2
\ge s_{\min}(A)^2\|N\|_F^2.
\tag{7}
\]

Let \(d_A=s_{\max}(A)s_{\min}(A)\). The contribution in \(\Lambda^2\operatorname{im}A\) is
\[
d_A^2\bigl(
|t_{21}|^2+|t_{12}|^2+
|t_{21}-t_{12}+t_{22}-t_{11}|^2\bigr).
\tag{8}
\]
Writing \(u=t_{21}\), \(v=-t_{12}\), \(w=t_{22}-t_{11}\), the quantity in parentheses is \(G=|u|^2+|v|^2+|u+v+w|^2\). Since \(|w|^2\le3G\),
\[
\operatorname{dist}(T,\mathbf CI)^2
=|u|^2+|v|^2+\tfrac12|w|^2
\le\tfrac52G.
\tag{9}
\]
Also
\[
\operatorname{dist}(AT,\mathbf CA)
\le s_{\max}(A)\operatorname{dist}(T,\mathbf CI).
\]
Equations (8)–(9) therefore bound the plane contribution below by
\[
\tfrac25s_{\min}(A)^2
\operatorname{dist}(AT,\mathbf CA)^2.
\]
Add (7), using the orthogonal decomposition of the distance from \(B\) to \(\mathbf CA\). \(\square\)

## The angle defect of a chord

**Lemma.** For every \(A,B,\zeta\),
\[
\boxed{\displaystyle
\Gamma(A,B)\le
12\,|P_A-P_B|\,|\mathcal T_\zeta(P_A-P_B)|.}
\tag{10}
\]

**Proof.** For \(H=ww^*-zz^*\), its second elementary symmetric function is
\[
\sigma_2(H)=-|w\wedge z|^2.
\]
Write \(H=c\zeta\zeta^*+E\), where \(E=\mathcal T_\zeta H\). Then
\[
\sigma_2(H)=c\,\operatorname{tr}E+\sigma_2(E).
\]
Here \(|\operatorname{tr}E|\le\sqrt2\|E\|_F\), \(|c|\le\|H\|_F\), and
\[
|\sigma_2(E)|\le\tfrac32\|E\|_F^2.
\]
Since \(E\) is an orthogonal projection of \(H\),
\[
|w\wedge z|^2\le3\|H\|_F\|E\|_F.
\tag{11}
\]
Apply (11) to \(w=Aq_j,z=Bq_j\) and use Cauchy–Schwarz. The linear evaluation map from the three source-basis values to the three \(q_jq_j^{\mathsf T}\) values is
\[
(H_1,H_2,H_3)\longmapsto(H_1,H_2,H_1+H_2+H_3).
\]
Its squared operator norm is \(2+\sqrt3<4\). The two factors after Cauchy–Schwarz are therefore at most \(2|P_A-P_B|\) and \(2|\mathcal T_\zeta(P_A-P_B)|\). This proves (10). \(\square\)

## A single conditioned ray

**Lemma.** With \(r=\|A\|_F\),
\[
|\mathcal T_\zeta P_A|
\ge\tfrac14 r\,s_{\min}(A),
\qquad
|P_A|\le\sqrt3\,r^2.
\tag{12}
\]
Thus, if \(s_{\min}(A)\ge\kappa r\),
\[
|P_A|\le7\kappa^{-1}|\mathcal T_\zeta P_A|.
\tag{13}
\]

**Proof.** Choose \(\zeta=e_1\) and split \(A\) into its first row \(a=(a_1,a_2)\) and the remaining matrix \(C=(c_1,c_2)\). Then \(r^2=|a|^2+\|C\|_F^2\). The transverse diagonal blocks give
\[
|\mathcal T_\zeta P_A|
\ge\frac1{\sqrt2}\|CC^*\|_F
\ge\tfrac12\|C\|_F^2.
\tag{14}
\]
The off-diagonal blocks include the three rows
\[
a_1c_1^*,\qquad a_2c_2^*,\qquad
a_1c_2^*+a_2c_1^*.
\]
Their squared norms sum to at least \(\tfrac12|a|^2\|C\|_F^2\). Each occurs with its Hermitian transpose, so
\[
|\mathcal T_\zeta P_A|\ge |a|\,\|C\|_F.
\tag{15}
\]
One has \(\|C\|_F\ge s_{\min}(A)\): choose a unit complex vector in \(\ker a\) and apply \(A\) to it. If \(\|C\|_F\ge r/\sqrt2\), (14) gives the first bound in (12). Otherwise \(|a|\ge r/\sqrt2\), and (15) gives it. The upper bound in (12) follows from \(\|M_i\|_{\mathrm{op}}=1\). Since \(4\sqrt3<7\), (13) follows. \(\square\)

## Uniform chord bound with arbitrary amplitude

**Theorem.** Suppose \(A\ne0\),
\[
s_{\min}(A)\ge\kappa\|A\|_F,\qquad
\|B\|_F\le K\|A\|_F,
\qquad 0<\kappa\le1/\sqrt2.
\tag{16}
\]
Then, for every real covector \(\xi\),
\[
\boxed{\displaystyle
|\sigma_{\mathscr D}(\xi)(P_A-P_B)|
\ge
2^{-17}\frac{\kappa^4}{1+K^2}
|\xi|\,|P_A-P_B|.}
\tag{17}
\]
No rank condition on \(B\) is needed for this assertion. In terms of the trace amplitudes \(\tau_A=\operatorname{tr}P_A(I)=\|A\|_F^2\) and \(\tau_B=\operatorname{tr}P_B(I)\), one may take \(K^2=\tau_B/\tau_A\).

**Proof.** It suffices to take \(\xi\ne0\) and \(P_A\ne P_B\). Put
\[
R=|P_A-P_B|,
\qquad \eta=|\mathcal T_\zeta(P_A-P_B)|,
\qquad r=\|A\|_F,\quad b=\|B\|_F.
\]
Orthogonally project the factor matrix onto the complex line through \(A\):
\[
B=zA+C,\qquad C\perp A.
\]
Equations (6) and (10) imply
\[
\|C\|_F^2
\le30\kappa^{-2}r^{-2}R\eta.
\tag{18}
\]
Write \(P_B=|z|^2P_A+J\). For each source-basis matrix, expansion of this quadratic map gives
\[
|J|\le\sqrt3\bigl(2|z|r\|C\|_F+\|C\|_F^2\bigr)
\le4b\|C\|_F,
\]
where \(b^2=|z|^2r^2+\|C\|_F^2\) was used. Hence
\[
|J|\le22K\kappa^{-1}\sqrt{R\eta}.
\tag{19}
\]
By (13) and the fact that \(\mathcal T_\zeta\) is a contraction,
\[
\begin{aligned}
R
&\le |1-|z|^2|\,|P_A|+|J|\\
&\le7\kappa^{-1}\eta+
(7\kappa^{-1}+1)|J|\\
&\le7\kappa^{-1}\eta+
176K\kappa^{-2}\sqrt{R\eta}.
\end{aligned}
\tag{20}
\]
For \(x=\eta/R\), this says
\[
1\le7\kappa^{-1}x+176K\kappa^{-2}\sqrt x.
\tag{21}
\]
If the first term is at least \(1/2\), then \(x\ge\kappa/14\). Otherwise, when \(K>0\),
\[
x\ge\frac{\kappa^4}{352^2K^2}.
\]
For \(K=0\), the first case necessarily applies. Since \(352^2=123904<2^{17}\) and \(\kappa\le1\), in all cases
\[
\eta\ge2^{-17}\frac{\kappa^4}{1+K^2}R.
\]
Use (4), dropping its factor \(\sqrt2>1\), to obtain (17). \(\square\)

**Corollary.** Suppose each of \(A,B\) is either zero or satisfies
\[
s_{\min}(A)\ge\kappa\|A\|_F,\qquad
s_{\min}(B)\ge\kappa\|B\|_F
\]
at its nonzero endpoint. Then
\[
\boxed{\displaystyle
|\sigma_{\mathscr D}(\xi)(P_A-P_B)|
\ge2^{-18}\kappa^4|\xi|\,|P_A-P_B|.}
\tag{22}
\]
Indeed, unless both are zero, choose the endpoint with the larger factor norm as \(A\) in (17). Then \(K\le1\). There is no amplitude normalization or positive lower amplitude bound.

The estimates also cover \(P_A\) arbitrarily close to \(P_B\); their proof does not divide by the factor distance or invoke a compactness argument near the diagonal. Homogeneity treats unbounded amplitudes. These are pointwise symbol estimates and do not by themselves supply a variable-coefficient PDE regularity theorem.

## Necessary restrictions and the power of conditioning

Conditioning only one endpoint cannot give a uniform bound without controlling the other amplitude. Take
\[
A=(e_1,e_2),\qquad B_N=(Ne_1,e_2),
\qquad \xi=dx_1.
\]
The first endpoint has conditioning \(1/\sqrt2\), and both endpoints have rank two. Their difference has source-basis values
\[
(1-N^2)e_1e_1^*,\quad 0,\quad
(1-N)(e_1e_2^*+e_2e_1^*).
\]
Thus
\[
\frac{|\sigma_{\mathscr D}(\xi)(P_A-P_{B_N})|}
{|P_A-P_{B_N}|}
=
\frac{2(N-1)}
{\sqrt{(N^2-1)^2+2(N-1)^2}}
\longrightarrow0.
\tag{23}
\]

There is also unavoidable deterioration as the common rank conditioning tends to zero. For \(0<a\le1\), set
\[
A_a=(e_1,ae_2),\qquad
B_a=(2e_1,\tfrac a2e_2),\qquad
\kappa=a/\sqrt{17}.
\]
Both endpoints are \(\kappa\)-conditioned. Their cross-member difference is zero, while their two diagonal differences are
\[
-3e_1e_1^*,\qquad \tfrac34a^2e_2e_2^*.
\]
For \(\xi=dx_1\),
\[
\frac{|\sigma_{\mathscr D}(\xi)(P_{A_a}-P_{B_a})|}
{|P_{A_a}-P_{B_a}|}
\le\tfrac12a^2=\tfrac{17}{2}\kappa^2.
\tag{24}
\]
Consequently a universal conditioning-dependent constant cannot remain bounded away from zero or be bounded below by a fixed positive multiple of \(\kappa^p\) with \(p<2\). The lower bound \(\kappa^4\) in (22) is explicit and sufficient for uniform coercivity on a fixed conditioned sector; the interval between powers two and four is not resolved here.
