# Crepant extraction and the smoothing polarization index

Research date: 2026-10-16. Status: new quantitative consequence of a threefold Cartier-index theorem, pending independent mathematical review. This note strengthens the rational transport result with an explicit bound in the source Picard rank. It also isolates why the same bound is false for arbitrary rational ample classes with the prescribed numerical pair.

Batch-thirty-one update: [the transition-defect theorem](transition-defect-repair-index.md) improves the extraction bound to r≤ρ(X)−ρ(Z) and proves that Picard loss one requires a Cartier multiple of at most two, giving movable-volume factor eight. Picard-preserving canonical transitions in the stated smooth-model scope are absorbed by deformation/flop saturation. The source-rank index bound and comparison examples below remain valid.

## Result

Use the notation of [rational-nef-smoothing-transport.md](rational-nef-smoothing-transport.md). Thus an actual projective analytic or algebraic transition

\[
X\longrightarrow Y\rightsquigarrow Z
\]

has a smooth projective strict Calabi–Yau source, and a smooth Calabi–Yau model birational to $Z$ carries a nef and big Cartier divisor $L$ with

\[
d=L^3>0,\qquad c=c_2\cdot L.
\]

The same result applies to a normal Gorenstein canonical central $Y$ with a smooth projective Calabi–Yau model $X$ birational to it; smallness of the original contraction is unnecessary here. The relative construction gives a normal Gorenstein canonical modified central fibre $Y^+$, an integral Weil divisor $D_0$ that is nef, big, and $\mathbf Q$-Cartier, and a projective crepant morphism

