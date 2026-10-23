# Full negative tangent vanishing on the singular ample model

Date: 2026-10-23. Status: a new orbifold HN argument, pending independent mathematical review. It extends the negative tangent degree budget from smooth-source deformation classes to the full ordinary-cotangent extension group on the singular ample model.

## Result

Let $f:X\to Y$ be a smooth projective crepant resolution of a normal projective canonical local complete intersection threefold with $K_Y\simeq\mathcal O_Y$. Let $A$ be ample Cartier, and put

$$
H=f^*A,\qquad V=A^3,\qquad c=c_2(X)H.
\tag{1}
$$

Suppose $\delta>0$ is a lower bound for $A^2D$ over all prime Weil divisors $D\subset Y$. Then, for every integer $m\ge1$,

$$
\boxed{
c<m\delta-\frac{\delta^2}{V}
\quad\Longrightarrow\quad
\operatorname{Ext}^1_Y(\Omega_Y^1,\mathcal O_Y(-mA))=0.
}
\tag{2}
$$

The equivalent numerical hypothesis is $m>c/\delta+\delta/V$. No local triviality of a deformation class is assumed. No exceptional-genus condition and no hypothesis on the degree-one base scheme occur.

More precisely, any nonzero extension class with

$$
c<\frac{m^2V}{4}
\tag{3}
$$

produces a nonzero effective **Weil** divisor $D$ on $Y$, whose degree satisfies

$$
\boxed{
0<e:=A^2D<\frac{mV}{2},
\qquad c\ge me-\frac{e^2}{V}.
}
\tag{4}
$$

The proof does not replace $D$ by a Cartier divisor on $Y$. Its restriction to a general Du Val surface is $\mathbf Q$-Cartier, which suffices for the intersection calculation.

For an actual minimum selector in the established nonfibred setting, assume

$$
V\ge137,\qquad 0\le c\le2V+24.
\tag{5}
$$

The [positive prime-degree floor](minimum-selector-positive-prime-degree.md) gives

$$
\delta=r-3=\frac{2V+c-36}{12}>0.
\tag{6}
$$

Therefore

$$
\boxed{
\operatorname{Ext}^1_Y(\Omega_Y^1,\mathcal O_Y(-mA))=0
\quad\text{for every }m\ge7.
}
\tag{7}
$$

If $Y$ is the strict Calabi–Yau ample model and $R=\bigoplus_{j\ge0}H^0(Y,jA)$ is its full section ring, the [cotangent-complex bridge](semismall-cone-tangent-source-injection.md) identifies the group in (7) with $T_R^1(-m)$. Thus (7) applies to the full cone tangent group. It agrees with the existing finite-base algebraic cutoff where both apply, and extends this particular cutoff without a finite-base assumption.

## The extension and its reflexive hull

Represent a nonzero class by

$$
0\longrightarrow L:=\mathcal O_Y(-mA)
\longrightarrow E\longrightarrow\Omega_Y^1\longrightarrow0.
\tag{8}
$$

Set $\mathcal E=E^{**}$ and $F=\Omega_Y^{[1]}$. The [orbifold Chern comparison](cdv-cotangent-extension-orbifold-chern.md) proves

$$
\widehat c_1(\mathcal E)=-mA,
\qquad C:=\widehat c_2(\mathcal E)A\le c,
\tag{9}
$$

and gives an exact sequence

$$
0\longrightarrow L\longrightarrow\mathcal E
\longrightarrow F'\longrightarrow0,
\qquad \Omega_Y^1\subseteq F'\subseteq F.
\tag{10}
$$

