# Source base curve and cover ramification

Date: 2026-10-25. Status: new degree, defect and ramification bounds, pending separate mathematical review. The new normal-section range extends the source base budget to the two lowest cover Chern values. Projection from the unique anti-invariant coordinate bounds the actual cover's moving-volume defect. An ADE lattice calculation bounds ramification along every positive-degree base curve independently of exceptional rank and null-fibre multiplicity. A clean genus-two curve has an additional character exclusion in the nonfibred cover branch.

## Result

Use the actual [even-scroll cover](even-scroll-cover-reduction.md), its [birational carried polarization](even-cover-birational-polarization.md), and [quadratic freeness](near-high-chern-quadratic-freeness.md). Write

$$
X\xrightarrow{g}Z\xrightarrow{h}Y,\qquad
\nu:U\to Z,\qquad H=g^*h^*A,\qquad L=\nu^*h^*A,
$$

$$
H^3=V\ge730,\qquad E=2D,\qquad
m=c_2(U)L\in\{4,8,12,16,20\},\qquad
j=\frac{m-12}{4}.
\tag{1}
$$

The source $H$ is the actual minimum selector in the nonfibred branch. The cover has $L^3=2V$, $|L|$ is birational, $|2L|$ is free, and its ample model is small. Put $r=h^0(X,H)$, so $h^0(U,L)=r+1$, with precisely one anti-invariant section.

Let $d,d^{\dagger}$ be the degrees of the respective first complete images, and set

$$
\beta=V-d,\qquad \beta^{\dagger}=2V-d^{\dagger}.
$$

The following bounds hold, with zero base degree understood if the corresponding system is free.

| $m$ | $j$ | Source defect $\beta$ | Total positive source base-curve degree | Cover defect $\beta^{\dagger}$ | Total positive cover base-curve degree |
| --- | --- | --- | --- | --- | --- |
| $4$ | $-2$ | $\le7$ | $\le3$ | $\le14$ | $\le6$ |
| $8$ | $-1$ | $\le6$ | $\le2$ | $\le12$ | $\le4$ |
| $12$ | $0$ | $\le5$ | $\le2$ | $\le10$ | $\le4$ |
| $16$ | $1$ | $\le4$ | $\le2$ | $\le8$ | $\le4$ |
| $20$ | $2$ | $\le3$ | $\le1$ | $\le6$ | $\le2$ |

Degrees mean intersection with $H$ or $L$, and the sums count distinct reduced curve components. The cover statement also applies to every base curve on its Cartier ample model, since all curves there have positive degree. The total scheme length at isolated base points on the smooth cover satisfies

$$
\boxed{\sum_{x\text{ isolated}}\operatorname{length}(\mathcal O_{U,x}/I_{\operatorname{Bs}|L|,x})
\le\beta^{\dagger}\le14.}
\tag{2}
$$

Every positive source base curve has normalization genus at most two. If $\Gamma$ is one such curve and $e=H\Gamma$, then

$$
\boxed{E\Gamma\le6(e+2)\le30.}
\tag{3}
$$

Every irreducible lifted curve on $U$ has normalization genus at most $3e+5\le14$. In particular, all positive cover base curves have degree at most six and normalization genus at most fourteen. These are bounds on curves and isolated base schemes; they do not make the degree-one base finite or bound embedded torsion along a curve.

## Extending the source budget to the two lowest rows

The [new normal-section theorem](near-high-chern-quadratic-freeness.md) supplies a normal Du Val general $S\in|H|$ for every row in (1). Its minimal resolution $\rho:\Sigma\to S$ is smooth minimal, with

$$
K_\Sigma=\rho^*(H|_S),\qquad K_\Sigma^2=V,\qquad
q(\Sigma)=0,\qquad p:=p_g(\Sigma)=r-1\ge242,
$$

$$
V=3p+u,\qquad u=3-j\le5.
\tag{4}
$$

The only new source rows are $j=-2,-1$. Here the numerical hypotheses in the accepted [primary scroll exclusion](primary-canonical-image-scroll-exclusion.md) still hold. Its curve theorem requires $n=p-2\ge8$, while here $n\ge240$. Its sectional-genus-three argument needs a surface linear system of dimension greater than fourteen, again automatic here. The quartic comparison is precisely

$$
h_W(4)\ge20p-45>19p+6u+1\ge h_{\operatorname{im}\phi_K}(4),
\qquad p>6u+46,
$$

and the last inequality follows from $p\ge242$ and $u\le5$. Thus the same stated primary curve and scroll theorems produce a free genus-three pencil at moving degrees $3p-6,3p-5,3p-4$, and at $3p-3$ if the complete system is nonfree. This extension only changes these explicit numerical checks; it uses no additional classification assertion.

