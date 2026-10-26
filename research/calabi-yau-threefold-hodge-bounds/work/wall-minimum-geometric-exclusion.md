# Riemann–Roch minimum criterion and Wall exclusion

Date: 2026-10-25. Scope corrected: 2026-10-27. Status: the actual restriction-nefness criterion remains a general effectivity and minimum-volume argument, pending separate mathematical review. It produces a movable class at the minimum's mixed degree and bounds its nef volume by its cubic and Chern values. Its application to [the formal Wall minimum lattice](minimum-volume-wall-obstruction.md) requires the rigid-endpoint hypothesis stated below, or the actual restriction hypothesis directly. The old unrestricted Wilson endpoint assertion does not cover arbitrary vertically nonnormal Type III contractions. The coordinate cone is not assumed to be the geometric nef or movable cone.

## Actual minimum criterion

Let $X$ be a smooth strict projective Calabi–Yau threefold with no fibred smooth flop model. Let $H$ be an actual integral nef-big minimum positive movable-volume class, put $V=H^3$, and suppose its full-ring model is small; equivalently,

$$
H^2E>0\quad\text{for every prime divisor }E\subset X.
$$

Let $D$ be an integral divisor satisfying

$$
\boxed{H^2D=V,\qquad \chi(X,\mathcal O_X(D))\ge2.}
\tag{A}
$$

Assume that on $X$, or on a very general small projective deformation with the line bundles extended, there is a smooth very ample divisor $Y\in|P|$ for which $D|_Y$ is nef and big. Then $D$ is movable on the original $X$, $c_D:=c_2(X)D\ge0$, and

$$
\boxed{V\le\operatorname{vol}(D)
\le D^3+\left(\frac{c_D}{2}\right)^3.}
\tag{B}
$$

In particular, (A), the actual restriction hypothesis, and
$D^3+(c_D/2)^3<V$ are incompatible.

To prove this, surface Kawamata–Viehweg vanishing gives
$H^1(Y,\mathcal O_Y(D+kP))=0$ for $k\ge1$. The successive divisor sequences inject
$H^2(X,\mathcal O_X(D+(k-1)P))$ into
$H^2(X,\mathcal O_X(D+kP))$. Serre vanishing at the far end gives $H^2(X,\mathcal O_X(D))=0$. Also $-D$ is not effective because $H^2D>0$ and $H$ is nef. Thus $h^0(D)\ge\chi(D)\ge2$. If this calculation was performed on a deformation, upper semicontinuity supplies the same section bound on the original fibre. The minimum hypothesis is used only on that original fibre.

