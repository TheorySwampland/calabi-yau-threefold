# Fano support of a smoothable canonical ribbon

Research date: 2026-10-14. The support obstruction and its proof below are deductions in this investigation, pending independent review. The subsequent identification of the smoothing component uses Bangere–Mukherjee. The result assumes a canonical ribbon on a **smooth support of Picard rank one**; it makes no assertion that an arbitrary Calabi–Yau threefold admits this degeneration.

## Result

Let $Y$ be a smooth connected complex projective threefold with $\rho(Y)=1$. Let $Z$ be a ribbon on $Y$, with square-zero ideal

\[
\mathcal I_{Y/Z}\simeq\omega_Y.
\tag{1}
\]

Assume $Z$ is the central fiber of a flat projective family over a smooth pointed curve, whose nearby fibers $X_t$ are smooth connected strict Calabi–Yau threefolds. Then

\[
\boxed{Y\text{ is Fano}.}
\tag{2}
\]

Consequently every such $X_t$ is deformation equivalent to a double cover of one of the seventeen smooth Fano threefold deformation types of Picard rank one, branched in $|-2K_Y|$. In particular,

\[
\boxed{h^{1,1}(X_t)=1,\qquad h^{2,1}(X_t)\le149.}
\tag{3}
\]

The upper bound is attained by a double octic over $\mathbf P^3$. If a relative polarization restricts to a primitive ample class $A_t$ on $X_t$, then

\[
\boxed{A_t^3\in2\mathbf Z,\quad A_t^3\le44,\quad
32\le c_2(X_t)A_t\le92.}
\tag{4}
\]

The support theorem closes a possible enlargement of the ribbon approach: within the stated smooth rank-one support class, allowing non-Fano supports does not generate further strict Calabi–Yau smoothing families.

## Leading smoothing coefficient

First consider a ribbon with an arbitrary conormal line bundle $L$ on a smooth projective variety $Y$. Suppose it occurs as the central fiber of a one-parameter smoothing, with local parameter $t$.

Near a point of $Y$, the ribbon has analytic equation $z^2=0$ over smooth coordinates $x$. Flatness and the local complete-intersection property give a local analytic hypersurface deformation. Weierstrass preparation followed by completing the square puts it in the form

\[
z_i^2=f_i(x_i,t),\qquad f_i(x_i,0)=0.
\tag{5}
\]

If all $f_i$ vanished identically, the family would remain nonreduced near its central fiber, contrary to smoothing. Choose the smallest positive $m$ for which some coefficient of $t^m$ in the functions $f_i$ is nonzero. Compactness allows a finite cover. Write

\[
f_i=t^m b_i(x_i)+O(t^{m+1}).
\tag{6}
\]

On an overlap, the change of the nilpotent coordinate at $t=0$ is $z_i=g_{ij}z_j$, where $g_{ij}$ is the transition function of $L$. Modulo $t^m$, both equations are squares equal to zero. Write the full coordinate change uniquely as $z_i=a_{ij}(x_j,t)+z_jc_{ij}(x_j,t)$, with $c_{ij}$ a unit. Its square modulo $t^m$ shows that $a_{ij}=0\pmod {t^m}$: the coefficient of $z_j$ is $2a_{ij}c_{ij}$, and the characteristic is zero. Comparing the constant coefficients of order $t^m$ in (5) therefore gives

\[
b_i=g_{ij}^{2}b_j
\tag{7}
\]

after the underlying coordinate change on $Y$. Possible dependence of the $x_i$ on $z_j$ does not alter this constant coefficient. Thus the $b_i$ glue to a nonzero section

\[
b\in H^0(Y,L^{-2}).
\tag{8}
\]

This is a necessary condition for an actual smoothing, including one whose first-order local smoothing class vanishes. The least nonzero order $m$, rather than only the first-order deformation, is essential.

For the canonical ribbon (1), (8) reads $H^0(Y,-2K_Y)\ne0$. Since $\rho(Y)=1$, either $-K_Y$ is ample, or $K_Y$ is numerically trivial. Indeed, a nonzero effective divisor on a rank-one projective variety has a positive numerical multiple of the ample class. The zero divisor of $b$ supplies such a divisor unless it is empty.

## Numerically trivial support

Assume the second case, $K_Y\equiv0$. A nonzero section of a numerically trivial line bundle has no zeros, so $b$ is nowhere zero and

