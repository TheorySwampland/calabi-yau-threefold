# A quadratic null Lagrangian for the Green pencil

Date: 2026-10-16. Status: a global algebraic inequality with unconditional consequences for the actual Green pencil. An explicit exterior quadratic form is nonnegative on every secant of the full congruence cone. Jensen's identity then identifies every Bedford–Taylor pencil product with its classical coefficient product. Hölder potentials give a fractional estimate for the full coefficient pencil, including its amplitude. On a whole ball where the rank is uniformly conditioned, the same quadratic form gives a Caccioppoli estimate and \(W^{1,2}\) regularity without any small angular range or amplitude bound. The actual pencil has not yet been shown to satisfy that whole-ball conditioning hypothesis.

## Setting

Use the absolutely continuous pencil from [quotient-null-full-pencil.md](quotient-null-full-pencil.md). In a holomorphic coordinate ball in \(\mathbf C^3\), set
\[
h_0=i\sum_{j=1}^3 dz_j\wedge d\bar z_j,
\qquad dV_0=h_0^3/6.
\]
For two complex covectors \(a,b\), write
\[
P_A=(U_A,V_A,C_A),\qquad A=(a,b),
\]
where
\[
U_A=i a\wedge\bar a,\qquad
V_A=i b\wedge\bar b,\qquad
C_A=i(a\wedge\bar b+b\wedge\bar a).
\tag{1}
\]
Thus \(P_A\) encodes the map \(M\mapsto AMA^*\) on real symmetric \(2\times2\) matrices. The actual coefficient triple takes values almost everywhere in
\[
\mathcal M\cup\{0\},\qquad
\mathcal M=\{P_A:\operatorname{rank}_{\mathbf C}A=2\},
\]
and all three component forms are distributionally closed. The first two components are positive and have local Hölder plurisubharmonic potentials; their sum is denoted by \(S\).

On the real vector space of triples of real \((1,1)\)-forms, define the quadratic scalar form
\[
q_K(U,V,C)\,dV_0
=\bigl[-K(U\wedge U+V\wedge V)
-C\wedge C-U\wedge V\bigr]\wedge h_0.
\tag{2}
\]
This quadratic form is indefinite on the ambient vector space. Its useful positivity is a consequence of the nonlinear pencil constraint. On an individual conic value,
\[
q_K(P_A)=\|a\wedge b\|^2,
\tag{3}
\]
independently of \(K\).

## Global secant inequality

**Theorem.** For \(K\ge3/2\),
\[
q_K(P_A-P_B)\ge0
\tag{4}
\]
for arbitrary complex \(3\times2\) matrices \(A,B\), including degenerate matrices. If \(K>3/2\), either matrix has complex rank two, and equality holds in (4), then \(P_A=P_B\).

**Proof.** Write \(A=(a,b)\) and \(B=(c,d)\). Restrict the four covectors to a fixed coordinate complex two-plane, and use the scalar minor notation
\[
A_0=a\wedge b,\quad B_0=c\wedge d,\quad
p=a\wedge c,\quad q=b\wedge d,\quad
x=a\wedge d,\quad y=b\wedge c.
\tag{5}
\]
Here each expression is a complex scalar in the fixed unit area coordinate. Put
\[
u=x+y,\qquad v=x-y,\qquad r=p+q,\qquad s=p-q.
\]
The Plücker identity is
\[
A_0B_0-pq+xy=0,
\]
or equivalently
\[
v^2=4A_0B_0-r^2+s^2+u^2.
\tag{6}
\]

