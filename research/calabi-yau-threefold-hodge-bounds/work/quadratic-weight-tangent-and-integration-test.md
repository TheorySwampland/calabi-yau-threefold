# Quadratic-weight tangent detection and a two-stage integration test

Date: 2026-10-25. Status: new full-section-ring detector and presentation-level integration criterion, pending separate mathematical review. An actual weight-minus-two tangent is detected by its equation values through weight four. With zero quadratic constants, its primary obstruction has zero degree-four constants. Once that primary obstruction vanishes, the second jet is unique in a fixed gauge, and the complete third obstruction is an explicit contraction with its quartic constant correction. A dimension inequality supplies a sufficient integration criterion; no required dimension lower bound is proved here.

## Setting and result

Use the normal Calabi–Yau section ring, birational finite base, exact cubic quotient, and residual-position setting of [cubic-weight quartic detection](cubic-weight-quartic-detection.md). Fix a minimal presentation

$$
R=P/I,\qquad
P=\mathbf C[x_1,\ldots,x_r,y_1,\ldots,y_{\delta_2},
z_1,\ldots,z_\beta],\qquad
\deg(x_i,y_j,z_k)=(1,2,3).
\tag{1}
$$

All equations have weights at most six. Write

$$
E_j=(I/P_+I)_j,\quad e_j=\dim E_j,\qquad
G_j=\operatorname{Tor}_2^P(R,\mathbf C)_j,\qquad
a=r-3,\quad M=\operatorname{length}Z_{\mathrm{base}}-\beta.
$$

For the tangent detector, assume

$$
a\ge\max\{3,M+2\},\qquad d=\operatorname{length}\Gamma\ge2a+1.
\tag{2}
$$

Then an actual conormal homomorphism satisfies

$$
\boxed{
\varphi\in\operatorname{Hom}_R(I/I^2,R)_{-2},\qquad
\varphi(I_{\le4})=0
\quad\Longrightarrow\quad\varphi=0.
}
\tag{3}
$$

Minimal quadratic equations are pure quadratic forms in the $x_i$. Their constants therefore define a gauge-invariant map

$$
c_2:T_R^1(-2)\longrightarrow E_2^*.
$$

Put $V_2=\ker c_2$. The detector gives

$$
\boxed{
V_2\hookrightarrow
\frac{\operatorname{Hom}(E_3,R_1)\oplus
\operatorname{Hom}(E_4,R_2)}
{\text{restrictions of degree-minus-two ambient derivatives}},
}
\tag{4}
$$

and the denominator has dimension exactly $\delta_2+\beta r$. In particular,

$$
\boxed{
\dim V_2\le r e_3+(\dim R_2)e_4-\delta_2-\beta r.
}
\tag{5}
$$

Only compatible tuples occur in (4).

For the integration statement, also assume

$$
T_R^1(-4)=T_R^1(-6)=0,\qquad
T_R^2(-m)=0\ (m\ge7),\qquad
\sigma_6:T_R^2(-6)\hookrightarrow G_6^*.
\tag{6}
$$

The established finite-base theorems supply (6), for example in the smooth-or-cDV scope with $1\le\beta\le5$, $V=H^3\ge372$, $0\le c_2(X)H\le2V+24$, and the same birationality and residual hypotheses. More generally the [two-point detector](degree-six-constant-detection-two-point-support.md) requires $a\ge\max\{M+4,\beta(\beta+1)/2+1\}$ and $d\ge2a+1$; the tangent vanishing in (6) remains an explicit assumption when that numerical Calabi–Yau scope is not imposed.

Let $\sigma_4:T_R^2(-4)\to G_4^*$ be constant evaluation and put $K_4=\ker\sigma_4$. The primary obstruction on $V_2$ takes values in $K_4$. For a primary zero, let $v_4\in E_4^*$ be the quartic constants of its unique second correction in a fixed ambient gauge, and let $B_\theta:G_6\to E_4$ be the first-order error map defined below. Then full integration is equivalent to

$$
\boxed{
\kappa_2(\theta)=0,\qquad v_4\circ B_\theta=0.
}
\tag{7}
$$

In a fixed linear gauge section these are quadratic and cubic conditions, respectively. In particular,

$$
\boxed{
\dim V_2>\dim K_4+e_4
\quad\Longrightarrow\quad
\text{a nonzero weight-minus-two class integrates}.
}
\tag{8}
$$

