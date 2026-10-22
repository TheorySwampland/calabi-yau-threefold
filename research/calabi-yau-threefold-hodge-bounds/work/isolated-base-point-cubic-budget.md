# Cubic cost of an isolated base point

Date: 2026-10-23. Status: new deduction from nef intersection theory and the bounded fourth-degree defect, pending separate mathematical review. The cost counts the actual order of every isolated base point. It does not count embedded points on a base curve or control the latter's infinitesimal structure.

The [scheme-length follow-up](isolated-base-scheme-length-bound.md) sharpens the isolated-point count to total Hilbert–Samuel multiplicity and scheme length at most four in the same high-Chern selector branch. It also classifies the unique possible non-complete-intersection isolated base. The general order and discrepancy budgets below remain valid.

## General point budget

Let $L$ be a nef and big line bundle on a smooth projective threefold $X$. Suppose its complete system has no fixed prime divisor and is birational. Let $d$ be its first-image degree, and put

$$
V=L^3,\qquad \beta=V-d.
$$

Let $x_1,\ldots,x_N$ be the isolated points in the support of the complete base ideal $I$, with

$$
a_i=\operatorname{ord}_{x_i}I\ge1.
$$

Then

$$
\boxed{\sum_{i=1}^N a_i^3\le\beta.}
\tag{1}
$$

There is a useful equality statement. Blow up these distinct points once, with exceptional planes $E_i$, and write

$$
\pi:Y\longrightarrow X,\qquad
U=\pi^*L-\sum_i a_iE_i.
\tag{2}
$$

Equality in (1) holds precisely when the complete system $|U|$ is free. In that case there are no base curves or other base points, and the integral closure of $I$ at each $x_i$ is $\mathfrak m_{x_i}^{a_i}$. If every $a_i=1$, then $I_{x_i}=\mathfrak m_{x_i}$ itself: all the base points are ordinary reduced points.

To prove nefness of $U$, let $C\subset X$ be an integral curve. If $C$ is a base curve, it avoids all the isolated points and $L\cdot C\ge0$. Otherwise choose a section of $L$ not vanishing identically on $C$. Its restriction has zero order at least $a_i\operatorname{mult}_{x_i}C$ at each marked point, so

$$
L\cdot C\ge\sum_i a_i\operatorname{mult}_{x_i}C.
\tag{3}
$$

This proves nonnegative intersection on every strict-transform curve. On $E_i$, the restriction is $\mathcal O_{\mathbf P^2}(a_i)$, so $U$ is nef on all of $Y$.

All original sections divide by the indicated exceptional factors, and conversely multiplication gives

$$
H^0(Y,U)=H^0(X,L).
$$

There is no fixed exceptional plane, because $a_i$ is the actual order of the complete ideal. Thus $|U|$ has no fixed prime divisor, retains the complete birational map, and is big. Resolving its remaining base ideal gives $b:W\to Y$ and

$$
P=b^*U=M+F,
\qquad |M|\text{ free},\qquad F\ge0\text{ exceptional over }Y.
$$

Both $P$ and $M$ are nef, and $M^3=d$. Since $P^2F=0$,

$$
U^3-d=PMF+M^2F\ge0.
\tag{4}
$$

Point-blowup intersections give $U^3=V-\sum_i a_i^3$, proving (1).