Expanding the exterior products in (2), the contribution of this two-plane to \(q_{3/2}(P_A-P_B)\) is
\[
|A_0|^2+|B_0|^2
+\frac32|u|^2-\frac12|v|^2
+\frac52|r|^2+\frac12|s|^2.
\tag{7}
\]
For example, the mixed term is determined by
\[
(C_A\wedge C_B)\wedge h_0
=2\operatorname{Re}(p\bar q+x\bar y)\,dV_0
\]
on this coordinate-plane contribution. The triangle inequality in (6) gives
\[
|v|^2\le4|A_0||B_0|+|r|^2+|s|^2+|u|^2.
\]
Consequently (7) is at least
\[
(|A_0|-|B_0|)^2+|u|^2+2|r|^2.
\]
For general \(K\ge3/2\), the additional term is
\[
(2K-3)(|p|^2+|q|^2).
\]
Summing over the three coordinate complex two-planes proves the more precise inequality
\[
\boxed{\displaystyle
q_K(P_A-P_B)\ge
\sum_{j<k}\left[
(|A_{0,jk}|-|B_{0,jk}|)^2
+|x_{jk}+y_{jk}|^2
+2|p_{jk}+q_{jk}|^2
+(2K-3)(|p_{jk}|^2+|q_{jk}|^2)
\right].}
\tag{8}
\]

Suppose now \(K>3/2\), \(A\) has rank two, and the left side vanishes. Equation (8) implies
\[
a\wedge c=0,\qquad b\wedge d=0,
\qquad a\wedge d+b\wedge c=0.
\]
Since \(a,b\) are nonzero and independent, the first two equations give \(c=za\) and \(d=wb\), and the third gives \(z=w\). Hence
\[
P_B=|z|^2P_A,\qquad
q_K(P_A-P_B)=(1-|z|^2)^2\|a\wedge b\|^2.
\]
Its vanishing forces \(|z|=1\), so \(P_A=P_B\). The case where \(B\) has rank two is symmetric. \(\square\)

## Uniform positivity under conditioning

For \(0<\kappa\le1/\sqrt2\), let
\[
\mathcal C_\kappa
=\{0\}\cup
\left\{P_A:
s_{\min}(A)\ge\kappa\|A\|_F\right\}.
\tag{9}
\]
The nonzero part consists of rank-two pencils. The condition is independent of the common unitary phase in the choice of \(A\). Fix any Euclidean norm on the coefficient-triple space.

**Proposition.** For each \(K>3/2\) and \(\kappa>0\), there is \(c_{K,\kappa}>0\) such that
\[
\boxed{\displaystyle
q_K(P-Q)\ge c_{K,\kappa}|P-Q|^2
\quad(P,Q\in\mathcal C_\kappa).}
\tag{10}
\]

**Proof.** First, \(q_K\) is positive definite on each tangent space \(T_{P_A}\mathcal M\). To see this, write a tangent variation as \(H=(\alpha,\beta)\) in the covectors. Apply (8) to \(B=A+tH\), divide by \(t^2\), and pass to the limit. If \(q_K(DP_AH)=0\), the last and second square terms in (8) imply
\[
a\wedge\alpha=0,\qquad b\wedge\beta=0,
\qquad a\wedge\beta+b\wedge\alpha=0.
\]
Thus \(\alpha=za\), \(\beta=zb\). In this case
\[
DP_AH=2\operatorname{Re}(z)P_A,
\]
and (3) forces \(\operatorname{Re}(z)=0\). Therefore \(DP_AH=0\), as required.

The normalized link of \(\mathcal C_\kappa\) is compact and lies in the smooth rank-two manifold. If (10) failed, positive homogeneity would give sequences \(P_n,Q_n\in\mathcal C_\kappa\) with
\[
\operatorname{tr}P_n(I)+\operatorname{tr}Q_n(I)=1,
\qquad
\frac{q_K(P_n-Q_n)}{|P_n-Q_n|^2}\longrightarrow0.
\]
Pass to limits \(P,Q\). If \(P\ne Q\), strictness in the preceding theorem gives a contradiction. If \(P=Q\), the normalization makes this a nonzero rank-two point. Every limit of the normalized secants
\[
\frac{P_n-Q_n}{|P_n-Q_n|}
\]
belongs to \(T_P\mathcal M\), by a smooth local graph chart for \(\mathcal M\). It has norm one and zero \(q_K\), contradicting tangent positivity. \(\square\)

