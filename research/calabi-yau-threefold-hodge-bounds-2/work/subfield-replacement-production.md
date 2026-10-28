# Quadratic algebra production and an incomparable rational field

Date: 2026-10-28. Batch: continuation after `b151f8f`. Status: actual subfield replacement in the finite exact canonical-cover sector with geometrically split algebra and smooth minimal-degree scroll target; a separate degree obstruction for replacement over the retained conic base. The first construction produces an incomparable rational field of index at most $120$ and an actual degree-two RC quotient, without assuming that the original quartic extension is Galois. The general jet residual has not been shown to satisfy its geometric hypotheses. These deductions await separate mathematical review.

The new rational field below changes the embedded subfield of the original source field. It is not a target coordinate change. No condition $\beta_{\min}=4e$ is imposed.

## The exact source sector

Let $X$ be the original smooth strict Calabi–Yau threefold, let $F=\mathbf C(X)$, and let $k=\mathbf C(t)\subset F$ be an actual pencil field with geometrically integral generic surface. Suppose its smooth canonical surface model $S/k$ has a finite complete canonical morphism

$$
h:S\longrightarrow T,
\qquad [F:R]=4,
\qquad R=k(T),
\qquad \omega_S=h^*\mathcal L,
\tag{1}
$$

with $q(S_{\bar k})=0$ and $p=p_g(S_{\bar k})\ge30$. Assume that $(T_{\bar k},\mathcal L_{\bar k})$ is a smooth surface of minimal degree and is a rational normal scroll, and that $h_*\mathcal O_S$ splits geometrically as a sum of line bundles. Canonical singularities on $S$ are also allowed, with the same geometric irregularity on a resolution.

Write geometrically

$$
T_{\bar k}=\mathbb F_e,
\quad \mathcal L=\mathcal O(C_0+mf),
\quad C_0^2=-e,
\quad m\ge e+1,
\quad p=2m-e+2.
$$

