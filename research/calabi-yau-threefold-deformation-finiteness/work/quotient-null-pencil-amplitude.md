# Amplitude control and angular regularity of the Green pencil

Date: 2026-10-16. Status: a new estimate for the actual absolutely continuous Green pencil and a stronger local regularity criterion. The Bedford–Taylor square controls the scalar amplitude in \(L^2\), with a Morrey growth bound, on every nondegenerate conditioning truncation. If the normalized full pencil has sufficiently small essential angular range on a whole ball, a homogeneous graph argument makes the full coefficient pencil continuous and smooth on its nonzero locus. The amplitude may initially be unbounded or vanish.

## Setting

Use the accepted absolutely continuous pencil and its conic classification from [quotient-null-full-pencil.md](quotient-null-full-pencil.md). In a holomorphic coordinate ball in \(\mathbf C^3\), put
\[
h_0=i\sum_{j=1}^3 dz_j\wedge d\bar z_j,
\qquad dV_0=h_0^3/6.
\]
Write the coefficient pencil as
\[
P(x)(M)=A(x)MA(x)^*,
\qquad M\in\operatorname{Sym}_2(\mathbf R),
\tag{1}
\]
where \(A\) has complex rank two or is zero almost everywhere. Each pencil member is closed. The positive members have local Hölder plurisubharmonic potentials.

Set
\[
S=L(I),\qquad
\tau=\operatorname{tr}P(I)=\|A\|_F^2,
\qquad
F=P/\tau\quad\text{on }\{\tau>0\}.
\tag{2}
\]
The trace normalization in (2) is fixed throughout. Thus \(F\) is a point of the normalized nondegenerate pencil manifold. The scalar \(\tau\) is initially only \(L^1_{\mathrm{loc}}\).

For \(0<\kappa\le1/\sqrt2\), define
\[
E_\kappa=
\{x:\tau(x)>0,\ s_{\min}(A(x))\ge\kappa\sqrt{\tau(x)}\}.
\tag{3}
\]
These measurable sets exhaust the nonzero carrier as \(\kappa\downarrow0\). No openness is assumed.

## The actual amplitude estimate

**Proposition.** On every relatively compact coordinate ball,
\[
\boxed{\displaystyle
\kappa^2\,\mathbf1_{E_\kappa}\tau^2\,dV_0
\le S^2_{\mathrm{BT}}\wedge h_0.}
\tag{4}
\]
In particular, \(\tau\in L^2_{\mathrm{loc}}(E_\kappa)\).

**Proof.** Let \(\lambda_1\ge\lambda_2>0\) be the nonzero eigenvalues of the coefficient matrix of \(S\) on its carrier. Then
\[
\tau=\lambda_1+\lambda_2,
\qquad
(S^2\wedge h_0)_{\mathrm{pt}}
=2\lambda_1\lambda_2\,dV_0.
\tag{5}
\]
On \(E_\kappa\), one has \(\lambda_2\ge\kappa^2\tau\) and \(\lambda_1\ge\tau/2\). Consequently
\[
2\lambda_1\lambda_2\ge\kappa^2\tau^2.
\tag{6}
\]