Write $|D|=|M|+N$ there, with $N\ge0$. The nonzero integral moving part is big in the nonfibred branch. The [actual minimum mixed-intersection bound](minimum-volume-birationality.md#a-mixed-intersection-bound-from-the-actual-minimum) gives

$$
H^2M\ge V^{2/3}\operatorname{vol}(M)^{1/3}\ge V.
$$

Equation (A) forces $H^2N=0$, and smallness forces $N=0$. Thus $D$ is movable. Along its directed flops to a nef endpoint, let $a_\alpha$ be the positive weighted intersection integers. The exact transformations give

$$
0\le\kappa(D)=c_D-2\sum_\alpha a_\alpha,
\qquad
\operatorname{vol}(D)=D^3+\sum_\alpha a_\alpha^3.
$$

Therefore $c_D\ge0$ and
$\sum a_\alpha^3\le(\sum a_\alpha)^3\le(c_D/2)^3$, proving (B).

A geometric sufficient test for the restriction hypothesis is a path from an ample class to $D$ in the positive-index cone, with an open neighbourhood satisfying $L^2E>0$ for every rigid nonmovable prime on a very general deformation. The restriction argument below makes this test explicit, including the case of infinitely many such primes. Neither Riemann–Roch positivity alone nor an arbitrary positive cubic is substituted for the restriction hypothesis.

## Wall-family result

Let $n\ge3$ be odd. Use the lattice, cubic form and Chern functional of [the formal construction](minimum-volume-wall-obstruction.md#lattice-and-cubic), with $n$ replacing its rank variable $r$:

$$
\begin{gathered}
\Lambda=\mathbf Z^n+\mathbf ZH,
\qquad H=\frac1{2n}\sum_{i=1}^n e_i,
\qquad \sigma(x)=2\sum_i x_i,\\
Q(x,y)=n\sum_i x_i y_i-
\left(\sum_i x_i\right)\left(\sum_i y_i\right),\\
\mu(x,y,z)=6n\sigma(x)\sigma(y)\sigma(z)
-\sigma(x)Q(y,z)-\sigma(y)Q(x,z)-\sigma(z)Q(x,y),\\
\gamma(x)=12\sigma(x).
\end{gathered}
\tag{1}
$$

Suppose these are the divisor lattice and actual intersection and second-Chern forms of a smooth strict projective Calabi–Yau threefold $X$. Suppose its class $H$ is nef and big and attains the minimum positive integral movable volume of its smooth birational class. Work in the branch with no fibred smooth flop model. Impose also the following **rigid-endpoint hypothesis** on the very general small deformation used in the proof: every rigid nonmovable prime there admits a chosen negative program with primitive endpoint $E_*$ satisfying $\chi(\mathcal O_{E_*})=1$ and $c_2E_*\ge-6$. Type-II endpoints and the covered rational normal or smooth-centre semismooth conic Type-III endpoints supply these numerical facts; they are not established here for arbitrary vertically nonnormal endpoints. Under this hypothesis:

* If $H$ is ample, one has $n\le73$.
* More generally, if $H^2E>0$ for every prime divisor $E\subset X$, one has $n\le73$.
* With only the stated nef-big minimum hypothesis, the established source theorem gives $n\le121$, hence $H^3\le726$.

The last assertion uses the existing $V\ge730$ minimum-selector interface only to make the full-ring model small; it then uses the same rigid-endpoint hypothesis for the restriction argument. It is not an asserted low-volume extension of that interface. Thus the formal family cannot survive in the unbounded-volume branch with its stated actual minimum and this additional geometric hypothesis. Alternatively, the actual restriction-nefness hypothesis of the first section for the class (2) supplies the needed effectivity directly and gives the same ensuing minimum contradiction.

Without the rigid-endpoint or direct restriction hypothesis, this note no longer asserts an unconditional exclusion of actual minimum-selector realizations of the Wall family. Even with it, the conclusion does not exclude a realization with a different minimum class or a fibred smooth birational model, and it does not bound arbitrary cubic lattices.

## The alternative integral class

Fix $j$ and set

$$
D=e_j-H.
\tag{2}
$$

Since $Q(H,-)=0$, one has

$$
\boxed{
\sigma(D)=1,\quad Q(D,D)=n-1,\quad
D^3=3n+3,\quad c_2D=12,\quad H^2D=H^3=6n.
}
\tag{3}
$$

In particular,

$$
\chi(X,\mathcal O_X(D))=\frac{n+3}{2}.
\tag{4}
$$

Riemann–Roch alone does not make this class effective: $H^2(X,\mathcal O_X(D))$ could contribute to (4). The next two steps remove that specific obstruction by controlling all rigid nonmovable prime divisors.

For comparison, the more immediate classes $H+e_i-e_j$ have cube zero and Euler characteristic one. Those numerical facts supply neither sections nor a movable class. Class (2) has a different effectivity argument below.

## A uniform bound for every rigid prime

For this step take $X$ very general in its local deformation family, so every prime with no movable multiple is rigid nonmovable in Wilson's terminology. Assume that

$$
H^2E>0\quad\text{for every prime }E.
\tag{5}
$$

Then every such prime has

$$
s:=\sigma(E)\in\mathbf Z_{\ge1},\qquad c_2E=12s.
$$

Under the rigid-endpoint hypothesis, choose a sequence of $E$-negative flops ending at the stated primitive exceptional prime $E_*$. The numerical inputs used below are precisely

$$
\chi(\mathcal O_{E_*})=1,
\qquad c_*:=c_2E_*\ge-6,
\qquad E_*^3=6-\frac{c_*}{2}.
\tag{6}
$$

The earlier proof invoked [Wilson, Section 2, printed pp. 7–10](https://arxiv.org/pdf/1706.01268#page=7), including its endpoint classification, to assert (6) for every such prime. The [Type III source correction](pseudoeffective-chern-flop-bound.md#the-prime-divisor-chern-floor) leaves that assertion unsupported for arbitrary vertically nonnormal endpoints. A rational normalization of the centre alone does not imply $\chi(\mathcal O_{E_*})=1$. The present proof therefore assumes exactly (6) through the rigid-endpoint hypothesis, while retaining the directed flop identities and the very-general deformation argument in their established scope.

Expand the actual nonnegative local flop multiplicities into a list of positive integers $a_\alpha$. Put

$$
T=\sum_\alpha a_\alpha,
\qquad B=\sum_\alpha a_\alpha^3.
$$

The Chern and cubic transformations give

$$
c_*=12s-2T,\qquad E_*^3=E^3+B,
\qquad 0\le T\le6s+3,
\qquad B\le T^3.
\tag{7}
$$

Consequently

$$
E^3=6-6s+T-B
\ge9-(6s+3)^3.
\tag{8}
$$

Here $T-T^3$ attains its minimum on the allowed nonnegative integers at $T=6s+3$. Substituting $E^3=6ns^3-3sQ(E,E)$ yields

$$
\begin{aligned}
Q(E,E)
&\le2ns^2+72s^2+108s+54+\frac6s\\
&\le(2n+240)s^2.
\end{aligned}
\tag{9}
$$

This is one uniform estimate for all rigid primes, with no bound on their number. After normalization by $s$, their classes lie in a compact set because $Q$ is positive definite on $\ker\sigma$.

The [nonmovable-prime cube bound](nonmovable-prime-intersection-rank.md#cube-bound) supplies a related route under its own corrected endpoint hypothesis, using $E_*^3\ge-2c_2E_*-3$. It is not an unconditional substitute for the missing case. The present proof needs only the very general rigid-prime case under (6); it retains deformation and semicontinuity to apply Wilson's restriction argument in its stated setting. Once the bound (9) is available by either valid route, the remaining restriction and minimum-volume argument does not use a prime Chern floor.

## Positive intersection with every rigid prime

Join $H$ to $D$ by

$$
D_t=H+t(e_j-2H),\qquad 0\le t\le1.
$$

Then $\sigma(D_t)=1$, $Q(D_t,D_t)=t^2(n-1)$ and

$$
D_t^3=6n-3t^2(n-1)>0.
$$

For every class of positive $\sigma$, its divisor intersection form is negative definite on $\ker\sigma$ and positive on $H$. Hence it has signature $(1,n-1)$. The whole segment therefore lies in the component of the positive-index cone containing the ample cone; when $H$ is merely nef and big, it can be connected to an ample class arbitrarily close to $H$.

For a rigid prime $E$ as above, Cauchy–Schwarz for $Q$ and (9) give

$$
\begin{aligned}
D_t^2E
&=s\bigl(6n-t^2(n-1)\bigr)-2tQ(e_j,E)\\
&\ge s\left[6n-t^2(n-1)
-2t\sqrt{(n-1)(2n+240)}\right]\\
&\ge s\left[5n+1-2\sqrt{(n-1)(2n+240)}\right].
\end{aligned}
\tag{10}
$$

The final bracket is positive for $n\ge55$. Indeed, the difference of the squares of its positive terms is

$$
(5n+1)^2-4(n-1)(2n+240)
=17n^2-942n+961>0
\quad(n\ge55).
\tag{11}
$$

There is therefore an open neighbourhood of the entire segment on which $L^2E>0$ for every rigid prime simultaneously. Uniformity follows from the compact normalized set after (9); it is not an intersection-of-infinitely-many-open-sets assumption.

## Restriction nefness and actual sections

The preceding uniform neighbourhood is exactly what is needed in Wilson's restriction argument. For completeness, choose a sufficiently ample integral class $P$ whose ray is close to $H$, and take a very general smooth member $Y\in|P|$. The positive-index condition gives $D^2P>0$ and $DP^2>0$, so surface Riemann–Roch makes $D|_Y$ big.

If $D|_Y$ were not nef, a curve on which it is negative would, as $Y$ varies, sweep a nonmovable prime surface. On the very general threefold that surface is rigid. The index theorem for its divisor form, applied along the connected neighbourhood in (10), gives $DPE>0$; this contradicts the negative intersection on a generic section of that surface. Thus $D|_Y$ is nef and big. This is the argument of [Wilson, Proposition 3.4 and Lemma 4.3, printed pp. 17–19](https://arxiv.org/pdf/1706.01268#page=17).

The original statement of Lemma 4.3 assumes finitely many rigid primes. We do not silently retain that assumption: the uniform neighbourhood above supplies the required open cone, and the argument applies to whichever prime a negative curve would produce. Wilson explicitly notes in the later [proof of Proposition 1.6, printed p. 11](https://arxiv.org/pdf/2202.05202#page=11) that the Proposition 4.1/Lemma 4.3 argument does not require finitely many rigid nonmovable surfaces.

The cohomological consequence applies already to $D$, without passing to a large multiple. For each integer $k\ge1$, surface Kawamata–Viehweg vanishing gives

$$
H^1\bigl(Y,\mathcal O_Y(D+kP)\bigr)=0,
$$

because $D+kP$ restricts as $K_Y+D+(k-1)P$. The sequence

$$
0\longrightarrow\mathcal O_X(D+(k-1)P)
\longrightarrow\mathcal O_X(D+kP)
\longrightarrow\mathcal O_Y(D+kP)\longrightarrow0
$$

therefore injects the second cohomology of the first term into that of the second. Serre vanishing at large $k$ gives

$$
H^2(X,\mathcal O_X(D))=0.
$$

Also $H^0(X,\mathcal O_X(-D))=0$, since $H^2(-D)<0$ and $H$ is nef. Riemann–Roch now gives

$$
\boxed{h^0(X,\mathcal O_X(D))\ge\frac{n+3}{2}>1.}
\tag{12}
$$

This is the explicit $m=1$ conclusion of the proof of Wilson's Proposition 4.1, rather than an assumed effectivity statement for every positive-cube class.

## Return to the original threefold

The effectivity step may be performed on a very general small deformation of the original threefold. Strictness gives $H^2(\mathcal O_X)=0$, so the chosen integral line bundles extend locally. Fix an ample polarization to keep the family projective. The class $H$ is nef on a very general fibre: a negative curve on such a fibre would specialize, through its relative Hilbert component, to an effective negative cycle on the original fibre. Its positive cube is unchanged.

Condition (5) persists on a very general fibre as well. An effective divisor class of $H$-degree zero there would specialize to a nonzero effective divisor of the same degree on the original fibre, contradicting (5). This can equivalently be expressed by upper semicontinuity for the countably many extended line bundles.

Apply (12) on that very general fibre, then use upper semicontinuity to obtain the same lower bound on the original $X$. No minimum-volume property is transported to the deformation. From this point onward, all divisors and flops are on the original smooth birational class, where the actual minimum is assumed.

Write the complete system there as

$$
|D|=|M|+N,
\qquad N\ge0.
$$

Equation (12) makes $M$ nonzero and integral movable. The nonfibred hypothesis makes it big. The [mixed-intersection inequality for the actual minimum](minimum-volume-birationality.md#a-mixed-intersection-bound-from-the-actual-minimum) gives

$$
H^2M\ge(H^3)^{2/3}\operatorname{vol}(M)^{1/3}\ge H^3.
$$

Together with $H^2D=H^3$, this forces $H^2N=0$. Under (5), $N=0$. Thus $D$ itself is an actual integral movable class.

## Its nef volume is smaller than the minimum

Take $D$ to a nef endpoint by its directed flop program. Let $b_\alpha$ denote the positive weighted intersection integers for that program and put $T_D=\sum b_\alpha$. Nonnegativity of the endpoint Chern degree and $c_2D=12$ give

$$
0\le\kappa(D)=12-2T_D,
\qquad T_D\le6.
$$

The cubic flop formula consequently gives

$$
\begin{aligned}
\operatorname{vol}(D)
&=D^3+\sum_\alpha b_\alpha^3\\
&\le3n+3+T_D^3\\
&\le3n+219.
\end{aligned}
\tag{13}
$$

For odd $n\ge75$, this is strictly smaller than $H^3=6n$, contradicting the actual minimum. This proves the first two assertions of the result.

The argument uses the intrinsic nef volume, not the unflopped cubic alone. In particular, it retains the entire possible increase of 216 under the directed flops.

## The nef-big source range

Suppose now only that $H$ is the actual nef-big minimum, and assume $n\ge123$. Then

$$
V=6n\ge738>730,\qquad c=12,\qquad h^0(X,H)=n+1.
$$

The [minimum-selector exceptional-curve calculation](minimum-selector-exceptional-curve-rank.md) applies. A divisorial exceptional centre would have polarization degree at least $n-1$ and transverse Chern charge at least $3/2$. Its localization identity would give

$$
12=c_2(X)H\ge\frac32(n-1),
$$

which is impossible. Point-contracted primes are already excluded by the actual minimum restriction argument. Hence the full-ring model is small, so $H^2E>0$ for every prime divisor $E$. The preceding proof applies and gives a contradiction.

Therefore $n<123$; since $n$ is odd, $n\le121$ and $H^3\le726$. This establishes the third assertion without using the high-volume interface below its stated threshold.

## Scope of the geometric mechanism

The conditional Wall obstruction is additional to the formal lattice minimum, Hodge signatures, Wall congruences and Gorenstein Hilbert series. It uses actual nonmovable surfaces with the stated endpoint data, vanishing on a general very ample surface, semicontinuity, and the Chern cost of actual directed flops. The initial actual restriction-nefness criterion (A)–(B) remains independent of the endpoint classification.

It is not necessary to identify the coordinate orthant with a geometric cone. The class $D=e_j-H$ is selected from the integral lattice; under the rigid-endpoint hypothesis, its sections are proved geometrically and its fixed part is removed using the actual minimum on the original fibre. The numerical construction remains a formal obstruction to purely numerical arguments. This note excludes an unbounded actual minimum-selector family only with the stated additional endpoint or restriction geometry; the uncovered vertical-nonnormal branch remains open.