## Closedness gives a Caccioppoli estimate

**Theorem.** Let \(P=(U,V,C)\in L^2_{\mathrm{loc}}(B)\) be a distributionally closed coefficient triple on a Euclidean ball in \(\mathbf C^3\). Suppose
\[
P(x)\in\mathcal C_\kappa\quad\text{for almost every }x\in B.
\tag{11}
\]
Then \(P\in W^{1,2}_{\mathrm{loc}}(B)\). If \(B_{2r}\Subset B\), then for every constant coefficient triple \(P_*\),
\[
\boxed{\displaystyle
\int_{B_r}|\nabla P|^2\,dV_0
\le C_{K,\kappa}r^{-2}
\int_{B_{2r}}|P-P_*|^2\,dV_0.}
\tag{12}
\]

**Proof.** For a small real translation vector \(h\), let
\[
\delta_hP(x)=P(x+h)-P(x),
\qquad
\beta_h(x)=\int_0^1\iota_h(P-P_*)(x+th)\,dt.
\tag{13}
\]
The homotopy formula for closed distributional forms gives
\[
d\beta_h=\delta_hP.
\tag{14}
\]
The components of \(\beta_h\) are one-forms, and
\[
\|\beta_h\|_{L^2(\Omega)}
\le |h|\,\|P-P_*\|_{L^2(\Omega+[0,1]h)}.
\tag{15}
\]

Writing \(\delta_hP=(\delta U,\delta V,\delta C)\) and \(\beta_h=(\beta_U,\beta_V,\beta_C)\), set
\[
\mathcal B_h=
-K(\beta_U\wedge\delta U+\beta_V\wedge\delta V)
-\beta_C\wedge\delta C-\beta_U\wedge\delta V.
\]
Closedness and (14) imply
\[
q_K(\delta_hP)\,dV_0=d\mathcal B_h\wedge h_0.
\tag{16}
\]
This identity is legitimate for the present \(L^2\) forms: mollify (13)–(14), use the smooth identity, and pass to the limit in the \(L^1\) products.

For a smooth compactly supported cutoff \(\chi\), equations (10) and (16), followed by Cauchy–Schwarz and absorption, give
\[
\begin{aligned}
c_{K,\kappa}\int\chi^2|\delta_hP|^2\,dV_0
&\le\int\chi^2q_K(\delta_hP)\,dV_0\\
&=-2\int\chi\,d\chi\wedge\mathcal B_h\wedge h_0\\
&\le C_K\int\chi|d\chi|\,|\beta_h|\,|\delta_hP|\,dV_0.
\end{aligned}
\tag{17}
\]
Thus
\[
\int\chi^2|\delta_hP|^2\,dV_0
\le C_{K,\kappa}\int|d\chi|^2|\beta_h|^2\,dV_0.
\tag{18}
\]
Choose \(\chi=1\) on \(B_r\), supported in a slightly smaller ball than \(B_{2r}\), with \(|d\chi|\le C/r\). For small enough \(h\), (15) and (18) bound every coordinate difference quotient in \(L^2(B_r)\). The Sobolev difference-quotient characterization proves the assertion and (12). \(\square\)