A free genus-three pencil on $\Sigma$ is impossible in the present source branch. Its fibre $F$ has $K_\Sigma F=4$. Every $\rho$-exceptional $(-2)$-curve $R$ satisfies

$$
(FR)^2\le\frac{2\cdot4^2}{V}<1,
$$

so the pencil descends to $S$. Its fibre degree four is less than $\sqrt V-1$, and the accepted [pencil theorem for an integral Cartier section](canonical-section-pencil-descent.md#the-pencil-lemma-for-a-singular-cartier-section) gives a fibred smooth flop model, contradicting the source hypothesis.

The moving Castelnuovo bound gives $d\ge3p-7$. Its equality case makes the canonical system free with canonical volume $d$; in the Du Val situation this would give $V=d$, incompatible with (4). The other four degrees were just excluded. Consequently a nonfree source system has

$$
\boxed{d\ge3p-2,\qquad \beta\le5-j.}
\tag{5}
$$

For $j\ge0$, this is the accepted final source bound. For $j=-2,-1$, the argument above proves the extension.

Write the full canonical fixed part as $Z_{\mathrm{fix}}$, with moving part $N$, and put

$$
a=K_\Sigma Z_{\mathrm{fix}},\qquad b=NZ_{\mathrm{fix}},\qquad
Q=\sum_i m_i^2.
$$

The existing exact budget and parity calculation give

$$
\beta=a+b+Q,\qquad
Z_{\mathrm{fix}}\ne0\Longrightarrow b\in2\mathbf Z_{>0}.
\tag{6}
$$

Initially $a\le5$. Hodge index gives $Z_{\mathrm{fix}}^2\le a^2/V<1$, so $Z_{\mathrm{fix}}^2=a-b\le0$ and $a\le b$. Combining with (5) and the even positivity of $b$ gives the rowwise bounds

$$
a\le3,2,2,2,1,
\tag{7}
$$

respectively. Every positive source base curve occurs in $Z_{\mathrm{fix}}$ with multiplicity at least one, proving the source degree column of the table. For its strict transform $C\subset\Sigma$, $K_\Sigma C=e\le3$ and Hodge index gives $C^2\le e^2/V<1$. Thus $C^2\le0$, and adjunction gives

$$
g(\widetilde\Gamma)\le p_a(C)
=1+\frac{e+C^2}{2}\le2.
\tag{8}
$$

## The anti-coordinate projection controls the actual cover defect

Let $Y_0\subset\mathbf P^{r-1}$ and $Y_0^{\dagger}\subset\mathbf P^r$ be the two integral first images. Forgetting the unique anti-invariant coordinate defines a linear projection from a point $P$ whose restriction

$$
Y_0^{\dagger}\dashrightarrow Y_0
$$

has generic degree two: its function-field map is the actual involution quotient followed by the birational source complete map.

A general codimension-three linear section of $Y_0$ has $d$ reduced points in the locus where this projection is finite étale of degree two. Its inverse linear section in $\mathbf P^r$ meets $Y_0^{\dagger}$ properly and contains those $2d$ reduced points. If $P$ lies on the cover image, it can contribute additional positive intersection multiplicity. Hence

$$
d^{\dagger}\ge2d,
\qquad
\boxed{0\le\beta^{\dagger}\le2\beta\le2(5-j)=16-\frac m2.}
\tag{9}
$$

No normality of either first image is required. The complete-system moving volume gives $d^{\dagger}\le L^3=2V$. The general normalized-blowup argument in [the isolated scheme-length theorem](isolated-base-scheme-length-bound.md#multiplicity-on-the-normalized-blowup) gives

$$
\sum_x\operatorname{length}(\mathcal O_{U,x}/I_x)
\le\sum_x e(I_x)\le\beta^{\dagger},
$$

for isolated base points, proving (2). It applies because the carried system is nef, birational and has no fixed prime; its proof does not require a high Chern pairing.

For the curve-degree column, invariant sections show that every cover base curve lies over a source base curve. A positive source base curve cannot be contained in $E$: a horizontal curve in $E$ has $H$-degree at least $a_E=4(r-1)>3$, and a ruling fibre has degree zero. The finite double cover therefore gives total lifted $L$-degree twice its source $H$-degree. The complete cover base has no larger curve support. Summing (7) proves the final column of the table, on $U$ and on its small ample model.

## An ADE contact inequality

Here is the lattice estimate used to keep null-fibre multiplicities out of the ramification bound. If $A$ is a finite ADE Cartan matrix and $G=A^{-1}$, then all entries are positive and

$$
\boxed{G_{ij}\le3G_{ii}\quad\text{for every }i,j.}
\tag{10}
$$

For $A_n$, the formula $G_{ij}=\min(i,j)(n+1-\max(i,j))/(n+1)$ even gives $G_{ij}\le G_{ii}$. For $D_n$, number the chain by $1,\ldots,n-2$ and the two final nodes by $n-1,n$. The chain entries are $\min(i,j)$, the mixed entries are $i/2$, and the final $2\times2$ block has diagonal $n/4$ and off-diagonal $(n-2)/4$. Its row ratio is at most $2-4/n<2$.

For completeness, the exceptional calculation is recorded below. Number $E_n$ by a chain $1-2-\cdots-(n-1)$, with node $n$ joined to node $3$, and take diagonal entries two and edge entries minus one. Direct rational inversion gives:

| Type | Diagonal of $G$ | Maximum entry in each row |
| --- | --- | --- |
| $E_6$ | $4/3,10/3,6,10/3,4/3,2$ | $2,4,6,4,2,3$ |
| $E_7$ | $2,6,12,15/2,4,3/2,7/2$ | $4,8,12,9,6,3,6$ |
| $E_8$ | $4,14,30,20,12,6,2,8$ | $10,20,30,24,18,12,6,15$ |

This proves (10); the constant three is attained in $E_8$. Consequently, for every vector $v$ of nonnegative integers and every node $j$,

$$
2v^TG e_j
\le6\sum_i G_{ii}v_i
\le6\sum_iG_{ii}v_i^2
\le6v^TGv.
\tag{11}
$$

Return to the general Du Val source surface. The intermediate image $D_Z=g(S)$ is also normal Du Val: pushforward of its divisor sequence gives $(g|_S)_*\mathcal O_S=\mathcal O_{D_Z}$, and adjunction gives $K_S=(g|_S)^*K_{D_Z}$. Thus $\Sigma\to D_Z$ is a crepant resolution.

Over a point of $D_Z\cap g(E)$, its exceptional curves form one ADE configuration. There is exactly one curve $F$ which survives on $S$, namely the ruling fibre of $E\to g(E)$; all other curves are exceptional for $\Sigma\to S$. Put $E_\Sigma=\rho^*(E|_S)$. Projection formula gives

$$
E_\Sigma F=-2,\qquad E_\Sigma R=0
\quad\text{for every other curve }R\text{ of this configuration}.
$$

If $F$ is node $j$, the coefficient vector of $E_\Sigma$ on the configuration is therefore $2G e_j$. This description allows arbitrarily large fibre multiplicities and arbitrarily large $A_n$ or $D_n$ rank.

Let $C$ be the strict transform of a positive base curve $\Gamma$. It is distinct from these exceptional curves, so its intersection vector $v$ has nonnegative integral entries. Its orthogonal projection onto this ADE space has negative square $-v^TGv$, while its contact with $E_\Sigma$ is $2v^TG e_j$. Summing (11) over the disjoint configurations, then applying Hodge index to the remaining component orthogonal to $K_\Sigma$, gives

$$
\boxed{
E\Gamma=E_\Sigma C
\le6\sum v^TGv
\le6\left(\frac{e^2}{V}-C^2\right).
}
\tag{12}
$$

All other $K_\Sigma$-null configurations can be included in the orthogonal projection with no contact contribution; they do not weaken the inequality.

Write $p_C=p_a(C)$. Adjunction and $6e^2/V<1$ turn (12) into the integral bound

$$
\boxed{E\Gamma\le6(e+2-2p_C).}
\tag{13}
$$

Equation (3) follows immediately. The crucial input is the full inverse-Cartan form; the square of $E_\Sigma$ alone would give a bound growing with the large ruling degree $a_E$.

## Ramification and the genus of the lifted curve

Restrict the finite branched cover $W\to X$ to the normalization $\widetilde\Gamma$. Its branch section is the restriction of the section defining $E=2D$, of degree $E\Gamma$. Normalization removes even vanishing orders, so the ramification degree $b_\Gamma$ satisfies

$$
b_\Gamma\le E\Gamma.
$$

Blowing down $W\to U$ does not change the normalization of a lifted positive-degree curve, since $\Gamma\not\subset E$. If that lift has degree two over $\widetilde\Gamma$, Riemann–Hurwitz and (13) give

$$
\begin{aligned}
g(\widetilde\Gamma^{\dagger})
&=2g(\widetilde\Gamma)-1+\frac{b_\Gamma}{2}\\
&\le2p_C-1+3(e+2-2p_C)\\
&=3e+5-4p_C\le3e+5\le14.
\end{aligned}
\tag{14}
$$

If the cover splits, each component has the source normalization genus, already at most two. This proves the asserted cover genus bound in all cases.

## A clean genus-two character exclusion

Suppose a positive source base curve $\Gamma$ has $e=2$ and normalization genus two. Equation (8) forces its strict transform $C$ to be smooth of genus two with $C^2=0$. Every $K_\Sigma$-null prime $R$ is a $(-2)$-curve, and Hodge index gives

$$
(CR)^2\le\frac{2e^2}{V}=\frac8V<1.
$$

Thus $C$ avoids every such curve. In particular, $\Gamma$ is smooth, lies in $S_{\mathrm{sm}}$, and avoids $E$. Its lifted curve is unramified, so its genus is at most three.

Assume in addition that the actual ambient base scheme is exactly the reduced curve $\Gamma$ on a neighbourhood of its entire support. The first-order base sections then generate

$$
(I_\Gamma/I_\Gamma^2)\otimes H|_\Gamma.
$$

The degree-two genus-two calculation in [the canonical fixed-curve note](canonical-fixed-curve-residual-scheme.md#the-genus-two-row) gives

$$
T:=\mathcal O_C(C)=K_C\otimes(H|_\Gamma)^{-1},
\qquad T\ne\mathcal O_C,\quad T^{\otimes2}\simeq\mathcal O_C.
\tag{15}
$$

This part of that calculation uses only generation of the rank-two conormal twist along $C$ and $q(\Sigma)=0$. It does not require the absence of other base components away from $C$.

Then the residual nonfibred cover must satisfy

$$
\boxed{D|_\Gamma\not\simeq T.}
\tag{16}
$$

To prove this, suppose equality holds. Since $T$ is nontrivial of order two, the lifted curve $C^{\dagger}\to C$ is connected étale of degree two, and its pullback of $T$ is trivial. Consider the invariant Cartier section $S^{\dagger}=\nu^*D_Z\in|L|$. It is normal: it is Cohen–Macaulay as a Cartier divisor in the smooth $U$, and it is smooth in codimension one since the finite cover is étale away from the finite set over $D_Z\cap g(E)$ and the Du Val singular points. Its structure-sheaf sequence and nef-big vanishing make it connected and give $H^1(S^{\dagger},\mathcal O)=0$. A finite cover of a Du Val surface étale off finitely many points is Du Val, as follows locally from the quotient description $\mathbf C^2/G$ and its subgroups. Hence the minimal resolution $\Sigma^{\dagger}$ has $q=0$ and $K^2=2V$.

The curve $C^{\dagger}$ avoids its exceptional locus and has

$$
(C^{\dagger})^2=0,\qquad
\mathcal O_{C^{\dagger}}(C^{\dagger})\simeq\mathcal O_{C^{\dagger}},
\qquad K_{\Sigma^{\dagger}}C^{\dagger}=4.
$$

The divisor sequence and $q(\Sigma^{\dagger})=0$ give $h^0(\Sigma^{\dagger},\mathcal O(C^{\dagger}))=2$. A section restricting to a nonzero constant on $C^{\dagger}$, together with its defining section, generates this line bundle everywhere. Thus $|C^{\dagger}|$ is a free pencil. Every resolution $(-2)$-curve is vertical, by the Hodge bound $32/(2V)<1$, so the pencil descends to the actual Cartier section $S^{\dagger}$.

Its general fibre has $L$-degree four. The [Cartier-section pencil theorem](canonical-section-pencil-descent.md#the-pencil-lemma-for-a-singular-cartier-section) applies because $4<\sqrt{2V}-1$, and produces a nonzero movable divisor of volume zero on $U$. The accepted movable realization and semiampleness input then gives a fibred smooth flop model. The cover Hodge-transfer inequality places the original source in the accepted Hodge-bounded branch. This proves (16) in the residual nonfibred cover branch.

The clean-base hypothesis in (15) is retained: embedded base structure on $\Gamma$ can obstruct first-order generation. The other cover characters, positive base curves of smaller genus, and null base curves upstairs remain outside this exclusion. None of the numerical bounds above proves that the remaining degree-one base is finite.

The subsequent [Cartier Francia-cycle calculation](even-cover-francia-cycle-character.md) sharpens the exceptional contact to $E\Gamma\in\{0,2\}$ when the source strict transform has square $-1$. It also proves Cartier descent and the clean-base order-two normal-bundle constraint for every degree-two Francia cycle, including reducible and nonreduced cycles, and identifies the corresponding character constraint for a ramified elliptic source curve.
