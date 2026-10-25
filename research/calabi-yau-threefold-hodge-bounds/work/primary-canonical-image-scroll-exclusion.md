# Canonical image and scroll exclusion

Date: 2026-10-23. Status: a new implication from primary curve and threefold classification results, with the lifting and descent arguments included below. It applies to a nonfree canonical system. The standalone conclusion is a free genus-three pencil; exclusion of the corresponding Calabi–Yau branch additionally uses its separate obstruction to such a pencil.

The final selector consequences, including the addenda below, are $c_2L\le2L^3+24$ and $\beta\le6-j$. A nonfree system has $1\le\beta\le5-j$, $j\le4$, fourth-degree defect at most $95-10j$, and positive-degree base curves of normalization genus at most two. The addendum also records the sharper discrepancy bounds; the earlier intermediate inequalities are retained to show their derivation.

## Result

Let $S$ be a smooth minimal complex projective surface of general type with

$$
p:=p_g(S)\ge243,\qquad q(S)=0,\qquad v:=K_S^2=3p+u,\qquad u\le3.
\tag{1}
$$

Assume that the complete canonical map is birational. Resolve its base locus, and let $M$ be the resulting free moving divisor. Write $d=M^2$, equivalently the degree of the canonical image. Then

$$
\boxed{d\in\{3p-6,\,3p-5\}\quad\Longrightarrow\quad
S\text{ has a free pencil of curves of genus }3.}
\tag{2}
$$

Neither freeness of $|K_S|$ nor a bound on its base loss is assumed. In particular, both values of $d$ are excluded in an ambient branch for which a free pencil of genus at most four on $S$ has already been excluded. Statement (1) alone does not exclude these surfaces: surfaces with a genus-three pencil do exist near this numerical range.

The final addendum proves the same free-pencil conclusion for $d=3p-4$, and for $d=3p-3$ when the fixed canonical part has positive intersection with the free moving part. The resulting final Calabi–Yau bounds are $\beta\le6-j$ and $c_2(X)L\le2V+24$; in the nonfree branch they sharpen to $\beta\le5-j$ and $j\le4$. Equations (31)–(32) give the corresponding fourth-degree section bounds.

The proof uses a scroll by planes. It does **not** infer that the scroll is normal, projectively normal, or of minimal degree. The quartic estimate is a lower bound valid for every nondegenerate integral threefold in the relevant projective space.

## Complete hyperplane series

Let $\pi:T\to S$ resolve the canonical system, with

$$
\pi^*K_S=M+Z,\qquad K_T=M+F,
\qquad Z\ge0,\quad F=Z+K_T-\pi^*K_S\ge0.
\tag{3}
$$

Here $M$ is free, $h^0(T,M)=p$, and the induced morphism is birational onto the canonical image

$$
\Sigma\subset\mathbf P^{p-1}=\mathbf P^{n+1},\qquad n=p-2.
$$

Both $\pi^*K_S$ and $M$ are nef, so

$$
v-d=Z\cdot(\pi^*K_S+M)\ge0.
\tag{4}
$$

A general $C\in|M|$ is smooth and irreducible and maps birationally onto a general hyperplane curve $\Delta\subset\Sigma$. Thus $C$ is the normalization of $\Delta$, and adjunction gives

$$
g(C)=d+1+\frac{MF}{2}\ge d+1,
\qquad p_a(\Delta)\ge g(C).
\tag{5}
$$

The image $\Sigma$ is linearly normal: pullback injects $H^0(\Sigma,\mathcal O_\Sigma(1))$ into the $p$-dimensional space $H^0(T,M)$, while ambient linear forms already supply $p$ independent sections.

The same assertion holds for $\Delta$, including when $|K_S|$ has base points. Indeed, $q(T)=0$, so

$$
0\longrightarrow\mathcal O_T\longrightarrow\mathcal O_T(M)
\longrightarrow\mathcal O_C(M)\longrightarrow0
$$

implies

$$
h^0(C,M|_C)=p-1=n+1.
\tag{6}
$$

Pullback from $\Delta$ to its normalization injects its hyperplane sections into this space; the $n+1$ ambient sections exhaust it. In particular,

