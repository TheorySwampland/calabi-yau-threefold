# Reflexive specialization and minimum-volume transport

Date: 2026-10-23. Status: new deduction from the accepted relative nef-repair construction, pending separate mathematical review. Degree-one sections survive reflexive specialization to the repaired canonical fibre. Taking the integral moving part of a rounded pullback gives a volume bound without making the repaired rational class integral. For a nonfibred source, an actual canonical transition satisfies $\mu_{\mathrm{mov}}(X)\le\max\{48,\mu_{\mathrm{mov}}(Z)\}$. Consequently a carried nef polarization whose cube is the actual source minimum greater than forty-eight remains an actual minimum after smoothing.

## Result

Let $X$ and $Z$ be smooth strict projective Calabi–Yau threefolds. Suppose a normal projective Gorenstein canonical threefold $Y$, with $K_Y\sim0$ and a smooth projective model birational to $X$, has an actual projective algebraic or analytic curve smoothing to $Z$ in the scope of [rational-nef-smoothing-transport.md](rational-nef-smoothing-transport.md). The named-fibre and analytic preparation are those of that note. No smallness hypothesis on a contraction to $Y$ is required.

Assume that $X$ has no fibred smooth projective birational model. Write $\mu_X$ and $\mu_Z$ for the minimum positive volumes of integral big movable divisors. Then

$$
\boxed{
\mu_X\le8\mu_Z,
\qquad
\mu_X\le\max\{48,\mu_Z\}.
}
\tag{1}
$$

More precisely, if a smooth flop model $Z'$ of $Z$ has a nef and big Cartier divisor $L$ with $h^0(Z',L)\ge2$, then

$$
\boxed{\mu_X\le L^3.}
\tag{2}
$$

The alternative in (1) is absolute and independent of Picard rank, Picard loss, and the index of the repaired rational class. It does not assert that the repaired class itself is integral. The integral class used in (2) is a moving part of its coefficientwise round-down.

In particular, suppose a transition carries a nef and big Cartier polarization to the smoothing with unchanged cube

$$
H_Z^3=V=\mu_X>48.
\tag{3}
$$

Then

$$
\boxed{\mu_Z=V,}
\tag{4}
$$

so $H_Z$ attains the actual minimum. This applies to the carried polarization in the relative type-III construction described below. The absence of a fibred source is essential to the moving-part argument; the fibred sector has its separate boundedness input.

## The precise repaired family used

Apply the accepted relative construction to the chosen nef-big $L$ on $Z'$. The outputs in [rational-nef-smoothing-transport.md](rational-nef-smoothing-transport.md#generic-nef-data) and [crepant-index-smoothing-transport.md](crepant-index-smoothing-transport.md#integral-central-weil-divisor) are:

* A projective flat family $\pi:\mathcal Y^+\to C$ over a smooth curve, with irreducible normal Gorenstein canonical Cartier central fibre $Y^+$ birational to $X$.
* A terminal total space near $Y^+$ and an integral Weil divisor $\mathcal D$ on it, which is $\mathbf Q$-Cartier, relatively nef and big, and has no central-fibre component after adjusting by a principal vertical divisor.
* An integral nef-big $\mathbf Q$-Cartier Weil divisor $D_0=\mathcal D|_{Y^+}$ and a smooth projective crepant source $g:X'\to Y^+$, with $X'$ birational to $X$.
* A nef-big rational divisor $P=g^*D_0$ satisfying

    $$
    P^3=L^3,
    \qquad c_2(X')P=c_2(Z')L.
    \tag{5}
    $$

The generic restriction of $\mathcal D$ has the same section dimensions as $L$. In the analytic preparation, this follows from the retained cubic and Chern pair and nef-big Calabi–Yau Riemann–Roch; the generic small modifications preserve the generic section ring. Equality (5) comes from flat intersection of a Cartier multiple on the repaired family, rather than from volume semicontinuity on the original central fibre.

The existing construction proves integrality of $D_0$ as a Weil divisor because terminal fourfolds are regular in codimension two. The new point is that the degree-one section space can be compared before clearing the Cartier index.

## Reflexive specialization retains degree-one sections

Set

$$
\mathcal F=\mathcal O_{\mathcal Y^+}(\mathcal D).
\tag{6}
$$

This is a coherent reflexive rank-one sheaf on the normal total space. It is $S_2$ and torsion-free. Over a local parameter ring of the smooth base curve, torsion-freeness makes it flat. Let $t$ be a local parameter at the central point and put

$$
\mathcal F_0=\mathcal F/t\mathcal F.
\tag{7}
$$

The sheaf $\mathcal F_0$ is torsion-free of rank one on $Y^+$. To see the torsion-freeness, take any positive-codimension point of the integral fibre. Its codimension in the total space is at least two. The $S_2$ condition gives depth at least two there, while $t$ is a nonzerodivisor on $\mathcal F$. Thus the quotient has depth at least one. Together with its generic rank one, this excludes every embedded or torsion associated prime on $Y^+$.

