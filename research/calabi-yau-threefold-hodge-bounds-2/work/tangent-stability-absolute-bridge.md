# Tangent stability and the absolute-constant limitation

Date: 2026-10-28. Status: the stability strip and ensuing inequality are new deductions in this exploration, with full arguments below; they await separate mathematical review. They do not bound the primitive volume or the middle Hodge number absolutely. The resulting Euler estimate is weaker than the existing linear Euler estimates. Its purpose is to remove an unnecessary stability hypothesis and distinguish a genuinely uniform Bogomolov–Gieseker constant from the remaining volume dependence.

Let $X$ be a smooth connected complex projective threefold with $K_X\simeq\mathcal O_X$ and $H^1(X,\mathcal O_X)=H^2(X,\mathcal O_X)=0$. Assume $\rho(X)=1$, and let $H$ generate $\operatorname{NS}(X)$ modulo torsion in the ample direction. Put

$$
V=H^3,\qquad c=c_2(X)H>0,\qquad e=\int_Xc_3(X),\qquad a=\frac cV.
\tag{1}
$$

## Result

Both $T_X$ and $\Omega_X^1$ are tilt-semistable in the region

$$
\boxed{-\frac13<\beta<0,\qquad \alpha^2>\frac{3c}{8V}.}
\tag{2}
$$

Here the tilted heart is $\operatorname{Coh}^{\beta H}(X)$ and the slope convention is

$$
\nu_{\alpha,\beta}(F)=
\frac{H\operatorname{ch}_2^{\beta H}(F)-\alpha^2V\operatorname{rk}(F)/2}
{H^2\operatorname{ch}_1^{\beta H}(F)}.
\tag{3}
$$

There is an absolute constant $\mathsf C_0$, valid for all smooth threefolds in the target class and all ample Cartier $H$, such that

$$
\boxed{
|e|\le
\frac{25c^2}{36Vt}+\frac23ct+2\mathsf C_0\sqrt{6Vc}
\qquad(0<t\le\tfrac13).
}
\tag{4}
$$