$$
H^1(\mathbf P^{n+1},\mathcal I_\Sigma(1))=0,
\qquad H^1(\mathbf P^n,\mathcal I_\Delta(1))=0.
\tag{7}
$$

The vanishing relevant to (6) is $H^1(T,\mathcal O_T)=0$, not $H^1(T,M)=0$.

## Primary curve theorem

Use [Petrakiev, *A Step in Castelnuovo theory via Gröbner bases*, Theorem 2.16 and formula (9), pp. 6–8](https://arxiv.org/pdf/math/0604517). The accessible author version is arXiv:math/0604517v1; the published article is *Castelnuovo theory via Gröbner bases*, J. reine angew. Math. 619 (2008), 49–73, [DOI 10.1515/CRELLE.2008.040](https://doi.org/10.1515/CRELLE.2008.040). The numbering here refers to the author version.

For an integral nondegenerate curve of degree $d$ in $\mathbf P^n$, put

$$
\lambda_\alpha=\left\lfloor\frac{d-1}{n-1+\alpha}\right\rfloor,
\qquad
\epsilon_\alpha=d-1-\lambda_\alpha(n-1+\alpha),
$$

$$
\mu_\alpha=\max\left\{0,
\left\lfloor\frac{\alpha-n+2+\epsilon_\alpha}{2}\right\rfloor\right\},
\qquad
\pi_\alpha(d,n)=\binom{\lambda_\alpha}{2}(n-1+\alpha)
+\lambda_\alpha(\epsilon_\alpha+\alpha)+\mu_\alpha.
\tag{8}
$$

For $n\ge8$, the two needed assertions are:

* If $p_a(\Delta)>\pi_2(d,n)$ and $d\ge2n+3$, then $\Delta$ lies on a surface of degree at most $n$.
* If $p_a(\Delta)>\pi_3(d,n)$ and $2n+5\le d\le4n+6$, then $\Delta$ lies on a surface of degree at most $n+1$.

For the two degrees in (2), direct substitution gives

| $d$ | $\alpha$ | $\lambda_\alpha$ | $\epsilon_\alpha$ | $\mu_\alpha$ | $\pi_\alpha(d,n)$ | Lower bound from (5) |
| --- | --- | --- | --- | --- | --- | --- |
| $3p-6=3n$ | $2$ | $2$ | $n-3$ | $0$ | $3n-1$ | $3n+1$ |
| $3p-5=3n+1$ | $3$ | $2$ | $n-4$ | $0$ | $3n$ | $3n+2$ |

All degree and dimension hypotheses hold since $n\ge241$. These are strict genus inequalities, so the two theorems apply.

The component statement needed for lifting is contained in the proof of Theorem 2.16, not merely inferred from its surface-containment wording. For linearly normal $\Delta$, the proof obtains an irreducible curve $D$ through its general hyperplane point section $\Gamma$, with $D$ a component of the base locus of quadrics through $\Gamma$. Remark 2.11 records its uniqueness and component property. The proof then lifts $D$ to a two-dimensional irreducible component of the quadric hull of $\Delta$, with the displayed degree bound.

## Quadric lift

For an embedded scheme $V$, write $Q(V)$ for the scheme cut out by its quadratic equations. Let $H\cong\mathbf P^n$ cut $\Delta$ on $\Sigma$, and let $H'\cong\mathbf P^{n-1}$ cut $\Gamma$ on $\Delta$. The hyperplane ideal sequences and (7) give isomorphisms

$$
H^0(\mathcal I_\Sigma(2))\xrightarrow{\ \sim\ }
H^0(H,\mathcal I_{\Delta,H}(2)),
\qquad
H^0(H,\mathcal I_{\Delta,H}(2))\xrightarrow{\ \sim\ }
H^0(H',\mathcal I_{\Gamma,H'}(2)).
\tag{9}
$$

The kernels vanish because the preceding variety is nondegenerate; surjectivity is exactly the corresponding $H^1(\mathcal I(1))=0$. Therefore

$$
Q(\Sigma)\cap H=Q(\Delta),\qquad
Q(\Delta)\cap H'=Q(\Gamma).
\tag{10}
$$