\[
g:X'\longrightarrow Y^+,
\qquad
P=g^*D_0,
\qquad
P^3=d,\quad c_2(X')\cdot P=c,
\tag{1}
\]

where $X'$ is a smooth Calabi–Yau threefold birational to $X$. The integrality of the Weil divisor $D_0$, which is stronger than rational Cartierness, is proved below.

Let $r$ be the number of $g$-exceptional prime divisors, and define

\[
B(0)=1,
\qquad
B(r)=6^{2^r}3^{2^r-1}
=\frac{18^{2^r}}3\quad(r\ge1).
\tag{2}
\]

Then there is an integer $m$ such that

\[
\boxed{
1\le m\le B(r),\qquad mP\text{ is Cartier},
\qquad r\le\rho(X)-1.
}
\tag{3}
\]

In particular,

\[
\boxed{
\mu_{\mathrm{mov}}(X)
\le B\bigl(\rho(X)-1\bigr)^3d.
}
\tag{4}
\]

Taking $L$ to realize the movable-volume minimum on a nef flop model of $Z$ gives

\[
\mu_{\mathrm{mov}}(X)
\le B\bigl(\rho(X)-1\bigr)^3
\mu_{\mathrm{mov}}(Z).
\tag{5}
\]

This is explicit in the source Picard rank. It does not give an absolute numerical bound in $d,c$ because no explicit bound for that rank in terms of $d,c$ is supplied. It also does not prove the factor-one inequality in general.

## Integral central Weil divisor

The relative program starts with the closure of an integral generic divisor representing $L$. Subtracting a multiple of the principal central fibre if necessary makes its support avoid that fibre. Small modifications preserve its integral Weil coefficients, so the final total-space divisor $\mathcal D^+$ is an **integral Weil divisor**, although it may cease to be Cartier.

The final total space $\mathcal Y^+$ is terminal near $Y^+$. Indeed the original total space is Gorenstein near its canonical central fibre, and inversion of adjunction makes the pair $(\mathcal Y,Y)$ plt. For an exceptional divisor $F$ whose center lies in $Y$,

\[
a(F,\mathcal Y)
=a(F,\mathcal Y,Y)+\operatorname{ord}_F(Y)>-1+1=0.
\tag{6}
\]

Away from the central fibre the family is smooth after shrinking the curve. This proves terminality. The small $\mathbf Q$-factorialization and the subsequent $K$-trivial small modifications are crepant, so terminality persists. These properties of the relative construction are recorded in [relative-generic-model-replacement.md](relative-generic-model-replacement.md).

A terminal variety is regular in codimension two. Hence at the generic point of every prime divisor of the threefold $Y^+$, the fourfold $\mathcal Y^+$ is regular. There $\mathcal D^+$ is Cartier, and its restriction to the normal Cartier divisor $Y^+$ has an integral order. Consequently the rational Cartier restriction

\[
D_0=\mathcal D^+|_{Y^+}
\]

has integer coefficient at every prime divisor of $Y^+$: it is an integral Weil divisor. This argument concerns its actual Weil coefficients; it does not assert that $D_0$ is Cartier at the singular points.

The flat-Cartier-multiple and Riemann–Roch argument in the rational transport note proves (1). Nothing here identifies the volume of the original nonnef specialization with its unchanged cube.

## Index theorem in dimension three

For a klt threefold pair $(V,\Delta)$, let $e(V,\Delta)$ count exceptional prime divisors over $V$ with discrepancy at most zero. [Han–Liu–Zhuang, Lemma 2.11](https://arxiv.org/html/2509.01501v1#S2.SS3) bounds the Cartier index of any integral $\mathbf Q$-Cartier Weil divisor by

\[
\left(\left\lceil\frac{k+2}{\varepsilon}\right\rceil!\right)^{2^{e(V,\Delta)}}
\left(\frac{3}{\operatorname{mld}(V,\Delta)}\right)^{2^{e(V,\Delta)}-1},
\tag{7}
\]

provided at most $k$ prime divisors have discrepancy in $(0,\varepsilon)$. Their total minimal log discrepancy includes prime divisors on $V$ itself. This is a statement about threefold pairs and requires no general-type assumption. The lemma appears in the separate September 2025 paper *Effective termination of general type MMPs in dimension at most five*, rather than only in the earlier combined preprint.

Apply it to $(V,\Delta)=(Y^+,0)$. Because $Y^+$ is Gorenstein canonical, every discrepancy is a nonnegative integer and its total minimal log discrepancy is $1$. There are no discrepancies in $(0,1)$. Taking $\varepsilon=1$ and the harmless upper count $k=1$ gives

\[
\operatorname{ind}(D_0)
\le 6^{2^{e(Y^+,0)}}3^{2^{e(Y^+,0)}-1}.
\tag{8}
\]

The choice $k=1$ avoids any convention about whether $0\in\mathbf N$. No factorial or exponent in (8) is meant to be optimal.

Every exceptional prime divisor of $g$ has discrepancy zero over $Y^+$. Conversely, a discrepancy-zero prime over $Y^+$ must occur on $X'$: if it were exceptional over the smooth $X'$, its discrepancy would be positive, contradicting crepancy. Thus

\[
e(Y^+,0)=r.
\tag{9}
\]

The exceptional divisors are linearly independent in $N^1(X'/Y^+)$. To see this, a real exceptional divisor numerically trivial over $Y^+$ and its negative are both relatively nef. Applying the negativity lemma to each shows that both are nonpositive, so the divisor is zero. Since the pullback of an ample divisor on the projective $Y^+$ is nonzero, this yields

\[
r\le\rho(X')-\rho(Y^+)\le\rho(X')-1=\rho(X)-1.
\tag{10}
\]

If $m=\operatorname{ind}(D_0)$, then $mP=g^*(mD_0)$ is Cartier and (8) proves (3) for $r\ge1$. If $r=0$, the morphism is small, and $P$ is simply the strict transform of the integral Weil divisor $D_0$. Smoothness of $X'$ makes that strict transform Cartier, giving $m=1$ without any index estimate.

Finally $mP$ is nef and big, and its strict transform on $X$ is integral, big, and movable with unchanged section ring. Its volume is $m^3d$, proving (4).

## Consequence for a fixed target pair

For fixed $d,c$, the prior boundedness theorem supplies a finite number $R(d,c)$ bounding the Picard ranks of all the sources under consideration. More precisely, a nef-big integral target polarization has a universally generated multiple; its canonical polarized image has fixed Hilbert polynomial. Thus the target class is birationally bounded. The canonical-predecessor theorem then birationally bounds its smooth Calabi–Yau ancestors and bounds their Hodge numbers. See [higher-rank-incoming-small-bound.md](higher-rank-incoming-small-bound.md), [deformation-saturated-backward-bound.md](deformation-saturated-backward-bound.md), and [movable-volume-saturation.md](movable-volume-saturation.md).

Combining that already established input with (3) gives

\[
\operatorname{ind}_{\operatorname{Pic}(X')}(P)
\le B\bigl(R(d,c)-1\bigr).
\tag{11}
\]

The new point is a bound on the actual repaired class. The earlier existence of some integral movable class of bounded volume is not a new consequence claimed here. Nor is $R(d,c)$ computed explicitly.

A bound on the index means that each class admits a possibly different multiple $m$ below the bound. It does not mean that the number $B(R-1)$ itself is a multiple of every index. If one common Cartier multiple is desired, the least common multiple of $1,\ldots,B(R-1)$, or its factorial, suffices.

[Han–Jiang, Theorem 1.2](https://arxiv.org/html/2503.23968v1#S1) independently gives bounded total Cartier index for an isomorphism-bounded family of projective klt varieties. Birational boundedness alone is not that hypothesis; their [Problem 4.9](https://arxiv.org/html/2503.23968v1#S4) asks a more general Calabi–Yau version. The present deduction uses the additional Gorenstein, three-dimensional, and smooth-crepant-model hypotheses, together with the explicit discrepancy count (9).

## Direct bound from the extraction matrix

There is a more concrete bound when the geometry of $g$ is known. Let $E_1,\ldots,E_r$ be its exceptional prime divisors, and let $\widetilde D_0$ be the strict transform of $D_0$. Then

\[
P=\widetilde D_0+\sum_{i=1}^r a_iE_i,
\qquad a_i\in\mathbf Q,
\tag{12}
\]

with $\widetilde D_0$ an integral Cartier divisor. By the independence just proved, there are integral contracted curves $C_1,\ldots,C_r$ such that

\[
M=(E_i\cdot C_j)_{j,i}
\]

is an invertible integer matrix. As $P\cdot C_j=0$, its coefficient vector solves

\[
M(a_i)_i=-(\widetilde D_0\cdot C_j)_j.
\tag{13}
\]

Cramer's rule shows that $|\det M|a_i\in\mathbf Z$ for every $i$, so

\[
|\det M|P\text{ is Cartier},
\qquad
\mu_{\mathrm{mov}}(X)\le|\det M|^3d.
\tag{14}
\]

This can be far sharper than (2). The rank bound alone does not bound arbitrary integer matrix entries; (7) is the separate geometric ingredient that provides a general bound.

## Single exceptional surface

Suppose that $g$ extracts just one prime divisor $E$. Write $P=\widetilde D_0+aE$. If $E$ is smooth, adjunction gives $E|_E=K_E$. For every contracted curve $C\subset E$,

\[
a(K_E\cdot C)=-\widetilde D_0\cdot C\in\mathbf Z.
\tag{15}
\]

This gives the following explicit sufficient multiples.

| Exceptional surface and contraction | Curve used in (15) | Sufficient multiple of $P$ | Volume bound |
| --- | --- | --- | --- |
| $E=\mathbf P^2$ contracted to a point | A line, $K_E\cdot C=-3$ | $3P$ | $27d$ |
| $E=\mathbf P^1\times\mathbf P^1$ contracted to a point | A ruling, $K_E\cdot C=-2$ | $2P$ | $8d$ |
| $E=\operatorname{Bl}_{p_1,\ldots,p_k}\mathbf P^2$, $1\le k\le8$, a smooth del Pezzo surface contracted to a point | An exceptional $(-1)$-curve, $K_E\cdot C=-1$ | $P$ | $d$ |
| $E$ a smooth ruled surface contracted along its ruling | A general fibre, $K_E\cdot C=-2$ | $2P$ | $8d$ |

These are implications of the indicated extraction geometry. They do not assert that the relative repair always has one of these forms. For the type-II contraction framework and compact examples, see [Kapustka–Kapustka, Section 2 and the constructions](https://arxiv.org/html/math/0703810v3#S2). No smoothing of the isolated plane-contraction singularity is asserted here.

If the exceptional prime divisors are pairwise disjoint and each has one of the displayed geometries, the same test curves isolate the individual coefficients in (12). Hence $6P$ is Cartier and

\[
\mu_{\mathrm{mov}}(X)\le216d.
\tag{16}
\]

If no plane occurs, $2P$ suffices. If every exceptional surface is a smooth del Pezzo blowup as in the third row, $P$ itself is integral. These assertions allow additional small exceptional curves, which do not add fractional prime-divisor coefficients in (12).

The index-two relative model of [small-smoothing-positivity-index.md](small-smoothing-positivity-index.md) has precisely the quadric-surface extraction responsible for the second row. The general small case $r=0$ also shows that nonintegrality in this construction requires a divisorial crepant extraction on the final central model.

## Compact numerical data alone do not bound the index

The integral Weil property of $D_0$ cannot be omitted from the argument. In fact, one fixed smooth projective strict Calabi–Yau threefold supports rational ample classes of unbounded numerical denominator with the same pair $(P^3,c_2\cdot P)$ as one integral ample class.

Let $B$ be any complex Enriques surface, $S\to B$ its K3 cover with involution $\iota$, and $E$ an elliptic curve. Set

\[
X_B=(S\times E)/\langle(\iota,[-1])\rangle.
\tag{17}
\]

The action is free. The quotient is a smooth projective strict Calabi–Yau threefold; see [Hashimoto–Kanazawa, Example 3.5](https://arxiv.org/html/1409.7601v3#S3.SS1). Its fundamental group is infinite, which is allowed by the class in the research input. There are morphisms

\[
q:X_B\to B,
\qquad f:X_B\to E/[-1]\simeq\mathbf P^1.
\]

The origin of $E$ gives a section $s:B\to X_B$ of $q$, and $f\circ s$ is constant. Put $Q=f^*\mathcal O_{\mathbf P^1}(1)$. For any rational ample class $D$ on $B$, the class

\[
P(D)=q^*D+Q
\]

is rational ample: on the finite étale cover $S\times E$ it is the sum of the ample pullback from $S$ and a degree-two ample class from $E$. Intersection on that degree-two cover gives

\[
P(D)^3=6D^2,
\qquad c_2(X_B)\cdot P(D)=24.
\tag{18}
\]

Here $c_2(S\times E)=\operatorname{pr}_S^*c_2(S)$ and $\int_S c_2(S)=24$.

Choose an integral ample class $A$ on $B$, and a nonzero integral class $V$ orthogonal to it. Such $V$ exists because $\operatorname{Num}(B)$ has signature $(1,9)$; see [Dolgachev, Section 3, pages 8–9](https://sites.lsa.umich.edu/idolga-new/wp-content/uploads/sites/1467/2024/08/Kyoto13.pdf#page=8). Write $A^2=u>0$ and $V^2=-v<0$. For sufficiently large integers $n$, put

\[
D_n=\frac{un^2+v}{un^2-v}A
+\frac{2un}{un^2-v}V.
\tag{19}
\]

Direct substitution gives $D_n^2=u$, and $D_n\to A$. The ample cone is open, so these are ample for all sufficiently large $n$. They are distinct. Their numerical denominators are unbounded: a bounded set in the finite-dimensional vector space $\operatorname{Num}(B)_\mathbf R$ contains only finitely many rational lattice points whose denominator is at most any fixed integer.

Since $s^*P(D_n)=D_n$, an integer making $P(D_n)$ numerically integral must also make $D_n$ numerically integral. Thus their numerical, and hence Picard, integralizing indices are unbounded, while every one has

\[
\bigl(P(D_n)^3,c_2(X_B)\cdot P(D_n)\bigr)=(6u,24),
\tag{20}
\]

the same pair as the integral ample class $q^*A+Q$.

These classes are not claimed to arise as smoothing repairs. In fact an ample pullback $g^*D_0$ forces a projective birational morphism $g$ to have no positive-dimensional fibres, hence to be an isomorphism. If $D_0$ is also integral Weil and the source is smooth, the pullback is integral. Therefore the nonintegral ample classes in (20) are excluded by the specific geometry used in (1). They show exactly why smooth compactness, fixed numerical pair, or boundedness of the underlying smooth variety cannot replace that geometry.

## Remaining quantitative gap

The actual repair index is now bounded explicitly by the source Picard rank and therefore uniformly, though non-effectively, for the fixed-target classes already known to be birationally bounded. A useful numerical formula depending only on $d,c$ still requires an explicit source-rank bound or a sharper control of the extraction geometry. The unrestricted Hodge boundedness problem and general movable-volume monotonicity remain unresolved.
