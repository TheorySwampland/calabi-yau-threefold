# Lefschetz pencil and the quartic obstruction generator

Date: 2026-10-23. Status: new deduction, pending separate mathematical review. A Lefschetz pencil makes the quartic generator bound strict. Combined with the established primary-obstruction criterion, one degree-three multiplication hypothesis forces an extension whenever a weight-minus-two tangent class exists. No unconditional absolute volume bound is proved.

## Result

Let $X$ be a smooth strict complex projective Calabi–Yau threefold and let $H$ be very ample. Put

$$
R_k=H^0(X,kH),\qquad F_k=\Omega_X^1(kH),\qquad
B_k=H^1(X,F_k),
$$

$$
V_i=H^1(X,T_X(-iH)),\qquad v_i=\dim V_i,
\qquad G_4=B_4/(R_1B_3),\qquad g_4=\dim G_4.
$$

Products denote images of actual cohomology multiplication maps. Assume

$$
\boxed{V_3=0.}
\tag{1}
$$

Then

$$
\boxed{
g_4=0\quad\text{if }v_2=0,
\qquad
g_4\le v_2-1\quad\text{if }v_2>0.
}
\tag{2}
$$

In particular $v_2\le1$ forces $B_4=R_1B_3$. Neither projective normality, a Picard-rank assumption nor minimum-volume minimality is needed for (2).

For an extension consequence, impose the ordinary-family cohomology base-change hypothesis of [generic-moduli-primary-obstruction.md](generic-moduli-primary-obstruction.md), together with

$$
\boxed{B_3=R_1B_2+R_3B_0.}
\tag{3}
$$

If $V_2\ne0$, then $X$ admits a normal canonical Gorenstein Fano fourfold extension with normal bundle $2H$. Thus, outside that extension class, (1) and (3) force $V_2=0$ at such a cohomology point.

## Nodal complete intersection

Let $s,t\in R_1$ cut out a reduced complete-intersection curve $C$ that is smooth or nodal. Write $H_C=H|_C$. Adjunction gives

$$
\omega_C\simeq\mathcal O_C(2H_C).
$$

The conormal sequence is left exact here:

$$
0\longrightarrow\mathcal O_C(3H_C)^{\oplus2}
\longrightarrow F_4|_C
\longrightarrow\Omega_C^1(4H_C)\longrightarrow0.
\tag{4}
$$

Indeed, before twisting, its possible left kernel is supported at the nodes, whereas the source is locally free on the reduced curve. Such a source has no nonzero subsheaf supported at finitely many points.

Let $\nu:\widetilde C\to C$ be the normalization and let $T$ be the torsion of $\Omega_C^1$. At a node with local equation $xy=0$, the relation is $y\,dx+x\,dy=0$; after removing the point-supported torsion, the two branches have their ordinary differentials. Consequently

$$
0\longrightarrow T\longrightarrow\Omega_C^1
\longrightarrow\nu_*\omega_{\widetilde C}\longrightarrow0.
\tag{5}
$$

The positive degree of $\nu^*H_C$ on every component and Serre duality on the smooth normalization give

$$
H^1(C,\Omega_C^1(4H_C))
\simeq H^1(\widetilde C,\omega_{\widetilde C}(4\nu^*H_C))=0.
$$

Gorenstein duality on $C$ also gives

$$
H^1(C,\mathcal O_C(3H_C))
\simeq H^0(C,\mathcal O_C(-H_C))^*=0.
$$

Equation (4) therefore proves

$$
\boxed{H^1(C,F_4|_C)=0.}
\tag{6}
$$

The argument allows a reducible nodal curve; positivity is checked on each component of its normalization.

## Koszul surjection

Set $\mathcal I=F_4\otimes\mathcal I_C$. The Koszul resolution and restriction give

$$
0\longrightarrow F_2\longrightarrow F_3^{\oplus2}
\longrightarrow\mathcal I\longrightarrow0,
\qquad
0\longrightarrow\mathcal I\longrightarrow F_4
\longrightarrow F_4|_C\longrightarrow0.
\tag{7}
$$

By Serre duality, (1) says $H^2(X,F_3)=0$. The first sequence identifies

$$
\operatorname{coker}\bigl(B_3^{\oplus2}\to H^1(X,\mathcal I)\bigr)
\simeq H^2(X,F_2)=V_2^*.
$$

The second sequence and (6) make $H^1(X,\mathcal I)\to B_4$ surjective. Hence they induce surjections

$$
\tau(s,t):V_2^*\longrightarrow
B_4/(sB_3+tB_3)\longrightarrow G_4.
\tag{8}
$$

Even without (1), the same proof has source $\ker[H^2(F_2)\to H^2(F_3)^{\oplus2}]$. In particular $V_2=0$ by itself implies $B_4=sB_3+tB_3$ for every smooth complete-intersection pair. Assumption (1) is used below to obtain a fixed source and a bilinear family.