Here $F'$ is torsion-free with $c_1(F')=0$, and is slope semistable for $A$. The semistability follows from that of $F$, supplied by [Guenancia, Theorem A](https://arxiv.org/pdf/1502.03711#page=3). The original $E$ is the inverse image of $\Omega_Y^1$ under $\mathcal E\to F$.

Take the complete HN filtration of $\mathcal E$ for $\mu_A(G)=A^2c_1(G)/\operatorname{rank}G$. Every proper HN prefix $P$ injects into $F$. Otherwise $P\cap L$ has rank one and degree at most $-mV$, while the image in $F$ has degree at most zero. For $k=\operatorname{rank}P<4$ this would give

$$
\mu_A(P)\le-\frac{mV}{k}<-\frac{mV}{4}=\mu_A(\mathcal E),
\tag{11}
$$

contrary to the defining slope property of a proper HN prefix. These prefixes are reflexive because they are saturated subsheaves of the reflexive sheaf $\mathcal E$ with torsion-free quotient.

## The orbifold filtration identity

Refine each semistable HN factor by a Jordan–Hölder filtration and lift the refinement to a filtration of $\mathcal E$ with saturated reflexive prefixes. Write $G_a$ for the resulting torsion-free stable quotients and set

$$
S_a=G_a^{**},\qquad
r_a=\operatorname{rank}G_a,\qquad
B_a=\widehat c_1(S_a),\qquad
x_a=-\frac{A^2B_a}{r_aV}.
\tag{12}
$$

Each $S_a$ is stable: taking a reflexive hull changes neither the slope nor the codimension-one comparison with a putative destabilizing subsheaf. The $x_a$ are constant within an HN block and strictly increase between successive blocks. They are nonnegative. If the HN filtration is nontrivial, this follows because its first prefix injects into the slope-zero semistable sheaf $F$. If it is trivial, all $x_a=m/4>0$. In either case,

$$
\sum_a r_a=4,\qquad \sum_a r_ax_a=m.
\tag{13}
$$

The necessary Chern-character additivity includes an effective finite correction. Choose a sufficiently general $S\in|nA|$ so that every reflexive sheaf in this finite filtration restricts reflexively and $S$ is Du Val. Pass to its smooth orbifold. The reflexive pullbacks of the prefixes are vector bundles and their maps remain injective. Their successive quotients are locally free away from finitely many points. On a smooth surface chart a quotient of an injective map of vector bundles has depth at least one, so it has no zero-dimensional torsion. Thus these quotients are torsion-free; their double duals are precisely the orbifold bundles corresponding to $S_a|_S$.

Let $\eta\ge0$ be $1/n$ times the sum of the orbifold lengths of the double-dual quotients. Additivity on this actual filtration gives

$$
\operatorname{ch}_2(\mathcal E)A
=\sum_a\widehat{\operatorname{ch}}_2(S_a)A-\eta.
\tag{14}
$$

Here the left side means the orbifold Chern character of the reflexive sheaf $\mathcal E$. Formula (14) supplies the correction that would be lost by applying an ordinary exact-sequence Chern formula directly to reflexive hulls on $Y$.

For $r_a\ge2$, the zero-Higgs-field case of [GKPT, Theorem 6.1](https://arxiv.org/pdf/1511.08822#page=32) applies to the **stable** reflexive sheaf $S_a$, giving

$$
\widehat\Delta(S_a)A\ge0.
\tag{15}
$$

For $r_a=1$ the orbifold sheaf is a line bundle, so its discriminant is zero. No unquoted semistable version of that theorem is needed.

The Hodge index theorem on the general Du Val surface gives

$$
\varepsilon_a:=\frac{(A^2B_a)^2}{V}-AB_a^2\ge0.
\tag{16}
$$

Indeed every Weil determinant is $\mathbf Q$-Cartier on that surface. Dividing its surface Hodge inequality by $n$ gives (16). The numerical products in (16) are precisely those in the orbifold Chern-class restriction construction of [GKPT, Theorem 3.13](https://arxiv.org/pdf/1511.08822#page=13).

Expanding (14), using $c_1(\mathcal E)^2A=m^2V$, yields the exact identity

$$
\boxed{
\frac CV=
\frac12\left(m^2-\sum_a r_ax_a^2\right)
+\frac1{2V}\sum_a
\frac{\varepsilon_a+\widehat\Delta(S_a)A}{r_a}
+\frac\eta V.
}
\tag{17}
$$

Every term after the first is nonnegative. Together with $C\le c$, this is the full analogue of the smooth-source scalar discriminant budget.

## The last HN rank

Suppose the last HN block had total rank at least two, and denote its common value of $x_a$ by $x_{\max}$. Nonnegativity and (13) imply $x_{\max}\le m/2$. Hence

$$
\sum_a r_ax_a^2
\le x_{\max}\sum_a r_ax_a
\le\frac{m^2}{2}.
$$

Equations (9) and (17) would imply $c/V\ge m^2/4$, contrary to (3). Therefore the last HN factor has rank one. In particular the filtration is nontrivial, and its penultimate prefix $P$ is a saturated reflexive sheaf of rank three.

The injection $P\to F$ has full generic rank. Its determinant defines an effective Weil divisor $D$ by

$$
\det P=\mathcal O_Y(-D)\hookrightarrow\det F\simeq\mathcal O_Y.
\tag{18}
$$

If $D=0$, this injection is an isomorphism in codimension one. The map $P\to F$ is then an isomorphism everywhere because both sheaves are reflexive. Its inverse, composed with $P\hookrightarrow\mathcal E$, splits $\mathcal E\to F$. Taking the inverse image of $\Omega_Y^1$ in (10) splits the original extension (8), a contradiction. Consequently $D>0$. Ampleness implies $e=A^2D>0$.

Put $t=e/V$. The pre-last blocks have total weighted $x$ equal to $t$, and the last factor has $x_{\max}=m-t$. If $t\ge m/2$, then every $x_a\le m/2$, giving the same contradiction to (3). Thus $t<m/2$. Also

$$
\sum_{a\text{ before last}}r_ax_a^2\le t^2.
$$

For example, each summand is bounded by $r_a^2x_a^2$, and their sum is at most the square of $\sum r_ax_a=t$. Substitution in (17) gives

$$
\frac cV\ge\frac CV
\ge\frac12\bigl(m^2-t^2-(m-t)^2\bigr)
=mt-t^2.
\tag{19}
$$

This proves (4). The exact Chern-defect refinement is $c-\zeta\ge me-e^2/V$, where $\zeta=c-C\ge0$ is the orbifold length defect from the preceding Chern-comparison note.

## Degree exclusion and the actual minimum

Assume the numerical hypothesis in (2). Completing the square gives

$$
m\delta-\frac{\delta^2}{V}\le\frac{m^2V}{4},
$$

so (3) holds. A divisor supplied by (4) has $e\ge\delta$. If $\delta\ge mV/2$, this is already impossible. Otherwise the function $x\mapsto mx-x^2/V$ is increasing on $[0,mV/2]$, and (4) gives

$$
c\ge me-\frac{e^2}{V}
\ge m\delta-\frac{\delta^2}{V},
$$

contradicting (2). This proves the vanishing criterion.

For a prime Weil divisor $D$ on $Y$, its strict transform $D_X$ is a prime Cartier divisor on the smooth $X$, and projection gives

$$
A^2D=H^2D_X>0.
\tag{20}
$$

Thus the minimum-selector prime-degree bound applies even when $D$ is not Cartier or globally $\mathbf Q$-Cartier on $Y$. Under (5)–(6), the established numerical calculation is

$$
7\delta-\frac{\delta^2}{V}-c
\ge\frac{2V}{9}-\frac{91}{3}-\frac1V>0
\qquad(V\ge137).
\tag{21}
$$

Since $\delta>0$, the same strict inequality holds with every $m\ge7$ in place of seven. This proves (7).

## Consequence for the weight-four question

The argument does not by itself force a nonzero zero of the weight-four quadratic obstruction. It gives a new necessary numerical condition for there to be a weight-four tangent direction at all:

$$
T_R^1(-4)\ne0
\quad\Longrightarrow\quad
c\ge4\delta-\frac{\delta^2}{V}.
\tag{22}
$$

Writing $\rho=c/V$ and using (6), the limiting threshold as $V\to\infty$ is

$$
\rho\ge36\sqrt2-50\approx0.911688.
\tag{23}
$$

The finite-volume assertion is (22), not the limiting expression. The surviving Chern range still includes $\rho$ near two. Controlling the weight-four quadratic map in that range remains a separate problem.
