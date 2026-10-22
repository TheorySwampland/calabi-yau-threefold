# Canonical image and the base defect

Date: 2026-10-23. Status: new bounds for the actual first-image degree, its degree-four section defect, and the base geometry. The curve Castelnuovo bound is applied to the free moving canonical system; its square is not replaced by the minimal canonical volume. The accepted stable-section and near-Castelnuovo deductions are used without a new audit.

## Result

Work in the high-Chern range of [minimum-volume-castelnuovo-descent.md](minimum-volume-castelnuovo-descent.md). Thus $X$ is a smooth strict projective Calabi–Yau threefold with no fibred smooth flop model, $L$ is integral nef and big, $|L|$ has no fixed divisor and is birational, and

$$
V=L^3\ge730,\qquad c=c_2(X)L\ge2V,\qquad
r=h^0(X,L),\qquad j=\frac{c-2V}{4}=3r-V.
$$

The minimum-volume selector supplies the complete-system hypotheses. Let $Y_0\subset\mathbf P^{r-1}$ be the first image, $Y$ its normalization, and $H_Y$ its ample Cartier hyperplane bundle. Put

$$
d=\deg Y_0=H_Y^3,\qquad \beta=V-d.
\tag{1}
$$

For a general stable ample-model section, let $\Sigma$ be the smooth minimal surface already constructed, and put $p=p_g(\Sigma)=r-1$, $v=K_\Sigma^2$, and $\delta=V-v$. The new moving-volume bound is

$$
\boxed{\delta\le\beta\le9-j.}
\tag{2}
$$

In particular, the actual first-image degree is at least $V-9$, and $\beta=0$ precisely when $|L|$ is free.

Let $A=\mathbf C[H^0(X,L)]$, let $B$ be its integral closure in the common graded fraction field, and let $R=\bigoplus_{n\ge0}H^0(X,nL)$. Then

$$
\boxed{
0\le\dim(R_4/B_4)\le90-9j+\beta\le99-10j.
}
\tag{3}
$$

The left side is zero precisely when $|L|$ is free. These are absolute bounds for both the cubic asymptotic defect and the fourth-degree vector-space defect.

There are also geometric bounds. On $X$, the sum of the $L$-degrees of the distinct positive-degree base curves, plus the number of isolated points in the set-theoretic base locus, is at most $\beta$. On the Cartier ample model all base curves have positive degree, so the corresponding statement counts every base curve. Neither assertion bounds the number of $L$-null curves upstairs, embedded-point structure, or the scheme length of the base ideal.

For the canonical system of $\Sigma$, write $|K_\Sigma|=|N|+Z_{\mathrm{fix}}$ and resolve the base points of its moving part, with successive positive multiplicities $m_i$. Then

$$
\boxed{
(K_\Sigma+N)Z_{\mathrm{fix}}+\sum_i m_i^2
=v-d=\beta-\delta\le9-j-\delta.
}
\tag{4}
$$

Every nonzero fixed part contributes at least two to the first term. In the surviving conductor-degree-two row this becomes particularly rigid:

$$
\boxed{
\beta=9,\quad d=V-9=v-1,\quad
Z_{\mathrm{fix}}=0,\quad
|K_\Sigma|\text{ has exactly one simple base point}.
}
\tag{5}
$$

No absolute upper bound for $V$ follows from these defects.

## Castelnuovo for the moving image

We first prove the relevant general surface statement. Let $T$ be a smooth surface of general type with birational complete canonical map and $p_g(T)=p\ge4$. Resolve the canonical base ideal by point blowups, and on the resulting smooth $W$ write

$$
K_W=M+F,
\qquad |M|\text{ free and birational},\qquad F\ge0.
\tag{6}
$$

Here $M$ is the free moving part of the complete canonical system on $W$; the discrepancy divisors created by the blowups are included in $F$. A smooth general $C\in|M|$ maps birationally to a nondegenerate hyperplane curve in $\mathbf P^n$, where $n=p-2$. Its degree is $d=M^2$, and adjunction gives

$$
g(C)=d+1+\frac{MF}{2}.
\tag{7}
$$