\[
L^2\simeq\mathcal O_Y,\qquad L=\omega_Y.
\tag{9}
\]

Every local equation now has the same order $m$ and can be written

\[
z_i^2=t^m u_i(x_i,t),\qquad u_i(x_i,0)=b_i(x_i)\ne0.
\tag{10}
\]

Make the base change $t=s^2$ and normalize the total space. Locally the normalization is obtained by adjoining $w_i=z_i/s^m$:

\[
w_i^2=u_i(x_i,s^2).
\tag{11}
\]

Because the $u_i$ are units, (11) is smooth over the $s$-disc. Normalization is finite and the original family is projective, so this produces a proper family, smooth near its entire central fiber. Away from $s=0$, normalization changes nothing because the original fibers are smooth. The central fiber is consequently a smooth connected projective variety $Y'$ with the same Hodge numbers as $X_t$.

The central transition functions are $w_i=g_{ij}w_j$. To see that no translation survives division by $s^m$, recall that $a_{ij}$ in the preceding calculation is divisible by $t^m=s^{2m}$. Thus the central fiber is the étale double cover

\[
\pi:Y'\longrightarrow Y,\qquad
\pi_*\mathcal O_{Y'}=\mathcal O_Y\oplus\omega_Y,
\tag{12}
\]

whose multiplication on $\omega_Y^{\otimes2}$ is determined by $b$. Connectedness follows because a smooth proper family has locally constant number of connected components and its nearby fibers are the connected $X_t$.

Strictness gives $H^1(Y',\mathcal O_{Y'})=H^2(Y',\mathcal O_{Y'})=0$. The direct-sum decomposition in (12) therefore gives the same vanishings on $Y$. Since $\pi$ is étale of degree two,

