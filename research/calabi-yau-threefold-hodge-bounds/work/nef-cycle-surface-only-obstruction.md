# A surface obstruction to isotropic-cycle production

Date: 2026-10-27. Status: explicit family and ambient extension test, pending independent review. The family tests a proposed surface-only implication; it is not a family of Calabi–Yau threefolds.

## Result

The absence of low-degree effective nef square-zero cycles does not by itself bound the canonical volume of a regular surface, even after requiring primitive very ample canonical class and the low-Chern numerical regime of an actual Calabi–Yau section. There are such surfaces with no nonzero rational square-zero divisor class at all.

The extra ambient input can matter decisively. For the family below, literal lifting of its two generated line bundles to an ample Calabi–Yau section forces nef ambient lifts. Their integral cubic intersections are then impossible. This supplies a concrete extension test without claiming that every surviving canonical section admits the required pair of line bundles.

## Surface family

Let

$$
F\subset\mathbf P^2\times\mathbf P^2
$$

be the smooth incidence divisor of bidegree $(1,1)$, and let $A,B$ denote the two hyperplane classes. Thus $F$ is the flag threefold, with

$$
\operatorname{Pic}(F)=\mathbf ZA\oplus\mathbf ZB,
\qquad K_F=-2A-2B.
$$

For $d\ge3$, let $S_d$ be a very general member of $|dA+(d+1)B|$. It is smooth and regular, and adjunction gives

$$
K_{S_d}=(d-2)A+(d-1)B.
\tag{1}
$$