[Gallego–Purnaprajna, Proposition 1.6(3)](https://arxiv.org/pdf/math/0302045#page=7) gives, under these hypotheses,

$$
\mathcal A:=h_*\mathcal O_S
=\mathcal O_T\oplus\mathcal O_T(-U)
\oplus\mathcal O_T(-V)\oplus\mathcal O_T(-U-V),
\tag{2}
$$

$$
U=C_0+(m+1)f,
\qquad V=2C_0+(e+1)f.
\tag{3}
$$

The cited proposition itself does not assume Galoisness. The unit is the displayed $\mathcal O_T$ summand; the other summands can be placed in the trace-zero bundle by subtracting their traces.

## Normality bounds the scroll invariant

**Lemma.** A normal cover with the algebra splitting (2) has $e\le2$.

Suppose $e\ge3$. At the generic point of the negative section $C_0$, let $t_0$ be a uniformizer and choose the free basis $1,u,v,w$ corresponding to (2). A section of $aC_0+bf$ has $C_0$-multiplicity at least $a-\lfloor b/e\rfloor$ whenever this is positive: after removing the fixed copies of $C_0$, an effective residual divisor not containing $C_0$ has nonnegative intersection with $C_0$.

The four components of $v^2$ belong to the following section spaces:

| Component | Coefficient class | Forced order along $C_0$ |
| --- | --- | ---: |
| $1$ | $2V=4C_0+(2e+2)f$ | at least $2$ |
| $u$ | $2V-U=3C_0+(2e-m+1)f$ | at least $2$, or the space is zero |
| $v$ | $V=2C_0+(e+1)f$ | at least $1$ |
| $w$ | $V-U=C_0+(e-m)f$ | the space is zero |

Here $m\ge e+1$ was retained. Consequently

$$
v^2=t_0^2a+t_0^2bu+t_0cv
$$

for regular coefficients. The element $z=v/t_0$ satisfies the monic equation

$$
z^2-cz-(a+bu)=0
\tag{4}
$$

over $\mathcal A$. Since the source is normal, $z$ belongs to $\mathcal A$. This contradicts its coordinate $1/t_0$ in the free basis $1,u,v,w$. Therefore $e\le2$.

It follows from $p\ge30$ that $m>2e+1$. Thus

$$
H^0(T,2V-U)=0,
\qquad H^0(T,V-U)=0.
\tag{5}
$$

These are exactly the components of $\mathcal O(-V)^2$ that could leave

$$
\boxed{\mathcal B=\mathcal O_T\oplus\mathcal O_T(-V).}
\tag{6}
$$

Hence (6) is an actual rank-two subalgebra of $\mathcal A$. Its generic fibre is a field because it embeds in $F$.

This algebra is already normal. The quotient $\mathcal A/\mathcal B$ is locally free, so

$$
\mathcal A\cap\operatorname{Frac}(\mathcal B)=\mathcal B.
$$

Any element integral over $\mathcal B$ is integral over $\mathcal O_T$, hence lies in the normal algebra $\mathcal A$ and then in the displayed intersection. Put

$$
q:Y=\operatorname{Spec}_T\mathcal B\longrightarrow T,
\qquad F_1=k(Y).
$$

We have constructed

$$
\boxed{R\subset F_1\subset F,
\qquad [F_1:R]=[F:F_1]=2.}
\tag{7}
$$

## Descent to the original pencil field

The construction above does not require a constant-field extension. For $e>0$, the negative section and ruling of $\mathbb F_e$ are intrinsic. For $e=0$, the polarization of bidegree $(1,m)$ distinguishes the rulings, since $m>1$. Thus the classes $C_0,f$ are Galois-invariant. [Tsen's theorem, as stated in Artin's notes, Theorem III.15.1](https://math.mit.edu/~etingof/artinnotes.pdf), gives $\operatorname{Br}(\mathbf C(t))=0$, so these classes descend. The descended ruling and section identify $T$ with the split Hirzebruch surface over $k$; for $e=0$, the two descended pencils give the product of two projective lines.

The trace-zero bundle $\mathcal A_0$ is defined over $k$. Geometrically,

$$
\dim\operatorname{Hom}(\mathcal O(-V),\mathcal A_0)=1,
$$

because $H^0(V-U)=H^0(-U)=0$. This Hom space commutes with field extension. Its image is the unique $V$-summand, so it descends, and its sum with the unit gives (6) over $k$. Algebra closure, local freeness of the quotient, and normality can all be checked after this faithfully flat field extension. Therefore (7) consists of actual subfields of the original $F$.

The double-cover formula gives

$$
\omega_Y=q^*\mathcal O_T(K_T+V)
=q^*\mathcal O_T(-f).
\tag{8}
$$

For a resolution $\rho:\widetilde Y\to Y$ and an ample divisor $A_T$ on $T$,

$$
K_{\widetilde Y}\cdot\rho^*q^*A_T=-2f\cdot A_T<0.
$$

Exceptional discrepancies have zero intersection with that pullback. Since it is nef, every plurigenus of $\widetilde Y$ vanishes. The dominant rational map from a resolution of $S$ also gives $q(\widetilde Y_{\bar k})\le q(S_{\bar k})=0$. Surface classification makes $\widetilde Y_{\bar k}$ rational.

A smooth complex threefold model of $F_1$ therefore fibres over $\mathbf P^1_t$ with geometrically rational generic surface and is RC by [Graber–Harris–Starr, Corollary 1.3](https://arxiv.org/pdf/math/0109220#page=3). Equation (7) supplies an actual degree-two rational map from the original $X$ to this RC field, and an actual birational involution of $X$. These conclusions are obtained from multiplication in the canonical cover algebra, not from an assumed quartic Galois action.

In the retained jet setting, this involution fixes $R$, hence every ratio in the actual adjoint space. The same inherited finite-subgroup packing argument used in [ruled-target-production.md](ruled-target-production.md) therefore bounds the minimum source polarization $H$ by $\operatorname{vol}(H)<256^4$. More generally, the produced quadratic RC quotient lies in the inherited degree-two quotient class. The sector is not left conditional on a new ramification estimate once (1)–(2) are supplied.

## An explicit incomparable rational subfield

The quadratic quotient also gives a direct rational-field replacement. On the now split $T=\mathbb F_e$ put

$$
J=C_0+(2e+1)f,
\qquad D=V+J=3C_0+(3e+2)f,
\qquad A=q^*D.
\tag{9}
$$

Both $D$ and $J$ are very ample. The line bundle $A$ is ample and globally generated, with

$$
H^0(Y,A)=H^0(T,D)\oplus yH^0(T,J),
\tag{10}
$$

where $y$ is the tautological anti-invariant section of $q^*\mathcal O_T(V)$.

Choose $s\in H^0(T,D)$ and $j\in H^0(T,J)$ so that $\operatorname{div}(s)$ contains no component of the branch divisor or of $\operatorname{div}(j)$. Then

$$
s_0=q^*s,\qquad s_1=yq^*j
$$

have finite common zero locus. Since $k$ is infinite and $A$ is generated, a section $s_2\in H^0(Y,A)$ avoids every closed point of this finite locus. The three sections generate $A$ and give a finite morphism

$$
\psi:Y\longrightarrow\mathbf P^2_k.
$$

Finiteness again follows because a positive-dimensional fibre would contain a curve of $A$-degree zero. Since

$$
D^2=9e+12,
\qquad \deg\psi=A^2=2(9e+12),
$$

the field

$$
\boxed{
K_{\mathrm{new}}=k(s_1/s_0,s_2/s_0)\subset F
}
\tag{11}
$$

is rational over $k$, hence over $\mathbf C$, and satisfies

$$
\boxed{
[F:K_{\mathrm{new}}]=4(9e+12)\in\{48,84,120\}.
}
\tag{12}
$$

The nonzero function $s_1/s_0$ changes sign under the involution of $F_1/R$, so $K_{\mathrm{new}}\not\subset R$. Conversely, $R\subset K_{\mathrm{new}}$ would force $4=[F:R]\ge[F:K_{\mathrm{new}}]\ge48$. Thus the two rational fields are incomparable. The construction retains the original pencil parameter $t$ while changing the remaining base functions.

Only the added generic ramification is automatically controlled. The weighted branch curve of $Y\to\mathbf P^2_k$ has degree

$$
\beta_\psi=(K_Y+3A)A=6D^2-6\le174.
\tag{13}
$$

Discriminant transitivity for $F/F_1/K_{\mathrm{new}}$ gives

$$
\deg\Delta_{F/K_{\mathrm{new}}}
=2\beta_\psi+A\cdot\Delta_{F/F_1}.
\tag{14}
$$

The last term is not bounded here. Nor does a generic-surface branch degree bound the vertical complexity over $\mathbf P^1_t$. Equations (11)–(12) therefore produce the requested kind of rational subfield replacement in this sector, without claiming that this particular presentation has uniformly bounded global $\beta$.

## What a fixed conic base permits

The general retained quartic case in [ruled-target-production.md](ruled-target-production.md) need not have the exact split algebra above. Its actual field diagram is

$$
K_0=\mathbf C(t,u)\subset R\subset F,
\qquad [F:R]=4,
$$

where $R/K_0$ is a conic function field. In the residual branch under consideration, $F/K_0$ and $R/K_0$ are regular and $F/R$ is primitive, meaning that it has no proper intermediate field.

Let $C/K_0$ be the smooth generic source curve, of genus $g$. For any actual function $z\in F\setminus R$, put $n=[F:K_0(z)]$. Primitivity gives $F=R(z)$. Regularity preserves this generation equality and both degrees after extending $K_0$ to its algebraic closure. The map of $C_{\overline K_0}$ to the product of the old conic and the new projective line is therefore birational onto a curve of bidegree $(n,4)$ in $\mathbf P^1\times\mathbf P^1$. Adjunction and normalization give the Castelnuovo–Severi estimate

$$
\boxed{g\le3(n-1),\qquad n\ge1+\left\lceil\frac g3\right\rceil.}
\tag{15}
$$

Geometric primitivity is unnecessary: the candidate function is defined over $K_0$, so arithmetic primitivity already gives the generation equality used in the proof.

There is an actual polarization test for (15). Let $\Gamma$ be the geometric conic fibre on a model of the canonical target and set $a=\mathcal L\cdot\Gamma$. Restricting the actual relation $K_S=h^*\mathcal L+Z$, $Z\ge0$, to the source generic fibre gives

$$
2g-2=4a+\deg Z|_C,
\qquad g\ge2a+1.
$$

Hence

$$
\boxed{
n\ge1+\left\lceil\frac{2a+1}{3}\right\rceil;
\qquad a\ge11\Longrightarrow n\ge9.
}
\tag{16}
$$

Thus every degree-at-most-eight rational field over this fixed $K_0$ remains inside $R$ when $a\ge11$. A replacement escaping $R$ in that range must change the two-dimensional base field. This is a restriction on actual candidate functions, not a claim that the source has no low-degree rational map with a different base.

The positive construction (11) is available once the actual canonical cover has the smooth minimal-degree scroll target, exact canonical pullback and geometric splitting in (1)–(2). The current jet residual supplies neither those conditions nor a universal replacement changing its conic base. No new field is inferred merely from the conductor's exceptional double map or its second-jet residue geometry.
