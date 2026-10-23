# Degree-two multiplication and curve residue

Date: 2026-10-23. Status: new exact restriction sequences, quantitative defect bound, and strengthened sufficient integration inequality, pending separate mathematical review. When weight minus two vanishes, the degree-two cotangent multiplication defect is controlled by an explicit complete-intersection curve residue. In the Picard-generator Chern-poor branch this gives a strict subtraction of one and improves the existing section-count criterion. The argument does not prove that the defect always vanishes, and Picard marking does not automatically remove the residue.

## Result

Let $X$ be a smooth strict complex projective Calabi–Yau threefold and let $H$ be very ample. Write

$$
R_m=H^0(X,mH),\qquad
B_m=H^1(X,\Omega_X^1(mH)),\qquad
V_m=H^1(X,T_X(-mH)),
$$

$$
r=\dim R_1,\qquad h=h^{2,1}(X),\qquad
\rho=h^{1,1}(X)=\dim B_0,\qquad v_1=\dim V_1.
\tag{1}
$$

Assume $V_2=0$. This is the hypothesis needed below; no vanishing of $B_2$ is assumed. Define the actual degree-two quotient

$$
C_2=\frac{B_2}{R_1B_1+R_2B_0}.
\tag{2}
$$

Then

$$
\boxed{\dim C_2\le h-2v_1+2r-4.}
\tag{3}
$$

More precisely, for two general sections $f,g\in R_1$ with smooth connected complete-intersection curve $C$, there are explicit maps $\delta_C$ and $\alpha_{f,g}$, defined below, such that

$$
\boxed{\dim\frac{B_2}{fB_1+gB_1}
=h-2v_1+2r-4-\operatorname{rank}\delta_C-\operatorname{rank}\alpha_{f,g}.}
\tag{4}
$$

If additionally $\operatorname{Pic}(X)=\mathbf ZH$ and $c_2(X)H<H^3$, the sections may be chosen so that $\operatorname{rank}\delta_C\ge1$. In this case

$$
\boxed{\dim C_2\le h-2v_1+2r-5.}
\tag{5}
$$

The strict estimate uses the accepted [canonical surface negative tangent bound](canonical-surface-negative-tangent-bound.md), with its stated integral Picard hypothesis. The general estimate (3) does not require that hypothesis or projective normality.

## Exact surface interpretation

Let $S=(f)\in|H|$ be smooth, and put $K=K_S=H|_S$ and

$$
W_S=H^1(S,T_S(-K)).
$$

The restriction sequence $0\to T_X(-2H)\to T_X(-H)\to T_X|_S(-K)\to0$, together with $V_2=0$ and negative Kodaira–Akizuki–Nakano vanishing, gives

$$
H^0(S,T_X|_S(-K))=0.
\tag{6}
$$

Since $q(S)=0$, the tangent-normal sequence

$$
0\longrightarrow T_S(-K)\longrightarrow T_X|_S(-K)
\longrightarrow\mathcal O_S\longrightarrow0
$$

therefore gives a nonzero normal extension class $\eta_S\in W_S$ and identifies

$$
H^1(S,T_X|_S(-K))\simeq W_S/\mathbf C\eta_S.
\tag{7}
$$

Continuing the restriction sequence and applying Serre duality on $X$ yields

$$
0\longrightarrow V_1\longrightarrow W_S/\mathbf C\eta_S
\longrightarrow\ker\bigl(f:B_2^*\to B_1^*\bigr)
\longrightarrow0.
\tag{8}
$$

In particular,

$$
\dim\operatorname{coker}(f:B_1\to B_2)=\dim W_S-v_1-1.
\tag{9}
$$

The right side counts the surface's first-order extension classes beyond the extension supplied by $X$ and the restrictions of $V_1$. The higher-weight surface vanishing theorem does not bound this weight-minus-one excess. Formula (9) alone therefore does not prove degree-two generation.

## The curve Koszul sequence

Choose $f,g$ as in (4), set $L=H|_C$, and put

$$
E_C=\Omega_X^1(2H)|_C.
$$

Adjunction and the scalar Koszul sequence give

$$
K_C=L^2,\qquad g(C)=H^3+1,\qquad h^0(C,L)=r-2.
\tag{10}
$$

Choose the order $(f,g)$ to fix the Koszul signs. Tensoring the ideal resolution of $C$ by $\Omega_X^1(2H)$ gives