For the actual Green pencil, the \(L^2\) hypothesis in this theorem is automatic under (11). Indeed, the [Bedford–Taylor amplitude estimate](quotient-null-pencil-amplitude.md#the-actual-amplitude-estimate) gives
\[
\kappa^2\tau^2\,dV_0\le S^2_{\mathrm{BT}}\wedge h_0,
\qquad \tau=\operatorname{tr}P(I),
\]
and \(|P|\le C\tau\). Its Morrey refinement also remains available.

## The Bedford–Taylor product is the classical product

This consequence uses no conditioning assumption. Retain the actual full pencil and its bounded-potential wedge identities
\[
U^2=V^2=0,\qquad C^2=-2U\wedge V
\tag{19}
\]
in the Bedford–Taylor sense. These follow by polarizing the zero squares of the positive rank-one members, as in the [accepted full-pencil construction](quotient-null-full-pencil.md). Let
\[
R_{\mathrm{BT}}=U\wedge V,
\qquad
R_{\mathrm{pt}}=(U\wedge V)_{\mathrm{pt}}.
\]
The accepted convolution/Fatou argument gives the positive-current inequality
\[
0\le R_{\mathrm{pt}}\le R_{\mathrm{BT}}.
\tag{20}
\]
In particular, \(R_{\mathrm{pt}}\) is an \(L^1\) coefficient \((2,2)\)-form, although \(P\) itself need not belong to \(L^2\).

**Theorem.** For the actual full Green pencil,
\[
\boxed{R_{\mathrm{BT}}=R_{\mathrm{pt}}.}
\tag{21}
\]
Every bounded-potential mixed product of two pencil members also equals its classical coefficient product.

**Proof.** Set \(q=q_K\) for any fixed \(K\ge3/2\), and let \(B_q\) be its symmetric polarization, so \(q(H)=B_q(H,H)\). Pointwise conic algebra gives
\[
q(P)\,dV_0=R_{\mathrm{pt}}\wedge h_0.
\tag{22}
\]
Thus \(q(P)\in L^1_{\mathrm{loc}}\). Let \(\rho_\varepsilon\) be a nonnegative smooth convolution kernel of total mass one, and write \(P_\varepsilon=P*\rho_\varepsilon\). The exact variance identity is
\[
\begin{aligned}
(q(P))*\rho_\varepsilon(x)-q(P_\varepsilon(x))
={}&\frac12\iint\rho_\varepsilon(y)\rho_\varepsilon(z)\\
&\qquad\cdot q\bigl(P(x-y)-P(x-z)\bigr)\,dy\,dz
\ge0.
\end{aligned}
\tag{23}
\]

There is no implicit \(L^2\) requirement in (23). Expand the integrand as
\[
q(P_1-P_2)=q(P_1)+q(P_2)-2B_q(P_1,P_2).
\]
The first two terms are integrable by (20)–(22). The last term is jointly integrable under the bounded compactly supported kernel because
\[
|B_q(P_1,P_2)|\le C_K|P_1||P_2|
\]
and \(P\in L^1_{\mathrm{loc}}\). Fubini therefore proves (23) exactly, without separately integrating the possibly nonintegrable squared coefficient norms. Its nonnegativity follows from (4).

All three component potentials are continuous; the potential of \(C\) is a difference of continuous plurisubharmonic potentials. Uniform convergence of their convolutions and polarization of Bedford–Taylor continuity give
\[
q(P_\varepsilon)\,dV_0
\longrightarrow
\bigl[-K(U^2+V^2)-C^2-U\wedge V\bigr]\wedge h_0
=R_{\mathrm{BT}}\wedge h_0
\tag{24}
\]
weakly. On the other side of (23), convolution of the \(L^1\) scalar density in (22) converges in \(L^1_{\mathrm{loc}}\). Taking limits against nonnegative test functions gives
\[
R_{\mathrm{BT}}\wedge h_0\le R_{\mathrm{pt}}\wedge h_0.
\]
Together with (20), this makes the positive current \(R_{\mathrm{BT}}-R_{\mathrm{pt}}\) have zero trace against \(h_0\), hence vanish.

For clarity, if
\[
\mathfrak d(M,N)
=\frac12\bigl(\det(M+N)-\det M-\det N\bigr),
\]
the accepted pencil identities and their pointwise algebra both read
\[
L(M)\wedge L(N)=2\mathfrak d(M,N)R.
\tag{25}
\]
Equation (21) identifies their common factor, proving the last assertion. \(\square\)

The density of the common pencil square is consequently explicit. If \(\lambda_1,\lambda_2\) are the two nonzero eigenvalues of \(S=U+V\), then
\[
R\wedge h_0
=\|a\wedge b\|^2dV_0
=\lambda_1\lambda_2\,dV_0,
\qquad S^2=2R.
\tag{26}
\]
This sharpens the previously established common measure class. It does not make that density positive outside the measurable carrier or give it a positive lower bound.

## A fractional estimate for the full coefficient pencil

Let \(0<\alpha\le1\) be a common local Hölder exponent of the component potentials. Work on fixed nested balls compactly contained in the coordinate chart.

**Proposition.** For every \(0<s<\alpha/2\),
\[
\boxed{\displaystyle
\iint_{B_r\times B_r}
\frac{q_K(P(x)-P(y))}{|x-y|^{6+2s}}\,dV_0(x)dV_0(y)<\infty.}
\tag{27}
\]

**Proof.** Choose an even convolution kernel with \(\rho>0\) on a neighborhood of zero, and put
\[
V_\varepsilon=(q_K(P))*\rho_\varepsilon-q_K(P_\varepsilon)\ge0.
\]
For a fixed smooth cutoff \(\chi\), compactly supported in the larger ball, (21) implies
\[
\left|\int\chi V_\varepsilon\,dV_0\right|
\le C_\chi\varepsilon^\alpha.
\tag{28}
\]
Here is the integration-by-parts justification of the rate. The convolution term differs from \(\int\chi q_K(P)\) by at most \(C\varepsilon^2\|D^2\chi\|_\infty\|q_K(P)\|_{L^1}\), since the kernel is even. Each term of
\[
q_K(P)\,dV_0-q_K(P_\varepsilon)\,dV_0
\]
can, by (21), be treated as a difference of bounded-potential wedge products. Polarize the difference into a current factor and \(dd^c(u-u_\varepsilon)\). Transfer \(dd^c\) to \(\chi\); the potential difference is \(O(\varepsilon^\alpha)\), and the remaining factor has locally bounded mass. Signed factors involving \(C\) are finite linear combinations of positive pencil members, so the same estimate applies. This proves (28).

Take \(\chi\ge0\), equal to one on a larger concentric ball. The variance formula (23), positivity, and a positive lower bound for the kernel on a smaller ball imply
\[
\int_{B_r}\int_{|h|<c\varepsilon}
q_K(P(x+h)-P(x))\,dh\,dV_0(x)
\le C\varepsilon^{6+\alpha}.
\tag{29}
\]
Indeed, after writing the variance as an integral over its two coefficient points, the integral in its convolution center has lower bound \(c'\varepsilon^{-6}\) whenever those points lie in \(B_r\) and their distance is less than \(c\varepsilon\). Equation (28) gives (29).

Decompose near-diagonal pairs in \(B_r\times B_r\) into dyadic distance shells. Their contributions to (27) are bounded by a constant times
\[
\sum_{j\ge j_0}2^{-j(\alpha-2s)}<\infty.
\]
Pairs at a fixed positive distance have finite contribution: use
\[
|q_K(P(x)-P(y))|
\le q_K(P(x))+q_K(P(y))+C_K|P(x)||P(y)|
\]
and the local \(L^1\) bounds. \(\square\)

For the actual measurable conditioning set \(E_\kappa\), (10) and (27) now give
\[
\boxed{\displaystyle
\iint_{(B_r\cap E_\kappa)^2}
\frac{|P(x)-P(y)|^2}{|x-y|^{6+2s}}\,dV_0(x)dV_0(y)<\infty.}
\tag{30}
\]
This controls the full pencil, including its scalar amplitude. The earlier [projective fractional estimate](quotient-null-pencil-besov.md) controlled normalized shape with two density weights. As before, (30) is a seminorm on a measurable set; it does not assert that extension by zero has ambient fractional regularity.

There is also a statement involving all nearby coefficient values, with no conditioning on the second endpoint.

**Lemma.** For every fixed nondegenerate \(Q\in\mathcal M\), there is \(c_Q>0\) such that, for every pencil \(P_A\), including degenerate pencils,
\[
q_K(P_A-Q)\ge c_Q\min\{|P_A-Q|^2,|P_A-Q|\},
\qquad K>3/2.
\tag{31}
\]

**Proof.** Close to \(Q\), smoothness of the cone and tangent positivity give a quadratic lower bound. On any compact set separated from \(Q\), strictness in (4) gives a positive lower bound. It remains to consider \(|P_A|\to\infty\).

Normalize the conic link by \(\operatorname{tr}R(I)=1\), and write \(P_A=tR\). Its degenerate part consists of rank-one matrices in the covector representation, and \(q_K(R)=0\) there. For every such \(R\),
\[
B_q(Q,R)<0.
\tag{32}
\]
To check strictness, use (8) with the rank-two covectors of \(Q\) fixed and the covectors of \(R\) scaled by \(\sqrt t\). Since its minor \(c\wedge d\) is zero, the coefficient of \(t\) in the lower bound is a sum of nonnegative squares. If all vanished, the last square terms and the \(x+y\) term would force \((c,d)=z(a,b)\), impossible for a nonzero rank-one pair. The coefficient of \(t\) in \(q_K(Q-tR)\) is exactly \(-2B_q(Q,R)\), proving (32).

Compactness makes (32) uniform on the degenerate link and a neighborhood of it. There
\[
q_K(tR-Q)=t^2q_K(R)-2tB_q(Q,R)+q_K(Q)\ge ct.
\]
On the rest of the normalized link, \(q_K(R)\) has a positive lower bound, so the same expression is bounded below by \(ct^2\) for sufficiently large \(t\). This proves (31). \(\square\)

By Fubini in (27), at almost every point \(x\) of the nonzero carrier, for every fixed \(s<\alpha/2\),
\[
\boxed{\displaystyle
\frac1{\operatorname{Vol}(B_\rho)}
\int_{B_\rho(x)}
\min\{|P(y)-P(x)|^2,|P(y)-P(x)|\}\,dV_0(y)
\le C_{x,s}\rho^{2s}}
\tag{33}
\]
for sufficiently small \(\rho\). Indeed, the inner fractional integral of \(q_K(P(y)-P(x))\) is finite at almost every \(x\); multiply by \(\rho^{6+2s}\), apply (31), and divide by volume. This is a genuine full-pencil approximate regularity statement with quadratic control of small errors and linear control of large errors. It supplies no essential supremum on a neighborhood.

## Scope

Equation (4) is global on the algebraic cone. It yields the unconditional product equality (21) and the full-pencil fractional estimates (27)–(33). Equation (10) allows arbitrary angular oscillation inside a fixed conditioning class. Equation (12) is a genuine derivative estimate; it uses the exterior null-Lagrangian identity rather than merely freezing a symbol.

The constants in (10) need not remain positive as \(\kappa\downarrow0\). In particular, distinct rank-one pencils can have a zero value of \(q_K\) on their difference. The proof therefore does not give an unweighted Sobolev estimate across arbitrarily ill-conditioned values.

The measurable truncations \(E_\kappa\) of the actual carrier exhaust its nonzero part, but they are not known to contain a ball up to a null set. Restricting the equation to such a truncation introduces uncontrolled derivatives of its indicator. Accordingly the argument establishes neither a smooth open patch for the actual pencil nor whole-carrier regularity. Its further variational and partial regularity consequence is developed in [quotient-null-pencil-calibration.md](quotient-null-pencil-calibration.md): whole-ball conditioning gives a smooth neighborhood at every nonzero \(L^2\) Lebesgue point, and global smoothness of a convex extension is unnecessary for that argument.