## Bilinear transgression

Fix an affine Čech cover computing the cohomology of the $F_k$, with differential $d$. Choose closed representatives $a_\alpha\in\check C^2(F_2)$ linearly in $\alpha\in V_2^*$. Since $H^2(F_3)=0$, choose $\gamma_s(\alpha)\in\check C^1(F_3)$ bilinearly in $(s,\alpha)$ such that

$$
d\gamma_s(\alpha)=s\,a_\alpha.
$$

Then

$$
\tau(s,t)(\alpha)
=\bigl[s\gamma_t(\alpha)-t\gamma_s(\alpha)\bigr]
\quad\text{in }G_4.
\tag{9}
$$

The displayed cochain is closed. Changing the $\gamma$ choices changes its class by an element of $R_1B_3$. Replacing $a_\alpha$ by $a_\alpha+db$ permits replacing $\gamma_s$ by $\gamma_s+sb$, whose contribution cancels in (9). Thus (9) is independent of the choices in $G_4$ and gives a canonical map

$$
\boxed{\tau:\bigwedge^2R_1\otimes V_2^*\longrightarrow G_4.}
\tag{10}
$$

It is the Koszul transgression in (8), up to the harmless overall sign convention. In particular, (8) is a surjective alternating bilinear family, rather than only a separate collection of dimension inequalities.

## Lefschetz pencil

Fix a smooth $S=(s=0)\in|H|$. Adjunction identifies $H|_S=K_S$, which is very ample. The restriction map $R_1\to H^0(S,K_S)$ is surjective because $H^1(X,\mathcal O_X)=0$.

Choose a Lefschetz pencil in this canonical embedding. Every projective embedding of a smooth proper variety in characteristic zero is a Lefschetz embedding by [SGA 7, Exposé XVII, Theorem 2.5.2 and Definition 2.2](https://grothendiecksga.com/read/sga7/en/17-2.html). Thus the pencil has transverse base locus, and every member is smooth or has one ordinary node. No replacement of $H$ by a multiple is involved.

Lift the pencil to a two-dimensional subspace $W\subset R_1$ whose restriction to $S$ is injective. For every $[t]\in\mathbf P(W)$, the curve $C_t=S\cap(t=0)$ satisfies (6). Fixing $s$ in (10) therefore supplies an everywhere surjective vector-bundle map

$$
\mathcal O_{\mathbf P(W)}(-1)\otimes V_2^*
\longrightarrow
\mathcal O_{\mathbf P(W)}\otimes G_4,
\qquad\mathbf P(W)\simeq\mathbf P^1.
\tag{11}
$$

It first gives $g_4\le v_2$. If $g_4=v_2>0$, its determinant would be a nowhere-vanishing section of $\mathcal O_{\mathbf P^1}(v_2)$, which is impossible. If $v_2=0$, surjectivity gives $g_4=0$. This proves (2).

## Extension consequence

The primary weight-minus-four obstruction quotient at a cohomology base-change point is

$$
C_4=B_4/(R_2B_2+R_4B_0).
$$

Under (3),

$$
R_1B_3\subseteq R_2B_2+R_4B_0,
$$

so $C_4$ is a quotient of $G_4$. If $v_2>0$, (2) gives

$$
\dim C_4\le g_4\le v_2-1<v_2.
$$

The pure weight-minus-two criterion in [generic-moduli-primary-obstruction.md](generic-moduli-primary-obstruction.md#finite-integration) now gives the normal-$2H$ canonical Fano extension. It uses an actual nonzero common zero of the quadratic primary equations; this note does not assert that every class in $V_2$ integrates.

For the actual very ample minimum selector with $c=c_2(X)H<2H^3$, the [ambient negative tangent theorem](ambient-negative-tangent-annihilator.md#vanishing-consequence-and-scope) supplies (1). Its stronger range $c<H^3$ gives $V_2=0$, hence automatically $B_4=R_1B_3$. The unresolved multiplication input in the positive-$V_2$ consequence is precisely (3); the note does not prove that condition or force $V_2\ne0$.

For very ample $H$, $c<H^3$ and $V_2=0$, the follow-up [degree-three pencil bound](degree-three-lefschetz-generator-bound.md) gives $\dim B_3/(R_1B_2)\le\max(v_1-1,0)$. Together with the [quartic criterion on cubic zeros](cubic-zero-quartic-obstruction.md), this yields a normal-$H$ Fano extension when $1\le v_1\le3$, provided the stated ordinary-family hypotheses hold, $V_i=0$ for $i\ge2$, and $C_2:=B_2/(R_1B_1+R_2B_0)=0$.

The [degree-two curve-residue budget](degree-two-multiplication-residue.md) bounds $\dim C_2\le h^{2,1}-2v_1+2h^0(H)-4$ for very ample $H$ with $V_2=0$. It does not establish $C_2=0$; that generation input remains necessary for the preceding small-$v_1$ consequence.
