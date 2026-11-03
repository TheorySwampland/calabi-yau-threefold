# A positive localized count in ten variables

Date: 2026-11-01. Status: a new assembly of the retained geometric transfers and the stated ordinary analytic inputs, awaiting independent review. This note proves a positive asymptotic in an arbitrarily small fixed real box at a smooth full-Hessian zero of the ten-variable inherited cubic. It does not give a uniform ample-degree bound.

## Result

Let \(F\in\mathbf Z[x_1,\ldots,x_{10}]\) be a cubic with the package established for the auxiliary section in [core-ten-variable-section.md](core-ten-variable-section.md): geometric integrality and nonconicality, GIT semistability, Davenport goodness, no rational projective line, no rational singular point, and a birational Gauss map with full Hessian rank on a dense open subset of

\[
Y=\{F=0\}\subset\mathbf P^9_{\mathbf Q}.
\tag{1}
\]

These hypotheses concern the polynomial and its rational structure; its variable space need not be the divisor space of a second variety. Use the ten-variable exceptional-hyperplane conclusions of [core-restricted-cubic.md](core-restricted-cubic.md), the arbitrary fixed-space second moment of [core-binary-fiber.md](core-binary-fiber.md), and the frequency transfer of [core-frequency-stratification.md](core-frequency-stratification.md) together with [core-dual-count.md](core-dual-count.md).

Fix any nonzero real vector \(x_0\) satisfying

\[
F(x_0)=0,\qquad \nabla F(x_0)\ne0,
\qquad \det H_F(x_0)\ne0.
\tag{2}
\]

**Theorem.** There is a fixed positive integer \(W\) and a nonempty set of residue classes \(\Omega[W]\subset(\mathbf Z/W\mathbf Z)^{10}\) with the following property. Let \(\omega\in C_c^\infty(\mathbf R^{10})\) be nonnegative, supported in \([-1,1]^{10}\), with \(\omega(0)>0\). For every sufficiently small fixed \(\ell>0\), set

\[
w(y)=\omega((x_0-y)/\ell),
\qquad
N_w(P)=\sum_{\substack{x\in\mathbf Z^{10}\\F(x)=0\\x\bmod W\in\Omega[W]}}w(x/P).
\tag{3}
\]

Then

\[
\boxed{N_w(P)=\mathfrak S_\Omega\,J_w\,P^7+o(P^7),
\qquad \mathfrak S_\Omega>0,\quad J_w>0.}
\tag{4}
\]

The modulus and residue classes are fixed before \(P\) varies. The scale \(\ell\) may be made arbitrarily small and then fixed; constants may depend on it. In particular every sufficiently small neighborhood of \(x_0\) contains a nonzero rational zero of \(F\).

