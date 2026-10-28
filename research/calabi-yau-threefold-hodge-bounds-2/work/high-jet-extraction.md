# Extraction budget for the actual high-jet map

Date: 2026-10-28. Status: new quantitative control of the constructed map, with proofs below, pending separate mathematical review. The full residual base ideal is retained. Its resolution gives a canonical-discrepancy budget, a weighted branch-discriminant bound, and a reduced extraction-support bound, all of order $V^{3/4}$. The same intersection calculation improves the map-degree constant from ten to eight. It does not make the intrinsic mixed support nonbig or produce a smaller integral source class.

## Setup and result

Use the actual map construction of [minimum-degree-production.md](minimum-degree-production.md#the-jet-map-comparison). Thus $X$ is a smooth strict projective Calabi–Yau threefold outside the fibred smooth flop class, $H$ is an actual nef representative of the minimum positive integral movable volume, and

$$
V=H^3\ge20^4,
\quad m=\lfloor V^{1/4}\rfloor,
\quad t=m-2,
\quad N=\left\lfloor\frac{V-36}{m(m+1)(m+2)}\right\rfloor.
\tag{1}
$$

Choose the very general points and the actual six-dimensional high-jet section space as in that construction. Outside its alternative Hodge bound $42$, the image has dimension three. A general linear projection gives

$$
\phi:X\dashrightarrow\mathbf P^3.
$$

The final linear projection is finite on the actual projective three-dimensional image: its centre is disjoint from that image, and the pulled-back hyperplane class is ample. Thus it introduces no new moving class on a resolution. The same argument below applies to the full high-jet kernel whenever its actual image has dimension three.

Let $a_0:X_0\to X$ blow up the selected points, with exceptional planes $E_i$, and put

$$
Q_0=a_0^*H-t\sum_iE_i.
$$

The construction proves $Q_0$ nef. There is a smooth resolution

$$
W\xrightarrow{\pi}X_0\xrightarrow{a_0}X,
\qquad h:W\longrightarrow\mathbf P^3,
$$

on which, writing $a=a_0\pi$,

$$
M=h^*\mathcal O_{\mathbf P^3}(1),
\qquad Q=\pi^*Q_0,
\qquad C=Q-M,
\qquad e=M^3=\deg\phi,
\qquad T=C\cdot M^2,
\tag{2}
$$

the following hold:

$$
\boxed{
C\ge0\text{ is integral and }a\text{-exceptional},
\qquad K_W^{\Omega}\le2C,
\qquad 0\le T\le Q^3-e.
}
\tag{3}
$$

Here $K_W^\Omega$ is the effective canonical divisor of the pullback of a nowhere-zero source volume form. Every prime exceptional over $X$ that occurs on the finite normalization of $\mathbf P^3$ is included in the positive support of $C$ on $W$.

Let $E\subset\mathbf P^3$ be the full reduced image of these normalization primes, and let $\Gamma$ be the canonical norm sub-boundary. Let $\mathcal D$ be the divisorial ramification discriminant: its coefficient at a target prime $B$ is $\sum_{F\mid B}f_F(r_F-1)$. Then

$$
\boxed{
\deg E\le T,
\qquad
e\deg\Gamma^-\le2T,
\qquad
\deg\mathcal D\le4e+2T.
}
\tag{4}
$$

The first degree is reduced support degree; the second uses the actual rational negative coefficients of the norm divisor; the third uses the ramification and residue weights just specified. In particular, if $B_{\rm red}=\operatorname{Supp}\mathcal D$, then

$$
\boxed{
\deg(B_{\rm red}\cup E)
\le4e+3T\le4Q^3\le40V^{3/4}.
}
\tag{5}
$$

This controls all additional curve, point, nonordinary, and infinitely near base contributions to divisorial extraction. No assertion is made that the first point blowups resolve the map.

## A resolution with a canonical budget

Let $I$ be the actual base ideal of the section space. Section atomicity gives no fixed source prime divisor. The imposed jets give the factorization

$$
I\mathcal O_{X_0}
=\mathcal O_{X_0}\left(-m\sum_iE_i\right)J_0
\tag{6}
$$

for an ideal $J_0$. This ideal retains every old base curve, any excess order $\mu_i-m$ at a selected point, and all residual base structure.

Use controlled principalization of the marked ideal $(J_0,1)$, with the initial exceptional planes included in the boundary. At each smooth blowup, the controlled transform divides out one exceptional factor; at the end it is the unit ideal. Existence and these transform conventions are [Włodarczyk, *Simple Hironaka Resolution in Characteristic Zero*, §2.2, §2.4 and Theorem 4.0.1](https://www.math.purdue.edu/~wlodarcz/singularities/Resolution.pdf). Divisorial-factor removal can be treated as the corresponding Cartier-centre bookkeeping step; it adds no relative canonical discrepancy.

Let $D_j$ be the accumulated divisor of removed factors after a sequence of these steps. At a blowup $\sigma$ of a smooth centre of codimension $c\le3$, the recurrences are

$$
D_{j+1}=\sigma^*D_j+F_{j+1},
\qquad
K_{X_{j+1}/X_0}
=\sigma^*K_{X_j/X_0}+(c-1)F_{j+1}.
\tag{7}
$$

Since $c-1\le2$, induction gives

$$
K_{W/X_0}\le2D_0,
\qquad J_0\mathcal O_W=\mathcal O_W(-D_0),
\tag{8}
$$

where $D_0$ now denotes the final accumulated divisor. All divisors involved are integral. This convention avoids assuming that an arbitrary principalization sequence blows up only the residual moving-base locus: the mark-one factor removed at each step is explicitly counted in $D_0$.

The moving system is generated on $W$, and (6) gives

$$
M=a^*H-m\pi^*\sum_iE_i-D_0,
\qquad
C=2\pi^*\sum_iE_i+D_0.
\tag{9}
$$

Also $K_{X_0}^\Omega=2\sum_iE_i$. Combining (8) and (9) proves the slightly stronger inequality

$$
\boxed{
K_W^\Omega
\le2C-2\pi^*\sum_iE_i
\le2C.
}
\tag{10}
$$

No fixed source prime was present, so $C$ is $a$-exceptional. Conversely, every $a$-exceptional prime has positive canonical coefficient because the source is smooth. Equation (10) then makes its coefficient in $C$ positive; integrality makes it at least one. This includes every prime that survives on the finite normalization over $\mathbf P^3$.

The two divisors $Q$ and $M$ are nef. Their difference $C$ is effective, though it need not be nef. Thus

$$
Q^3-e=C\cdot(Q^2+QM+M^2)\ge C\cdot M^2=T,
\tag{11}
$$

which proves (3). Further smooth blowups after the map becomes a morphism can create only exceptional divisors mapping into curves or points of $\mathbf P^3$; they add no normalization prime over a target divisor. The degree calculations can therefore be made on the resolution just constructed.

## Full extraction and weighted ramification

Factor $h$ through the finite normalization $p:Z\to\mathbf P^3$. For a prime $F\subset W$ mapping onto a target surface $B$, write $f_F=[\mathbf C(F):\mathbf C(B)]$. Projection formula gives

$$
F\cdot M^2=f_F\deg B.
\tag{12}
$$

For every component $B$ of $E$, at least one such $F$ is exceptional over $X$ and has coefficient $c_F\ge1$ in $C$. Therefore

$$
\deg E
\le\sum_{F\text{ exceptional over }X}f_F\deg h(F)
\le\sum_Fc_Ff_F\deg h(F)=T,
\tag{13}
$$

where divisors with lower-dimensional image contribute zero. The same bound controls the number of exceptional normalization primes, since every positive summand is an integer at least one. It does not count all divisors on an arbitrarily extended resolution.

Put $a_F=A_X(F)-1$, the coefficient of $K_W^\Omega$. At a target divisor $B$, the norm formula gives

$$
e\gamma_B=e-\sum_{F\mid B}f_F(a_F+1).
$$

Using $e=\sum r_Ff_F$ and $r_F\ge1$,

$$
e\gamma_B^-
\le\sum_{F\mid B}f_Fa_F.
$$

Sum with target degrees and apply (10):

$$
e\deg\Gamma^-
\le K_W^\Omega\cdot M^2\le2T.
\tag{14}
$$

For the weighted ramification statement, let $R_h$ be the effective Jacobian divisor of the generically finite morphism $h$. Its line bundle gives

$$
R_h\sim K_W-h^*K_{\mathbf P^3}.
$$

Its coefficient along a divisor dominating $B$ is $r_F-1$, and divisors contracted by $h$ have zero divisorial pushforward. Consequently

$$
\boxed{
\deg\mathcal D=R_h\cdot M^2
=4e+K_W^\Omega\cdot M^2
\le4e+2T.
}
\tag{15}
$$

This statement concerns the codimension-one discriminant and requires no flatness or canonical-singularity assertion for $Z$. The effective Jacobian divisor is intrinsically defined; the chosen source volume form computes its numerical canonical class, not a literal equality of divisors from incompatible top-form choices.

Every positive coefficient of $\mathcal D$ is an integer at least one. Hence $\deg B_{\rm red}\le\deg\mathcal D$. Equations (13) and (15) prove (5). Independently, $\deg\Gamma=4$ by the norm principal-divisor identity, so (14) also bounds the positive norm degree by

$$
\deg\Gamma^+\le4+\frac{2T}{e}.
\tag{16}
$$

## The selected-plane budget and a sharper map degree

Let $\mu_i\ge m$ be the actual common order of the section space at the selected point $q_i$, and let $\widetilde E_i$ be the strict transform of its first exceptional plane. Then

$$
\operatorname{mult}_{\widetilde E_i}C=\mu_i-t,
\qquad
Q^2\widetilde E_i=t^2,
\qquad d_i:=M^2\widetilde E_i\ge0.
$$

The restrictions of $Q$ and $M$ to this surface are nef. Applying the surface Hodge index inequality, on a resolution if necessary, gives

$$
QM\widetilde E_i\ge t\sqrt{d_i}.
$$

Taking just these components in (11) yields the sharper budget

$$
\boxed{
Q^3-e\ge
\sum_i(\mu_i-t)\bigl(t^2+t\sqrt{d_i}+d_i\bigr).
}
\tag{17}
$$

Thus both excess imposed vanishing and the degrees of surface images consume the same finite budget. No condition on the remaining base ideal has been added.

Dropping the last two nonnegative terms in each summand gives

$$
\boxed{
e\le V-t^2\sum_i\mu_i
\le V-Nm(m-2)^2
<8V^{3/4}.
}
\tag{18}
$$

For the numerical constant, write $x=V^{1/4}$, so $m\le x<m+1$, and use $N\ge(V-36)/(m(m+1)(m+2))-1$. The right side of (18), divided by $x^3$, is at most

$$
\frac{7m-2}{m+2}
 +\left(1-\frac2m\right)^2+\frac{36}{m^3}
=8-\frac{16}{m+2}-\frac4m+\frac4{m^2}+\frac{36}{m^3}<8
$$

for $m\ge20$. This improves the degree constant for the same actual construction. The original bound $Q^3\le10V^{3/4}$ still governs the full support budget (5).

## What the first leading forms do not determine

Near $q_i$, write the four actual coordinate sections as

$$
s_j=z^{\mu_i}\bigl(F_{j,\mu_i}+zF_{j,\mu_i+1}+\cdots\bigr).
$$

The rational map on the exceptional plane is defined by its nonzero degree-$\mu_i$ initial forms. These may have a common curve factor, and they may define a map to a curve. Let the common factor have degree $g_i$, and resolve the remaining plane system, with base-point multiplicities $b_{i,\alpha}$. Its moving square is

$$
d_i=(\mu_i-g_i)^2-\sum_\alpha b_{i,\alpha}^2.
\tag{19}
$$

The first plane has a surface image $B_i$ exactly when $d_i>0$. In that case

$$
d_i=f_i\deg B_i,
\qquad A_X(E_i)=3.
\tag{20}
$$

For an equation $R_i$ of that image, of degree $\beta_i$, its ramification index is

$$
r_i=\operatorname{ord}_{q_i}R_i(s_0,s_1,s_2,s_3)-\mu_i\beta_i.
\tag{21}
$$

This depends on higher jets, not just the imposed order. In particular, none of (19)–(21) identifies $r_i$ with $m$, assumes $f_i=1$, or asserts that every selected plane survives as an extraction surface. Higher base-resolution divisors can survive even when a first plane does not. They are already included in (13)–(15).

## The remaining source-support problem

The original $\mathbf P^3$ extraction support is necessarily nonempty, as recorded in the companion [normal-selector feedback argument](normal-selector-feedback.md). If its finite normalization had no prime exceptional over $X$, prime-inequality section transfer would give $V=e$, whereas $e\le Q^3<V$. Thus the initial reduced support $E$ is big on $\mathbf P^3$.

This does not determine its intrinsic minimum after target saturation. If no source prime is contracted by the rational map, the existing saturation theorem already makes $\kappa_{\rm exc}=3$. In other cases a contracted source prime is necessary for this kind of target repair, but neither its existence nor its usefulness is proved by the present budget.

There is also no automatic source-volume transfer from (13). If $d=\deg E$, substituting the coordinate sections into an equation of $E$ produces an actual divisor in $|dH|$. The represented mixed sheets occur in its support, together with any source primes contracted into $E$. Consequently the controlled target degree does not give a source class whose volume is $d$ or $ed^3$: the retained source class involves $H$, whose minimum volume is the unknown $V$.

The separate [finite blowup-family construction](jet-map-family-production.md) supplies actual sublinear-degree maps with intrinsic big mixed support. It uses a different very ample class on the point blowup and does not identify its finite-map geometry with the six-section system studied here. It nevertheless rules out inferring nonbigness merely from sublinear degree and point-supported extraction.

The new output is therefore the complete quantitative budget (3)–(5), the refined selected-plane inequality (17), and the sharper actual degree (18). Canonicality of the normalization, nonbigness of $D_{\rm mix}$, and an integral source-volume decrement remain unproved.