This is also the lifting argument used in [Ciliberto–Mendes Lopes–Pardini, *Surfaces with $K^2<3\chi$ and finite fundamental group*, Proposition 3.3](https://intlpress.com/api/bgcloud-front/resource/pdf/volume/1806605257100652546-1806605257100652546-25b9e0bbe08d360f4ef7dcfc01914f83.pdf), Math. Res. Lett. 14 (2007), 1069–1086, pp. 1074–1075. Here (6) supplies its linear-normality input without assuming a free canonical system.

For general hyperplanes, the component supplied by Petrakiev consequently lifts to an irreducible three-dimensional component

$$
W\subset Q(\Sigma),\qquad \Sigma\subset W\subset\mathbf P^{n+1},
\qquad
\deg W\le
\begin{cases}
n,&d=3n,\\
n+1,&d=3n+1.
\end{cases}
\tag{11}
$$

To justify containment, if a threefold component $W$ did not contain $\Sigma$, then $W\cap\Sigma$ would have dimension at most one. Its general hyperplane section would be finite and could not contain $\Delta$. There are only finitely many components, so the argument applies to a general $H$. Bertini gives an integral general section of the reduced $W$, and its degree is $\deg W$.

The threefold $W$ is linearly normal. Restriction

$$
H^0(W,\mathcal O_W(1))\longrightarrow H^0(\Sigma,\mathcal O_\Sigma(1))
$$

is injective: a nonzero section of $\mathcal O_W(1)$ has an effective Cartier zero divisor of degree $\deg W<d$, so cannot vanish on the surface $\Sigma$ of degree $d$. The target has dimension $n+2$, already supplied by ambient linear forms. This proves linear normality, without asserting normality of $W$.

## Scroll theorem and its scope

Let $\gamma$ be the arithmetic genus of a general curve section of $W$. Such a curve is nondegenerate in $\mathbf P^{n-1}$ and has degree at most $n+1$. The classical Castelnuovo bound therefore gives

$$
0\le\gamma\le2.
\tag{12}
$$

The exact hypotheses of [Ciliberto–Mendes Lopes–Pardini, Proposition 2.4, pp. 1071–1072](https://intlpress.com/api/bgcloud-front/resource/pdf/volume/1806605257100652546-1806605257100652546-25b9e0bbe08d360f4ef7dcfc01914f83.pdf) are a nondegenerate irreducible linearly normal threefold $W\subset\mathbf P^{n+1}$ and the arithmetic sectional genus $\gamma$. Its conclusions are:

* For $\gamma=0$, $W$ is a rational normal scroll, or the cone in $\mathbf P^6$ over the Veronese surface in $\mathbf P^5$.
* For $\gamma=1$, if $W$ is not a scroll then $n\le9$.
* For $\gamma=2$, if $W$ is not a scroll then $n\le11$.

Their scroll convention means a variety swept out by a one-dimensional family of planes parametrized by a curve. Consequently $n\ge241$ forces $W$ to be a scroll by planes in every case of (12).

The canonical image dominates the ruling base: otherwise it would be contained in a single plane, contrary to nondegeneracy. Resolving the induced map from $S$ and taking its Stein factorization produces a connected fibration over a smooth curve $B$. Since irregularity is unchanged by blowup and $q(S)=0$, the injection $H^1(B,\mathcal O_B)\hookrightarrow H^1(\widetilde S,\mathcal O_{\widetilde S})$ gives $B\cong\mathbf P^1$. The original ruling base is also rational, being dominated by $B$.

No further inference about the normality or degree of the scroll is needed below. In particular, rationality of the ruling base and linear normality are not used as a substitute for a proof that its embedding is normal.

## Quartic bound without normality

For any nondegenerate integral threefold $W\subset\mathbf P^{p-1}$, let $\Gamma_W\subset\mathbf P^{p-4}$ be its general zero-dimensional linear section. It spans this projective space, so

$$
h_{\Gamma_W}(0)=1,\qquad
h_{\Gamma_W}(k)\ge p-3\quad(k\ge1).
$$

Here $h_V(k)$ denotes the dimension of the image of ambient degree-$k$ forms on $V$. The second inequality follows from $h_{\Gamma_W}(1)=p-3$ by multiplication by a linear form avoiding all its points. Successive hyperplane-section inequalities give

$$
\begin{aligned}
h_W(4)
&\ge\sum_{k=0}^4\binom{6-k}{2}h_{\Gamma_W}(k)\\
&\ge15+(10+6+3+1)(p-3)\\
&=20p-45.
\end{aligned}
\tag{13}
$$

At each step, a general linear form is a nonzerodivisor on the integral preceding coordinate ring; passage from the raw section ring to its saturated homogeneous coordinate ring gives a quotient. Thus the inequality has the indicated direction. Cohen–Macaulayness and projective normality are unnecessary. This is the elementary Hilbert-function method recalled in the same paper, §2.4, equation (2.4).

On the other hand, pullback of forms on $\Sigma$ injects into $H^0(S,4K_S)$, and nef-big vanishing and Riemann–Roch give

$$
h_\Sigma(4)\le P_4(S)=6v+\chi(\mathcal O_S)
=19p+6u+1.
\tag{14}
$$

Since $p>6u+46$ under (1), equations (13)–(14) give $h_W(4)>h_\Sigma(4)$. Therefore there is a quartic hypersurface containing $\Sigma$ but not $W$. Its restriction to a general ruling plane is nonzero. Every moving curve component cut out there by $\Sigma$ has degree at most four.

## Fibre genus and descent

Resolve the ruling map by a sequence of point blowups $\rho:\widetilde S\to S$, dominating $T$, and take its Stein factorization

$$
f:\widetilde S\longrightarrow B\cong\mathbf P^1.
$$

Let $G$ be a smooth connected general fibre. The canonical morphism maps $G$ birationally onto an integral plane curve of degree $e\le4$: a general fibre is not contained in the exceptional locus of the birational canonical morphism. Pull back $M$ to $\widetilde S$ and write

$$
K_{\widetilde S}=M_{\widetilde S}+F_{\widetilde S},
\qquad F_{\widetilde S}\ge0.
$$

Since $G$ is nef and $G^2=0$, adjunction and the plane genus bound give

$$
2g(G)-2=K_{\widetilde S}G
\ge M_{\widetilde S}G=e>0,
\qquad
g(G)\le\frac{(e-1)(e-2)}2.
\tag{15}
$$

For $e=1,2,3$ the two inequalities are incompatible. Hence

$$
e=4,\qquad g(G)=3,\qquad F_{\widetilde S}G=0.
\tag{16}
$$

There cannot be multiple distinct general connected fibres mapping into the same general ruling plane: each image would be a distinct integral quartic contained in the nonzero plane quartic. This also shows that the Stein base maps with degree one to the ruling base.

To descend to the minimal surface without assuming that the ruling was originally defined everywhere, let $D$ be the image of a general $G$ on $S$, and let $m_i\ge0$ be the multiplicities of its successive strict transforms at the blowup centres. The blowup formulas give

$$
D^2=\sum_i m_i^2,
\qquad
K_SD=4-\sum_i m_i\le4.
\tag{17}
$$

Nefness of $K_S$ gives $K_SD\ge0$. From (4), $v\ge d\ge3p-6>16$. The Hodge index theorem now yields

$$
vD^2\le(K_SD)^2\le16,
$$

so $D^2=0$ and every $m_i$ vanishes. The pencil has no base point on $S$ and its general fibre has genus three, proving (2).

The exceptional-horizontal issue can also be seen directly in (16): every exceptional prime divisor over the smooth minimal surface occurs in $F_{\widetilde S}$ with positive coefficient, because this fixed divisor includes the relative canonical divisor of $\rho$. Thus $F_{\widetilde S}G=0$ forces every such divisor to be vertical. Formula (17) supplies a separate numerical descent argument.

## Ambient extension

Suppose additionally that $\Sigma$ is a general hyperplane section of an integral linearly normal threefold image $Y_0\subset\mathbf P^{p}$, as in the complete Calabi–Yau linear-system setting. The same ideal sequence gives

$$
Q(Y_0)\cap H=Q(\Sigma).
$$

The component $W$ consequently extends to a four-dimensional irreducible component $U\subset Q(Y_0)$ containing $Y_0$, with $\deg U=\deg W$. Its linear normality follows by restriction to $Y_0$ and $\deg U<\deg Y_0$, exactly as above. This additional lift is not needed for the genus-three pencil proof.

For comparison, the next curve-theorem case $d=3p-4=3n+2$ has $\pi_4(d,n)=3n+1$ and satisfies Petrakiev Theorem 2.16(c). It gives a threefold hull component of degree at most $n+2$, and the same optional ambient lift. Its sectional genus is at most three. Proposition 2.4 above only covers sectional genus at most two; the later addendum supplies a separate scroll lift for this next degree.

## Calabi–Yau consequence

Apply this theorem to the high-Chern minimum-volume branch in [minimum-volume-castelnuovo-descent.md](minimum-volume-castelnuovo-descent.md). Put

$$
V=L^3\ge730,\qquad c=c_2(X)L\ge2V,\qquad
r=h^0(X,L),\qquad
j=\frac{c-2V}{4}=3r-V,\qquad p=r-1.
$$

The accepted moving-image bound in [canonical-image-base-defect-bound.md](canonical-image-base-defect-bound.md) already gives $d\ge3p-6$. Both borderline degrees in (2) are now impossible by the established absence of a free genus-three pencil. Thus, with $\beta=V-d$,

$$
\boxed{
d\ge3p-4,\qquad
0\le\beta\le7-j,\qquad
0\le j\le7,\qquad
c\le2V+28.
}
\tag{18}
$$

The earlier exact Hilbert-function estimate consequently improves to

$$
\boxed{\dim(R_4/B_4)\le90-9j+\beta\le97-10j.}
\tag{19}
$$

These conclusions do not use a normal embedding of either the canonical image or its scroll hull. They control the base defect; $V$ itself is still not bounded.

## The remaining canonical fixed curve

The new [nef-big conductor normality theorem](nef-big-conductor-normality.md) makes a general actual Cartier section $D\in|L|$ on the smooth $X$ normal Du Val. Its crepant resolution $S$ is already minimal, with

$$
K_S^2=V,\qquad K_S=\tau^*(L|_D),\qquad
q(S)=0,\qquad p_g(S)=r-1.
$$

Write $|K_S|=|N|+Z_{\mathrm{fix}}$, and let $m_i$ be the point-base multiplicities of $|N|$. Both $K_S$ and $N$ are nef and big. The previously established exact base budget is

$$
\beta=(K_S+N)Z_{\mathrm{fix}}+\sum_i m_i^2.
\tag{20}
$$

There is a useful stronger positivity statement for the full fixed part:

$$
\boxed{Z_{\mathrm{fix}}\ne0\Longrightarrow
NZ_{\mathrm{fix}}\in2\mathbf Z_{>0}.}
\tag{21}
$$

Indeed, adjunction parity gives $K_SZ_{\mathrm{fix}}+Z_{\mathrm{fix}}^2\in2\mathbf Z$. Since $Z_{\mathrm{fix}}=K_S-N$, this makes $NZ_{\mathrm{fix}}=K_SZ_{\mathrm{fix}}-Z_{\mathrm{fix}}^2$ even. If it were zero, Hodge index for the nef big $N$ would give $Z_{\mathrm{fix}}^2<0$, whereas $K_SZ_{\mathrm{fix}}=NZ_{\mathrm{fix}}+Z_{\mathrm{fix}}^2<0$ would contradict nefness of $K_S$. Thus (21) holds.

Combining (18), (20), and (21) yields

$$
\boxed{
K_SZ_{\mathrm{fix}}
\le\beta-2-\sum_i m_i^2
\le5-j-\sum_i m_i^2
\quad\text{if }Z_{\mathrm{fix}}\ne0.
}
\tag{22}
$$

Every ambient base curve is contained in the general $D$, and its strict transform on $S$ is a canonical fixed curve: the complete restriction of $H^0(X,L)$ is $H^0(D,K_D)$, and the Du Val resolution is crepant. If $C$ is the strict transform of a positive-$L$-degree ambient base curve, put $e=K_SC>0$. Its fixed-part multiplicity is at least one, so (22) gives $e\le5-j\le5$. Hodge index gives

$$
C^2\le\frac{e^2}{V}<1,
$$

hence $C^2\le0$. Adjunction then gives

$$
\boxed{
g(\widetilde C)\le p_a(C)
=1+\frac{C^2+e}{2}
\le1+\left\lfloor\frac e2\right\rfloor
\le3.
}
\tag{23}
$$

Here $\widetilde C$ is the normalization of the ambient base curve as well. The total degree of the distinct positive-degree base curves is at most $5-j$, with the stronger multiplicity-weighted bound supplied by $K_SZ_{\mathrm{fix}}$.

A $K_S$-null prime fixed curve is a smooth rational $(-2)$-curve, by Hodge index and adjunction. Its degree contributes nothing to (22). Long exceptional configurations can have a fundamental cycle of square $-2$, so the constant fixed-part cost does not bound their number. This remains a separate obstruction at small $j$.

## The last two Chern rows

For $j\ge6$, equation (18) gives $\beta\le1$. Equation (21) then forces $Z_{\mathrm{fix}}=0$. Since every ambient base curve would produce a canonical fixed component, there are no ambient base curves in these rows, including $L$-null base curves.

For $j=7$, $\beta=0$ and the original system $|L|$ is free by the established strict-volume criterion.

For $j=6$, either $|L|$ is free, or $\beta=1$. In the latter case the complete base locus is exactly one ordinary simple point. Here is the local argument, which also excludes an exceptional fixed curve hidden over that point.

The base locus is finite. If a general Du Val section $D$ were singular at one of its base points, every restricted canonical section would vanish along an exceptional curve of the Du Val resolution. That would give a nonzero canonical fixed part, already excluded. Thus $D$ is smooth at every base point; Bertini makes it smooth outside the complete base as well.

Equation (20) now gives exactly one proper canonical base point of multiplicity one, with no infinitely near base point. Its base ideal on the smooth surface is the maximal ideal: otherwise its first-order sections would span at most one tangent direction, leaving a base point on the first exceptional line. If $s$ defines this general $D$ at the point and $I$ is the ambient complete base ideal, restriction of the complete system gives

$$
I/(s)=\mathfrak m_{D},\qquad s\in I.
$$

Since $D$ is smooth there, this implies $I=\mathfrak m_X$. Hence

$$
\boxed{
j=7\Longrightarrow |L|\text{ free};
\qquad
j=6,\ |L|\text{ nonfree}
\Longrightarrow \operatorname{Bs}|L|=\{x\},\ I_x=\mathfrak m_x.
}
\tag{24}
$$

The remaining fixed curves of genus at most three need not move in a pencil. Their small genus alone therefore does not invoke the free-pencil obstruction.

## The next classification gate

The next possible moving degree is $d=3p-4$. The final paragraph of the ambient-extension argument gives a linearly normal threefold hull $W$ of degree at most $p$ and sectional genus at most three. If its sectional genus were at most two, Proposition 2.4 and the same quartic argument would again produce the excluded free genus-three pencil. Thus a surviving hull in this boundary case must satisfy

$$
\deg W=p,\qquad \gamma(W)=3,\qquad
\Delta(W,\mathcal O_W(1))=\deg W+3-h^0(W,\mathcal O_W(1))=3.
\tag{25}
$$

The optional ambient fourfold hull has the same degree and the same $\Delta$-genus. The following addendum closes this gate with a separate surface theorem and a line-incidence argument; it is not an extension inferred from Proposition 2.4 alone.

## Sectional-genus-three addendum

The remaining scroll lift follows from an additional primary surface theorem and an incidence argument. It applies to an integral nondegenerate threefold $W\subset\mathbf P^N$ whose general curve section has arithmetic genus at most three, provided $N$ is large as here.

Let $Y$ be a general hyperplane surface of $W$, take a smooth resolution $\sigma:\widetilde Y\to Y$, and put $A=\sigma^*\mathcal O_Y(1)$. The pulled-back ambient system is free and birational. A general member $C$ is smooth and irreducible and is the normalization of the corresponding curve section of $W$. Therefore

$$
A^2=\deg W>0,\qquad
g(C)\le3,\qquad
\dim|A|\ge N-1\ge241.
\tag{26}
$$

In particular, $A$ is nef and big. No smoothness or normality of $Y$ was assumed.

Use [Ciliberto–Russo, *Varieties with minimal secant degree and linear systems of maximal dimension on surfaces*, Theorem 7.3, publisher PDF p. 39](https://www.iris.unict.it/retrieve/dfe4d227-0ee7-bb0a-e053-d805fe0a78d9/Advances.pdf). For a smooth surface with an irreducible divisor $C$, their theorem gives

$$
\dim|C|\le3g(C)+5+\epsilon
\tag{27}
$$

unless the pair is an $h$-scroll with $h\le1$, where $\epsilon=1$ when $g(C)=1$ and is zero otherwise. Their definition in §1.12, PDF p. 16, means that there is a smooth rational curve $F$ with

$$
F^2=0,\qquad A\cdot F=h.
$$

The bound in (27) is at most fourteen, contradicting (26). Thus such an $F$ exists. Hodge index excludes $h=0$ because $A$ is nef and big and $F^2=0$. Hence $A\cdot F=1$.

These curves form an actual covering family. Their normal bundle is $\mathcal O_{\mathbf P^1}$, so their Hilbert scheme is smooth of dimension one locally and their nearby deformations sweep an open subset of the surface. Properness of the Hilbert family makes its evaluation image the whole surface. The original ambient subsystem restricts to a base-point-free subsystem of $H^0(\mathbf P^1,\mathcal O(1))$, necessarily the full two-dimensional space. Therefore these rational curves map isomorphically to actual projective lines on $Y$.

Now use the Fano scheme of lines on $W$. It has finitely many irreducible components. For a component of dimension $a$, the incidence of its lines with hyperplanes containing them has dimension

$$
a+(N-2).
$$

A general hyperplane surface is covered by a one-dimensional family of lines. Among the finitely many Fano components, at least one supplies such a covering family for a general hyperplane and itself covers $W$. Its incidence dominates the $N$-dimensional dual projective space with fibre dimension at least one, so $a\ge3$.

The classical Segre theorem, stated without a singularity assumption in [Mezzetti–Portelli, *On threefolds covered by lines*, Introduction, pp. 1–2](https://arxiv.org/pdf/math/0003213#page=2), says that a maximal covering component of the line family of a threefold has dimension at most four. Dimension four forces a linear $\mathbf P^3$; dimension three forces a quadric or a scroll by planes. Nondegeneracy in our ambient space of dimension at least 242 excludes the linear and quadric cases. Consequently

$$
\boxed{W\text{ is a scroll by planes}.}
\tag{28}
$$

This uses the Segre statement in the introduction, not the separate two-dimensional-family theorem of that paper that assumes a generically reduced Fano scheme.

For $d=3p-4$, Petrakiev Theorem 2.16(c) already supplied precisely such a hull, with sectional genus at most three. Equation (28) now applies. The coordinate quartic estimate (13)–(14), plane-fibre argument (15)–(16), and descent (17) consequently give a free genus-three pencil. Thus the third degree is also excluded in the nonfibred Calabi–Yau branch:

$$
\boxed{d=3p-4\Longrightarrow
S\text{ has a free genus-three pencil}.}
\tag{29}
$$

## The strict endpoint and updated defect

The same primary theorem has one additional useful endpoint. At

$$
d=3p-3=3n+3
$$

Petrakiev's degree interval in Theorem 2.16(c) still applies. Formula (8), with $\alpha=4$, gives

$$
\lambda_4=2,\qquad \epsilon_4=n-4,\qquad
\mu_4=1,\qquad \pi_4(d,n)=3n+4=d+1.
\tag{30}
$$

If the canonical fixed intersection $MF$ on the free resolution is positive, equation (5) gives the strict genus inequality required by that theorem. It produces the same degree-at-most-$n+2$ hull, so the new scroll lift again yields a free genus-three pencil.

In the Calabi–Yau setting this positivity holds whenever $|L|$ is nonfree. On a smooth threefold base resolution the canonical fixed part of a general moving section is the restriction of the effective relative canonical divisor, and $MF=M_{\mathrm{threefold}}^2K_{\mathrm{resolution}}>0$ by the extracted-divisor theorem recorded in [canonical-image-base-defect-bound.md](canonical-image-base-defect-bound.md#discrepancy-degree-on-the-first-image). Hence $d=3p-3$ is unavailable to a nonfree system.

Combining (29), (30), and the first two exclusions gives the strengthened final bounds

$$
\boxed{
\beta\le6-j,\qquad j\le6,\qquad
c\le2V+24,\qquad
\dim(R_4/B_4)\le96-10j.
}
\tag{31}
$$

For a nonfree system there is the further improvement

$$
\boxed{
|L|\text{ nonfree}\Longrightarrow
d\ge3p-2,\quad
1\le\beta\le5-j,\quad j\le4,\quad
\dim(R_4/B_4)\le95-10j.
}
\tag{32}
$$

Thus the $j=5$ and $j=6$ rows are free. In a nonfree row, equations (20)–(21) now give $K_SZ_{\mathrm{fix}}\le3-j-\sum_i m_i^2$ whenever the fixed part is nonzero. In particular, the total positive-degree ambient base-curve degree is at most $3-j$, and the normalization genus of each such curve is at most two.

For $j=4$, a nonfree system has $\beta=1$. The argument of the last-two-Chern-row section then gives no ambient base curve and exactly one ordinary simple base point. For $j\ge4$ there are no ambient base curves at all; the higher rows are free. Null fixed configurations can remain only in the smaller rows, and their rank is still not controlled.

The next unfixed degree is now $d=3p-2$ in the nonfree branch. It lies outside the degree interval used in Petrakiev Theorem 2.16(c). No extension of that theorem, disappearance of the remaining base defect, or absolute bound on $V$ is asserted here.

## Surviving discrepancy budget

The same primary $\alpha=3$ theorem yields a useful necessary inequality throughout the remaining degree range, without any conjectural extension. Put

$$
d=3p-7+s=3n-1+s,\qquad
s=10-j-\beta,\qquad t=MF.
$$

Let $\eta=p_a(\Delta)-g(C)\ge0$ be the normalization genus defect of the general canonical image curve. Then

$$
p_a(\Delta)=3n+s+\frac t2+\eta.
$$

The interval $2n+5\le d\le4n+6$ of Petrakiev Theorem 2.16(b) contains every $0\le s\le10$ here. If $p_a(\Delta)>\pi_3(d,n)$, that theorem gives a degree-at-most-$n+1$ hull, and the already proved scroll, quartic, and descent argument gives the forbidden free genus-three pencil. Thus every surviving Calabi–Yau branch satisfies $p_a(\Delta)\le\pi_3(d,n)$.

For clarity, the quotient in formula (8) changes at $s=8$. Direct calculation gives

$$
\pi_3(d,n)=
\begin{cases}
3n-4+2s+\max\{0,\lfloor(s-1)/2\rfloor\},&0\le s\le7,\\
3n+3s-9,&8\le s\le10.
\end{cases}
$$

Consequently

$$
\boxed{
\frac t2+\eta\le
\begin{cases}
s-4+\max\{0,\lfloor(s-1)/2\rfloor\},&0\le s\le7,\\
2s-9,&8\le s\le10.
\end{cases}
}
\tag{33}
$$

In the nonfree branch, (32) and $\beta\ge1$ give $5\le s\le9$. The explicit bounds are

| $s$ | Maximum $t/2+\eta$ | Maximum $t$ |
| --- | --- | --- |
| $5$ | $3$ | $6$ |
| $6$ | $4$ | $8$ |
| $7$ | $6$ | $12$ |
| $8$ | $7$ | $14$ |
| $9$ | $9$ | $18$ |

The formal $s=10$ value is $t/2+\eta\le11$; that row is free because $s=10$ forces $j=\beta=0$. At the other free endpoint $s=4$, the $\alpha=4$ calculation (30) is stronger: it forces $\eta=0$ as well as $t=0$. These are constraints on actual canonical fixed intersections and actual curve-normalization defects. They do not force the remaining positive base defect to vanish.

## Subsequent moving-curve closure

The exact canonical base budget in this note supplies the [canonical moving-volume theorem](canonical-moving-volume-bound.md): all actual high-Chern minimum selectors satisfy $H^3\le91809$, including nonfree systems with base curves. The companion near-high-Chern argument gives $H^3\le254016$ for $c_2(X)H\ge2H^3-8$. The former remaining canonical base configurations no longer obstruct boundedness in those source ranges; freeness of the original system is not asserted.