The argument transfers the analytic estimates of [Bonolis–Browning–Glas–Wang, *The Artin–Davenport conjecture on cubic forms*, arXiv:2610.08226v2](https://arxiv.org/html/2610.08226v2), treated as an ordinary new preprint input. It does not infer real approximation merely from that paper's existence theorem.

## Geometric input to the analytic estimates

Write \(V_r=\{x:\operatorname{rank}H_F(x)\le r\}\) with its reduced structure, and \(I=\{(x,y):H_F(x)y=0\}\). The weight arguments in BBGW Lemmas 3.9 and 3.11 use semistability, once that property is supplied. Together with full generic Hessian rank they give, in ten variables,

\[
\begin{gathered}
\dim\operatorname{Sing}Y\le4,
\qquad \dim I\le12,
\qquad \dim I|_{\operatorname{Sing}(\widehat Y)\times\mathbf A^{10}}\le11,\\
\dim V_r\le\min\{r+2,9\}\quad(1\le r\le9),
\qquad V_0=V_1\cap\widehat Y=\{0\},\\
\dim(V_r\cap\widehat Y)\le\min\{2r-2,8\}\quad(1\le r\le9).
\end{gathered}
\tag{5}
\]

For the final bound when \(r\ge8\), full generic Hessian rank makes this a proper closed subset of the nine-dimensional affine cubic. The smaller-rank bounds are the direct weight bounds. Davenport goodness is the separately retained arithmetic estimate on integer Hessian-rank strata; a geometric bound \(\dim V_r\le r\) is not being assumed.

The exact analytic dependency is as follows.

| Source step | Input retained here |
| --- | --- |
| BBGW Lemma 5.2 and Proposition 5.1 | Geometric integrality, \(\dim\operatorname{Sing}Y\le4\), and \(\dim(V_2\cap\widehat Y)\le2\); these give the good-prime hyperplane-section estimates, including the allowed conical sections. |
| Lemmas 6.1–6.8 | Absolute convergence of the ordinary singular series, goodness, and the rank-locus and incidence bounds in (5). |
| Lemma 7.7 | The same rank-locus dimensions, with the finite exceptional-prime set enlarged as required by the Smith-lifting argument. |
| Lemma 8.4 | Fixed compact open neighborhoods of smooth full-Hessian zeros at the finitely many exceptional primes. |
| Proposition 10.9 | The corrected frequency partition, the second-moment input, and the ordinary-dual Pila estimate; the two linked frequency notes supply the same final weighted cube-free envelope. |

The exceptional-hyperplane statements needed in that partition are exactly \(B_4(\mathbf Q)\) finite, \(B_5(\mathbf Q)=\varnothing\), \(\dim B_4\le3\), \(\dim B_5\le2\), and \(B_6=\varnothing\). They are supplied by the arbitrary-restriction theorem, not by assuming that every restriction contains an ample vector. The §9 moment applies to every fixed rational codimension-two frequency space, including the pure-cube binary case. Thus the original assumption \(Y(\mathbf Q)=\varnothing\) is not used in these transferred inputs.

## A single rational point for every finite prime

The ordinary ten-variable existence theorem gives a rational point on \(Y\). It is smooth because \(Y\) has no rational singular point. The unirationality and rational-density argument fixed in [core-gauss-map.md](core-gauss-map.md#rational-point-and-zariski-density) then lets us choose a rational point in the nonempty full-Hessian locus. Clear denominators and divide the coordinates by their greatest common divisor to obtain

\[
\xi\in\mathbf Z^{10}\text{ primitive},
\qquad F(\xi)=0,
\qquad \nabla F(\xi)\ne0,
\qquad \det H_F(\xi)\ne0.
\tag{6}
\]

This same vector is a primitive smooth full-Hessian zero over every \(\mathbf Q_p\). It need not lie in the chosen real box. Its role is to give positive finite local factors and controlled local neighborhoods; the real weight will select the desired real component independently.

Fix \(0<\gamma<1/96\). Choose a Smith-lifting loss parameter \(\eta_0>0\) sufficiently small relative to \(1/96-\gamma\), and take a finite prime set \(S\) large enough for the good-prime estimates and all spreading statements. It may be enlarged by any other fixed finite exceptional set. For each \(p\in S\), choose \(M_p\ge1\) sufficiently large that on

\[
B_p=\xi+p^{M_p}\mathbf Z_p^{10}
\]

one fixed nonzero component of \(\nabla F(\xi)\) and \(\det H_F(\xi)\) have constant finite valuations. All points of this ball are primitive. Put

\[
\Omega_p=\mathbf Z_p^\times B_p,
\qquad W=\prod_{p\in S}p^{M_p}.
\tag{7}
\]

The sets \(\Omega_p\) are compact open, invariant under unit scaling, and determined modulo \(p^{M_p}\). Homogeneity preserves the gradient and determinant valuations under unit scaling. The Chinese remainder theorem defines \(\Omega[W]\).

## Positive localized singular series

For \(q\ge1\), let \(m_q=\operatorname{lcm}(q,W)\) and define

\[
S_{q,W}(v)=
\sum_{a\in(\mathbf Z/q\mathbf Z)^\times}
\sum_{\substack{x\bmod m_q\\x\bmod W\in\Omega[W]}}
e_q(aF(x))e_{m_q}(v\cdot x).
\tag{8}
\]

For \(W=1\) this is the usual \(S_q(v)\). The ordinary primary convergence input is [Bernert, *The singular series of a cubic form in many variables and a new proof of Davenport's Shrinking Lemma*, Theorem 1](https://doi.org/10.1112/blms.13221), with [the arithmetic definition of its geometric condition and theorem in the author version](https://arxiv.org/html/2310.02036#S2). Its hypothesis is precisely the integer rank-stratum estimate of Davenport goodness, in at least ten variables. It gives

\[
\sum_{q\ge1}q^{-10}|S_q(0)|<\infty.
\tag{9}
\]

The usual local factors \(\chi_p\) are positive because (6) supplies a smooth local zero at every prime.

Unit invariance in (7) is the condition that retains the CRT multiplicativity in [BBGW Lemma 8.2](https://arxiv.org/html/2610.08226v2#S8). Their local Hessian estimate (8.5), with rank ten, gives

\[
|S_{p^k}^{\Omega_p}(v)|\ll_{F,p}p^{6k}.
\tag{10}
\]

For \(k\ge M_p\), this equals \(S_{p^k,p^{M_p}}(v)\); the remaining finitely many \(k\) are absorbed into the constant. The normalized local tails are therefore \(O_{F,p}(p^{-4k})\).

Consequently the localized singular series

\[
\mathfrak S_\Omega
=\sum_{q\ge1}m_q^{-10}S_{q,W}(0)
=\prod_{p\notin S}\chi_p\prod_{p\in S}\chi_{p,\Omega}
\tag{11}
\]

converges absolutely. For a modified prime, additive-character orthogonality gives the exact identity

\[
\begin{aligned}
\chi_{p,\Omega}
&=\sum_{k\ge0}p^{-10\max\{k,M_p\}}S_{p^k,p^{M_p}}(0)\\
&=\lim_{j\to\infty}p^{-9j}
\#\{x\bmod p^j:x\in\Omega_p[j],\ F(x)\equiv0\pmod{p^j}\}.
\end{aligned}
\tag{12}
\]

The \(k=0\) term is \(p^{-10M_p}\#\Omega_p[M_p]\), not one. A neighborhood of the smooth zero \(\xi\) lies in \(\Omega_p\), so the \(p\)-adic implicit function theorem makes the limit in (12) positive. Thus every modified factor is positive. Equation (9) and the finite replacement of factors prove \(\mathfrak S_\Omega>0\). This is the argument of BBGW Lemma 8.3 with all local-point hypotheses supplied by (6).

## Mixed modulus estimate

The squarefull argument contributes the cubefull average in BBGW Lemma 6.8. In ten variables its needed form is

\[
\sum_{\substack{r\sim C\\r\text{ cubefull}}}
\sum_{\substack{v\ne0\\|v-v_0|\le L}}|S_r(v)|
\ll_{F,\varepsilon}C^{32/5+\varepsilon}(L+C^{1/3})^{10}.
\tag{13}
\]

Its inputs are those in (5), goodness, and (9). The cube-root Smith average is BBGW Lemma 7.7; it uses those same geometric rank bounds after discarding the fixed finite prime set. At primes in \(S\), Lemma 8.4 applies to (7). Full rank improves its averaged bound to \(p^{9k}\), and in particular supplies the weaker rank-eight bound \(p^{28k/3}\) used in §11.

The corrected weighted cube-free bound from Proposition 10.9 is unchanged after the transfer in [core-frequency-stratification.md](core-frequency-stratification.md) and [core-dual-count.md](core-dual-count.md). The ordinary dual contributes to the same \(D^{59/6}(x+x^9)\) envelope, so the interpolation exponents in §11 remain unchanged.

These are exactly the four estimates combined in [BBGW Proposition 11.1](https://arxiv.org/html/2610.08226v2#S11). They yield, for the fixed modulus (7), every \(\varepsilon>0\), and every shifted box,

\[
\sum_{q\sim R}\sum_{\substack{v\in\mathbf Z^{10}\setminus\{0\}\\|v-v_0|\le L}}
|S_{q,W}(v)|
\ll_{F,\gamma,\varepsilon}
(LR+|v_0|)^\varepsilon
(L+R^{1/3})^{10}R^{20/3-\gamma}.
\tag{14}
\]

Here \(L,R\ge1/2\). The modulus depends on \(F,\gamma\), not on \(v_0,L,R,\varepsilon\) or the later counting parameter \(P\). The proof of §11 after these four inputs is CRT decomposition and interpolation; it makes no additional appeal to the absence of rational points.

## Arbitrarily small fixed real support

Choose a coordinate with \(F_1(x_0)\ne0\), permuting coordinates if necessary. Since \(H_F(x_0)\) is invertible, the gradient map is a local diffeomorphism near \(x_0\). Shrink its neighborhood so that the gradient map and its inverse have bounded derivatives and the absolute Hessian determinant stays bounded below. Choose \(\ell\) so small that the doubled box

\[
|y-x_0|\le2\ell
\tag{15}
\]

lies in that neighborhood, has \(|F_1(y)|\) bounded below, and avoids the origin. Every smaller fixed \(\ell\) is equally admissible. This is precisely the real input to BBGW §2.5 and §12. No specified real component other than the one containing \(x_0\) enters their estimates.

Write

\[
J_w(t)=\int_{\mathbf R^{10}}w(y)e(tF(y))\,dy.
\]

The coordinate change \(y\mapsto(F(y),y_2,\ldots,y_{10})\) and integration by parts show that \(J_w(t)\) is Schwartz. Fourier inversion gives

\[
J_w:=\int_{\mathbf R}J_w(t)\,dt
=\int_{F(y)=0}\frac{w(y)}{|F_1(y)|}\,dy_2\cdots dy_{10}>0.
\tag{16}
\]

The positivity uses \(w(x_0)>0\), smoothness, and nonnegativity of the weight. Full Hessian rank is needed for the nonzero-frequency estimate, not for this positivity calculation.

## Zero frequency and the remainder

Use the smooth delta-method formula in [BBGW Proposition 12.1](https://arxiv.org/html/2610.08226v2#S12) with \(Q=P^{3/2}\), followed by Poisson summation modulo \(m_q\). Its zero-frequency contribution \(M(P)\) satisfies

\[
M(P)=\mathfrak S_\Omega J_wP^7+o(P^7).
\tag{17}
\]

For precision, set \(a_q=m_q^{-10}S_{q,W}(0)\). BBGW Lemma 12.2 bounds the normalized main-term error by a constant times

\[
Q^{-1/2}\sum_{q\ge1}|a_q|
+\sum_{q>Q^{1/2}}|a_q|,
\tag{18}
\]

which tends to zero by the absolute convergence in (11). A quantitative rate for the singular-series tail is unnecessary.

For the remaining Poisson frequencies, let \(q\sim R\) and \(|\theta|\sim\phi\), and use the notation

\[
V=RP^{-1}\max\{1,\phi P^3\},
\qquad V_0=RP^{-1}\max\{1,\sqrt{\phi P^3}\}.
\tag{19}
\]

The gradient chart (15) gives the oscillatory-integral volume bounds in BBGW Lemmas 12.3–12.5 with \(\rho=10\). Their shifted-box averaging uses \(L\asymp R^{1/3}\) and the complete-sum estimate (14). Thus Proposition 12.7 has

\[
b=20/3-\gamma,
\qquad
\Delta=\min\{\rho/4-3/2,\rho/2-1,20/3-b\}
=\gamma>0.
\tag{20}
\]

Choose the separate delta-method parameter \(\eta_\delta\in(0,1/12)\) and then \(\varepsilon>0\) sufficiently small relative to \(\gamma\). These choices occur after fixing \(W\); \(\eta_\delta\) is not the Smith-lifting loss \(\eta_0\). The contribution \(E(P;R,\phi)\) of the nonzero frequencies in each dyadic range obeys

\[
E(P;R,\phi)
\ll\min\{1,\phi P^3\}
\left(1+P^{7+O(\eta_\delta+\varepsilon)-\gamma}\right).
\tag{21}
\]

There are \(O(\log P)\) relevant \(R\)-ranges. The \(\phi\)-ranges above \(P^{-3}\) cost another logarithm, while those below \(P^{-3}\) sum geometrically because of the prefactor in (21). After making \(\eta_\delta,\varepsilon\) small, their total is \(o(P^7)\). The delta-method truncation error is negligible by choosing its smoothing order sufficiently large. Therefore

\[
N_w(P)=M(P)+o(P^7).
\tag{22}
\]

Equations (17) and (22) prove (4).

## Consequence and scope

The proof holds for the inherited auxiliary ten-variable package; it never requires that the variable space itself parametrize divisors on a new variety. It also permits any sufficiently small fixed real neighborhood at the chosen full-Hessian smooth point. For all sufficiently large \(P\), positivity of (4) gives an integral vector \(x\ne0\) with \(x/P\) in that neighborhood. Taking \(P\) to be an integer makes \(x/P\) a rational zero there.

Consequently a real patch of the cubic containing such a point cannot be rationally empty under the stated package. Applying this to the actual boundary patch produced by the ten-variable-section argument is a separate geometric corollary. The result proves local rational approximation in that patch, not a uniform height bound for the first rational point, a uniform ample Cartier degree, or unrestricted deformation finiteness.
