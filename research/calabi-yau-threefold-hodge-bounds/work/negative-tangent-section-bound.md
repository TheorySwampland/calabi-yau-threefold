# Section bound and a negative tangent class

Date: 2026-10-14. Status: proved numerical implication; pending independent review.

## Result

Let $X$ be a smooth strict complex projective Calabi–Yau threefold, and let $H$ be an ample basepoint-free line bundle. Put $d=H^3$ and $c=c_2(X)H$. Then

$$
h^0(X,\Omega_X^1(H))\le2d.
\tag{1}
$$

Consequently,

$$
h^1(X,T_X(-H))
\ge h^{2,1}(X)-h^{1,1}(X)-\frac32d-\frac34c
    +h^1(X,\Omega_X^1(H)).
\tag{2}
$$

In particular, absence of a negative tangent class implies

$$
H^1(X,T_X(-H))=0
\quad\Longrightarrow\quad
h^{2,1}(X)\le h^{1,1}(X)+\frac32d+\frac34c.
\tag{3}
$$

When $H$ is very ample, the classical hyperplane-section bound $c\le2d+40$ gives the more direct implication

$$
H^1(X,T_X(-H))=0
\quad\Longrightarrow\quad
h^{2,1}(X)\le h^{1,1}(X)+3d+30.
\tag{4}
$$

Thus, in Picard rank one, $h^{2,1}(X)>3d+31$ forces a nonzero weight-$-1$ tangent class. No primitivity or simple connectedness is needed for this conclusion.

## Restriction of the jet bundle

Write $J=J^1(H)$. Its defining extension is

$$
0\longrightarrow\Omega_X^1(H)
\longrightarrow J\longrightarrow H\longrightarrow0.
\tag{5}
$$

The extension obtained by tensoring (5) with $-H$ has class $c_1(H)$. Since $h^0(X,\Omega_X^1)=0$ and $c_1(H)\ne0$, its connecting map on $H^0(X,\mathcal O_X)$ is injective. Hence

$$
H^0(X,J(-H))=0.
\tag{6}
$$

Negative Kodaira–Akizuki–Nakano vanishing gives $H^1(X,\Omega_X^1(-H))=0$, because $1+1<3$. Kodaira vanishing and Serre duality give $H^1(X,-H)=0$. Tensoring (5) with $-2H$ therefore gives

$$
H^1(X,J(-2H))=0.
\tag{7}
$$

For the vanishing convention, see [Demailly, §1, Corollary (1.4)–(1.5)](https://www-fourier.univ-grenoble-alpes.fr/~demailly/manuscripts/vanishing_anal.pdf). In dimension three, an antiample twist has $H^q(\Omega^p\otimes L)=0$ when $p+q<3$.

Choose two general members of $|H|$ with smooth connected complete intersection $C$. Bertini gives smoothness, and the Koszul sequence with Kodaira vanishing gives connectedness. Tensoring its ideal resolution with $J$ gives

$$
0\longrightarrow J(-2H)
\longrightarrow J(-H)^{\oplus2}
\longrightarrow J\otimes\mathcal I_C\longrightarrow0.
$$

Equations (6)–(7) imply $H^0(X,J\otimes\mathcal I_C)=0$. Restriction is therefore injective:

$$
H^0(X,J)\hookrightarrow H^0(C,J|_C).
\tag{8}
$$

The jet restriction sequence for the regular immersion $C\subset X$ is

$$
0\longrightarrow N_{C/X}^*\otimes H|_C
\longrightarrow J|_C
\longrightarrow J^1(H|_C)\longrightarrow0.
$$

Here $N_{C/X}^*\otimes H|_C\simeq\mathcal O_C^{\oplus2}$. The ordinary jet sequence on $C$ and (8) consequently give

$$
h^0(X,J)\le2+h^0(C,H|_C)+h^0(C,K_C\otimes H|_C).
\tag{9}
$$

The twisted Koszul resolution, using $H^1(X,\mathcal O_X)=H^2(X,-H)=0$, gives

$$
h^0(C,H|_C)=h^0(X,H)-2.
\tag{10}
$$

Adjunction gives $K_C=2H|_C$, hence $g(C)=d+1$. Curve Riemann–Roch gives

$$
h^0(C,3H|_C)=3d-(d+1)+1=2d,
\tag{11}
$$

because its Serre-dual line bundle is $-H|_C$, which has no section.

Finally, every section of $H$ has a global first jet. Thus $H^0(X,J)\to H^0(X,H)$ is surjective as a map of complex vector spaces, and

$$
h^0(X,J)=h^0(X,H)+h^0(X,\Omega_X^1(H)).
\tag{12}
$$

Combining (9)–(12) proves (1). No splitting of the jet extension as an $\mathcal O_X$-module is used.

## Riemann–Roch consequence

The Chern character calculation gives

$$
\chi(X,\Omega_X^1(H))
=\frac12d-\frac34c-\frac12c_3(X)
=\frac12d-\frac34c-h^{1,1}(X)+h^{2,1}(X).
\tag{13}
$$

Serre duality identifies $H^2(X,\Omega_X^1(H))^*$ with $H^1(X,T_X(-H))$. Also $H^3(X,\Omega_X^1(H))=0$: its dual is $H^0(X,T_X(-H))=H^0(X,\Omega_X^2(-H))$, which vanishes by negative Kodaira–Akizuki–Nakano. Therefore

$$
h^1(X,T_X(-H))
=\chi(X,\Omega_X^1(H))-h^0(X,\Omega_X^1(H))
 +h^1(X,\Omega_X^1(H)).
$$

Insert (1) and (13) to obtain (2)–(3).

For very ample $H$, a smooth member $S\in|H|$ has $K_S=H|_S$, $K_S^2=d$, and $p_g(S)=h^0(X,H)-1$. Its canonical system embeds $S$, so Castelnuovo's inequality $K_S^2\ge3p_g(S)-7$, combined with $h^0(X,H)=d/6+c/12$, gives $c\le2d+40$. This classical calculation is recorded explicitly in [Kanazawa, §5.3, equation (43)](https://arxiv.org/html/2609.17513v2#S5.SS3). Substitution proves (4). It uses only that classical hyperplane-section estimate, not the new Euler inequalities of that preprint.

For ample basepoint-free $H$ without very ampleness, Noether's inequality $K_S^2\ge2p_g(S)-4$ instead gives $c\le4d+36$. Thus (3) implies $h^{2,1}(X)\le h^{1,1}(X)+\frac92d+27$ in that case.

## Scope

The result supplies a degree-dependent Hodge bound on the branch where the weight-$-1$ tangent space vanishes. On its complementary large-Hodge branch it produces an actual tangent class, which is the first hypothesis of [negative-weight-extension-integration.md](negative-weight-extension-integration.md).

It does not force the remaining obstruction groups $H^1(X,\Omega_X^1(kH))$ to vanish. For very ample $H$, the unresolved twists remain $k=2,3,4$ by [jet-bundle-obstruction-cutoff.md](jet-bundle-obstruction-cutoff.md). The diagonal positivity condition in [diagonal-positivity-obstruction.md](diagonal-positivity-obstruction.md) is one sufficient geometric mechanism for those vanishings, but it is not established universally. The exact failure of a direct BTT replacement is recorded in [negative-weight-semiregularity-gap.md](negative-weight-semiregularity-gap.md).

Since $d$ itself remains unbounded here, neither (3) nor (4) is an absolute Hodge bound.