$$
0\longrightarrow\Omega_X^1
\xrightarrow{(-g,f)}\Omega_X^1(H)^{\oplus2}
\longrightarrow\mathcal I_C\otimes\Omega_X^1(2H)
\longrightarrow0.
\tag{11}
$$

Define

$$
\mu_{f,g}:H^2(X,\Omega_X^1)\longrightarrow
H^2(X,\Omega_X^1(H))^{\oplus2},
\qquad
A_{f,g}=\ker\mu_{f,g},\quad Q_{f,g}=\operatorname{coker}\mu_{f,g}.
\tag{12}
$$

The source of $\mu_{f,g}$ has dimension $h$, and its target has dimension $2v_1$. Also $H^3(X,\Omega_X^1)=H^3(X,\Omega_X^1(H))=0$. The cohomology of (11) consequently gives

$$
H^2(X,\mathcal I_C\otimes\Omega_X^1(2H))\simeq Q_{f,g},
$$

and a surjection from $H^1(X,\mathcal I_C\otimes\Omega_X^1(2H))$ to $A_{f,g}$ whose kernel is the image of $B_1^{\oplus2}$. Combining this with restriction to $C$ and $H^2(X,\Omega_X^1(2H))=V_2^*=0$ gives the exact sequence

$$
H^0(C,E_C)\xrightarrow{\alpha_{f,g}}A_{f,g}
\longrightarrow\frac{B_2}{fB_1+gB_1}
\longrightarrow H^1(C,E_C)\longrightarrow Q_{f,g}
\longrightarrow0.
\tag{13}
$$

Here $\alpha_{f,g}$ is the restriction boundary followed by the surjection to $A_{f,g}$. The quotient in the middle is essential: it removes precisely the image of $B_1^{\oplus2}$ from (11).

Taking dimensions in (13), the rank of $\mu_{f,g}$ cancels:

$$
\dim\frac{B_2}{fB_1+gB_1}
=h-2v_1+h^1(C,E_C)-\operatorname{rank}\alpha_{f,g}.
\tag{14}
$$

## The normal Kodaira–Spencer residue

The conormal sequence of the smooth complete intersection, twisted by $2H$, is

$$
0\longrightarrow L^{\oplus2}\longrightarrow E_C
\longrightarrow L^4\longrightarrow0.
\tag{15}
$$

Let

$$
\delta_C:H^0(C,L^4)\longrightarrow H^1(C,L)^{\oplus2}
\tag{16}
$$

be its connecting map. Since $H^1(C,L^4)=0$ and $L^2=K_C$, equations (10) and (15) give

$$
R_C:=H^1(C,E_C)=\operatorname{coker}\delta_C,
\qquad
\dim R_C=2r-4-\operatorname{rank}\delta_C.
\tag{17}
$$

Substitution in (14) proves (4), and the quotient map to $C_2$ proves (3).

This residue has an intrinsic meaning. Curve Serre duality identifies

$$
R_C^*\simeq H^0(C,T_X|_C).
\tag{18}
$$

Under the normal sequence of $C\subset X$, it is the kernel of the normal Kodaira–Spencer map:

$$
0\longrightarrow H^0(C,T_X|_C)
\longrightarrow H^0(C,N_{C/X})
\xrightarrow{\operatorname{KS}_C}H^1(C,T_C),
\qquad N_{C/X}\simeq L^{\oplus2}.
\tag{19}
$$

The maps $\delta_C$ and $\operatorname{KS}_C$ are Serre dual. Thus the term in (17) cannot be discarded without information about actual variation of the complete-intersection curve. No nonvanishing of $R_C$ is asserted either.

## A strict subtraction in the Picard-generator branch

Assume $\operatorname{Pic}(X)=\mathbf ZH$ and $c_2(X)H<H^3$. Choose a very general smooth $S\in|H|$, and then a general smooth $C\in|K_S|$. The [canonical surface theorem](canonical-surface-negative-tangent-bound.md) gives

$$
H^1(S,T_S(-2K_S))=0.
\tag{20}
$$

Restriction to $C$, together with $H^0(S,T_S(-K_S))=0$, yields

$$
H^0(C,T_S|_C\otimes L^{-1})=0.
\tag{21}
$$

Consequently the normal extension of $C\subset S$,

$$
0\longrightarrow L^{-3}\longrightarrow T_S|_C\otimes L^{-1}
\longrightarrow\mathcal O_C\longrightarrow0,
\tag{22}
$$

