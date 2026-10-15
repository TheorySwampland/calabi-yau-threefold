# Primitive surface obstruction space

Date: 2026-10-16. Status: new deduction and source boundary, pending separate review. This note closes the surface-moduli branch of batch 27. It proves an exact obstruction-space identity and isolates a missing special-case discriminant inequality; it does not prove a positive lower bound for $c/d$ or nonvanishing of a negative tangent group. Earlier notes remain unchanged.

## Setup

Let $X$ be a smooth strict complex projective Calabi–Yau threefold with $\operatorname{Pic}(X)=\mathbf ZH$, where $H$ is very ample. Set

\[
d=H^3,\qquad c=c_2(X)H,\qquad r=h^0(X,H)=\frac{2d+c}{12}.
\]

Let $S\in|H|$ be smooth, put $K=K_S=H|_S$, and let $E=\Omega_X^1|_S$. Then

\[
K^2=d,\quad c_2(S)=d+c,\quad q(S)=0,\quad
\chi(\mathcal O_S)=r,\quad \operatorname{rk}E=3,\quad c_1(E)=0,\quad c_2(E)=c.
\tag{1}
\]

Assume $E$ is $K$-stable. The established [primitive elementary-transform criterion](primitive-elementary-transform-restriction.md) supplies this stability on every smooth $S$ when $c<d/3$. For very general $S$, the established Noether–Lefschetz argument also gives $\operatorname{Pic}(S)=\mathbf ZK$.

## Exact deformation consequence

Write $\mathcal A=\mathcal End_0(E)$ for the trace-free endomorphism bundle. Stability gives $H^0(S,\mathcal A)=0$. Since

\[
\operatorname{rk}\mathcal A=8,\qquad c_1(\mathcal A)=0,\qquad c_2(\mathcal A)=6c,
\]

surface Riemann–Roch gives

\[
\chi(S,\mathcal A)=8r-6c=\frac{4d-16c}{3}.
\]

Consequently

\[
\boxed{
h^2(S,\mathcal End_0E)-h^1(S,\mathcal End_0E)
=\frac{4d-16c}{3}.}
\tag{2}
\]

By the trace pairing and Serre duality this is equivalently

\[
\boxed{
h^0(S,\mathcal End_0(E)\otimes K)
=h^1(S,\mathcal End_0E)+\frac{4d-16c}{3}.}
\tag{3}
\]

Thus $c<d/4$ forces at least $(4d-16c)/3$ independent trace-free $K$-valued endomorphisms of $E$. The fixed-determinant deformation problem has negative expected dimension

\[
\operatorname{expdim}=6c-8r=\frac{16c-4d}{3},
\tag{4}
\]

and a nonzero obstruction space. This does **not** say that the Kuranishi obstruction map is nonzero, that the moduli space is singular, or that $E$ cannot exist. Nonzero obstruction spaces need not contain nonzero actual obstruction classes.