Both the defining bundle and its adjoint on $F$ are very ample. [Ravindra–Srinivas, *The Noether–Lefschetz theorem for the divisor class group*, Theorem 1, printed p. 3374](https://www.math.umsl.edu/~girivaru/dcg.pdf#page=2), therefore gives

$$
\operatorname{Pic}(S_d)=\mathbf ZA\oplus\mathbf ZB.
\tag{2}
$$

Here the theorem is applied to the embedding defined by $dA+(d+1)B$; its adjoint-generation hypothesis is precisely generation of $(d-2)A+(d-1)B$. The flag Picard group also follows directly from its projective-line-bundle projection to either projective plane. Regularity follows from Kodaira vanishing in the divisor sequence on the Fano threefold $F$.

Equation (1) is primitive because its two coefficients are coprime. Its canonical bundle is very ample, so the complete canonical map is an embedding. The intersection matrix is

$$
\begin{pmatrix}
A^2&AB\\ AB&B^2
\end{pmatrix}_{S_d}
=
\begin{pmatrix}
d+1&2d+1\\ 2d+1&d
\end{pmatrix}.
\tag{3}
$$

The binary form in (3) has a nonzero rational isotropic vector exactly when

$$
\Delta_d=(2d+1)^2-d(d+1)=3d^2+3d+1
\tag{4}
$$

is a rational square, equivalently an integer square. If $d\equiv1$ or $2\pmod4$, then $\Delta_d\equiv3\pmod4$, so no such vector exists. Thus this infinite subfamily has no nonzero rational square-zero divisor class. In particular it satisfies every degree exclusion for effective nef square-zero cycles vacuously, regardless of connectedness, rigidity or multiplicity.

For comparison with the actual canonical-section identities, put

$$
V_d=K_{S_d}^2,\qquad r_d=\chi(\mathcal O_{S_d}),
\qquad c_d=c_2(S_d)-K_{S_d}^2.
$$

Direct intersection and the divisor sequence on $\mathbf P^2\times\mathbf P^2$ give

$$
\begin{aligned}
V_d&=6d^3-15d^2+3d+8,\\
p_g(S_d)&=\frac{d(d-1)(2d-1)}2,\\
r_d&=p_g(S_d)+1,\\
c_d&=12r_d-2V_d=12d^2-4>0.
\end{aligned}
\tag{5}
$$

The geometric-genus computation is

$$
h^0(F,(d-2)A+(d-1)B)
=\binom d2\binom{d+1}2-\binom{d-1}2\binom d2.
$$

Consequently

$$
V_d\longrightarrow\infty,\qquad
\frac{c_d}{V_d}\longrightarrow0,\qquad
r_d=\frac{2V_d+c_d}{12}.
\tag{6}
$$

This is the same numerical identity as for a canonical divisor on a strict Calabi–Yau threefold. It does not identify $c_d$ with the pairing of a realized ambient second Chern class.

## An ambient generated-class test

Let $X$ be a smooth projective threefold with $K_X\simeq\mathcal O_X$, let $H$ be ample, and let $S\in|H|$ be smooth, so $K_S=H|_S$. Suppose a globally generated line bundle $L$ on $S$ has a literal ambient lift $D\in\operatorname{Pic}(X)$ and $K_S-L$ is nef and big. Then

$$
\boxed{H^0(X,D)\twoheadrightarrow H^0(S,L),\qquad D\text{ is nef}.}
\tag{7}
$$

The section-surjectivity part is the standard restriction argument already used in [the Riemann–Roch competitor](canonical-section-riemann-roch-competitor.md). For completeness, put $E=H-D$. For every $j\ge0$, the restriction term in

$$
0\longrightarrow\mathcal O_X(E+jH)
\longrightarrow\mathcal O_X(E+(j+1)H)
\longrightarrow\mathcal O_S((j+2)K_S-L)
\longrightarrow0
$$

has vanishing $H^1$: it is $K_S+((j+1)K_S-L)$ with the parenthesized divisor nef and big. Thus $H^2(X,E)$ injects into $H^2(X,E+jH)$ for arbitrarily large $j$, and Serre vanishing makes it zero. Threefold Serre duality gives $H^1(X,D-H)=0$, proving surjectivity.

The lifted sections generate $D$ along $S$. Every integral curve of $X$ meets the ample divisor $S$, so no curve is contained in the base locus of $D$. Restricting a section nonzero somewhere on a given curve proves nonnegative degree on that curve. Hence $D$ is nef. This last inference uses amplitude of $H$; a merely nef-big $H$ may have null curves disjoint from $S$.

Now suppose $S_d$ for $d\ge6$ were such an ample Calabi–Yau section, and both $A,B$ in (2) lifted to line bundles $D,E$ on $X$. The residual bundles $K_{S_d}-A$ and $K_{S_d}-B$ are nef and big. Equation (7) makes $D,E$ nef. Restriction to a smooth ample divisor is injective on numerical divisor classes, so (1) yields

$$
H\equiv(d-2)D+(d-1)E.
\tag{8}
$$

Set $a=D^3$ and $b=D^2E$. They are nonnegative integers. Restricting (8) to the intersection with $D^2$ and using (3) gives

$$
(d-2)a+(d-1)b=d+1.
\tag{9}
$$

Write $m=d-2\ge4$. Then $m(a+b)+b=m+3<2m$, forcing $a+b=1$. Equation (9) also forces $b=3$, a contradiction. Thus these surfaces admit no such ample Calabi–Yau extension with both classes lifted. In particular, they cannot be very general sections in an ample Calabi–Yau family to which exact Picard restriction applies.

In the actual minimum-selector setting, the existing section-lifting criterion already gives a contradiction as soon as a suitable generated class lifts and has mixed degree below $H^3$. The cubic argument above is different in scope: it needs no volume-minimum assumption, but it does require amplitude to make both lifted classes nef.

## Remaining interface

The family realizes regularity, primitive very ample canonical class, birational canonical map, the section Riemann–Roch identity, arbitrarily low positive ratio $c_d/V_d$, and the strongest possible absence of rational isotropic divisor classes. It does not realize a section-atomic Calabi–Yau polarization, its ambient deformation family, or the literal extension of the surface Picard group to such a threefold. In fact the preceding test excludes one natural realization of those missing data.

Accordingly, a proof from the new [nef-cycle floor](atomic-nef-genus-two-cycle-exclusion.md) needs an additional ambient mechanism. One possible target is a generated integral class $L$ on the actual canonical section with $K_S-L$ nef-big and a literal ambient lift. The surface's canonical volume and absence of low-degree isotropic cycles do not produce that class here. No absolute source-volume bound or unrestricted Hodge bound is concluded.
