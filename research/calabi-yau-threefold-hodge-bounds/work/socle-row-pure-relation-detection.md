# Socle detection and a smaller conductor threshold

Date: 2026-10-25. Status: new full-section-ring deductions, pending separate mathematical review. A nonparameter finite base supplies trace-normalized socle cubics with zero primitive class. Away from the residual rational-normal-curve case, their quartic maps force a cubic-weight tangent with zero cubic constants to vanish on every pure relation. Independently, quadratic products fill the fourth-degree finite-section space when $d>2a$. This removes the fourth-degree normalization complement, improves the atomic conductor threshold to $r\ge3\beta^2+2$, and gives an all-pure-relation detector in weight minus two. The proof concerns actual full-ring maps and does not lift arbitrary finite-section tangents.

## Result

Use the normal full section ring, birational finite-base, exact cubic-quotient and residual-position setting of [quartic detection](cubic-weight-quartic-detection.md). Write

$$
R=P/I,\qquad P=P_0[z_1,\ldots,z_\beta],
\qquad P_0=\mathbf C[x_i,y_j],
\qquad \deg(x_i,y_j,z_k)=(1,2,3),
\tag{1}
$$

$$
S_0=\mathbf C[R_1,R_2],\qquad J_0=I\cap P_0.
\tag{2}
$$

For a general linear parameter triple $L\subset R_1$, let $Z=Z_{\mathrm{base}}\sqcup\Gamma$ be its finite complete intersection and put

$$
a=\dim R_1-3,\qquad
M=\operatorname{length}Z_{\mathrm{base}}-\operatorname{length}B.
\tag{3}
$$

Assume

$$
\boxed{M>0,\qquad a>M,\qquad a\ge3,\qquad d=\operatorname{length}\Gamma\ge2a-1,}
\tag{4}
$$

and assume the general reduced residual section is in linear general position and is not contained in a rational normal curve in $\mathbf P^{a-1}$.

Let $c_3$ be the cubic constant map. Let $\rho_{\mathrm{pure}}$ be restriction to every relation in $J_0$, as in [cubic generator elimination and conductor detection](cubic-generator-conductor-detection.md). Then

$$
\boxed{\ker c_3=\ker\rho_{\mathrm{pure}}
\quad\text{inside }T_R^1(-3).}
\tag{5}
$$

Thus, under the further normalization hypotheses of the conductor theorem,

$$
\boxed{
\ker c_3\simeq T^1(R/S_0,R)_{-3}
\simeq\operatorname{Der}_{S_0}(R,\operatorname{Frac}(R)/R)_{-3}.
}
\tag{6}
$$

A conductor with no divisorial support makes this space zero. The residual non-RNC hypothesis remains part of (5); no general exclusion of its exceptional geometry is asserted here.

There is a separate improvement of the conductor threshold, without imposing $M>0$ or the non-RNC hypothesis. Retain the mixed Artin Gorenstein and normalization hypotheses of the conductor note, assume $d>2a$, and put $\mathfrak c=(S_0:R)$. Then

$$
\boxed{
F_2F_2=H^0(Z,4H),\qquad
\operatorname{codim}_{R_1}\mathfrak c_1\le3\beta^2.
}
$$

If $|H|$ is section-atomic and $r\ge3\beta^2+2$, the conductor has no divisorial support and

$$
\boxed{
T^1(R/S_0,R)=0\text{ in every weight},\qquad
T_R^1(-2)\hookrightarrow T^1(S_0/\mathbf C,R)_{-2}.
}
$$

The sufficient section threshold is at most $77$ for $\beta\le5$. Combined with (5), it gives $\ker c_3=0$ under that theorem's nonparameter-base and non-RNC hypotheses, directly through normalization. The weight-minus-two statement detects restriction to all pure relations modulo quadratic translations; it does not assert detection by pure quartics alone.

## A decomposable socle-supported cubic

Put $\mathscr A=R/(L)$ and $V=\mathscr A_1=F_1$. The linear sections restrict to the ideal $J_B=I_{B/Z_{\mathrm{base}}}$. Its length is $M$, and restriction $V\to H^0(\Gamma,H)$ is injective.