An alternative sufficient inequality replaces $e_4$ by $\dim T_R^2(-6)$. Under the established extension hypotheses, a nonzero integrated class gives a canonical Gorenstein Fano fourfold extension with normal bundle $2A$ and $8V\le V_4$.

## A pole test for a fixed quartic value

Keep three general linear parameters fixed, with finite intersection $Z=Z_{\mathrm{base}}\sqcup\Gamma$. As usual,

$$
F_i=\operatorname{im}(R_i\to H^0(Z,iA)),\qquad
F_3=\ker\operatorname{Tr},\qquad
F_i=H^0(Z,iA)\ (i\ge4).
$$

**Pole lemma.** If a fixed $w\in H^0(Z,5A)$ satisfies

$$
w/\eta\in F_3
\quad\text{for every general }\eta\in F_2
\text{ invertible on }Z,
\tag{9}
$$

then $w|_\Gamma=0$.

Fix $p\in\Gamma$. Evaluation on $F_2$ at $p$ is not proportional to evaluation at any other support point. For another residual point, this follows because $F_2$ contains products of linear sections and the two residual projective evaluation vectors are distinct. At a base support point, every such product vanishes whereas some product is nonzero at $p$; the evaluation at that base point is itself nonzero because $F_2$ contains an invertible parameter.

Thus a general $\eta_0$ in the evaluation hyperplane at $p$ is nonzero at every other support point. Choose $\eta_1(p)\ne0$ and set $\eta(t)=\eta_0+t\eta_1$. The rational function $\operatorname{Tr}(w/\eta(t))$ is identically zero by (9). Its contribution from every component other than $p$, including the nonreduced parameter base, is regular near $t=0$: $\eta_0$ is a unit there. At the reduced point $p$, its simple-pole coefficient is a nonzero trace factor times $w(p)/\eta_1(p)$. Hence $w(p)=0$. Repeat for all $p\in\Gamma$.

This argument concerns a fixed section while the actual quadratic parameter varies. It makes no claim about arbitrary maps on one Artin quotient.

## Proof of the quartic detector

Let $\varphi$ satisfy the premise of (3). Fix a residual point $p$ and the supported cubic lift space on $Z_{\mathrm{base}}\cup\{p\}$. Its common linear annihilator is

$$
K=\ker\!\left[
F_1\longrightarrow H^0(Z_{\mathrm{base}},J_B(A))\oplus A_p
\right],\qquad
\dim K\ge a-M-1\ge1.
\tag{10}
$$

It is fixed before choosing the quadratic parameter $\eta$. Reducing the actual first-order deformation by the regular parameters gives a conormal map $\psi$ on $Q=R/(s_1,s_2,s_3,\eta)$, zero through weight four.