It remains to compare the pointwise square with the Bedford–Taylor square. If \(S=dd^cu\) locally, mollify the continuous plurisubharmonic potential by positive radial kernels on a larger ball. The smooth positive forms converge coefficientwise almost everywhere to \(S\), because its coefficients are \(L^1\). Their potentials converge uniformly, and their squares converge weakly to \(S^2_{\mathrm{BT}}\), by [Bedford–Taylor, *A new capacity for plurisubharmonic functions*, Theorem 2.1](https://www.math.stonybrook.edu/~ebedford/PapersForM655/BTNewCapacity.pdf). Applying Fatou's lemma against each nonnegative compactly supported test function gives
\[
(S^2\wedge h_0)_{\mathrm{pt}}
\le S^2_{\mathrm{BT}}\wedge h_0.
\tag{7}
\]
Equations (6)–(7) prove (4). Equality of the two products is unnecessary. \(\square\)

The same potential gives a quantitative growth estimate.

**Corollary.** Suppose \(S=dd^cu\), with \(u\in C^\alpha(B_{4r})\), \(0<\alpha\le1\). Then
\[
\boxed{\displaystyle
\int_{B_r\cap E_\kappa}\tau^2\,dV_0
\le C\kappa^{-2}[u]_{C^\alpha(B_{4r})}^2
r^{2+2\alpha}.}
\tag{8}
\]

**Proof.** Choose a cutoff equal to one on \(B_r\), supported in \(B_{2r}\), with second derivatives bounded by \(Cr^{-2}\). Positivity and integration by parts give, after subtracting a constant from \(u\),
\[
\int_{B_r}S\wedge h_0^2
\le C r^{-2}\operatorname{osc}_{B_{2r}}u\,
\operatorname{Vol}(B_{2r})
\le C[u]_{C^\alpha(B_{2r})}r^{4+\alpha}.
\tag{9}
\]
The bounded-potential product permits the same integration by parts with one factor \(S\):
\[
\begin{aligned}
\int_{B_r}S^2_{\mathrm{BT}}\wedge h_0
&\le C r^{-2}\operatorname{osc}_{B_{2r}}u
\int_{B_{2r}}S\wedge h_0^2\\
&\le C[u]_{C^\alpha(B_{4r})}^2r^{2+2\alpha}.
\end{aligned}
\tag{10}
\]
Apply (4). \(\square\)

This is an actual Morrey growth bound on the conditioning truncation. It does not make the truncation open and does not assert any \(L^p\) amplitude estimate with \(p>2\).

## A homogeneous chart including zero amplitude

Let
\[
\mathcal V=\operatorname{Hom}_{\mathbf R}
\bigl(\operatorname{Sym}_2(\mathbf R),\operatorname{Herm}_3\bigr),
\qquad
\mathcal M=\{P_A:\operatorname{rank}_{\mathbf C}A=2\},
\]
and let \(\mathscr D\) apply the exterior derivative to all three coefficient forms. The accepted pencil theorem says that \(\mathcal M\) is a smooth cone and
\[
\sigma_{\mathscr D}(\xi)|_{T_{P_0}\mathcal M}
\quad\text{is injective for }\xi\ne0.
\tag{11}
\]
Fix \(P_0\in\mathcal M\) with
\[
\lambda(P_0)=1,\qquad
\lambda(Q):=\operatorname{tr}Q(I).
\]
Put \(E=T_{P_0}\mathcal M\) and \(E_0=E\cap\ker\lambda\). Choose a linear complement \(Z\) to \(E\) in \(\mathcal V\) with \(Z\subset\ker\lambda\).

The normalized link \(\mathcal M\cap\{\lambda=1\}\) has a graph chart
\[
H(u)=P_0+u+N(u),\qquad u\in E_0,
\qquad
N(0)=DN(0)=0,\quad N(u)\in Z.
\tag{12}
\]
For sufficiently small \(\varepsilon>0\), consider the convex cone in \(E\)
\[
\mathcal C_\varepsilon
=\{tP_0+v:t\ge0,\ v\in E_0,\ |v|\le\varepsilon t\}.
\tag{13}
\]
Define
\[
\widehat N(tP_0+v)=tN(v/t)\quad(t>0),
\qquad \widehat N(0)=0.
\tag{14}
\]
This is positively homogeneous of degree one. It is not required to be differentiable at zero.

**Lemma.** On \(\mathcal C_\varepsilon\),
\[
\operatorname{Lip}(\widehat N)\le C\varepsilon.
\tag{15}
\]

**Proof.** Away from the vertex, writing \(u=v/t\), one has
\[
\partial_v\widehat N=DN(u),
\qquad
\partial_t\widehat N=N(u)-DN(u)u.
\tag{16}
\]
Smoothness of \(N\) and its zero first jet give bounds \(C\varepsilon\) and \(C\varepsilon^2\), respectively. The cone (13) is convex, so integrate these bounds along the segment joining any two points. At the vertex, continuity follows from
\[
|\widehat N(tP_0+v)|\le C\varepsilon^2t.
\]
Passing to that endpoint preserves the same Lipschitz bound. \(\square\)

Thus every pencil whose normalized shape lies in this chart can be written
\[
P=Q+\widehat N(Q),
\qquad
Q=\tau P_0+\tau u\in\mathcal C_\varepsilon,
\tag{17}
\]
including \(P=Q=0\). The constants in (15) are independent of the size or positive lower bound of \(\tau\).

## Small angular range gives a smooth patch

**Theorem.** Fix a normalized nondegenerate pencil \(P_0\). There exists \(\delta(P_0)>0\) such that the following holds. Let \(P\) be the actual coefficient pencil on a ball \(B\), as in (1), and assume
\[
\operatorname*{ess\,sup}_{B\cap\{\tau>0\}}
|F-P_0|<\delta(P_0).
\tag{18}
\]
Then \(P\in W^{1,12}_{\mathrm{loc}}(B)\), hence has a \(C^{0,1/2}_{\mathrm{loc}}\) representative. Its nonzero locus is open, and \(P\) is smooth and nondegenerate there. If \(P\) is not zero almost everywhere on \(B\), this locus contains a nonempty open smooth patch.

Condition (18) concerns the normalized **full** pencil on a whole ball. It imposes no upper or positive lower bound on the amplitude and no continuity assumption on \(F\).

**Proof.** Shrink \(\delta\) until the normalized range lies in (12) with \(|u|\le\varepsilon\). Since \(P_0(I)\) has rank two, the two positive normalized eigenvalues remain uniformly bounded below. Thus all nonzero points of \(B\) belong, up to null sets, to one fixed \(E_\kappa\). Equation (4) gives
\[
P,\ Q,\ \widehat N(Q)\in L^2_{\mathrm{loc}}(B).
\tag{19}
\]
Closedness and (17) give
\[
D_0Q=-\mathscr D\widehat N(Q),
\qquad D_0:=\mathscr D|_E.
\tag{20}
\]

By (11), \(D_0\) is an injectively elliptic constant-coefficient operator. Its left parametrix gives, for every \(1<p<\infty\) and compactly supported \(E\)-valued \(w\),
\[
\|w\|_{L^p}
\le C_p\bigl(\|D_0w\|_{W^{-1,p}}+
\|w\|_{W^{-1,p}}\bigr).
\tag{21}
\]
This is the same estimate used in the accepted [coefficient criterion](quotient-null-pencil-ellipticity.md#a-local-regularity-criterion); it follows from the left symbol inverse
\[
\bigl(D_0(\xi)^*D_0(\xi)\bigr)^{-1}D_0(\xi)^*.
\]
The needed order-zero multiplier bound is the standard elliptic parametrix estimate; see [Taylor, *Short course on pseudodifferential operators*, I.3–I.4](https://mtaylor.web.unc.edu/wp-content/uploads/sites/16915/2022/05/psidolect.pdf#page=10).

Suppose presently that \(Q\in L^p_{\mathrm{loc}}\). For a fixed cutoff \(\chi\), supported inside \(B\), take the unscaled translation difference \(\delta_hQ(x)=Q(x+h)-Q(x)\). Equation (20) implies
\[
\begin{aligned}
D_0(\chi\delta_hQ)
={}&-\mathscr D\bigl(\chi\delta_h\widehat N(Q)\bigr)\\
&+\sigma_{\mathscr D}(d\chi)\,
\delta_h\bigl(Q+\widehat N(Q)\bigr).
\end{aligned}
\tag{22}
\]
For an \(L^p\) function \(g\) and any fixed smooth multiplier \(a\),
\[
\|a\,\delta_hg\|_{W^{-1,p}}
\le C_a|h|\,\|g\|_{L^p}
\tag{23}
\]
on a slightly larger compact set. This follows by transferring the translation to the test function and multiplier. Apply (21) to (22). The first term is at most
\[
C_p\|\chi\delta_h\widehat N(Q)\|_{L^p}
\le C_p\operatorname{Lip}(\widehat N)
\|\chi\delta_hQ\|_{L^p}.
\tag{24}
\]
All the remaining terms are \(O(|h|)\) by (23), since \(\widehat N(0)=0\) and \(\widehat N\) is Lipschitz. If
\[
C_p\operatorname{Lip}(\widehat N)<1/2,
\tag{25}
\]
absorption gives \(\|\chi\delta_hQ\|_{L^p}\le C_\chi|h|\). Hence \(Q\in W^{1,p}_{\mathrm{loc}}\).

Choose the angular chart once so that (25) holds for \(p=2,3,4,12\). Starting from (19), real six-dimensional Sobolev embedding on nested interior balls gives
\[
\begin{aligned}
L^2
&\longrightarrow W^{1,2}\longrightarrow L^3\\
&\longrightarrow W^{1,3}\longrightarrow L^6
\subset L^4\\
&\longrightarrow W^{1,4}\longrightarrow L^{12}
\longrightarrow W^{1,12}.
\end{aligned}
\tag{26}
\]
The Lipschitz composition in (17) gives \(P\in W^{1,12}_{\mathrm{loc}}\) as well. Equivalently, its translation differences are bounded by those of \(Q\). No derivative of \(\widehat N\) at zero is taken anywhere in this argument.

Morrey embedding makes \(P\) continuous. Its continuous representative takes values in the closure of the small conic chart, whose only degenerate point is zero. Thus \(\{P\ne0\}\) is open and its pencil values are nondegenerate. On this set the accepted continuous-coefficient criterion makes \(P\) smooth. If the original current is nonzero on \(B\), continuity guarantees at least one such point and therefore a nonempty smooth patch. \(\square\)

The angular theorem also holds for a general \(L^1\) closed conic pencil without the Hölder-potential input. In that formulation the initial \(L^2\) step follows from [Arroyo-Rabasa–De Philippis–Hirsch–Rindler–Skorobogatova, Corollary 1.2](https://arxiv.org/pdf/2106.03077#page=3): the polar lies in a narrow convex cone around the positive ray through \(P_0\), and the line \(\mathbf RP_0\) meets the wave cone of \(\mathscr D\) only at zero by (11). Their homogeneous-equation corollary allows any prescribed finite exponent, after reducing the cone aperture. The elementary estimate (4) supplies the needed \(L^2\) step directly for the actual currents and additionally works on measurable conditioning truncations where the narrow-cone theorem cannot be applied.

## The remaining neighborhood issue

The unconditional estimate (4), and its Morrey refinement (8), apply to the actual measurable sets \(E_\kappa\). They do not permit cutting the closed-current equation down to those sets: multiplication by their indicators would create uncontrolled distributional derivatives.

The [weighted fractional shape estimate](quotient-null-pencil-besov.md) gives genuine additional control of \(F\), but it does not establish (18). Small mean oscillation at a Lebesgue point, fractional regularity on a measurable truncation, or continuity on a Lusin compact set does not give a small essential angular range throughout a neighborhood.

The new criterion removes the separate amplitude and Dini-modulus requirements from that neighborhood problem. In particular, a continuous normalized nondegenerate full pencil on a whole ball, with only an \(L^1\) nonnegative amplitude, now gives a smooth nonempty patch by shrinking around a support point until (18) holds. What is still missing for the actual Green pencil is such a whole-neighborhood angular condition, or another mechanism that produces it.

## Thirty-second-batch continuation

The [full-cone null-Lagrangian identity](quotient-null-pencil-null-lagrangian.md) now identifies actual Bedford–Taylor products with coefficient products and includes amplitude in the fractional estimate on conditioning truncations. The [convex calibration](quotient-null-pencil-calibration.md) gives smoothness at nonzero Lebesgue points under whole-ball conditioning, without small angular range. The [chord-symbol estimate](quotient-null-pencil-chord.md) makes the ellipticity quantitative. The actual truncations remain measurable and need not contain a neighborhood.

## Thirty-third-batch continuation

The [whole-cone convex-domain theorem](quotient-null-pencil-convex-domain.md) identifies the actual coefficient pencil with a convex-domain minimizer without assuming uniform conditioning. Its [blowup analysis](quotient-null-pencil-defect.md) obtains strong \(L^1\) tangent convergence and isolates a positive closed \((2,2)\) concentration defect; its vanishing is not yet proved. The [square-root energy estimate](quotient-null-square-integrability.md) gives fractional regularity and improved integrability of the trace of the common square, including an explicit conditioning-weighted moment. This improves measurable control, but still does not provide a whole nondegenerate neighborhood.