has nonzero class $\kappa\in H^1(C,L^{-3})$. The corresponding Kodaira–Spencer map $H^0(C,L)\to H^1(C,L^{-2})$ is nonzero. Indeed, if it vanished, Serre duality would make $\kappa$ annihilate the image of

$$
H^0(C,L)\otimes H^0(C,L^4)\longrightarrow H^0(C,L^5).
\tag{23}
$$

This multiplication is surjective. The line bundle $L$ is globally generated, so two general sections have no common zero on the curve. Their pencil sequence, tensored by $L^4$, is

$$
0\longrightarrow L^3\longrightarrow (L^4)^{\oplus2}
\longrightarrow L^5\longrightarrow0.
$$

Curve duality gives $H^1(C,L^3)=H^0(C,L^{-1})^*=0$. Thus this pencil already surjects onto $H^0(C,L^5)$, proving the assertion for (23). Vanishing of the Kodaira–Spencer multiplication would therefore imply $\kappa=0$, contrary to (21)–(22).

The normal direction $N_{C/S}$ is a subbundle of $N_{C/X}$, and restriction of (19) to it is the just-considered map. Hence $\operatorname{rank}\operatorname{KS}_C=\operatorname{rank}\delta_C\ge1$. Equation (4) proves (5). This uses neither a general maximal-variation assertion nor an unproved restriction-stability statement.

## What Picard marking removes

Put $h_H=c_1(H)\in B_0$, and define

$$
G_2=B_2/R_1B_1,
\qquad
D_2=\operatorname{coker}\bigl(\operatorname{Sym}^2R_1\to R_2\bigr).
\tag{24}
$$

There is a canonical exact sequence

$$
D_2\otimes(B_0/\mathbf C h_H)
\longrightarrow G_2\longrightarrow C_2\longrightarrow0.
\tag{25}
$$

The first map sends $q\otimes\beta$ to $q\beta$ modulo $R_1B_1$. Products of two linear sections act through $R_1B_1$, so the map factors through $D_2$. It also factors through $B_0/\mathbf C h_H$: the first-jet sequence for $2H$ has connecting map $q\mapsto2q h_H$, and every global section has a global first jet, so $q h_H=0$. Its image is precisely $(R_2B_0+R_1B_1)/R_1B_1$, proving (25). In particular,

$$
0\le\dim G_2-\dim C_2\le(\rho-1)\dim D_2.
\tag{26}
$$

Thus Picard marking does not further reduce the degree-two quotient whenever degree-two normal generation holds, or whenever $\rho=1$.

The same limitation is visible on $C$. Let $\mathcal F$ be the universal Picard extension

$$
0\longrightarrow\Omega_X^1\longrightarrow\mathcal F
\longrightarrow B_0\otimes\mathcal O_X\longrightarrow0
\tag{27}
$$

with extension class the identity of $B_0$. The scalar Koszul sequence gives $H^1(X,\mathcal I_C(2H))=0$, so $R_2\to H^0(C,K_C)$ is surjective. Therefore the boundary image after twisting (27) by $2H$ and restricting to $C$ is exactly the restriction of $R_2B_0$ to $R_C$. There is an exact sequence

$$
0\longrightarrow R_C/\operatorname{res}_C(R_2B_0)
\longrightarrow H^1(C,\mathcal F(2H)|_C)
\longrightarrow B_0\longrightarrow0.
\tag{28}
$$

When $\rho=1$, the first-jet argument gives $R_2B_0=0$. The entire residue $R_C$ then survives in (28), and the right-hand term is one dimensional. Equivalently, up to a nonzero scalar on the extension class, $\mathcal F(2H)$ is $J^1(2H)$. The extra line in (28) concerns the cohomology of this restricted auxiliary bundle; it is not an assertion that the global marked obstruction space acquires an extra dimension.