Since $M>0$, some local $J_B$ is a nonzero ideal in an Artin local Gorenstein ring. It contains that ring's socle. Choose a cubic section $b$ in this socle, extended by zero on the other components, and normalize it so that

$$
b\in H^0(Z_{\mathrm{base}},J_B(3H)),\qquad
Vb=0,\qquad \operatorname{Tr}(b)=1.
\tag{7}
$$

The trace is nonzero on the local socle, and every linear section restricts to the maximal ideal there, so both assertions are available simultaneously.

For $p\in\Gamma$, let $e_p$ be the residual cubic supported at $p$ with trace one. Define

$$
z_p=b-e_p\in F_3,\qquad K_p=\ker[\operatorname{ev}_p:V\to\mathbf C].
\tag{8}
$$

Then $K_pz_p=0$ on all of $Z$. Moreover $z_p$ restricts to zero on $B$, so the exact cubic quotient gives

$$
\boxed{z_p\in VF_2.}
\tag{9}
$$

It can therefore be represented by a cubic polynomial using only the linear and quadratic generators. This zero primitive class distinguishes the present socle rows from the trace-active primitive row when $M=0$.

Take an actual homogeneous conormal map $\varphi$ of weight minus three with zero cubic constants. Its induced map $\varphi_L$ on $\mathscr A$ is zero on all relations through degree three. The quartic maps

$$
A_p:K_p\to V,\qquad A_p(x)=\varphi_L(xz_p)
\tag{10}
$$

