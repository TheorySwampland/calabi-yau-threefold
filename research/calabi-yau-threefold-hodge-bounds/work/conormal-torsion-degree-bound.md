# Conormal torsion and degree bound

Date: 2026-10-23. Status: new conditional degree bound and an unconditional cubic torsion estimate, pending separate mathematical review. Positive depth of the conormal module already forces bounded degree. This substantially weakens the Cohen–Macaulay hypothesis in [the earlier conormal bound](conormal-depth-degree-bound.md), while giving a slightly larger numerical bound. No automatic depth or primary-obstruction vanishing is asserted.

## Result

Let $X$ be a smooth strict complex projective Calabi–Yau threefold, and let $H$ be very ample. Use the complete embedding, without assuming projective normality. Put

$$
r=h^0(X,H),\qquad V=H^3,\qquad c=c_2(X)H,
$$

$$
S=\operatorname{Sym}H^0(X,H),\qquad
R=S/I,\qquad
M=I/I^2.
\tag{1}
$$

Here $R$ is the homogeneous coordinate ring, regarded as a graded subring of the full section ring. Thus $R_1=H^0(X,H)$, while equality in higher degrees is not assumed.

Let $\mathfrak m=R_{>0}$ and let $T=H^0_{\mathfrak m}(M)$ be the finite-length torsion submodule of the conormal module. Then

$$
\boxed{
\begin{aligned}
\dim T_3
&\ge \binom{r+2}{3}-r(V+2r)\\
&=\frac r6\bigl(r^2-9r+2-6V\bigr)\\
&\ge\frac r6\bigl(r^2-45r+2\bigr).
\end{aligned}}
\tag{2}
$$

When a right side is negative, that inequality supplies no information. It is positive for every $r\ge45$; at $r=45$, the last bound is fifteen.

Consequently, depth at the homogeneous maximal ideal satisfies

$$
\boxed{\operatorname{depth}M\ge1
\quad\Longrightarrow\quad
r\le44,\qquad V\le264.}
\tag{3}
$$

No projective-normality, Picard-rank, minimum-volume, or negative-tangent hypothesis is required. Conversely, a complete very ample embedding with $V>264$ has conormal depth zero, with the explicit nonzero degree-three defect in (2).

## The conormal differential

The punctured cone $U=\operatorname{Spec}R\setminus\{\mathfrak m\}$ is smooth, even without projective normality. Indeed, for a degree-one coordinate $z$ one has $R_z\simeq(R_z)_0[z,z^{-1}]$, and $\operatorname{Spec}(R_z)_0$ is the corresponding smooth affine chart of $X$. These charts cover the punctured cone. Consider the right-exact differential sequence

$$
M\xrightarrow{d}R(-1)^{\oplus r}\longrightarrow\Omega_R^1\longrightarrow0.
\tag{4}
$$

Off the vertex, the cone is smooth and its embedding in affine space is a regular immersion, so the first map is injective there. Its kernel is therefore supported at the vertex and has finite length. Conversely, every finite-length submodule of $M$ maps to zero in the free module $R(-1)^r$, which has no such submodule. Thus

$$
\boxed{\ker d=T=H^0_{\mathfrak m}(M).}
\tag{5}
$$

In particular, conormal depth at least one makes (4) short exact. This is a statement about the graded module at the cone vertex; the conormal sheaf on the smooth projective threefold is already locally free without any depth hypothesis.

In characteristic zero, the differential criterion for the second symbolic power identifies the same kernel as $T=I^{(2)}/I^2$. The symbolic and ordinary squares agree off the vertex, where the cone is smooth, so this quotient has precisely the finite support described above.

The complete embedding is nondegenerate, so $I$ has no linear terms. Hence $(I^2)_3=0$, and

$$
M_3=I_3.
\tag{6}
$$

In coordinates $z_1,\ldots,z_r$, the degree-three part of $d$ sends a cubic $F\in I_3$ to

$$
\left(\frac{\partial F}{\partial z_1},\ldots,
\frac{\partial F}{\partial z_r}\right)\pmod{I_2}
\quad\text{in }R_2^{\oplus r}.
\tag{7}
$$

Euler's identity gives

$$
\sum_i z_i\frac{\partial F}{\partial z_i}=3F=0
\quad\text{in }R_3.
$$

Therefore (7) lands in the kernel of the multiplication map

$$
\mu:R_1\otimes R_2\longrightarrow R_3.
\tag{8}
$$

The homogeneous coordinate ring is generated in degree one, so (8) is surjective. Writing $r_j=\dim R_j$, we obtain

$$
\dim\ker\mu=r r_2-r_3,
\qquad
\dim I_3=\binom{r+2}{3}-r_3.
$$

Equations (5)–(8) now imply the exact dimension estimate

