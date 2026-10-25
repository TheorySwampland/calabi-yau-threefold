# Free bounded-defect quadratic quotient bound

Date: 2026-10-25. Status: a new uniform extension of the adjacent-row argument, pending separate mathematical review. Every free minimum selector in the range $c_2(X)H\ge2H^3-8$ has volume at most $64516$. The proof retains the actual bounded quadratic-generation defect and uses the unrestricted degree range in the second higher-Castelnuovo theorem. It does not assume that the lower source rows are free.

## Result

Let $X$ be a smooth strict projective Calabi–Yau threefold whose smooth flop class has no nontrivial fibration. Let $H$ be its nef-big integral movable selector of minimum positive volume. Assume

$$
V=H^3\ge730,\qquad |H|\text{ is free},\qquad
c_2(X)H\ge2V-8.
\tag{1}
$$

Then

$$
\boxed{V\le254^2=64516.}
\tag{2}
$$

The accepted bounded-degree birational branch consequently gives a uniform Hodge bound in this free source range. The freeness hypothesis is essential to the source interface used here; freeness of $|2H|$ alone does not supply it.

Write

$$
J=\frac{c_2(X)H-2V}{4}=3h^0(X,H)-V,
\qquad b=h^0(X,H)-4,\qquad \alpha=6-J.
\tag{3}
$$