The precise primary input is the classical curve bound in [Harris, *A bound on the geometric genus of projective varieties*, §1, printed pp. 40–41](https://www.numdam.org/item/ASNSP_1981_4_8_1_35_0.pdf#page=7). If

$$
d-1=m(n-1)+\epsilon,\qquad0\le\epsilon\le n-2,
$$

then

$$
g(C)\le\pi(d,n):=\binom m2(n-1)+m\epsilon.
\tag{8}
$$

For $d\le3n-2$, the right side is at most $d$, contradicting (7). Thus the bound concerns the degree of the birational canonical image itself:

$$
\boxed{\deg\operatorname{im}\phi_K=M^2\ge3p-7.}
\tag{9}
$$

For $d=3p-7+s$ with $0\le s\le10$ and $p\ge243$, substitution into (8) gives $\pi(d,n)=d+1+2s$. Therefore

$$
\boxed{MF\le4s.}
\tag{10}
$$

This is a bound on the free moving part's intersection with the entire canonical fixed part on the resolution.

At $s=0$, equality forces $MF=0$. Let $h:W\to Y_K$ be the morphism to the normalization of the canonical image, with $M=h^*H_K$ and $H_K$ ample Cartier and free. Every component of $F$ is $h$-exceptional, because $H_K$ is ample. Pushing (6) forward gives $K_{Y_K}\sim H_K$, and the same equality exhibits nonnegative discrepancies:

$$
K_W=h^*K_{Y_K}+F.
$$

Thus $Y_K$ is canonical with free ample canonical bundle. The minimal smooth surface has free canonical system and canonical volume $v=d$. This conclusion uses the fixed-part geometry, not just the inequality $d\le v$.

## Identification with the threefold degree

Take a smooth resolution $\pi:W\to X$ of the complete base ideal and write

$$
P=\pi^*L=M+F_X,
\qquad |M|\text{ free},\qquad F_X\ge0.
\tag{11}
$$

The first complete map is birational, so $M^3=d$. A general $S\in|M|$ is smooth and birational to the general stable section of the Cartier ample model. Hence $p_g(S)=r-1$ by the accepted lifting theorem.

The ambient canonical divisor induced by the volume form on $X$ is effective and exceptional:

$$
K_W=\sum_E a_EE,\qquad a_E\in\mathbf Z_{>0}.
$$

Since $H^1(W,\mathcal O_W)=0$, the restriction sequence gives $h^0(S,M|_S)=r-1$. Multiplication by the section of $K_W|_S$ injects this space into $H^0(S,K_S)$, and the dimensions are equal. Consequently the complete canonical system on $S$ has free moving part $M|_S$ and fixed part $K_W|_S$. Its birational image is a general hyperplane section of $Y_0$, of degree

$$
(M|_S)^2=M^3=d.
\tag{12}
$$

Apply (9) with $p=r-1$. Since $3r=V+j$,

$$
d\ge3r-10=V+j-10,\qquad
\beta\le10-j.
\tag{13}
$$

Equality $d=3p-7$ would, by the last paragraph of the preceding section, give $v=d=3p-7$. The accepted nonfibred surface theorem instead gives $v\ge3p-5$. Equality is impossible, improving (13) to $\beta\le9-j$.

Finally $d\le v$: the free moving canonical divisor is bounded above by the canonical divisor on a resolution, and volume is monotone. Thus $\delta\le\beta$, proving (2). The equivalence $\beta=0\Longleftrightarrow |L|$ free is the strict nef-volume argument in [degree-one-normalization-base-obstruction.md](degree-one-normalization-base-obstruction.md#an-extracted-divisor-carries-positive-canonical-order).

## A fourth-degree Hilbert-function bound

Set $n=r-3\ge241$. Take two general hyperplane sections of the integral nondegenerate threefold $Y_0$ to obtain an integral nondegenerate curve in $\mathbf P^n$, then take a general hyperplane section $\Gamma\subset\mathbf P^{n-1}$ of that curve.

The points are in linear general position. The exact primary statement is in [Harris, §1, printed pp. 38–39](https://www.numdam.org/item/ASNSP_1981_4_8_1_35_0.pdf#page=4); the point-interpolation lemma on printed p. 36 gives

$$
h_\Gamma(k)\ge\min\{d,k(n-1)+1\}.
\tag{14}
$$

Here $d\ge3n$ by (2), while $d\le V=3n+9-j<4n-3$. Thus for degrees zero through four the lower bounds are

$$
h_\Gamma(0),\ldots,h_\Gamma(4)
\ \ge\ (1,n,2n-1,3n-2,d).
\tag{15}
$$

For each integral hyperplane section a general linear form is a nonzerodivisor in its homogeneous coordinate ring. Passing from the raw linear quotient to the saturated coordinate ring only decreases the Hilbert function. Accordingly, each first difference of the preceding coordinate Hilbert function is at least that of its saturated hyperplane section. Three successive summations give

$$
\begin{aligned}
\dim A_4
&\ge \sum_{k=0}^4\binom{6-k}{2}h_\Gamma(k)\\
&\ge15+10n+6(2n-1)+3(3n-2)+d\\
&=31n+3+d.
\end{aligned}
\tag{16}
$$

No Cohen–Macaulay or projective-normality hypothesis was used.

Since $A_4\subseteq B_4\subseteq R_4$, nef-big vanishing and Riemann–Roch give

$$
\begin{aligned}
\dim(R_4/B_4)
&\le (10V+4r)-(31n+3+d)\\
&=90-9j+\beta\\
&\le99-10j.
\end{aligned}
\tag{17}
$$

This proves (3). The degree-four freeness criterion in the base-obstruction note makes the defect positive in every nonfree case. Its cubic asymptotic coefficient is also absolutely bounded:

$$
\lim_{k\to\infty}\frac6{k^3}
\bigl(\dim R_k-\dim B_k\bigr)=\beta\le9-j.
\tag{18}
$$

The finite fourth-degree bound is stronger than merely controlling this leading coefficient.

## Base degree on the normalized blowup

Use the normalization $b:\widehat X\to X$ of the blowup of the complete base ideal. There the ideal is invertible, say $\mathcal O_{\widehat X}(-F_X)$, and

$$
P=b^*L,\qquad M=P-F_X
$$

are Cartier. The divisor $M$ is globally generated and relatively ample over $X$. The divisor $F_X$ is effective and exceptional, since $|L|$ has no fixed divisor. Intersection of Cartier divisors on this normal projective threefold gives

$$
\begin{aligned}
\beta
&=P^3-M^3\\
&=P^2F_X+PMF_X+M^2F_X\\
&=PMF_X+M^2F_X.
\end{aligned}
\tag{19}
$$

The first term vanishes by projection formula because $b_*F_X=0$. Both remaining terms are nonnegative: intersect the effective $F_X$ with the nef Cartier divisors $P,M$.

The effective curve cycle $b_*(MF_X)$ has a positive integral coefficient on every curve in the set-theoretic base locus. Indeed, for every such curve $C$, the normalized blowup has an exceptional prime over its generic point. If $b_E$ is its positive base order, its contribution to the coefficient of $C$ is $b_E$ times the positive integral $M$-degree on the generic fibre of $E\to C$. Positivity follows from relative ampleness of $M$.

An isolated base point has an exceptional surface over it on this normalized blowup. The restriction of $M$ to that surface is ample, so its positive integral square contributes at least one to $M^2F_X$. Distinct isolated base points give distinct contributions. Thus

$$
\boxed{
\sum_{\substack{C\text{ a distinct base curve}\\L\cdot C>0}}L\cdot C
+\#\{\text{isolated base points}\}
\le\beta.
}
\tag{20}
$$

The same proof on the Cartier ample model $Z$ uses $H$ in place of $L$, and counts all its base curves. This argument concerns the actual normalized blowup and its Rees divisors. It does not count every exceptional prime on a further resolution. It gives no count for $L$-null base curves on $X$, and no length bound for embedded points or infinitesimal thickening.

## Discrepancy degree on the first image

Return to the smooth base resolution (11) and its smooth general $S\in|M|$. Its complete canonical fixed part is $K_W|_S$, as proved above. Write

$$
s=d-(3p-7)=10-j-\beta.
$$

Then (10) gives the weighted discrepancy-image bound

$$
\boxed{
t:=M^2K_W=\sum_E a_E M^2E
\le4s=4(10-j-\beta).
}
\tag{21}
$$

The integer $t$ is even by adjunction on a general canonical curve. A prime with $M^2E>0$ maps to a surface in the normalized first image; its contribution is the positive discrepancy times that surface's hyperplane degree.

If $|L|$ is free, then $t=0$. Otherwise $\beta\ge1$, and the extracted-divisor result in the base-obstruction note gives $t>0$. Hence

$$
|L|\text{ nonfree}\Longrightarrow
2\le t\le36-4j.
\tag{22}
$$

This bounds the total weighted degree of the exceptional divisors that survive as surfaces on the first image. Exceptional divisors whose images have smaller dimension have zero contribution.

The lc base-valuation bound additionally says $b_E\le a_E+1\le2a_E$. Multiplying by the nonnegative $M^2E$ and summing yields

$$
M^2F_X\le2t\le8s.
\tag{23}
$$

It does not give a bound on all base valuations themselves.

## The minimal canonical fixed part and base point

On the smooth minimal $\Sigma$, write $|K_\Sigma|=|N|+Z_{\mathrm{fix}}$. Both $K_\Sigma$ and the movable divisor $N$ are nef and big. Resolve the point base locus of $|N|$, with positive multiplicities $m_i$ at its proper or infinitely near base points. The moving square is

$$
d=N^2-\sum_i m_i^2.
$$

It follows that

$$
v-d=(K_\Sigma+N)Z_{\mathrm{fix}}+\sum_i m_i^2,
\tag{24}
$$

which proves (4).

If $Z_{\mathrm{fix}}\ne0$, its contribution is at least two. A zero contribution would give $K_\Sigma Z_{\mathrm{fix}}=NZ_{\mathrm{fix}}=Z_{\mathrm{fix}}^2=0$, contradicting negative definiteness orthogonal to a nef big class and effectivity. If the contribution were one, the nonnegative integral pair $(K_\Sigma Z_{\mathrm{fix}},NZ_{\mathrm{fix}})$ would be either $(1,0)$ or $(0,1)$. The first gives $Z_{\mathrm{fix}}^2=1$, contradicting Hodge index for the big nef $N$. The second gives $Z_{\mathrm{fix}}^2=-1$, contradicting adjunction parity for $K_\Sigma Z_{\mathrm{fix}}+Z_{\mathrm{fix}}^2$. This proves the claim.

For conductor degree two, the accepted refinement has $j=0$, $\delta=8$, and a nonfree canonical system on $\Sigma$. Its moving degree is strictly smaller than $v$: either the fixed-part contribution in (24) is positive or there is a point base locus. Combining with (2) gives

$$
8<\beta\le9,\qquad v-d=\beta-\delta=1.
$$

Formula (24) now forces $Z_{\mathrm{fix}}=0$ and exactly one multiplicity $m_i=1$. It must be a proper base point, since an infinitely near point would require an earlier proper base point as well. One blowup resolves the system, and there are no further infinitely near base points. This proves (5).

The canonical curve through this simple base point is smooth there. Its genus is $v+1=d+2$, so the discrepancy degree in (21) is exactly

$$
t=2
\tag{25}
$$

in the conductor-degree-two row. Equivalently, on the blowup of the unique point the canonical fixed part is twice the exceptional curve; additional resolution curves have zero moving degree.

## Remaining issue

The base defect is now uniformly small even when the polarization volume is large. What remains unbounded by this argument is the ambient volume itself, the number of null base curves on a smooth crepant model, and the infinitesimal structure invisible to the normalized blowup degree. A bounded fourth-degree quotient and bounded positive base degree do not by themselves make that quotient vanish or produce a smaller integral movable class.

## Further geometric refinement

The [primary scroll exclusion](primary-canonical-image-scroll-exclusion.md) excludes additional low moving-image degrees without assuming a free canonical system, sharpening the image and fourth-degree defects. The [nef-big normality theorem](nef-big-conductor-normality.md) makes the actual and ample-model general sections Du Val at arbitrary Picard rank, so $\delta=0$ and the conductor-degree-two row above is no longer a surviving case. The [isolated-point cubic budget](isolated-base-point-cubic-budget.md) charges $a^3$ for an isolated point of base order $a$, and its fourth jets give a precise multipoint curve obstruction.