are independent of the chosen cubic polynomial representatives. The exact syzygies give $xA_p(y)=yA_p(x)$ on $\Gamma$. The [codimension-one scroll theorem](quartic-multiplier-scroll-and-transition.md#the-scroll-forced-by-a-nonscalar-map) and the non-RNC assumption consequently make every $A_p$ scalar inclusion.

## Fixing the lower generators at a residual point

Let

$$
K_0=\ker[V\longrightarrow H^0(J_B(H))].
\tag{11}
$$

Its dimension is at least $a-M>0$. At most $M$ residual points are common zeros of $K_0$: linear general position makes vanishing at $t$ residual points impose $t$ independent conditions while $t\le a$. Call a residual point good if some $x_0\in K_0$ is nonzero there. There are at least

$$
d-M\ge a
\tag{12}
$$

good points.

Fix a good $p$. Localize $\mathscr A$ at an invertible quadratic parameter. Its residual component at $p$ is $\mathbf C[\theta,\theta^{-1}]$, with $\deg\theta=1$. As in the [parameter-base quartic detector](parameter-base-cubic-kernel-bound.md#supported-values-detect-every-reduced-quartic), smoothness of this component extends the localized conormal map to a homogeneous ambient derivation $\partial_p$ of degree minus three. This is a derivation from the localized ambient polynomial algebra, not a derivation of $\mathscr A$ itself.

Since $z_p(p)\ne0$, the scalar condition on $A_p$ makes the linear values of $\partial_p$ radial. Subtract a derivation of the Laurent component to arrange

$$
\partial_p(V)=0
\tag{13}
$$

without changing its conormal values. Vanishing of relation values through degree three now defines linear functionals

$$
\ell_p:F_2\to\mathbf C,\qquad
\nu_p:F_3\to\mathbf C,
\qquad \nu_p(xq)=x(p)\ell_p(q),
\qquad \ell_p(V^2)=0.
\tag{14}
$$

Use compatible frames on $\Gamma$ and let $W\subset F_2$ be the pure residual quadratic subspace. Under the weighted residual trace pairing,

$$
W=(V|_\Gamma)^\perp,
\qquad D_\Gamma:=\ker\operatorname{Tr}_\Gamma\subset F_3.
\tag{15}
$$

Represent $\nu_p|_{D_\Gamma}$ by a vector $\alpha\in\mathbf C^\Gamma$, modulo constants. For $x\in K_p$ and $q\in W$, (14) makes $\operatorname{Tr}_\Gamma(\alpha xq)=0$. Thus coordinate multiplication by $\alpha$ takes the residual code of $K_p$ into itself. It is scalar: subtract an eigenvalue, and the no-zero-product property for two nonzero linear sections makes any rectangular multiplier with a nonzero kernel zero. Therefore $\alpha$ is constant off $p$. For some scalar $\kappa$,

$$
\nu_p|_{D_\Gamma}=\kappa\operatorname{ev}_p,
\qquad \ell_p|_W=\kappa\operatorname{ev}_p.
\tag{16}
$$

Choose $x_0\in K_0$ nonzero at $p$. Its square has zero base restriction, so $x_0^2\in W$. Equations (14) and (16) force $\kappa=0$. For an arbitrary $q\in F_2$, the product $x_0q$ also has zero base restriction and belongs to $D_\Gamma$. Consequently

$$
0=\nu_p(x_0q)=x_0(p)\ell_p(q).
$$

Hence

$$
\boxed{\partial_p(R_1)=\partial_p(R_2)=0
\quad\text{on every good residual component}.}
\tag{17}
$$

Every pure relation therefore has zero localized conormal value there. In particular every pure quartic relation of the parameter quotient has value in $V$ vanishing at the at least $a$ good points. Linear general position makes that value zero.

## Vary the actual linear parameter space

Let $F\in J_0$ be any homogeneous pure relation. Its actual value $q=\varphi(F)$ has degree $\deg F-3$. Values in degrees at most zero already vanish by the cubic-constant hypothesis. Suppose a remaining value $q$ is nonzero.

Choose the linear parameter space $L$ generally so that all preceding conditions hold and $q$ is nonzero at every residual point. This is possible: the complete degree-one map is birational, and a general complementary linear section of its three-dimensional image avoids the image of the proper zero divisor of $q$ away from the base. But there is a good residual point, and (17) makes the value of the pure polynomial $F$ zero there. Its localized conormal value is the restriction of the actual section $q$, a contradiction.

Thus $\varphi(J_0)=0$. Conversely, every cubic relation of the minimal presentation is pure, since a linear term in a cubic generator would contradict its minimality. Hence vanishing on all pure relations implies zero cubic constants, proving (5). Cubic translations act trivially on $J_0$, so the equality descends to cotangent classes.

The relative description (6) and the conductor consequence are the established conclusions of the conductor note applied to this equality. The argument does not assert that $J_0$ is generated through weight four. Pure relations created after imposing $L$ need not lift to pure quartic relations of the original presentation; their actual induced values are used only on the parameter quotient. No statement that original pure quartic values alone detect the full tangent is needed.

The socle element in (7) has zero primitive cubic class, and supplies a detector rather than a deformation direction. In particular, it does not by itself construct a weight-minus-two tangent or solve an obstruction equation in that weight.

## Quadratic products fill degree four

This section uses only $d>2a$, residual linear general position, the complete-intersection trace pairing, injectivity of $V\to\mathbf C^\Gamma$, and surjectivity of $F_2\to H^0(Z_{\mathrm{base}},2H)$. In particular, it does not assume a parameter base or exclude a rational normal curve.

Suppose $f\in H^0(Z,-H)$ annihilates $F_2F_2$ under the perfect trace pairing with $H^0(Z,4H)$. Since $F_2=V^\perp$, this is equivalent to

$$
fF_2\subset V.
\tag{18}
$$

Let $T\subset\Gamma$ be the support on which $f$ is nonzero, and put $t=|T|$. The pure residual space $W=(V|_\Gamma)^\perp\subset F_2$ has dimension $d-a$ and is the dual of a linear-general-position evaluation code. Restriction to any $t$ residual coordinates therefore has rank $\min(t,d-a)$. For clarity, the kernel of $W\to\mathbf C^T$ is the orthogonal of the projection of $V$ to the complementary $d-t$ coordinates; its dimension is $\max(0,d-t-a)$, giving the stated rank.

Multiplication by $f$ preserves that rank on $T$. But (18) places $fW$ inside the subspace of $V$ supported on $T$, whose dimension is $\max(0,a-d+t)$ by linear general position. If $t>0$, this would require

$$
\min(t,d-a)\le\max(0,a-d+t).
\tag{19}
$$

For $t\le d-a$, the left side is positive and the right side zero. For $t>d-a$, the left side is $d-a>a$, while the right side is at most $a$. Both are impossible. Hence $f|_\Gamma=0$.

Now $fF_2\subset V$ is supported on $Z_{\mathrm{base}}$. Injectivity of $V\to\mathbf C^\Gamma$ makes it zero. Surjectivity of $F_2\to H^0(Z_{\mathrm{base}},2H)$ then makes $f$ zero on the base as well. The annihilator is zero, so perfect trace duality proves

$$
\boxed{F_2F_2=H^0(Z,4H).}
\tag{20}
$$

## The actual normalization complement

Let $A_0=\mathbf C[s_1,s_2,s_3,\eta]$ be the parameter ring of weights $(1,1,1,2)$, over which $R$ is finite free. Let $Q=R/A_{0,+}R$, and let $\overline S_0$ be the image of $S_0$ in $Q$. The established mixed reduction is Gorenstein with socle $Q_5$.

Equation (20) descends to $Q_4=Q_2^2$, so $\overline S_{0,4}=Q_4$. Also $Q_1Q_4=Q_5$: the perfect pairing of $Q_1$ and $Q_4$ has nonzero image in the one-dimensional socle. Thus weight five is in $\overline S_0$ as well. Weights zero, one and two are in it by definition, while the missing weight-three space is precisely $C$, of dimension $\beta$.

Choose a homogeneous basis of $Q$ adapted to $\overline S_0$, and lift every basis vector in $\overline S_0$ to an actual element of $S_0$. Lifting the remaining $\beta$ cubic vectors to $R$ gives a homogeneous free $A_0$-basis of $R$, because $R$ is free over $A_0$. Consequently there is an actual decomposition

$$
\boxed{
R=F\oplus G,\qquad F\subset S_0,\qquad
G=A_0(-3)^\beta.
}
\tag{21}
$$

This is the passage from the finite quotient to actual full-ring module data. It is not a claim that $R$ is free over $S_0$, or that $R/S_0$ is free over $A_0$.

Let $\pi:R\to G$ be projection. For $x\in R_1$, the compressed operator $\pi\circ m_x|_G$ has degree one and is a $\beta\times\beta$ matrix with entries in $(A_0)_1$, which has dimension three. The kernel of this linear operator-assignment map consists of actual conductor sections: if $xG\subset F$, then $xG\subset S_0$, and also $xF\subset S_0$ because $x\in S_0$. Therefore $xR\subset S_0$. It follows that

$$
\boxed{\operatorname{codim}_{R_1}\mathfrak c_1\le3\beta^2.}
\tag{22}
$$

If $r\ge3\beta^2+2$, there are two independent linear conductor sections. Any divisorial conductor component would be a common fixed divisor of those sections, contrary to section atomicity. Hence the conductor has no height-one support. The irrelevant vertex of the four-dimensional cone has codimension four and does not affect this assertion.

## Relative vanishing and the weight-two detector

The finite birational normalization $S_0\subset R$ has common fraction field $K$. The relative cotangent argument in the conductor note gives, without fixing an internal weight,

$$
T^1(R/S_0,R)\simeq\operatorname{Der}_{S_0}(R,K/R).
\tag{23}
$$

For such a derivation $\delta$, every $c\in\mathfrak c$ and $u\in R$ satisfy $c\delta(u)=0$, because $c,cu\in S_0$. Thus $\delta(R)\subset(R:\mathfrak c)/R$. Normality and the absence of height-one conductor support give $(R:\mathfrak c)=R$: at every height-one localization the conductor is the unit ideal, and a normal domain is the intersection of its height-one localizations in $K$. Hence the right-hand side of (23) is zero in every weight.

Cotangent transitivity consequently injects $T_R^1(-2)$ into $T^1(S_0/\mathbf C,R)_{-2}$. In the pure presentation $P_0\to S_0$, this target is

$$
\frac{\operatorname{Hom}_{S_0}(J_0/J_0^2,R)_{-2}}
{\{D|_{J_0}:D\in\bigoplus_j\mathbf C\,\partial_{y_j}\}}.
\tag{24}
$$

Thus if the values of an actual weight-minus-two tangent on every pure relation agree with one constant quadratic translation, its class is zero. Remaining cubic-coordinate changes have the allowed form $z_i\mapsto z_i+\epsilon\ell_i$, with $\ell_i\in R_1$; they are ambient coordinate changes, not additional relative tangent classes. No tangent or unobstructed direction in weight minus two is constructed by this detector.