At the generic point of every prime divisor of $Y^+$, the total space is regular in codimension two, so $\mathcal F$ is invertible there. Its restriction agrees with the ordinary Cartier restriction defining the integral coefficient of $D_0$. Therefore

$$
\mathcal F_0^{**}\simeq\mathcal O_{Y^+}(D_0),
\qquad
\mathcal F_0\hookrightarrow\mathcal O_{Y^+}(D_0).
\tag{8}
$$

Flatness of $\mathcal F$ and proper cohomology semicontinuity give

$$
\boxed{
h^0(Y^+,D_0)
\ge h^0(Y^+,\mathcal F_0)
\ge h^0(\mathcal Y^+_\eta,\mathcal F_\eta)
=h^0(Z',L).
}
\tag{9}
$$

The central quotient need not be reflexive. Its torsion-freeness and the injection in (8) are sufficient. This is also why one cannot replace the argument by an unsupported assertion that every degree-one section extends as a section of a line bundle on the singular central fibre.

## Round down, then take the integral moving part

For the crepant map $g$ and the integral $\mathbf Q$-Cartier Weil divisor $D_0$, one has

$$
g_*\mathcal O_{X'}(\lfloor g^*D_0\rfloor)
=\mathcal O_{Y^+}(D_0).
\tag{10}
$$

Here no vanishing statement for the rounded sheaf is needed. Indeed, a rational function $u$ is a local section downstairs exactly when $D_0+\operatorname{div}(u)$ is effective. Its rational Cartier pullback is then effective, and rounding down commutes with adding the integral principal divisor upstairs. This proves one inclusion in (10); pushing an effective rounded divisor forward proves the other.

Suppose $h^0(Z',L)\ge2$. Equations (9) and (10) give

$$
h^0(X',\lfloor P\rfloor)\ge2.
\tag{11}
$$

Choose an effective representative of $D_0$ using a nonzero section in (9), and use its effective rational pullback as the representative of $P$. Write the complete linear system as its fixed divisor plus its moving system,

$$
\lfloor P\rfloor=F+M,
\qquad F\ge0,
\tag{12}
$$

where $M$ is integral, effective, nonzero, and movable. The moving system has at least two sections, so $M$ is not the zero divisor.

The nonfibred hypothesis now supplies the decisive step. By the accepted [movable-volume saturation theorem](movable-volume-saturation.md) and semiampleness input, every nonzero integral closed movable class on a smooth birational model of $X$ is big: otherwise its nef flop representative would be semiample of numerical dimension one or two and give a fibred smooth birational model. Hence $M$ is big.

The divisor comparison

$$
0\le M\le\lfloor P\rfloor\le P
\tag{13}
$$

and monotonicity of volume give

$$
\mu_X\le\operatorname{vol}(M)
\le\operatorname{vol}(P)=P^3=L^3.
\tag{14}
$$

Strict transform of $M$ through the smooth flop chain retains integrality, movability, bigness, and its section ring. Thus (14) concerns the original minimum $\mu_X$, proving (2).

The argument selects a different integral movable class. Fractional coefficients of $P$, including the previously recorded numerical index-two or index-three repairs, are not contradicted or removed.

## An absolute small-volume alternative

Take $L$ to attain $\mu_Z$ on a smooth nef flop model, and put $d=L^3=\mu_Z$. Smooth Calabi–Yau Riemann–Roch, nef Chern nonnegativity, and Kawamata–Viehweg vanishing give

$$
h^0(Z',L)=\frac d6+\frac{c_2(Z')L}{12}\ge\frac d6,
\qquad
h^0(Z',2L)=\frac{4d}{3}+\frac{c_2(Z')L}{6}.
\tag{15}
$$

Since $d$ is a positive integer, the second expression is an integer greater than one. Applying (2) to $2L$ gives the first inequality in (1).

If $h^0(L)\ge2$, (2) gives $\mu_X\le d$. Otherwise (15) is a positive integer equal to one, so $d\le6$. Applying (2) to $2L$ then gives $\mu_X\le8d\le48$. This proves the second inequality in (1).

Finally, under (3), the carried nef-big Cartier divisor gives $\mu_Z\le V$. The second inequality in (1), together with $V>48$, gives $V\le\mu_Z$. Equality follows, proving (4).

## Scope and remaining issue

The constant forty-eight is a sufficient small-volume threshold, not an optimality claim. The conclusion uses the actual relative repair and its degree-one integral Weil divisor; arbitrary rational nef classes with the same cubic and Chern pairing do not supply the flat reflexive sheaf or (9).

The proof also needs the source to have no fibred smooth birational model. Without that hypothesis, the integral moving part in (12) could have zero volume, and (14) would fail to compare positive movable minima.

This closes the large-volume factor-one transport gap for actual canonical smoothings in the established scope, and preserves an actual carried minimum above the threshold. It does not construct a transition, bound the number of unrelated transitions, or bound the minimum volume of a terminal endpoint. The original absolute Hodge-sum proposition remains unresolved.