For completeness, (4) is strictly positive whenever $F\ne0$. Let $q:W\to Z$ be the map to the normalization of the first image. On every $q$-contracted curve, $F=P-M$ has nonnegative intersection. If every component of $F$ were $q$-exceptional, the negativity lemma would force $F\le0$. Hence some component maps to a surface on $Z$, giving $M^2F>0$. This is the strict nef-volume argument of [the degree-one obstruction](degree-one-normalization-base-obstruction.md#an-extracted-divisor-carries-positive-canonical-order); its strictness uses no Calabi–Yau hypothesis. Consequently equality in (1) means $|U|$ is already free.

In the equality case,

$$
I\mathcal O_Y=\mathcal O_Y\!\left(-\sum_i a_iE_i\right).
$$

The divisorial-valuation description of integral closure then gives $\overline{I_{x_i}}=\mathfrak m_{x_i}^{a_i}$. When $a_i=1$, the first jets of the sections generate $\mathcal O_{E_i}(1)$ everywhere. Their linear forms must span the entire cotangent space of $X$ at $x_i$, since a proper linear subsystem of $H^0(\mathbf P^2,\mathcal O(1))$ has a base point. Nakayama's lemma gives $I_{x_i}=\mathfrak m_{x_i}$.

## Discrepancy cost of the same points

Assume now that $X$ is Calabi–Yau, and let $W\to Y$ resolve the remaining base in (2). Write $P_X$ for the pullback of $L$ to $W$, retain $U$ for the pullback of (2), and use $M$ for its free moving divisor. Let $E_i'$ denote the total pullback of the ordinary exceptional plane. The canonical divisor supplied by the volume form satisfies

$$
K_W\ge2\sum_iE_i'.
$$

There is a second point budget:

$$
\boxed{\tau:=M^2K_W\ge2\sum_i a_i^2.}
\tag{5}
$$

Here the isolated-point assumption is essential. The residual base is a disjoint union of loci over the marked points and a locus away from all their exceptional planes. Decompose its exceptional divisor as $F=\sum_iF_i+F_{\mathrm{away}}$ accordingly. On the support of $F_i$, the divisor $P_X$ is numerically trivial. Since $F_i$ is exceptional over $Y$ and $U$ comes from $Y$,

$$
U^2F_i=0,\qquad U E_i' F_i=0,
\qquad M E_i'F_i=-\frac1{a_i}UMF_i\le0.
$$

The middle equality follows from $U=P_X-a_iE_i'$ on this support. The last uses nefness of $U,M$ and effectivity of $F_i$. The other residual components do not meet $E_i'$. Therefore

$$
UM E_i'=U^2E_i'=a_i^2,
\qquad
M^2E_i'=UM E_i'-MF_iE_i'\ge a_i^2.
$$

Intersecting the canonical-divisor inequality with the nef $M^2$ proves (5). Thus residual base infinitely near an isolated point cannot erase its ordinary point-blowup discrepancy charge.

## Fourth jets give a curve obstruction

Now let $X$ be a smooth strict Calabi–Yau threefold in the nonfibred high-Chern selector setting of [the canonical-image defect theorem](canonical-image-base-defect-bound.md). Thus

$$
V\ge730,\quad c=c_2(X)L\ge2V,\quad
r=h^0(L),\quad j=(c-2V)/4=3r-V\ge0.
$$

Retain the point blowup (2), allowing base curves and further base structure away from its exceptional planes. Write $R$ for the full section ring and $B$ for the normalization of its degree-one generated subring. The established bound is

$$
\Delta_4:=\dim(R_4/B_4)\le90-9j+\beta.
\tag{6}
$$

Every section in $B_4$ satisfies all fourfold base-valuation inequalities, in particular those of the ordinary blowups at $x_i$. Hence

$$
B_4\subseteq H^0\!\left(X,4L\otimes\prod_i\mathfrak m_{x_i}^{4a_i}\right).
\tag{7}
$$

The points are disjoint, and the length of a jet algebra at a smooth threefold point is

$$
\operatorname{length}(\mathcal O_{X,x_i}/\mathfrak m_{x_i}^{4a_i})
=\binom{4a_i+2}{3}.
$$

Nef-big vanishing gives $H^1(X,4L)=0$. The jet-evaluation exact sequence and (6)–(7) therefore imply

$$
\boxed{h^1(Y,4U)\ge
\sum_i\binom{4a_i+2}{3}-(90-9j+\beta).}
\tag{8}
$$

Here the equality of the cohomology on $Y$ and that of the point-ideal twist on $X$ follows from $\pi_*\mathcal O_Y(-kE_i)=\mathfrak m_{x_i}^k$ and the vanishing of its higher direct images for $k\ge0$. The latter follows by the exceptional-plane exact sequences and the higher-cohomology vanishing of $\mathcal O_{\mathbf P^2}(k)$.

If the right side of (8) is positive, there is an integral curve $C\subset X$ meeting at least one marked point and satisfying

$$
\boxed{
\sum_i a_i\operatorname{mult}_{x_i}C
\le L\cdot C
<\sum_i\left(a_i+\tfrac12\right)\operatorname{mult}_{x_i}C.
}
\tag{9}
$$

Indeed $K_Y=2\sum_iE_i$. Were

$$
4U-K_Y=4\pi^*L-\sum_i(4a_i+2)E_i
\tag{10}
$$

nef, it would also be big. The point budget and the earlier $\beta\le9-j\le9$ give $a_i\le2$ and

$$
(4U-K_Y)^3
=64V-\sum_i(4a_i+2)^3
\ge64V-216\sum_i a_i^3
>0.
$$

Kawamata–Viehweg vanishing would then contradict (8). Thus (10) has negative intersection with some curve. It is positive on every curve contained in an exceptional plane, so this curve is the strict transform of a curve on $X$. Its negative intersection gives the strict upper bound in (9); nefness of $U$ gives the lower bound. A base curve cannot be this curve, because it misses all the isolated points.

For ordinary-order points $a_i=1$, condition

$$
20N>90-9j+\beta
\tag{11}
$$

therefore forces a curve with the multipoint Seshadri ratio

$$
1\le\frac{L\cdot C}{\sum_i\operatorname{mult}_{x_i}C}<\frac32.
\tag{12}
$$

This is a necessary geometric obstruction, not a contradiction or a covering-family statement. The curve may be isolated, and (12) gives no uniform absolute bound for $V$.

## Consequence of the scroll exclusion

The [canonical-image scroll exclusion](primary-canonical-image-scroll-exclusion.md) improves the actual image bound to $\beta\le6-j$ in this selector branch, and to $\beta\le5-j$ if the system is nonfree. Formula (1) therefore excludes every isolated base point of order two or higher: one such point would cost at least eight. Consequently

$$
\boxed{a_i=1\text{ for all isolated points},\qquad N\le5-j\text{ if }N>0.}
\tag{13}
$$

A general member of $|L|$ is smooth at every isolated base point, because its first jet there is nonzero. This does not say that the full local base ideal is reduced.

There is a stronger consequence of the discrepancy charge. In the notation $s=10-j-\beta$, the same primary curve theorem and forbidden-pencil argument give

$$
\frac\tau2\le s-4+\left\lfloor\frac{s-1}{2}\right\rfloor
\qquad(5\le s\le9).
\tag{14}
$$

If $N\ge4$, then $\beta\ge4$ and $\beta+j\le5$, so $s$ is five or six. The case $s=5$ would give $\tau\le6$, contradicting $\tau\ge2N\ge8$. Hence $s=6$, $\beta+j=4$, and necessarily $N=\beta=4$, $j=0$. In particular

$$
\boxed{N\le4;\qquad
N=4\Longrightarrow j=0,\ \beta=4,\ I_{x_i}=\mathfrak m_{x_i},
\ |\pi^*L-\sum_{i=1}^4E_i|\text{ free}.}
\tag{15}
$$

The equality clause of (1) also excludes any other base component in this four-point case. Its general member is smooth everywhere. The four exceptional planes account for the entire base volume and discrepancy degrees: $\beta=4$ and $\tau=8$.

The fourth-jet criterion (8)–(12) is retained as an independent general mechanism. With all the sharper selector bounds now imposed, its sufficient nonvanishing inequality has no surviving numerical row: for $N\le3$, use $j\le5-N$ and $\beta\ge N$ to obtain $19N+9j\le75<90$; the only $N=4$ row has $j=0$, $\beta=4$, and $20N=80<94$. Thus the earlier fourth-jet trigger is superseded in this fully refined branch. The point and discrepancy budgets, rather than a claimed jet contradiction, give (15).

When $\beta=N$, the equality clause also proves that one ordinary blowup at each isolated point resolves the entire complete system, with no residual base curve, infinitely near point, or thickened point. When $\beta>N$, the remaining volume loss still permits such residual base structure. None of these conclusions controls the rank of null curve configurations.
