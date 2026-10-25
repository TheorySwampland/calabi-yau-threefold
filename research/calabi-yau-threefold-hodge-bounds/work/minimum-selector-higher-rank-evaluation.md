# Higher-rank evaluation for a minimum selector

Date: 2026-10-25. Status: new stability theorem for the actual elementary-transform kernel in every rank, pending separate mathematical review. Plücker minors control the determinant of every saturated subsheaf, including its possible fixed divisor on the section. The discriminant inequality gives a higher-dimensional linear-series degree bound and a conditional paired-series constraint on the canonical fixed degree.

## Result

Let $X$ be a smooth strict projective Calabi–Yau threefold with no fibred smooth flop model, and let $H$ be an integral nef-big representative of the minimum positive integral movable volume. Put

$$
V=H^3.
\tag{1}
$$

Let $S\in|H|$ be integral. Choose $n\ge2$ linearly independent rational functions $r_1,\ldots,r_n\in\mathbf C(S)$, and form

$$
\mathcal Q=\sum_{i=1}^n\mathcal O_Sr_i,
\qquad
0\longrightarrow\mathcal E\longrightarrow\mathcal O_X^n
\longrightarrow i_*\mathcal Q\longrightarrow0.
\tag{2}
$$

The sheaf $\mathcal E$ is reflexive of rank $n$, with $c_1(\mathcal E)=-H$. For every proper nonzero saturated subsheaf $\mathcal A\subset\mathcal E$ of rank $p$,

$$
\boxed{-c_1(\mathcal A)H^2\ge V.}
\tag{3}
$$

Consequently $\mathcal E$ is slope-stable for $H^2$, and

$$
\boxed{2n\,c_2(\mathcal E)H\ge(n-1)V.}
\tag{4}
$$

The stability statement itself requires only an integral section. Normality enters when its Chern degree is identified with the degree of a linear series on a resolution.

Suppose $S$ is normal, let $\rho:T\to S$ be a smooth resolution, and put $P=\rho^*(H|_S)$. For any line bundle $L$ on $T$ with at least $n$ independent global sections,

$$
\boxed{PL\ge\frac{n-1}{2n}V.}
\tag{5}
$$

