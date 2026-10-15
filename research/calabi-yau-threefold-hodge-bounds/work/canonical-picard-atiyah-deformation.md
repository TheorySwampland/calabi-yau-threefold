# Picard classes and locally trivial deformations of the canonical endpoint

Date: 2026-10-16. Status: new deductions from the canonical endpoint and the maximal Cohen–Macaulay theorem, pending separate independent review.

## Result and scope

Let $g:X\to Y$ be the endpoint in [Null-prime wall elimination](null-prime-wall-elimination.md): $Y$ is a normal projective $\mathbf Q$-factorial canonical threefold with $K_Y\sim0$, and $X$ is a smooth projective strict Calabi–Yau threefold giving a crepant resolution. Retain the nef Cartier divisor $D$ with

$$
\nu(D)=2,\qquad c_2(X)g^*D=0,\qquad \kappa(Y,D)=-\infty,
$$

its cohomological $1$-ampleness, and the absence of $D^2$-null prime divisors. Write

$$
F=\Omega_Y^{[1]},\qquad T=\mathcal T_Y\simeq\Omega_Y^{[2]},\qquad
\rho=\rho(Y),\qquad R=\operatorname{rad}(A,B\mapsto DAB).
$$

Use the conclusions of [Reflexive cotangent duality defect](reflexive-cotangent-duality-defect.md): $F,T$ are maximal Cohen–Macaulay, all their positive sheaf Ext groups into $\mathcal O_Y$ vanish, and $\chi(Y,F)=0$.

Then the following hold.

* The first Chern class is an isomorphism

    $$
    \boxed{c_1:\operatorname{Pic}(Y)\otimes_{\mathbf Z}\mathbf C
    \xrightarrow{\ \sim\ }H^1(Y,F).}
    \tag{1}
    $$

* The four middle cohomology dimensions agree:

    $$
    \boxed{h^1(Y,F)=h^2(Y,F)=h^1(Y,T)=h^2(Y,T)=\rho.}
    \tag{2}
    $$

* For line bundles $L_1,\ldots,L_s$ with independent complex Chern classes, their simultaneous Atiyah sheaf $\mathcal A_{\mathbf L}$ satisfies

    $$
    H^1(Y,\mathcal A_{\mathbf L})\simeq H^1(Y,T),\qquad
    H^2(Y,\mathcal A_{\mathbf L})^*
    \simeq
    \frac{\operatorname{Pic}(Y)\otimes\mathbf C}
    {\operatorname{span}_{\mathbf C}\{L_1,\ldots,L_s\}}.
    \tag{3}
    $$

* The functor of locally trivial deformations of $Y$ is formally smooth, with tangent dimension $\rho$. If $Y$ has only isolated singularities, its entire deformation functor is formally smooth of that dimension, since those singularities are locally rigid by the cited maximal Cohen–Macaulay note.

These statements do not assert that a nonisolated singularity can be smoothed. They neither bound $\dim R$ nor prove abundance. The calculation below identifies precisely how the radical enters the Atiyah obstruction space.

## Chern classes exhaust reflexive first cohomology

Canonical singularities are rational. Strictness of the smooth source therefore gives

$$
H^1(Y,\mathcal O_Y)=H^2(Y,\mathcal O_Y)=0,
\qquad H^3(Y,\mathcal O_Y)\simeq\mathbf C.
\tag{4}
$$

The extension theorem for reflexive differentials identifies $g_*\Omega_X^1=F$. The degree-one edge map of Leray is consequently injective:

$$
\iota:H^1(Y,F)\hookrightarrow H^1(X,\Omega_X^1).
\tag{5}
$$

Because $H^1(X,\mathcal O_X)=H^2(X,\mathcal O_X)=0$, the exponential sequence and Hodge decomposition identify the target with $\operatorname{Pic}(X)\otimes\mathbf C$ through first Chern class.

We first show that the image of (5) has degree zero on every curve contracted by $g$. Let $C\subset X$ be such an integral curve, let $\nu:\widetilde C\to C$ be its normalization, and write $h:\widetilde C\to X$ for the normalization followed by inclusion. The composite

$$
f=g\circ h:\widetilde C\longrightarrow X\xrightarrow{g}Y
$$