One may take $\mathsf C_0=96\cdot6144^2$ using only the fixed-multiple argument already recorded in [the general polarization criterion](global-boundedness.md#normal-generation-after-a-fixed-multiple). In particular,

$$
|e|\le\frac{25c^2}{12V}+\frac{2c}{9}+2\mathsf C_0\sqrt{6Vc}.
\tag{5}
$$

If $c/V\le8/75$, minimizing the first two terms in (4) gives

$$
|e|\le\frac{10}{3\sqrt6}\frac{c^{3/2}}{\sqrt V}
+2\mathsf C_0\sqrt{6Vc}.
\tag{6}
$$

The coefficient in the generalized inequality is therefore not an additional uncontrolled parameter in this ample Calabi–Yau setting. Equations (4)–(6) nevertheless retain the volume scale.

## Tangent slope stability

The positive-$c$ and Picard-one hypotheses ensure that the restricted holonomy is $\operatorname{SU}(3)$. Indeed, the smooth Beauville–Bogomolov decomposition leaves, in dimension three, the possibilities of a finite étale abelian cover, a finite étale cover by a K3 surface times an elliptic curve, or an irreducible Calabi–Yau cover. The abelian case has $c=0$. In the product case, the two parallel factor Kähler classes descend after averaging over a Galois cover and give two independent real $(1,1)$ classes. Since $h^{2,0}(X)=0$, this contradicts $\rho(X)=1$.

The remaining irreducible $\operatorname{SU}(3)$ representation makes $T_X$ and its dual slope-stable for $H$. This is the smooth case of the holonomy and stability results in [Greb–Guenancia–Kebekus, Proposition 7.9 and Theorem 8.1](https://msp.org/gt/2019/23-4/gt-v23-n4-p08-s.pdf). No simple-connectivity assumption on $X$ is needed.

## Stability strip

The argument works for any slope-stable rank-three vector bundle $E$ with $c_1(E)\equiv0$ and

$$
\frac{H\operatorname{ch}_2(E)}V=-a<0.
$$

Fix $\beta\in(-1/3,0)$. Large-volume tilt stability, the wall-and-chamber property, and discriminant nonnegativity for tilt-semistable factors are the standard inputs from [Bayer–Macrì–Stellari, §2–3](https://arxiv.org/pdf/1410.1585). We show that every actual wall on this vertical line has squared radius at most $3a/8$.

At an actual wall, take a destabilizing exact sequence

$$
0\longrightarrow F\longrightarrow E\longrightarrow G\longrightarrow0
\quad\text{in }\operatorname{Coh}^{\beta H}(X),
\tag{7}
$$

with finite-slope semistable factors. Taking ordinary sheaf cohomology shows that $F$ is a torsion-free sheaf and gives

$$
0\longrightarrow K:=\mathcal H^{-1}(G)
\longrightarrow F\longrightarrow I\longrightarrow0,
\qquad I\subseteq E.
\tag{8}
$$

Since $F$ belongs to the positive part of the slope torsion pair, every nonzero torsion-free quotient of $F$, including $I$, has slope strictly greater than $\beta$.

If $s=\operatorname{rk}(I)<3$, slope stability of $E$ and integral Picard rank one imply

$$
\mu_H(I):=\frac{H^2c_1(I)}{Vs}\le-\frac1s\le-\frac12<\beta,
$$

a contradiction. Thus $\operatorname{rk}(I)=3$. Write $c_1(I)\equiv-kH$, where $k\ge0$ because $I\subseteq E$ has full rank. The inequality $-k/3>\beta>-1/3$ forces $k=0$.

If $\operatorname{rk}(F)=3$, then $K=0$ and $F=I\subseteq E$ has quotient supported in codimension at least two. Its second Chern character satisfies $H\operatorname{ch}_2(F)\le H\operatorname{ch}_2(E)$, so it cannot produce a genuine destabilizing wall. The equality case differs only by a zero-dimensional quotient and does not define a wall for the first tilt slope. Hence every genuine wall has

$$
f:=\operatorname{rk}(F)\ge4,\qquad
\operatorname{rk}(G)=3-f<0.
\tag{9}
$$

Write the normalized first three Chern coordinates as

$$
\operatorname{ch}_{\le2,H}(E)=(3,0,-a),\qquad
\operatorname{ch}_{\le2,H}(F)=(f,x,y).
$$

The numerical wall is a semicircle with center $s$ and radius $R$ satisfying

$$
s=\frac{3y+fa}{3x},\qquad
R^2=s^2-\frac{2a}{3}.
\tag{10}
$$

There is no semicircular wall when $x=0$; equal slopes then impose equality of the first three normalized coordinates up to rank and give no genuine wall. For $x\ne0$, normalized discriminant nonnegativity gives

$$
\begin{aligned}
0&\le\overline\Delta_H(F)/V^2=(x-fs)^2-f^2R^2,\\
0&\le\overline\Delta_H(G)/V^2=(-x+(f-3)s)^2-(f-3)^2R^2.
\end{aligned}
\tag{11}
$$

Both tilted first-Chern denominators in (7) are positive. At the wall point $|\beta-s|<R$, these denominator signs and (11) select the positive square roots:

$$
x-fs\ge fR,\qquad
-x+(f-3)s\ge(f-3)R.
\tag{12}
$$

For example, $x-fs=(x-f\beta)+f(\beta-s)>-fR$, so the negative square-root alternative is impossible. The other inequality follows in the same way. Adding (12) gives $-3s\ge(2f-3)R$. Using (10),

$$
9\left(R^2+\frac{2a}{3}\right)
\ge(2f-3)^2R^2,
$$

and consequently

$$
\boxed{R^2\le\frac{3a}{2f(f-3)}\le\frac{3a}{8}.}
\tag{13}
$$

No actual wall can meet the region $\alpha^2>3a/8$. Starting from large volume proves (2), first for $T_X$ and then for its slope-stable dual, which has the same first three Chern coordinates.

## Uniform generalized inequality

[Li–Liu–Perry–Zhao, Theorem 1.1 and Remark 5.4, arXiv:2610.18595v1](https://arxiv.org/html/2610.18595v1#S5.SS4) give, for every tilt-semistable object,

$$
Q_{\alpha,\beta}(E)
+6\mathsf C\,H^2\operatorname{ch}_1^{\beta H}(E)
\sqrt{\overline\Delta_H(E)}\ge0,
\tag{14}
$$

where

$$
Q_{\alpha,\beta}(E)=
\alpha^2\overline\Delta_H(E)
+4\bigl(H\operatorname{ch}_2^{\beta H}(E)\bigr)^2
-6H^2\operatorname{ch}_1^{\beta H}(E)\operatorname{ch}_3^{\beta H}(E).
$$

For a Calabi–Yau threefold, their explicit constant is $\mathsf C=96m^2$ whenever $mH$ is very ample: the quotient of the restricted projective cotangent bundle makes $\Omega_X^1(2mH)$ globally generated. The fixed multiple $6144H$ in [the general polarization criterion](global-boundedness.md#normal-generation-after-a-fixed-multiple) therefore gives the absolute choice in (4). This use does not normalize $H$ to a rational class or discard its Cartier index.

For $T_X$ the twisted Chern data are

$$
\begin{aligned}
H^2\operatorname{ch}_1^{\beta H}(T_X)&=-3\beta V,\\
H\operatorname{ch}_2^{\beta H}(T_X)&=-c+\frac32\beta^2V,\\
\operatorname{ch}_3^{\beta H}(T_X)&=\frac e2+\beta c-\frac12\beta^3V,\\
\overline\Delta_H(T_X)&=6Vc.
\end{aligned}
\tag{15}
$$

Thus the complete left side of (14) is

$$
6Vc(\alpha^2+\beta^2)+4c^2+9\beta Ve
-18\mathsf C_0\beta V\sqrt{6Vc}.
\tag{16}
$$

For $\Omega_X^1$, only the sign of the $e$ term changes. Apply both inequalities in (2), put $t=-\beta$, and divide by $9tV$. This gives

$$
|e|\le\frac{2c}{3t}(\alpha^2+t^2)
+\frac{4c^2}{9tV}+2\mathsf C_0\sqrt{6Vc}.
$$

Letting $\alpha^2\downarrow3c/(8V)$ proves (4) for $t<1/3$; continuity includes $t=1/3$. Formula (6) follows by taking $t=5\sqrt{c/(24V)}$ when this is at most $1/3$.

## Remaining scale

After division by $V^2$, the tangent expression (16) depends only on

$$
a=\frac cV,\qquad b=\frac eV,
$$

and the fixed stability coordinates and constant:

$$
6a(\alpha^2+\beta^2)+4a^2+9\beta b
-18\mathsf C_0\beta\sqrt{6a}.
\tag{17}
$$

The cotangent expression replaces $b$ by $-b$. The established stability region also depends only on $a$. Thus the complete direct calculation controls ratios and leaves the common integral scale unchanged.

For an explicit numerical check, the data

$$
(V,c,e)=(6n,12n,-12n),\qquad
(h^{1,1},h^{2,1})=(1,1+6n)
\tag{18}
$$

satisfy the line-bundle Riemann–Roch congruence and give $h^0(H)=2n$. They also satisfy both uncorrected tangent polynomials throughout the proved strip: there $a=2$, $b=-2$, and

$$
12(\alpha^2+\beta^2)+16\pm18\beta>0.
$$

The nonnegative correction only increases these quantities. This is a formal numerical ray, not a construction of Calabi–Yau threefolds or stable tangent bundles with these invariants. It shows specifically that the inequalities proved here, even strengthened by removing their correction, cannot eliminate an unbounded integral scale by arithmetic alone.

For Picard number one, $e=2(1-h^{2,1})$. The existing very-ample inequality $e+6c_2(X)A>0$, applied to a fixed very ample multiple $A=m_0H$, already gives a stronger linear bound in $c$; see [Kanazawa, arXiv:2609.17513v2, §5.2](https://arxiv.org/html/2609.17513v2#S5.SS2). Neither estimate supplies an upper bound for $c$ or for $V$. The new content is the direct stability region and the uniformity of $\mathsf C_0$, not an improved Hodge estimate or a general obstruction to every possible use of stability theory.
