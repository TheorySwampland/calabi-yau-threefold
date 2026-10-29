# Global conductor movability and full reduced-fibre inverse-square control

Date: 2026-10-28. Starting state: `f2a94a1`. Status: new deductions, pending separate mathematical review. The actual first adjoint is big and has a movable multiple of degree at most eight. The previously missing inverse-square comparison for the rank-one quadratic torsor is also supplied, extending the corrected third system to every reduced irreducible full fibre. Global generation of the complete first or third conductor system remains unproved.

The global conclusion is about movability and complete volume, rather than an assumed nef cube. The inverse-square conclusion uses a normal Rees algebra and the actual image of a finite jet map. It does not require exact generators for the whole relative inverse-square evaluation module.

## Actual source

Retain the actual source and notation of [adjoint-class-repair.md](adjoint-class-repair.md#actual-source-and-fibre-sector). Thus

$$
\pi:W=\operatorname{Bl}_{D_0}X\longrightarrow X,
\qquad K_W=E,
\qquad M_W=\pi^*H-E=f^*P,
$$

where $W$ is smooth, $f:W\to Z$ is the existing small birational conductor morphism, and $P$ is ample generated Cartier. The source is the specified smooth strict Picard-one threefold with actual ample free minimum $H$, in the one-generator degree-one conductor sector. The original inverse conductor $D_0$ is smooth elliptic. The retained source data are

$$
V=H^3\ge730,\qquad r=h^0(X,H)\ge V/6,
\qquad h^0(X,\mathcal I_{D_0}^3(H))=r-6-t,
\qquad 0\le t\le6.
$$

## A bounded multiple removes the divisorial fixed part

Put $A=M_W-K_W=\pi^*H-2E$ and

$$
U_2=H^0(X,\mathcal I_{D_0}^2(H)).
$$

The [whole-base intersection theorem](global-conductor-repair.md#compact-generic-multiplicity-bounds-the-relative-width) bounds its minimum generic normal order along $D_0$ by an integer $2\le k\le9$. Set

$$
C_k=\pi^*H-kE.
$$

**Proposition.** One has $H^0(W,C_k)=U_2$, the complete $|C_k|$ has no fixed prime divisor, and the complete system $|(k-1)A|$ has no fixed prime divisor. In particular, a multiple of $A$ of degree at most eight is movable.

**Proof.** By the definition of $k$, all sections of $U_2$ vanish to order at least $k$ on $D_0$, and some have exact generic order $k$. Since $k\ge2$, the two inclusions give $H^0(W,C_k)=U_2$. Exact order removes $E$ from the fixed part. Any other fixed prime would descend to an effective divisor $G$ on $X$ on which the at least two independent source sections in $U_2$ vanish. This contradicts the retained section atomicity $h^0(X,H-G)\le1$.

Now use the actual identity

$$
\boxed{(k-1)A=(k-2)M_W+C_k.}
$$

Products of sections of the free $M_W$ system and the fixed-prime-free $C_k$ system give a subsystem of the left side with no fixed prime. The complete system has no fixed prime either. $\square$

When $k\ge3$, this product subsystem already has the full source function field: fixing a nonzero $C_k$ section and all but one of the $M_W$ factors recovers every $M_W$ ratio. This statement is about the displayed multiple, not about properness of the original unscaled $U_2$ field.

## The complete adjoint volume is bounded below without nefness

**Proposition.** For an integer $a\ge1$ with $V>6a^2$,

$$
\operatorname{vol}_W(\pi^*H-aE)\ge V-6a^2.
$$

In particular,

$$
\boxed{V-24\le\operatorname{vol}_W(A)\le V-6.}
$$

Thus $A$ is big in the entire retained source scope, and so is $C_k$ because $k\le9$ and $V\ge730$. No Hodge-sum alternative or degree-one image-dimension assertion is needed for this bigness statement.

**Proof.** The rank-two normal bundle $N=N_{D_0/X}$ is semistable of degree zero. Its symmetric powers are semistable of degree zero by the retained split or unipotent description. For $m>0$, each quotient in the normal filtration of $\mathcal O_X/\mathcal I_{D_0}^{am}$, twisted by $mH$, has vanishing first cohomology and

$$
h^0\bigl(D_0,\operatorname{Sym}^jN^*\otimes(H|_{D_0})^m\bigr)
=2m(j+1).
$$

Consequently the full target jet space has dimension

$$
\sum_{j=0}^{am-1}2m(j+1)
=a^2m^3+am^2.
$$

The kernel of its restriction map from $H^0(X,mH)$ therefore has dimension at least

$$
\frac{V-6a^2}{6}m^3-am^2+\frac{c_2(X)H}{12}m.
$$

It is exactly $H^0(W,m(\pi^*H-aE))$. Dividing by $m^3/6$ and taking the volume limit proves the lower bound. Restriction surjectivity is not assumed. For $a=2$, the upper bound follows from $A=M_W-E$ and the inclusion of its section spaces into those of the nef-big $M_W$, whose cube is $V-6$. $\square$

The bounded movable multiple and the positive volume do not establish finite generation of the section ring, a nef small model, or global generation of $|A|$. They remove a stable divisorial fixed part while retaining the remaining curve and point base conditions.

## The rank-one local model

Let a nontrivial full fibre $C=f^{-1}(z)$ be a reduced smooth conic of the rank-one quadratic-torsor type. In the [formal coordinates already constructed](global-conductor-repair.md#formal-model),

$$
v=u^{-1},\qquad
y=u^4x+t_0^n(u^3+t_0^mu),
\qquad n\ge2,\quad m\ge1\text{ or }m=\infty.
\tag{1}
$$

The variable $t_0$ is the transverse formal parameter, distinct from the global jet rank $t$. Here

$$
N_{C/W}=\mathcal O_C\oplus\mathcal O_C(-4),
\qquad K_W|_C=\mathcal O_C(2).
$$

The full intrinsic relative inverse-canonical ideal is

$$
\mathfrak c_U=(ux+t_0^n,t_0^mx,x^2),\qquad
\mathfrak c_V=(y,t_0^w),\qquad
w=n+\min(m,n).
\tag{2}
$$

For $m=\infty$, omit $t_0^mx$ and set $w=2n$. The existing intrinsic principalization is an actual smooth morphism

$$
b:T\longrightarrow W,\qquad
F=K_T-b^*K_W,\qquad
\mathfrak c\mathcal O_T=\mathcal O_T(-F).
\tag{3}
$$

Every centre is $M_W$-null. Neither (2) nor (3) uses equality of the whole global first base ideal with $\mathfrak c$.

## The rank-one conic inverse-square

Define

$$
J_2=b_*\mathcal O_T(-2F).
$$

Since (3) is a principalization, $J_2$ is the integral closure of $\mathfrak c^2$. In this case the integral closure can be removed:

$$
\boxed{J_2=\mathfrak c^2.}
\tag{4}
$$

Here is a direct local algebra proof. Set $q=ux+t_0^n$. The identity

$$
t_0^nx=xq-ux^2
$$

shows that every case $m\ge n$, including infinity, has the same ideal $(q,x^2)$ as $m=n$. It is enough to take $1\le m\le n$.

First let $1\le m<n$ and work over the regular ring $R=\mathbf C[u,x,t_0]$, localized or completed at the relevant point. For $I=(q,t_0^mx,x^2)$, consider

$$
S=R[A,B,C_0]/
\bigl(xA-t_0^{n-m}B-uC_0,\ xB-t_0^mC_0\bigr).
\tag{5}
$$

The map

$$
A\longmapsto q\tau,\qquad
B\longmapsto t_0^mx\tau,\qquad
C_0\longmapsto x^2\tau
$$

identifies $S$ with the Rees algebra of $I$. To check that there are no hidden equations, invert $x$: both relations solve for $A,B$, giving a polynomial ring over $R_x$. The two displayed equations form a regular sequence. Their locus with $x=0$ has dimension three, whereas $S$ has dimension four, so no irreducible component is supported in $x=0$. The complete intersection is unmixed and generically reduced; it is consequently the domain determined by the $x\ne0$ chart. This proves the claimed identification.

The complete intersection is $S_2$. It is regular away from $x=t_0=0$: if $x$ is invertible the preceding description applies. At a point where $t_0$ is invertible and $x$ vanishes, $q=t_0^n+ux$ is a unit, and the two relations solve for $B,C_0$.

The locus $x=t_0=0$ has two possible divisorial components:

$$
\{x=t_0=C_0=0\},\qquad
\{x=t_0=u=0\}.
$$

At the generic point of the first, $u$ and $B$ are nonzero; the Jacobian rows have independent $dC_0$ and $dx$ terms. At the generic point of the second, $B$ and $C_0$ are nonzero; the rows have independent $du$ and $dx$ terms, with an additional $dt_0$ term allowed when an exponent is one. Thus $S$ is regular at every height-one point. Serre's criterion makes $S$ normal.

For $m=n$, the ideal is the regular-sequence ideal $(q,x^2)$, and its Rees algebra is the domain

$$
R[A,C_0]/(x^2A-qC_0).
\tag{6}
$$

It is a hypersurface, hence $S_2$. Outside $x=t_0=0$ one partial derivative is a unit. The only possible height-one component over this locus is generically regular, because its $dx$ derivative is $-uC_0$ with $uC_0\ne0$ generically. It is therefore normal as well.

A normal Rees algebra over a normal domain has every homogeneous coefficient ideal integrally closed. Hence every power of $I$ is integrally closed, proving (4) on this chart. On the other chart, the powers of $(y,t_0^w)$ are integrally closed by their two-variable monomial Newton polygons. The same conclusions persist in the formal local ring; equivalently, normality can be checked by the identical complete-intersection and height-one argument there. In particular the stronger identity

$$
\boxed{b_*\mathcal O_T(-jF)=\mathfrak c^j\qquad(j\ge1)}
$$

holds for every positive discrepancy multiple in this rank-one sector.

This calculation does **not** identify the intrinsic relative evaluation ideal $\mathfrak c_2$ of $-2K_W$ with $\mathfrak c^2$. Equality of the discrepancy square is a different statement.

## A finite jet captures every discrepancy condition

The exact generators of $\mathfrak c_2$ are not needed for a uniform bound on the actual section loss. Put

$$
N=2w+3.
$$

The local ideal (2) contains $x^2$ and $t_0^w$. Indeed, for $m\le n$,

$$
t_0^{n+m}=t_0^mq-u(t_0^mx)\in\mathfrak c,
$$

and the redundant-generator identity handles $m\ge n$. Consequently

$$
(x^4,t_0^{2w})\subseteq\mathfrak c_U^2.
$$

There is also the direct containment

$$
\boxed{\mathcal I_C^{w+1}\subseteq\mathfrak c,}
$$

since $(x,t_0)^{w+1}\subseteq(x^2,t_0^w)$ on the first chart and the other chart is immediate. This can be used for higher canonical-subtraction systems. For the present inverse-square comparison, the following deliberately coarser jet is enough.

Every monomial of total $(x,t_0)$-degree $2w+3$ has either $x$-exponent at least four or $t_0$-exponent at least $2w$. On the other chart, $\mathfrak c_V^2=(y,t_0^w)^2$ gives the same inclusion with room to spare. Therefore the actual ideal sheaves satisfy

$$
\boxed{\mathcal I_C^N\subseteq\mathfrak c^2=J_2.}
\tag{7}
$$

This can be checked after completion and then descends by faithful flatness. It is an inclusion for the complete scheme ideal of the original smooth curve $C$, not merely a generic valuation bound.

Let

$$
\mathcal L=\mathcal O_W(M_W-2K_W).
$$

Because $M_W$ is pulled back from the contracted point,

$$
\mathcal L|_C=\mathcal O_C(-4).
$$

A global section vanishing in the actual finite jet

$$
H^0\bigl(W,\mathcal L\otimes\mathcal O_W/\mathcal I_C^N\bigr)
$$

satisfies all conditions in (7). Thus the codimension lost by imposing $J_2$ is bounded by the dimension of this jet space. This bounds the **image of actual global sections**; it does not replace that image by a potentially larger space of quotient sections modulo $J_2$.

The successive jet sequence has graded pieces

$$
\mathcal L|_C\otimes\operatorname{Sym}^jN_{C/W}^*
=\bigoplus_{i=0}^j\mathcal O_C(4i-4),
\qquad 0\le j<N.
$$

No splitting of the thickened curve is required. Applying $h^0$ to the successive short exact sequences gives

$$
\begin{aligned}
h^0\bigl(W,\mathcal L\otimes\mathcal O_W/\mathcal I_C^N\bigr)
&\le\sum_{j=0}^{N-1}\sum_{i=1}^j(4i-3)\\
&=\sum_{j=0}^{N-1}(2j^2-j)\\
&=\frac{N(N-1)(4N-5)}6.
\end{aligned}
$$

Hence the new local loss bound is

$$
\boxed{
\lambda_C\le L(w):=
\frac{(2w+3)(2w+2)(8w+7)}6.
}
\tag{8}
$$

It is not an optimized bound. For later summation, the elementary estimate

$$
L(w)\le50w^3\qquad(w\ge1)
\tag{9}
$$

suffices.

## Extension to every reduced irreducible fibre

Suppose every nontrivial full scheme fibre of $f$ is reduced and irreducible. The frozen degree-one and conic calculations, together with (4)--(8), now cover **all** such fibres. Let $b:T\to W$ be their actual intrinsic principalization, and put

$$
M=b^*M_W,\qquad B=M-2K_T.
$$

Projection formula and (4) identify its full unscaled section space as

$$
H^0(T,B)=H^0\bigl(W,\mathcal O_W(M_W-2K_W)\otimes J_2\bigr).
$$

Over the previously covered fibres use their exact loss calculations. Over each new rank-one torsor use the finite jet (7). The fibres are disjoint, so the losses add. This gives

$$
\boxed{
h^0(T,B)\ge r-6-t-\lambda,\qquad
\lambda\le\lambda_{\mathrm{old}}+
\sum_{\text{rank-one conic }i}L(w_i).
}
\tag{10}
$$

The [established whole-base theorem](global-conductor-repair.md#compact-generic-multiplicity-bounds-the-relative-width) supplies, without global base-ideal equality,

$$
\sum_{\kappa_i=1}w_i+2\sum_{\kappa_i=2}w_i\le154.
$$

To align the bound with all reduced irreducible fibre types, define the single finite constant

$$
K_{\mathrm{red}}
=12+\max\left\{a+\sum_jL(w_j):
a+2\sum_jw_j\le154,\quad
a\in\mathbf Z_{\ge0},\quad w_j\in\mathbf Z_{>0}\right\}.
$$

The term $a$ covers the degree-one widths. The function $L(w)$ also dominates the already known losses $0$ or $1$ in every other smooth-conic sector, so this maximum bounds all cases. The degree-one total is at most $154$, and the total conic width is at most $77$. Using (9), an intentionally coarse upper bound is

$$
K_{\mathrm{red}}\le166+50\cdot77^3.
$$

Thus

$$
\boxed{
\operatorname{codim}_{H^0(X,H)}H^0(T,B)
\le K_{\mathrm{red}}\le166+50\cdot77^3.
}
\tag{11}
$$

No optimization of this constant is needed for the extension. It is universal in the stated source and fibre scope.

All intrinsic centres are still $M$-null, so [the actual moving-divisor argument](adjoint-class-repair.md#the-actual-moving-cube-and-degree) applies unchanged. Its actual generated moving divisor has cube at most $V-30$. Inserting the fixed codimension (11) into that argument gives a field of degree at most six outside the Hodge-sum-$42$ alternative and the bounded range $V\le42K_{\mathrm{red}}-54$. Every proper field output is covered by [the fixed-codimension proper-field theorem](second-conductor-repair.md#the-bounded-codimension-proper-field-theorem). This does not produce properness of the field or global nefness of $B$.

## Remaining global evaluation

The new coverage is every reduced irreducible full fibre. Reducible conics and doubled lines remain outside this statement. The exact intrinsic $\mathfrak c_2$ for the general rank-one torsor is not determined here; its computation is unnecessary for the actual-image bound (8) and the extension (11).

For the original adjoint, a bounded multiple now has no fixed divisor and its complete volume is positive, but the whole evaluation ideal may still be strictly smaller than the intrinsic relative ideal. Neither the normal Rees algebra of $\mathfrak c$ nor the bounded full base and conormal implies generation by the actual unscaled global sections. No additional smooth admissible pair, nef adjoint, or unrestricted Hodge bound is asserted.