The [primary scroll bound](primary-canonical-image-scroll-exclusion.md#the-strict-endpoint-and-updated-defect) gives $J\le6$ in the high-Chern range. The [adjacent-row theorem](free-next-row-quadratic-quotient-bound.md) bounds $J=5$ by $57600$ and excludes $J=6$ when $V\ge730$. Thus it remains to consider $-2\le J\le4$, equivalently $2\le\alpha\le8$.

For $J\ge0$, the accepted [free-row theorem](free-endpoint-projective-normality.md#every-free-high-chern-row) and its [divisorial-normalization exclusion](free-endpoint-projective-normality.md#divisorial-normalization-is-excluded) supply the curve interface below. The [near-high-Chern interface](free-near-high-chern-curve-interface.md) establishes the additional rows $J=-2,-1$ when $b\ge500$. In that range, a general smooth double section $C$ is embedded by $A=H|_C$, with

$$
K_C=2A,\qquad \deg A=V=3b+6+\alpha,\qquad
g(C)=3b+7+\alpha,\qquad h^0(A)=b+2,
\tag{4}
$$

$$
\delta_2:=\dim\operatorname{coker}
\bigl(\operatorname{Sym}^2H^0(A)\longrightarrow H^0(K_C)\bigr)
\le\alpha.
\tag{5}
$$

If $b<500$, the numerical identity $V=3b+6+\alpha$ already gives $V\le1511$, without a curve-interface assumption. We therefore prove the following curve statement for $b\ge500$.

**Curve theorem.** Suppose $2\le\alpha\le8$, $b\ge500$, and a smooth connected complex projective curve has a very ample line bundle $A$ satisfying (4)–(5). Then

$$
\boxed{\operatorname{gon}(C)\le253.}
\tag{6}
$$

This statement concerns the actual section multiplication on the curve. It does not require projective normality of $A$, normality of a residual image, or vanishing of a formal normal-class obstruction.

## Pencil and residual image

Choose any gonality pencil $E$ and put

$$
k=\deg E,\quad n=h^0(A-E),\quad
\epsilon=2n+k-2b-4,\quad
F=\operatorname{Fix}|A-E|,\quad f=\deg F,
$$

$$
M=A-E-F,\qquad R=n-1=b+1-\frac k2+\frac\epsilon2,
\qquad D=\deg M=3b+6+\alpha-k-f.
\tag{7}
$$

Let $c_C=\operatorname{Cliff}(C)$. The same Clifford-degree theorem used in [the theta-pencil construction](endpoint-theta-pencil-rank-eight-family.md#the-theta-series-does-not-compute-the-clifford-index) shows that $A$ does not compute $c_C$. Indeed, if it did, then $c_C=b+4+\alpha>2$, so the hyperelliptic and bielliptic exceptions do not occur. [Coppens–Martens, Theorem C and §3.2](https://www.numdam.org/item/CM_1991__78_2_193_0.pdf#page=3) would give

$$
3b+6+\alpha\le2(b+6+\alpha),
$$

contrary to $b>6+\alpha$. Their gonality inequality then gives

$$
k-3\le c_C\le b+3+\alpha,
\qquad k\le b+6+\alpha.
\tag{8}
$$

The halfcanonical pencil trick gives

$$
\epsilon\ge0,\qquad \epsilon\equiv k\pmod2,
\qquad n\ge b+2-\frac k2\ge\frac{b-2-\alpha}{2}>0.
\tag{9}
$$

The bundle $M$ contributes to the Clifford index, since $h^0(M)=n\ge2$ and $K_C-M=A+E+F$ has at least $h^0(A)$ sections. Thus

$$
c_C\le D-2R=b+4+\alpha-f-\epsilon.
$$

Combining this with (8) gives the bounds needed later:

$$
k+f+\epsilon\le b+7+\alpha,
\qquad D\ge2b-1+\epsilon,
\qquad D-2R\ge k-3.
\tag{10}
$$

To prove (6), suppose henceforth that $k\ge254$. We first show that the complete basepoint-free residual series $|M|$ is birational. Its degree satisfies

$$
D-5R
\le-\frac b2+10+\frac{5\alpha}{2}<0.
\tag{11}
$$

If its degree onto its image is $\delta\ge2$, nondegeneracy consequently restricts $\delta$ to $2,3,4$. Let $B$ be the normalization of that image and $\gamma=g(B)$. The classical Castelnuovo bound and the pullback of a gonality pencil on $B$ give

$$
k\le\delta\left\lfloor\frac{\gamma+3}{2}\right\rfloor.
\tag{12}
$$

Here the existence bound for a pencil on $B$ is the one recorded in the [double-pencil theorem](endpoint-theta-double-pencil-section-bound.md#double-pencil-theorem). For $\delta=3,4$, the Castelnuovo quotient is one. Substitution of (7) in (12) gives respectively

$$
3k+2f+3\epsilon\le24+2\alpha\le40,
\qquad
k\le14+\alpha-b-f-2\epsilon<0.
\tag{13}
$$

Both contradict $k\ge254$.

For $\delta=2$, the Castelnuovo quotient is one or two. The quotient-two case gives

$$
\gamma\le4+\alpha+\frac k2-f-\frac{3\epsilon}{2},
\qquad
k\le14+2\alpha-2f-3\epsilon\le30,
\tag{14}
$$

again impossible. In the quotient-one case,

$$
\gamma\le\frac{b+4+\alpha-f-\epsilon}{2}.
\tag{15}
$$

Every gonality map factors through this double cover. Otherwise its product with the degree-two map to $B$ is birational, and Castelnuovo–Severi gives

$$
g(C)\le2\gamma+k-1\le2b+9+2\alpha<3b+7+\alpha,
$$

a contradiction. Therefore $E=\pi^*E_0$ and $A=\pi^*L_0+F$, where

$$
\deg L_0=\frac{3b+6+\alpha-f}{2}.
$$

Saturate $L_0\hookrightarrow\pi_*A$ to a line subbundle. Since $\chi(A)=0$, the rank-two bundle $\pi_*A$ has degree $2\gamma-2$. Its quotient line bundle has degree at most

$$
2\gamma-2-\deg L_0
\le-\frac b2-1+\frac\alpha2-\frac f2-\epsilon<0.
\tag{16}
$$

All sections of $A$ would come from this line subbundle and restrict to a space of dimension at most one on a general double fibre. This contradicts very ampleness. Hence $|M|$ is birational.

## The actual defective Petri quotient

Choose generators $u,v$ of $H^0(E)$. Put

$$
s=h^0(A-2E),\qquad t=h^0(2E),\qquad
Q_A=\frac{H^0(A)}{uH^0(A-E)+vH^0(A-E)}.
$$

The pencil trick gives

$$
h:=\dim Q_A=k-b-2-\epsilon+s.
\tag{17}
$$

The canonical pencil quotient

$$
Q_K=\frac{H^0(K_C)}{uH^0(K_C-E)+vH^0(K_C-E)}
$$

has dimension $t-3$, by the pencil trick and Riemann–Roch. Products involving $uH^0(A-E)$ or $vH^0(A-E)$ vanish in $Q_K$. Thus the actual multiplication map induces

$$
\operatorname{Sym}^2Q_A\longrightarrow Q_K
$$

with cokernel of dimension at most $\delta_2$. Consequently

$$
\boxed{t\le3+\alpha+\binom{h+1}{2}.}
\tag{18}
$$

For the other inequality, a general hyperplane section of the birational residual image consists of $D$ points in linear general position. By (10), $D\ge2R-1$. Products of two hyperplanes separate any chosen $2R-1$ of these points, so their quadratic Hilbert function is at least $2R-1$. Multiplication by the hyperplane equation in the coordinate ring then gives

$$
h^0(2M)\ge3R.
$$

Since $K_C-2M=2E+2F$, Riemann–Roch gives

$$
h^0(2E+2F)\ge\frac k2+2f+\frac{3\epsilon}{2}-3-\alpha.
$$

Adding a divisor of length $2f$ raises a section dimension by at most $2f$. Hence

$$
\boxed{t\ge\frac k2+\frac{3\epsilon}{2}-3-\alpha.}
\tag{19}
$$

The fixed divisor has canceled without any assumption on $h^0(E+F)$.

If $s\ge2$, the bundle $A-2E$ contributes to $c_C$, since its residual $A+2E$ has at least $h^0(A)$ sections. Equations (8) and (17) imply

$$
2s\le3b+11+\alpha-3k,
\qquad
h\le\left\lfloor\frac{b-k+7+\alpha}{2}\right\rfloor-\epsilon.
$$

If $s\le1$, (8) instead gives $h\le5+\alpha-\epsilon$. Combining the cases,

$$
h\le\max\left\{5+\alpha,
\left\lfloor\frac{b-k+7+\alpha}{2}\right\rfloor\right\}-\epsilon.
\tag{20}
$$

Suppose $k\ge b-21$. Since $\alpha\le8$, (20) gives $h\le18$. Thus (18) gives $t\le11+\binom{19}{2}=182$, whereas (19) gives

$$
t\ge\frac{b-43}{2}\ge\frac{457}{2}>182.
$$

This contradiction proves the uniform gap

$$
\boxed{k\le b-22.}
\tag{21}
$$

## The shifted doubled pencil and residual hull

The companion [bounded-defect double-pencil theorem](bounded-defect-double-pencil-section-bound.md) applies to $2\le\alpha\le8$, $k\ge254$, (4), and (21). It gives

$$
t\le\left\lfloor\frac k2\right\rfloor-\alpha.
\tag{22}
$$

Its shift is necessary: project the doubled-pencil image into dimension $R'=\lfloor k/2\rfloor-\alpha$. The degree is $4R'+4\alpha$ or $4R'+4\alpha+2$, which can exceed the degree interval of the third higher-Castelnuovo theorem. Instead [Petrakiev, Theorem 2.16(a)](https://arxiv.org/pdf/math/0604517#page=7) has no upper degree restriction. Its second genus threshold is $3k+10\alpha-6$ in the even case and $3k+10\alpha-1$ in the odd case; the gap (21) makes $g(C)$ strictly larger. The companion note excludes composite maps and proves the required gonality bound on the resulting low-degree surface.

Return to the complete residual image $C_M\subset\mathbf P^R$. It is linearly normal: its ambient $R+1=n$ sections already exhaust $H^0(C,M)$. A general hyperplane point section $\Gamma$ therefore satisfies the exact quadratic relation

$$
h_\Gamma(2)=h_{C_M}(2)-(R+1).
$$

Riemann–Roch, the section increase of at most $2f$, and (22) give

$$
h^0(2M)\le\deg A-2k+t,
$$

$$
h_\Gamma(2)-(2R+2)
\le\alpha-\frac k2+t-\frac{3\epsilon}{2}\le0.
\tag{23}
$$

The actual residual curve also lies in the required degree range. Equations (7), (10), and (21) give

$$
R\ge\frac b2+12\ge262,\qquad D-2R\ge k-3\ge251,
$$

$$
D-4R=k-b+2+\alpha-f-2\epsilon\le-12.
\tag{24}
$$

Thus $2R+7\le D\le4R+6$. The proved symmetric-position cases and the [fixed-component quadratic lifting argument](endpoint-theta-quadratic-hull-closure.md#the-fixed-quadratic-hull-supplies-a-global-surface) place $C_M$ on an integral nondegenerate surface of degree at most $R+2$. The accepted [sectional-genus-three ruling bound](endpoint-theta-double-pencil-section-bound.md#one-higher-surface-degree) applies also to singular and nonnormal surfaces and gives

$$
k\le24.
$$

This contradicts $k\ge254$, proving the curve theorem (6).

## Source volume consequence

For the actual free selector with $b\ge500$, (9) guarantees $h^0(A-E)>0$ for every gonality pencil. The accepted [direct Lazarsfeld–Mukai pencil bound](free-next-row-quadratic-quotient-bound.md#a-direct-pencil-bound) therefore gives

$$
V\le(k+1)^2\le254^2.
\tag{25}
$$

Together with the already bounded case $b<500$ and the preceding $J=5,6$ results, this proves (2). The accepted [birational bounded-degree Hodge transfer](birational-calabi-yau-low-degree-hodge-injection.md) supplies the stated uniform Hodge consequence.

The new argument closes the free source part of the bounded-defect range. It makes no assertion that a remaining nonfree system becomes free, and it does not apply the minimum-selector property to $2H$.