The standard deformation interpretation is recorded explicitly in [O’Grady, *Moduli of vector bundles on projective surfaces: some basic results*, (0.2)–(0.3), printed pp.1–2](https://arxiv.org/pdf/alg-geom/9404004#page=2). His introduction states generic smoothness and expected dimension in the regime of sufficiently large discriminant, with the surface and polarization fixed. That statement does not give the needed vanishing at the particular bundle $E$ when $c/d$ is small. Even generic smoothness of an unspecified component would not imply $H^2(S,\mathcal End_0E)=0$ at this specified point.

## Precise discriminant gap

Ordinary Bogomolov–Gieseker gives only $\Delta(E)=6c\ge0$. The following special statement would provide an actual ratio bound:

> For $E=\Omega_X^1|_S$ in the primitive Calabi–Yau setting above, whenever $E$ is stable, one has $\Delta(E)\ge\tfrac34c_2(S)$.

Indeed, this would imply

\[
6c\ge\frac34(d+c),\qquad\text{hence}\qquad c\ge\frac17d.
\tag{5}
\]

No proof or applicable primary-source theorem for this special statement was obtained in this batch. It is a missing statement, not a conjecture adopted by the project. An inequality $c\ge\varepsilon d$ for any uniform $\varepsilon>0$ on the same special class would serve the same purpose.

The coefficient in (5) comes from the proposed strengthened Bogomolov inequality

\[
2n c_2(F)-(n-1)c_1(F)^2\ge\frac{n^2}{12}c_2(S)
\tag{6}
\]

for stable rank-$n$ bundles on simply connected surfaces with ample or trivial canonical bundle. The broad statement (6) is false. [Miró-Roig’s own lecture notes, Conjecture 2.17 and Propositions 2.18–2.19, printed p.10](https://www.dmi.unict.it/pragmatic/docs/Pragmatic2009_RMMiroRoig-NotesModuliSpaces.pdf#page=10) give the formula and report counterexamples on K3 surfaces and surfaces in $\mathbf P^3$ of degree at least seven. The cited research paper is Costa–Miró-Roig, *Some counterexamples to a conjecture of Douglas, Reinbacher and Yau*, J. Geom. Phys. 57 (2007), 2229–2233.

There is a source-version distinction. [Douglas–Reinbacher–Yau, arXiv:math/0604597v4, printed p.6](https://arxiv.org/pdf/math/0604597v4#page=7) reports counterexamples to a previously proposed strengthening. Its printed p.32, equation (5.19), nevertheless asks a surface question with an additional nontrivial-moduli qualification, and Appendix B disproves a corresponding threefold inequality. The Appendix B example alone is not a surface counterexample. Neither that qualified question nor the false broad formulation supplies (5); nontrivial moduli of the specified $E$ have not been proved here.

## Primitive canonical comparison

Primitivity, simple connectedness, and very ampleness of $K_S$ alone do not repair the broad inequality (6). The following explicit calculation also illustrates why the nonzero obstruction space in (2) cannot be treated as nonexistence.

Let $S\subset\mathbf P^3$ be a very general smooth quintic surface. Then $K_S=\mathcal O_S(1)$, $\operatorname{Pic}(S)=\mathbf ZK_S$, and $S$ is simply connected. Put

\[
F=\Omega_{\mathbf P^3}^1(1)|_S.
\]

The restricted Euler sequence gives

\[
0\longrightarrow F\longrightarrow\mathcal O_S^{\oplus4}
\longrightarrow\mathcal O_S(K_S)\longrightarrow0,
\tag{7}
\]

so $\operatorname{rk}F=3$, $c_1(F)=-K_S$, and $c_2(F)=K_S^2=5$.

The bundle $F$ is stable. Linear normality gives $H^0(S,F)=0$. Dualizing (7) and twisting by $-K_S$ gives

\[
0\longrightarrow\mathcal O_S(-2K_S)
\longrightarrow\mathcal O_S(-K_S)^{\oplus4}
\longrightarrow\bigwedge^2F\longrightarrow0.
\]

Kodaira vanishing and Serre duality give $H^1(S,\mathcal O_S(-2K_S))=0$, hence $H^0(S,\bigwedge^2F)=0$. A destabilizing rank-one or rank-two subsheaf would have determinant $aK_S$ with $a\ge0$. Taking determinants and multiplying by a nonzero section of $aK_S$ contradicts one of these two exterior-power vanishings.

For this bundle,

\[
\Delta(F)=6\cdot5-2\cdot5=20,
\qquad \frac{3^2}{12}c_2(S)=\frac34\cdot55=\frac{165}{4}>20.
\tag{8}
\]

Thus (6) fails even on a simply connected surface with primitive very ample canonical class and for a stable rank-three bundle. This example has $c_1(F)=-K_S$, so it does not disprove the special $c_1=0$ cotangent-restriction statement (5).

One can also calculate its deformation space exactly. Let $B=\mathcal End(\Omega_{\mathbf P^3}^1(1))$. Euler sequences give

\[
H^0(\mathbf P^3,B)=\mathbf C,\quad H^{>0}(\mathbf P^3,B)=0,
\qquad h^0(\mathbf P^3,B(1))=24,\quad H^{>0}(\mathbf P^3,B(1))=0.
\]

For example, these follow by tensoring the dual Euler sequence with $\Omega_{\mathbf P^3}^1(1)$ and with $\Omega_{\mathbf P^3}^1(2)$: $\Omega^1(1)$ is acyclic, $\Omega^1$ has only $H^1=\mathbf C$, and $\Omega^1(2)$ has only $H^0$ of dimension six. The sequence

\[
0\longrightarrow B(-5)\longrightarrow B\longrightarrow\mathcal End(F)\longrightarrow0
\]

and Serre duality on $\mathbf P^3$ therefore give

\[
h^1(S,\mathcal End F)=0,\qquad h^2(S,\mathcal End F)=24.
\]

Since $p_g(S)=4$, the trace-free values are

\[
\boxed{h^1(S,\mathcal End_0F)=0,\qquad h^2(S,\mathcal End_0F)=20.}
\tag{9}
\]

The stable-bundle moduli point is a reduced isolated point despite the twenty-dimensional obstruction space. Its expected dimension is $-20$. This comparison is consequently outside the nontrivial-moduli qualification in DRY v4; it addresses the broad inequality and the misuse of obstruction-space dimension.

## Remaining geometric input

The established universal-extension threshold already gives $H^1(X,T_X(-H))=0$ when $c\le3d/8$. The established low-ratio restriction result and [surface extension calculation](primitive-universal-extension-obstruction.md) give stability of $E$ and uniqueness up to scale of the Calabi–Yau conormal extension when $c<d/3$. Formula (2) is compatible with all of these facts.

A successful continuation would have to control the trace-free $K$-valued endomorphisms of this particular cotangent restriction, prove a discriminant gap for that particular class, or force an actual negative tangent deformation. Stability, negative expected dimension, and uniqueness of the conormal extension do not yet furnish any of those steps.