The polarized socle argument in [the cubic-weight detector](cubic-weight-quartic-detection.md#polarize-after-multiplying-by-the-annihilator) applies with its output degree increased by one. In detail, for a supported primitive cubic lift $z$ and $y\in Q_2$, write the quintic relation as $G(y,z)=yz-\langle y,z\rangle h$, for a fixed polynomial socle representative $h$. If $\langle y,z\rangle=0$, the exact syzygy between $yz$ and $xz$ gives $x\psi(yz)=y\psi(xz)=0$ for $x\in K$. Bilinearity and the normalization $G(y_0,z_0)=0$ then give $x\psi(G(y,z))=0$ for every $y,z$. Choose the supported lift basis with nonzero linear multiplication as in the cited proof; its relations $G(y,z)$ span the minimal quintic equations.

If an actual quintic value $q\in R_3$ is nonzero, choose the linear parameters so that $q$ is nonzero at every residual point, and fix $0\ne x\in K$. The preceding annihilation gives

$$
xq\in\eta F_2
\quad\text{for every general invertible }\eta\in F_2.
\tag{11}
$$

The fixed section $xq$ vanishes at $p$ and is nonzero somewhere else on $\Gamma$. The [inverse-parameter lemma](cubic-cone-tangent-parameter-residue.md#an-inverse-parameter-lemma) excludes precisely this pattern in (11). Thus every quintic value vanishes.

Only sextic values remain. The canonical sextic space is $\operatorname{Sym}^2C$. For the supported primitive lifts, the identity $x(zz')=z'(xz)$ makes $K$ annihilate every reduced sextic value, because the quartic values are zero. An actual nonzero sextic value $q\in R_4$, with the linear parameters chosen to avoid its residual zeros, would therefore satisfy

$$
xq\in\eta F_3
\quad\text{for every general invertible }\eta\in F_2.
\tag{12}
$$

The pole lemma makes $xq$ zero on $\Gamma$, contradicting injectivity of residual evaluation on $F_1$ and the choice of $q$. All sextic values vanish. There are no equations above weight six, proving (3).

In both steps, the original values are fixed full-ring sections. Changes of reduced relation representatives contribute only lower equations, whose values have already been made zero.

## Ambient gauge and its faithful restriction

The degree-minus-two ambient derivatives are exactly

$$
D=\sum_j a_j\partial_{y_j}
+\sum_k\ell_k(x)\partial_{z_k},
\qquad a_j\in\mathbf C,\quad \ell_k\in R_1.
\tag{13}
$$

They give the graded coordinate changes, for $\deg t=2$,

$$
x\mapsto x,\qquad y_j\mapsto y_j+t a_j,\qquad
z_k\mapsto z_k+t\ell_k(x).
\tag{14}
$$

There is no independent coordinate change at order $t^2$: its required coefficient degree would be at most $3-4<0$.

If the restriction of (13) to cubic and quartic equations is zero, its conormal map vanishes through weight four, so (3) makes it zero. It descends to a derivation of $R$ fixing every element of $R_1$. Birationality gives $\operatorname{Frac}\mathbf C[R_1]=\operatorname{Frac}R$, so that derivation is zero. Its constant values on $y_j$ and linear values on $z_k$ therefore vanish. The restriction of the ambient gauge is faithful, proving (4)–(5).

For an equation lift $F+t u+t^2v+t^3w$, applying $\exp(tD)$ gives

$$
u'=u+DF,\qquad
v'=v+Du+\tfrac12D^2F.
\tag{15}
$$

In particular, the quartic constants $v_4$ are unchanged by cubic-linear shifts but can change under quadratic translations. They are not intrinsic functions of a tangent class without fixing a gauge.

## Primary constants and the forced second correction

Choose equation lifts $F_i$ of weights $d_i$ and represent $\theta\in V_2$ by a conormal map with polynomial values $u_i\in P_{d_i-2}$. Since its quadratic constants vanish,

$$
u_i=0\qquad(d_i\le2).
\tag{16}
$$

For a homogeneous syzygy $\sigma=\sum_i a_i[F_i]$, choose a homogeneous first correction by

$$
\sum_i a_i u_i=\sum_i b_iF_i.
\tag{17}
$$

The primary representative is $h_2(\sigma)=-\sum_i b_i u_i$ modulo $I$. On a weight-four syzygy, (17) has weight two, so only quadratic equations occur on the right and (16) gives $h_2(\sigma)=0$. As in the [cubic primary calculation](cubic-primary-obstruction-constant-vanishing.md#why-the-constant-detector-is-well-defined), minimality makes every weight-minus-four relation-module coboundary zero on weight-four syzygies: their constant coefficients on quartic equations are zero. Hence

$$
\boxed{\sigma_4\kappa_2(\theta)=0,\qquad
\kappa_2:V_2\longrightarrow K_4.}
\tag{18}
$$

For a weight-five syzygy, the same calculation puts its linear primary value in the span of the cubic tangent values $\varphi(E_3)\subset R_1$. No vanishing of the entire primary class is inferred from these low-weight restrictions.

Assume $\kappa_2(\theta)=0$. Choose a second equation correction $v_i\in P_{d_i-4}$, so $F_i+t u_i+t^2v_i$ is flat to second order. In a fixed first-order polynomial representative, its class modulo $I$ is unique. Indeed the difference between two choices is a degree-minus-four conormal homomorphism. There are no ambient derivatives of that weight, and $T_R^1(-4)=0$ by (6). In particular the constants on quartic equations define a forced $v_4\in E_4^*$ in the chosen gauge.

For a fixed conormal representative, changing the polynomial lift of a quartic first-order value can only add constant multiples of quadratic equations. The associated second-order change is a multiple of $u_2=0$. Thus $v_4$ has no additional ambiguity from that lift choice. Its ambient change is exactly (15).

## The complete third-order equation

For a weight-six syzygy, the right side of (17) has weight four. Define the linear first-error map

$$
B_\theta:G_6\longrightarrow E_4,\qquad
B_\theta(\sigma)=
\left[\sum_i a_i u_i\right]\in(I/P_+I)_4.
\tag{19}
$$

It is independent of the choices of polynomial lifts and of the lift of the minimal weight-six syzygy: those changes add multiples of lower equations. It depends on the chosen ambient first-order representative.

Second-order flatness gives coefficients $c_i$ with

$$
\sum_i a_i v_i-\sum_i b_i u_i=\sum_i c_iF_i.
\tag{20}
$$

The corrected syzygy is $\sum_i(a_i-tb_i-t^2c_i)[F_i]$. Its third-order error is $-\sum_i b_i v_i-\sum_i c_i u_i$, modulo a possible third equation correction. For this weight-six syzygy, $c_i$ has weight $2-d_i$, so its contribution is zero by (16). The only surviving term in the first sum has $d_i=4$. A third equation correction consists of constants on sextic equations, whose coefficients in a weight-six syzygy are zero by minimality. Consequently

$$
\boxed{
\sigma_6\bigl(\kappa_3(\theta)\bigr)
=-\,v_4\circ B_\theta.
}
\tag{21}
$$

Because the second jet is unique, $\kappa_3$ is an intrinsic obstruction on the primary-zero locus. Although $B_\theta$ and $v_4$ separately depend on the first-order gauge, their contraction in (21) represents this intrinsic constant detector. Injectivity of $\sigma_6$ in (6) makes (21) the complete third obstruction, proving (7). A gauge with $v_4=0$ is sufficient; no existence of such a gauge is asserted.

If it vanishes, $T_R^1(-6)=0$ makes the third correction unique in the fixed gauge. All later obstructions lie in $T_R^2(-2n)$ for $n\ge4$ and vanish by (6). The [intrinsic graded extension theorem](nef-big-negative-weight-extension-integration.md) then gives integration.

## A dimension criterion with legitimate global choices

Choose a linear section from the finite-dimensional tangent space $V_2$ to its actual conormal representatives, and linear homogeneous polynomial lifts and decompositions in (17). The resulting $h_2$ is quadratic in the tangent coordinates.

Let $\partial$ be the relation-module coboundary in weight minus four. Its kernel is the space of degree-minus-four conormal maps, which is zero under (6). Thus it is injective. Choose a linear inverse on its image and extend that inverse linearly to the whole finite-dimensional syzygy-value space. Applying it to $-h_2$ gives a quadratic correction $v$ on all of $V_2$. On the primary-zero locus it is exactly the unique valid second correction. Its off-locus values have no deformation-theoretic meaning and are not used.

The $\dim K_4$ primary quadratics, together with the $e_4$ coordinates of this quadratic extension of $v_4$, are homogeneous equations on $V_2$. If (8) holds, the projective dimension bound for homogeneous equations over $\mathbf C$ supplies a nonzero common zero. At that point the primary obstruction is zero, $v$ is valid, and $v_4=0$. Equation (21) and (6) give integration. This proves (8) without treating second-order corrections as freely adjustable parameters.

Alternatively, $v_4B_\theta$ is a cubic polynomial tuple. On the primary-zero locus it belongs to the fixed subspace $\sigma_6(T_R^2(-6))\subset G_6^*$. Project linearly onto that subspace and choose its coordinates. Their common zero with the primary equations gives the alternative sufficient inequality

$$
\dim V_2>\dim K_4+\dim T_R^2(-6).
\tag{22}
$$

Neither inequality is proved to hold for the remaining Calabi–Yau branch.

Finally, the [quadratic cyclotomic restriction](cartier-cone-cyclotomic-constant-obstruction.md#the-quadratic-weight) says that an integrated weight-minus-two direction with nonzero quadratic constants requires $c_2(X)H=V+48$. When $c_2(X)H\ge2V$ and $V>48$, this is impossible. Thus in the requested high-Chern branch every integrated weight-minus-two direction lies in the space $V_2$ treated here. The remaining problem is to produce such a class satisfying the explicit primary and third-order conditions, or the sufficient dimension inequality.