More precisely, the same inequality holds for the carried degree of the moving part of the chosen $n$-dimensional series, after resolving its base ideal. It does not require the original series to be free, complete, or birational. For $n=2$, it recovers the [minimum-selector pencil inequality](minimum-selector-linear-pencil-transfer.md#the-ambient-pencil-kernel).

An equivalent section-count form, whenever $h^0(T,L)>0$ and $f=PL<V/2$, is

$$
\boxed{h^0(T,L)\le\left\lfloor\frac{V}{V-2f}\right\rfloor.}
\tag{5a}
$$

For a single section this follows from $f\ge0$; otherwise apply (5) with $n=h^0(T,L)$.

For two line bundles $L_1,L_2$ on $T$ with $h^0(L_1)\ge n\ge2$ and $h^0(L_2)\ge m\ge2$, suppose

$$
P(L_1+L_2)\le V-a.
$$

Then

$$
\boxed{a\le\frac V{2n}+\frac V{2m}.}
\tag{6}
$$

For the canonical moving divisor $M$ on a resolution of a Du Val section, one has $PM=V-K_{S_0}Z$, where $Z$ is the fixed canonical part on the minimal resolution $S_0$. Thus any actual pair of surface series with $L_1+L_2\le M$ gives (6) with $a=K_{S_0}Z$. This consequence requires those series on the surface; curve sections or formal dimensions alone do not supply them.

## The minimum-volume input

The accepted [mixed-intersection inequality for the actual minimum](minimum-volume-birationality.md#a-mixed-intersection-bound-from-the-actual-minimum) is

$$
H^2B\ge V^{2/3}\operatorname{vol}(B)^{1/3}\ge V
\tag{7}
$$

for every nonzero integral movable divisor $B$. Accepted movable realization and semiampleness make $B$ big in the nonfibred branch, and the minimum property gives its final volume bound. The comparison applies even if $B$ is not nef on the selected model; its proof uses the supporting tangent of $\operatorname{vol}^{1/3}$ at $H$.

We use (7) without replacing an actual divisor by a formal numerical class. Every divisor to which it is applied below has two independent global sections and no fixed prime divisor.

## The determinant and its possible fixed divisor

The fractional sheaf $\mathcal Q$ in (2) is coherent and torsion free of rank one on the integral surface. The same depth argument as in [the reflexive evaluation construction](reflexive-normalization-pencil-criterion.md#the-reflexive-elementary-transform) makes $\mathcal E$ reflexive. The argument is independent of the rank of the free sheaf. Its determinant is $\mathcal O_X(-S)$ because the quotient has generic length one along $S$.

Let $\mathcal A\subset\mathcal E$ be saturated of rank $1\le p<n$, and write

$$
\det\mathcal A:=(\mathop{\bigwedge}\nolimits^p\mathcal A)^{**}
\simeq\mathcal O_X(-B).
\tag{8}
$$

On the open set where the sheaves are locally free, the inclusion into $\mathcal O_X^n$ induces

$$
\det\mathcal A\longrightarrow
\mathop{\bigwedge}\nolimits^p\mathcal O_X^n.
\tag{9}
$$

Its complement has codimension at least two. Normality of the smooth $X$ extends each coordinate of (9) across that complement. Thus the Plücker minors are genuine global sections

$$
s_I\in H^0(X,\mathcal O_X(B)),
\qquad |I|=p,
\tag{10}
$$

not all zero.

At the generic point of any prime divisor different from $S$, the evaluation kernel is $\mathcal O_X^n$. Saturation makes $\mathcal A$ a direct summand over that discrete valuation ring, so at least one minor is a unit. Therefore the common fixed divisor of the sections (10) is supported on $S$.

The order on $S$ is at most one. Indeed, at its generic point let $R$ be the ambient discrete valuation ring with parameter $t$. After choosing bases,

$$
\mathcal E_R=R^{n-1}\oplus tR\subset R^n.
\tag{11}
$$

Since $\mathcal E_R/\mathcal A_R$ is torsion free, $\mathcal A_R$ is a direct summand of $\mathcal E_R$. Its exterior vector has a unit coordinate in an exterior basis of $\mathcal E_R$. Passing to the ambient exterior basis multiplies each coordinate by either $1$ or $t$. Consequently the minimum valuation of the Plücker coordinates is zero or one.

Thus their common fixed divisor is exactly

$$
mS,\qquad m\in\{0,1\}.
\tag{12}
$$

If $m=1$, dividing any nonzero minor by the section of $S$ shows that $B-H$ is effective. Nefness gives

$$
H^2B\ge H^3=V.
\tag{13}
$$

This case is controlled by effectivity and does not require the residual minors to define a movable system.

## The constant Plücker map is impossible

Assume $m=0$. The minors have no common prime divisor. If at least two are linearly independent, they make $B$ a nonzero integral movable divisor and (7) gives $H^2B\ge V$.

It remains to exclude the possibility that they span a single line. In that case a generator has no zero divisor. A nonzero section of a line bundle on the smooth integral $X$ cannot vanish only in codimension at least two, so it trivializes $\mathcal O_X(B)$. The minors are then constants, defining a fixed Plücker point and hence a fixed $p$-dimensional vector space

$$
W_0\subset\mathbf C^n.
\tag{14}
$$

Over the function field of $X$, the image of $\mathcal A$ is $W_0\otimes\mathbf C(X)$. At the generic point of $S$, a unit minor makes $\mathcal A_R$ saturated in $R^n$. A saturated submodule is the intersection of its generic vector space with $R^n$. Since $W_0$ is constant,

$$
\mathcal A_R=W_0\otimes R.
\tag{15}
$$

The inclusion into the evaluation kernel now says that every $(c_1,\ldots,c_n)\in W_0$ satisfies

$$
\sum_{i=1}^n c_i r_i=0
\quad\text{in }\mathbf C(S).
\tag{16}
$$

This contradicts the assumed linear independence and $p>0$. The constant case is therefore absent. Together with (13), this proves (3) for every proper saturated subsheaf, not only for a hypothetical destabilizer.

## Stability and the Chern degree

Equation (3) gives

$$
\mu_{H^2}(\mathcal A)
=\frac{c_1(\mathcal A)H^2}{p}
\le-\frac Vp
<-\frac Vn
=\mu_{H^2}(\mathcal E).
\tag{17}
$$

This proves slope stability. Applying [Langer, *On boundedness of semistable sheaves*, Theorem 3.13](https://ems.press/content/serial-article-files/26645#page=11), to the nef pair $(H,H)$ gives

$$
\bigl(2n c_2(\mathcal E)-(n-1)c_1(\mathcal E)^2\bigr)H\ge0,
\tag{18}
$$

which is (4).

One can also pass through ample polarizations without an openness assertion at the nef boundary. Fix an ample divisor $A$ and put $H_\varepsilon=H+\varepsilon A$. The minors make every $B$ effective, so $H_\varepsilon^2B\ge H^2B\ge V$. Choose $\varepsilon>0$ so small that $H_\varepsilon^2H<nV/(n-1)$. Then (17) remains strict for every proper saturated subsheaf simultaneously, with $H_\varepsilon^2$ in place of $H^2$. The ample discriminant inequality and the limit $\varepsilon\to0$ give (18) as well.

For a general nonzero $b\in\langle r_1,\ldots,r_n\rangle$, set $\mathcal T=\mathcal Q/b\mathcal O_S$. The exact divisor sequence and (2) give in $K$-theory

$$
[\mathcal E]=(n-1)[\mathcal O_X]+[\mathcal O_X(-H)]-[i_*\mathcal T].
\tag{19}
$$

Therefore

$$
c_1(\mathcal E)=-H,\qquad
c_2(\mathcal E)=[i_*\mathcal T]_1.
\tag{20}
$$

Zero-dimensional terms of $\mathcal T$ do not affect this formula.

Now assume $S$ normal and start with independent sections of $L$ on $T$. Divide by one of them to obtain the functions in (2). Resolve the chosen series and remove its fixed divisor. At each codimension-one point of the normal $S$, the fractional sheaf $\mathcal Q$ is invertible, and the cycle of $\mathcal Q/b\mathcal O_S$ is the image of a general moving member. Additional exceptional curves over points have zero degree against the pullback of $H|_S$. Consequently

$$
c_2(\mathcal E)H=f_{\mathrm{mov}}\le PL.
\tag{21}
$$

Combining (4) and (21) proves (5). If $S$ is nonnormal, the same inclusion into its normalized fractional evaluation sheaf gives only

$$
c_2(\mathcal E)H\le f_{\mathrm{mov}}+\delta_H,
\qquad
\delta_H=H[\nu_*\mathcal O_{S^\nu}/\mathcal O_S]_1.
\tag{22}
$$

Thus the geometric conclusion in that case is

$$
\boxed{2n(f_{\mathrm{mov}}+\delta_H)\ge(n-1)V.}
\tag{23}
$$

No conductor term is discarded in passing from the stable kernel to a geometric series.

## A paired-series consequence

Apply (5) separately to $L_1$ and $L_2$. It gives

$$
P(L_1+L_2)
\ge\left(1-\frac1{2n}-\frac1{2m}\right)V.
\tag{24}
$$

The assumed upper bound $P(L_1+L_2)\le V-a$ proves (6).

If $n\ge\lambda V$ and $m\ge\mu V$ for fixed positive $\lambda,\mu$, then

$$
\boxed{a\le\frac1{2\lambda}+\frac1{2\mu}.}
\tag{25}
$$

For a decomposition below the actual canonical moving divisor, this bounds $K_{S_0}Z$ independently of $V$. The [all-Chern normal-section theorem](all-chern-canonical-section-normality.md) now supplies the normal Du Val section for the actual minimum selector, so normality is available in that application.

This does not automatically bound the full moving-volume loss. Its exact canonical expression also includes the other fixed-part intersection and the squares of the point-base multiplicities. Nor has an arbitrary residual series on the moving curve been lifted to a surface line bundle with the same section count. Producing the two actual surface series in the difficult Petri range remains an additional geometric step.