is constant. The functorial pullback of reflexive differentials on klt spaces exists for arbitrary morphisms, including those whose image lies in the singular locus; see [Kebekus, Theorems 1.3 and 5.2](https://arxiv.org/pdf/1210.3255#page=3). Its composition rule makes

$$
f^*F\longrightarrow h^*\Omega_X^1
\longrightarrow\Omega_{\widetilde C}^1
\tag{6}
$$

zero: it factors through the reflexive cotangent sheaf of the point through which $f$ factors. Naturality of pullback in cohomology now makes the composite

$$
H^1(Y,F)\xrightarrow{\iota}H^1(X,\Omega_X^1)
\longrightarrow H^1(\widetilde C,\Omega_{\widetilde C}^1)
$$

zero. For a divisor class, the last map records its degree on $C$. Thus every divisor class represented by $\operatorname{im}\iota$ is numerically trivial over $Y$.

Let $A$ be a complex linear combination of Cartier divisors on $X$ representing such a class. Since $Y$ is $\mathbf Q$-factorial, the Weil divisor $B=g_*A$ is a complex linear combination of $\mathbf Q$-Cartier divisors. The difference

$$
E=A-g^*B
$$

is $g$-exceptional and numerically trivial over $Y$. Apply the negativity lemma to the real and imaginary parts of $E$ and their negatives. Each part is both nonpositive and nonnegative, so $E=0$. Consequently

$$
\operatorname{im}\iota
\subseteq g^*(\operatorname{Pic}(Y)\otimes\mathbf C).
\tag{7}
$$

Conversely, for every line bundle on $Y$, its ordinary $d\log$ Chern cocycle maps from $\Omega_Y^1$ into $F$ and then under (5) to the Chern class of its pullback. Therefore (7) is an equality. Pullback of Picard groups is injective because $g_*\mathcal O_X=\mathcal O_Y$. This proves (1). In particular, $h^1(Y,F)=\rho$; the vanishing of $H^1(Y,\mathcal O_Y)$ identifies Picard rank with the dimension after tensoring by $\mathbf C$.

## The four middle cohomology groups

Extension of one- and two-forms to $X$, followed by strictness, gives

$$
H^0(Y,F)=H^0(Y,T)=0.
\tag{8}
$$

The maximal Cohen–Macaulay theorem makes ordinary cohomological Serre duality valid:

$$
H^q(Y,F)^*\simeq H^{3-q}(Y,T).
\tag{9}
$$

In particular the degree-three groups vanish. Combining $\chi(Y,F)=0$ with (1) therefore gives $h^2(Y,F)=h^1(Y,F)=\rho$. Duality proves (2). This argument does not use ordinary Hodge symmetry on the singular space $Y$.

## Simultaneous Atiyah classes

For a line bundle $L$, its sheaf of first-order differential operators with scalar symbol fits into the Atiyah sequence

$$
0\longrightarrow\mathcal O_Y
\longrightarrow\mathcal A_L
\longrightarrow T\longrightarrow0.
$$

It is locally split even on the singular space: in a local trivialization of $L$, an operator is a derivation plus multiplication by a function. For a tuple $\mathbf L=(L_1,\ldots,L_s)$, take the fiber product of these extensions over their common quotient $T$. This gives

$$
0\longrightarrow\mathcal O_Y^{\oplus s}
\longrightarrow\mathcal A_{\mathbf L}
\longrightarrow T\longrightarrow0.
\tag{10}
$$

Locally, $\mathcal A_{\mathbf L}\simeq\mathcal O_Y^{\oplus s}\oplus T$, so it is maximal Cohen–Macaulay. The extension components are the classes $c_1(L_i)\in H^1(Y,F)$: this follows directly from changing the local trivialization by a unit and its logarithmic derivative. Here

$$
\operatorname{Ext}^1_Y(T,\mathcal O_Y)\simeq H^1(Y,F)
$$

because the positive sheaf Ext groups of $T$ vanish.

Equations (4) and (8) turn the cohomology sequence of (10) into

$$
H^0(Y,\mathcal A_{\mathbf L})\simeq\mathbf C^s,
\qquad
H^1(Y,\mathcal A_{\mathbf L})\simeq H^1(Y,T),
\tag{11}
$$

and

$$
0\longrightarrow H^2(Y,\mathcal A_{\mathbf L})
\longrightarrow H^2(Y,T)
\xrightarrow{\delta_{\mathbf L}}\mathbf C^s
\longrightarrow H^3(Y,\mathcal A_{\mathbf L})
\longrightarrow0.
\tag{12}
$$

Serre duality identifies the dual of $\delta_{\mathbf L}$, up to the common harmless extension-sign convention, with

$$
\mathbf C^s\longrightarrow H^1(Y,F),\qquad
(a_1,\ldots,a_s)\longmapsto\sum_i a_i c_1(L_i).
\tag{13}
$$

For independent classes, (13) is injective and (12) has $H^3(Y,\mathcal A_{\mathbf L})=0$. Dualizing its kernel description proves (3). In particular,

$$
h^2(Y,\mathcal A_{\mathbf L})=\rho-s.
\tag{14}
$$

## Formal unobstructedness of locally trivial deformations

Take $L_1,\ldots,L_\rho$ whose classes form a basis of $\operatorname{Pic}(Y)\otimes\mathbf C$. Equation (14) gives

$$
H^2(Y,\mathcal A_{\mathbf L})=0.
\tag{15}
$$

The group in (15) is a complete obstruction space for locally trivial deformations of the tuple $(Y,\mathbf L)$. The single-line-bundle version, including singular schemes, is the locally trivial part of [Altmann–Christophersen, Theorem 3.1 and its proof](https://arxiv.org/pdf/0901.2502#page=5). The extension to a tuple can also be seen directly: choose an affine cover trivializing every $L_i$, keep the local schemes and bundles trivial over the Artin base, and describe the deformation by transition automorphisms and transition units. Across a small extension with kernel $I$, choose lifts of these transitions. The triple-overlap error is a Čech two-cocycle in $\mathcal A_{\mathbf L}\otimes_{\mathbf C}I$. Its vanishing cohomology class permits correcting the transitions to satisfy the cocycle condition. In characteristic zero, local transition automorphisms reducing to the identity lift using logarithms and exponentials of nilpotent derivations; transition units lift as well. Thus there is no additional local obstruction in this locally trivial problem.

It follows that the locally trivial deformation functor of $(Y,\mathbf L)$ is formally smooth. Its tangent space is (11), of dimension $\rho$.

Moreover, the forgetful map

$$
\operatorname{Def}_{\mathrm{lt}}(Y,\mathbf L)
\longrightarrow\operatorname{Def}_{\mathrm{lt}}(Y)
\tag{16}
$$

is an isomorphism on functors of isomorphism classes. Indeed, for a small extension of Artin bases and a fixed deformation of $Y$, the Picard lifting sequence has obstruction and ambiguity groups

$$
H^2(Y,\mathcal O_Y)\otimes I,
\qquad H^1(Y,\mathcal O_Y)\otimes I,
$$

respectively. Both vanish by (4); see [Stacks, Lemma 37.4.1](https://stacks.math.columbia.edu/tag/0C6Q). Induction therefore extends every $L_i$ uniquely up to isomorphism across every infinitesimal deformation. Scalar automorphisms of the extended line bundles remain; uniqueness here concerns isomorphism classes. This proves (16) and the claimed formal smoothness of $\operatorname{Def}_{\mathrm{lt}}(Y)$.

If the singularities are isolated, the accepted local-rigidity theorem gives $T^1_{Y,y}=0$ at each one. Induction through small Artin extensions makes every deformation locally trivial, so the same conclusion applies to the entire deformation functor. With a positive-dimensional singular locus, this additional conclusion is not made.

## What marking the radical does

Let $r=\dim R$ and choose Cartier classes $M_1,\ldots,M_r$ spanning the rational radical. They are independent together with $D$: otherwise $D\in R$, contradicting $D^2\ne0$. An ample Cartier class $H$ is independent from all of them because

$$
D^2D=D^2M_i=0,
\qquad D^2H>0.
$$

Apply (14) to the $r+2$ markings $D,M_1,\ldots,M_r,H$. Then

$$
\boxed{
h^2\bigl(Y,\mathcal A_{D,M_1,\ldots,M_r,H}\bigr)
=\rho-r-2=\operatorname{rank}q_D-2.
}
\tag{17}
$$

This is an actual geometric interpretation of the nonradical rank. In rank two, marking $D$, the radical, and an ample class already makes the locally trivial pair unobstructed. In every rank, marking a full Picard basis does so. The tangent space stays of dimension $\rho$ because line bundles have no lifting obstructions or choices by (4).

Consequently a large radical supplies independent Atiyah functionals on the obstruction space, but does not supply an injection into the finite support of twisted differential sections. Nor does formal extension of $D$ prove that it remains nef throughout a family. A further argument relating these deformations to nefness, sections, or a geometric contraction is required for a rank bound or abundance conclusion.