$$
\boxed{\dim T_3\ge\binom{r+2}{3}-r r_2.}
\tag{9}
$$

No assumption about the higher conormal resolution, multiplication of cotangent cohomology, or a deformation obstruction map enters this calculation.

## Riemann–Roch and the degree bound

Kodaira vanishing and Calabi–Yau Riemann–Roch give

$$
r=\frac V6+\frac c{12},\qquad
r_2\le h^0(X,2H)=\frac{4V}{3}+\frac c6=V+2r.
\tag{10}
$$

Miyaoka's nef Chern inequality gives $c\ge0$, hence

$$
V\le6r.
\tag{11}
$$

The inequality for $r_2$ uses only the injection of the coordinate ring into the section ring. Substituting (10)–(11) into (9) proves (2). If $\operatorname{depth}M\ge1$, then $T_3=0$, so

$$
\binom{r+2}{3}\le r(V+2r).
$$

After division by $r>0$, this is

$$
r^2-9r+2\le6V\le36r,
$$

and therefore

$$
r^2-45r+2\le0.
\tag{12}
$$

The left side equals two at $r=45$ and increases for every larger integer $r$. Thus $r\le44$, and (11) gives $V\le264$, proving (3).

## Geometric meaning and scope

The vector space $T_3$ consists exactly of cubic forms whose first partial derivatives vanish on $X$. Equivalently, they vanish to order at least two along the smooth projective variety:

$$
T_3\simeq H^0(\mathbf P^{r-1},\mathcal I_X^2(3)).
\tag{13}
$$

Indeed, sheafifying (4) gives the injective conormal sequence along $X$, so a cubic in its differential kernel lies locally in $\mathcal I_X^2$. Conversely, a cubic with this double vanishing has zero class under (7). Since the homogeneous ideal square has no cubic component, these sections are precisely the cubic saturation defect. This agrees with [Wahl, *On Cohomology of the Square of an Ideal Sheaf*, Remark 1.5.2](https://arxiv.org/pdf/alg-geom/9601027#page=6).

Equivalently, $T_3=H^0(\mathbf P^{r-1},\mathcal I_{\operatorname{Sec}(X)}(3))$, where the secant variety has its reduced structure: double vanishing along $X$ forces the restriction of a cubic to every secant line to have two double zeros, hence to vanish identically. Conversely, if a cubic $F$ vanishes on all secant lines, then for fixed $x\in X$ the linear coefficient of $F(x+ty)$ gives $dF_x(y)=0$ for every $y$ on the affine cone over $X$, and nondegeneracy forces $dF_x=0$; thus (2) also bounds the number of independent secant cubics from below.

There is a limited consequence when $I_2$ contains no nonzero quadric of rank at most four. Every nonzero $F\in T_3$ then uses at least eight essential variables. Indeed, if $m$ is its essential-variable count, its first polars span an $m$-dimensional space of quadrics in those variables, all lying in $I_2$. For $m\le4$ their rank is already at most four. For $5\le m\le7$, the locus of quadrics of rank at most four in $\mathbf P(\operatorname{Sym}^2\mathbf C^m)$ has codimension $(m-4)(m-3)/2\le m-1$, so it meets the projective polar space. This again gives a forbidden polar. For $m\ge8$, this dimension argument no longer forces an intersection; the torsion lower bound alone does not produce a small-variable cubic host.

The earlier Cohen–Macaulay conormal result gives the sharper degree bound $V\le228$ under depth four. The present result instead requires only depth at least one and forces the explicit torsion (13) throughout the larger-degree residual. In particular, depth at least two cannot be imported as an automatic consequence of the four-dimensional Gorenstein section ring.

This torsion is not the obstruction quotient $C_2=B_2/(H^0(X,H)B_1+H^0(X,2H)B_0)$, where $B_k=H^1(X,\Omega_X^1(kH))$ and these products use the full section ring. The proof supplies no map from (13) that kills the actual primary quadratic, no normal-generation conclusion for the $B_k$, and no Fano extension. Its conclusion is the bounded-degree positive-depth branch and the quantified failure of that depth hypothesis outside it.

## Secant-Hessian continuation

The [normal Hessian theorem](secant-cubic-normal-hessian.md) shows that a secant cubic with everywhere nondegenerate transverse quadratic term forces $r=12$ and $V\le72$. For larger $r$, a generically nondegenerate normal Hessian has a discriminant divisor in $|(r-12)H|$; generic degeneracy is the other case. The accompanying [apolar construction](cubic-prolongation-rank-obstruction.md) keeps the Hilbert and polar-rank data at unbounded degree on nonreduced schemes. It is not a Calabi–Yau counterexample and does not identify its prolongation with finite conormal torsion.