\[
0=\chi(\mathcal O_{Y'})=2\chi(\mathcal O_Y).
\tag{13}
\]

Hence $h^3(Y,\mathcal O_Y)=1$, so $H^0(Y,\omega_Y)\ne0$. Numerical triviality implies $\omega_Y\simeq\mathcal O_Y$. But then (12), with its nowhere-zero constant multiplication, is the split double cover over $\mathbf C$. This contradicts connectedness of $Y'$ and excludes the numerically trivial case.

The argument uses odd dimension and strictness. It does not rule out the familiar canonical-cover behavior over torsion-canonical supports in settings where the smooth fibers have different structure-sheaf cohomology.

## Smoothing component

Write $-K_Y=iH$ with $H$ the ample generator of $\operatorname{Pic}(Y)$, and put $d=H^3$. The exact sequence

\[
0\longrightarrow\omega_Y\longrightarrow\mathcal O_Z
\longrightarrow\mathcal O_Y\longrightarrow0
\tag{14}
\]

and Kodaira vanishing give $H^1(Z,\mathcal O_Z)=H^2(Z,\mathcal O_Z)=0$. They also show that restriction $\operatorname{Pic}(Z)\to\operatorname{Pic}(Y)$ is an isomorphism, by the square-zero units sequence. Thus $H$ lifts uniquely to a line bundle on $Z$ and extends to the smoothing after an étale base change. One may justify the latter assertion either through the relative Picard scheme, which is smooth at this point because $H^2(\mathcal O_Z)=0$, or through successive lifting and formal existence.

Choose a sufficiently large fixed multiple $lH$, with $l\ge4$ in the exceptional family 1.11. It is very ample on $Z$ and extends as a very ample line bundle on nearby fibers. Higher cohomology vanishes by (14), so the resulting embeddings use complete linear series in a constant projective space.

[Bangere–Mukherjee, Proposition 3.1(4)](https://arxiv.org/html/2409.03960v3#S3) states that all linearly normal embedded canonical ribbons on this $Y$, polarized by $lH$, are smooth points of a unique Hilbert component containing the deformations of anticanonical double covers. Every smoothing through $Z$ therefore belongs to this component. Its smooth locus is irreducible, so its smooth fibers have the same deformation type as these double covers. This argument does not assert that every smoothing remains a double cover.

If the given family carries a polarization $A$ primitive on a nearby fiber, write $A|_Y=aH$. Let $\mathcal H$ be an extension of the lift of $H$. The line bundle $A\otimes\mathcal H^{-a}$ is trivial on $Z$, hence locally trivial in the relative Picard scheme because $H^1(\mathcal O_Z)=0$. Therefore $A_t=\mathcal H_t^{\otimes a}$. Primitivity forces $a=1$.

## Numerical calculation

For the double cover $\pi:X\to Y$ branched in a smooth $B\in|-2K_Y|$, let $A=\pi^*H$. Projection formula and Riemann–Roch give

\[
\chi(X,mA)=\chi(Y,mH)+\chi(Y,mH+K_Y).
\]

Comparing the cubic and linear coefficients yields

\[
A^3=2d,\qquad c_2(X)A=2c_2(Y)H+2i^2d
=\frac{48}{i}+2i^2d.
\tag{15}
\]

Here $c_2(Y)(-K_Y)=24$. If $q=h^{1,2}(Y)$, then $e(Y)=4-2q$. Adjunction on $B$ gives $e(B)=48+4i^3d$, and therefore

\[
e(X)=2e(Y)-e(B)=-40-4q-4i^3d,
\qquad h^{2,1}(X)=21+2q+2i^3d.
\tag{16}
\]

The input classification is recorded by [Mukai, Table 1.4](https://www.kurims.kyoto-u.ac.jp/~mukai/paper/Sugaku_1995.pdf), with the same numerical data in [Kuznetsov–Prokhorov, Table 5](https://www.mathnet.ru/php/getFT.phtml?jrnid=im&option_lang=eng&paperid=9585&what=fullteng). The following table substitutes these data into (15)–(16).

| $i$ | $d$ | $q$ | $A^3$ | $c_2(X)A$ | $h^{2,1}(X)$ |
| --- | --- | --- | --- | --- | --- |
| 1 | 2 | 52 | 4 | 52 | 129 |
| 1 | 4 | 30 | 8 | 56 | 89 |
| 1 | 6 | 20 | 12 | 60 | 73 |
| 1 | 8 | 14 | 16 | 64 | 65 |
| 1 | 10 | 10 | 20 | 68 | 61 |
| 1 | 12 | 7 | 24 | 72 | 59 |
| 1 | 14 | 5 | 28 | 76 | 59 |
| 1 | 16 | 3 | 32 | 80 | 59 |
| 1 | 18 | 2 | 36 | 84 | 61 |
| 1 | 22 | 0 | 44 | 92 | 65 |
| 2 | 1 | 21 | 2 | 32 | 79 |
| 2 | 2 | 10 | 4 | 40 | 73 |
| 2 | 3 | 5 | 6 | 48 | 79 |
| 2 | 4 | 2 | 8 | 56 | 89 |
| 2 | 5 | 0 | 10 | 64 | 101 |
| 3 | 2 | 0 | 4 | 52 | 129 |
| 4 | 1 | 0 | 2 | 44 | 149 |

These are necessary numerical possibilities for a canonical-ribbon smoothing on smooth rank-one support. Coinciding numerical rows are not asserted to identify deformation components.

## Extension scope

The paper was first posted in 2024; the version used here is [arXiv:2409.03960v3, revised 2026-06-29](https://arxiv.org/abs/2409.03960v3). Its general Metaprinciple 2.1 assumes a smooth extension of the reduced support, a compatible extended ribbon, and an actual embedded smoothing of that ribbon. It produces some smooth extendable fibers. Passing to a general member of a Hilbert component additionally requires dominance of the relevant flag Hilbert scheme.

For the anticanonical embedding of the support, Theorem 4.1 proves positive smooth extendability for families 1.2–1.9 and 1.14. Families 1.2–1.4 yield complete intersections; the remaining listed extension lengths are respectively $3,7,5,3,2,2$. The first extension of the resulting Calabi–Yau threefold is a smooth Fano fourfold. The argument supplies neither all seventeen families nor an arbitrary rank-one Calabi–Yau component.

The general cohomological Theorem 2.2 points in the other direction: it bounds the negative normal-bundle invariant $\alpha$ of a ribbon, and a bound of zero implies nonextendability for a general smoothing. Its hypotheses do not integrate a nonzero first-order extension into a smooth Fano extension.

Thus the substantive new conclusion here is the support restriction (2), together with exhaustion by the finite smoothing class once Bangere–Mukherjee is applied. No degeneration to a canonical ribbon on smooth rank-one support has been constructed for a general Calabi–Yau threefold. Singular support, larger Picard rank, and non-ribbon degenerations remain outside the statement.