The principal-parts sequence used here is the usual [first-jet sequence](https://stacks.math.columbia.edu/tag/09CN). The universal Picard extension is also called the Euler–Jaczewski extension; see [Occhetta–Wiśniewski, p. 2](https://arxiv.org/pdf/math/0105166#page=2). The annihilation $R_kc_1(H)=0$ for $k>0$ is the first-jet calculation already used in [negative-weight-semiregularity-gap.md](negative-weight-semiregularity-gap.md).

## An improved integration budget

For this section impose the ordinary polarized-family cohomology hypothesis of [generic-moduli-primary-obstruction.md](generic-moduli-primary-obstruction.md): $(X,H)$ is a point of a smooth locally complete polarized deformation family where the weight-minus-one and weight-minus-two Atiyah cohomology commutes with first-order base change. Local constancy of the relevant cohomology dimensions is a sufficient condition and holds on a dense open subset. Also retain $V_2=0$ and suppose the higher negative tangent weights vanish.

Write

$$
Q_k=B_k/(R_kB_0),\qquad q_k=\dim Q_k.
\tag{29}
$$

The cited primary-obstruction theorem produces an actual normal-$H$ canonical Gorenstein Fano extension if $v_1>\dim C_2+q_3+q_4$. Consequently (3) gives the sufficient condition

$$
\boxed{3v_1>h+2r-4+q_3+q_4.}
\tag{30}
$$

Under the additional Picard-generator Chern-poor hypotheses of (5), the right side improves to $h+2r-5+q_3+q_4$. These conditions control the full finite obstruction system through the cited theorem; they do not infer integration merely from the primary quadratic map having a nonzero zero.

There is an explicit section-count consequence. Assume $\operatorname{Pic}(X)=\mathbf ZH$, set $V=H^3$, $c=c_2(X)H<V$, and write

$$
s=h^0(X,\Omega_X^1(H)),\qquad b_k=\dim B_k,\qquad
a_k=h^0(X,\Omega_X^1(kH)).
$$

The accepted canonical-surface theorem and jet cutoff give $V_k=0$ for $k\ge2$ in this branch. Riemann–Roch and the estimates in [negative-weight-section-count.md](negative-weight-section-count.md), equations (2) and (8), give

$$
\begin{aligned}
v_1&=\frac V2-\frac{3c}{4}+h-1-s+b_1,\\
b_3+b_4&=a_3+a_4-\frac{91V}{2}+\frac{21c}{4}-2h+2,\\
a_3+a_4&\le7s+10r+42V-9.
\end{aligned}
\tag{31}
$$

Since $q_3+q_4\le b_3+b_4$, the strict version of (30) follows from

$$
\boxed{4h+3b_1>10s-3V+\frac{17}{2}c-9.}
\tag{32}
$$

Indeed, substituting (31) into $3v_1>h+2r-5+b_3+b_4$ shows that the following inequality suffices:

$$
4h+3b_1>10s+12r-5V+\frac{15c}{2}-9,
$$

and $12r=2V+c$ gives (32). Thus (32), at the specified cohomology point, produces a nonconical normal canonical Gorenstein Fano fourfold containing $X$ with normal bundle $H$.

If additionally $V>625$, such an extension is excluded by [the primitive normal-bundle degree bound](rank-one-ample-extension-degree.md). Primitivity holds here because $\operatorname{Pic}(X)=\mathbf ZH$. We therefore obtain the necessary inequality

$$
\boxed{4h+3b_1\le10s-3V+\frac{17}{2}c-9
\qquad(V>625).}
\tag{33}
$$

This improves the earlier section-count inequality $4h+b_1\le10s-3V+17c/2-8$ on the additional Chern-poor and cohomology-base-change locus specified above. It is still a degree-dependent constraint; neither $s$ nor $V$ has been uniformly bounded by this argument.

## Remaining implication

Equations (4)–(5) give a quantitative budget for degree-two generators, and (8) identifies the single-surface defect exactly. To prove $C_2=0$, one still needs enough rank in $\delta_C$, $\alpha_{f,g}$, or the remaining multiplication maps to exhaust this budget. The known higher negative-tangent vanishings do not themselves supply those ranks. Picard marking only contributes the explicit image in (25), and its restricted auxiliary extension retains the residue described by (28).

The [quadratic-zero Euler rank criterion](quadratic-zero-euler-rank-closure.md) instead uses the actual primary quadratic map. With very ample $H$, $V_i=0$ for $i\ge2$, and its stated actual ordinary-family and constant-rank hypotheses, a common radical subbundle of codimension $a$ yields an actual normal-$H$ Fano extension if $a+g\le2$ and $v_1>a+g$, where $g=\dim B_3/(R_1B_2+R_3B_0)$. This does not require $C_2=0$. The dimension budget above does not control $a$: even a single quadratic may have large rank. Geometric forcing of a sufficiently large common radical over the ordinary family remains unproved.
