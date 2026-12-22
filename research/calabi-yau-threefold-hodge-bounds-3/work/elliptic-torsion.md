# Elliptic fibre thickness and odd residual index

Date: 2026-11-01. New deductions in the inherited minimum-selector framework; separate mathematical review remains pending. A positive conormal criterion now controls the entire Artin defect of certain first-image fibres, including a specified nodal attachment sector. The odd residual-index test also extends the inherited cubic torsion restriction to every odd index. Neither result supplies a uniform source-volume bound.

## Inherited setup

Use the strict smooth projective Calabi–Yau threefold $X$ and actual integral nef-big minimum selector $H$ from the pinned [source-recovery result](https://github.com/TheorySwampland/research-atlas-cache/blob/e2eebb6e4c082f76f1e357648eac7e90867335c5/problem/0002-calabi-yau-threefold-hodge-bound/attempt/20261028-source-recovery-threshold/output/result.md). Write

$$
V=H^3,\qquad r=h^0(X,H),\qquad I=\mathfrak b_{|H|},\qquad \Delta=\ell(V(I)),\qquad W_j=H^0(X,H I^{j+1}).
$$

The finite curvilinear base, section atomicity, small ordinary graph $b:G\to Y$, and the degree-one smooth elliptic witness are retained only in their stated scopes. The [elliptic witness note](https://github.com/TheorySwampland/research-atlas-cache/blob/e2eebb6e4c082f76f1e357648eac7e90867335c5/problem/0002-calabi-yau-threefold-hodge-bound/attempt/20261028-source-recovery-threshold/work/elliptic-witness-jet-budget.md) gives the following inputs at a reduced base point $p$, for $r\ge10$ and a supplied smooth elliptic curve $C$ with $HC=1$:

$$
H|_C=\mathcal O_C(p),\qquad N=N_{C/X}\text{ semistable of degree zero},\qquad \det N=\mathcal O_C,\qquad H^0(C,N)=0.
\tag{1}
$$

For every $j\ge1$, the actual sections of $W_j$ vanish to order at least $j$ along $C$, and their order-$j$ normal terms, divided by the section of $\mathcal O_C(p)$, lie in $H^0(C,\operatorname{Sym}^jN^*)$. The same source establishes the exceptional-plane leading-jet bound

$$
\dim\operatorname{im}(W_j\to H^0(\mathbf P^2,\mathcal O(j+1)))\le j+2+h^0(C,\operatorname{Sym}^jN^*).
\tag{2}
$$

The half-canonical module and its separate algebraic consequences are treated in [source-recovery.md](source-recovery.md). The arguments here use actual curve neighborhoods.

## Formal thickness criterion

**Proposition.** Let $b:G\to Y$ be proper and let the reduced fibre $F=(b^{-1}(y))_{\mathrm{red}}$ be a connected projective local complete intersection curve. Assume $G$ is smooth near $F$ and put $Q=I_F/I_F^2$. If

$$
H^1(F,\operatorname{Sym}^mQ)=0\qquad(m\ge1),
\tag{3}
$$

then the completed stalk of $R^1b_*\mathcal O_G$ is $H^1(F,\mathcal O_F)$, with the maximal ideal of $y$ acting by zero. Consequently

$$
(R^1b_*\mathcal O_G)_y\simeq k(y)^{\oplus h^1(F,\mathcal O_F)}.
\tag{4}
$$

No reducedness assumption on the full scheme fibre is needed.

**Proof.** Since $F$ is a regular immersion, $I_F^m/I_F^{m+1}=\operatorname{Sym}^mQ$. For $F_n=V(I_F^n)$, the sequences

$$
0\to\operatorname{Sym}^{n-1}Q\to\mathcal O_{F_n}\to\mathcal O_{F_{n-1}}\to0
$$

and (3) show that every map $H^1(F_n,\mathcal O_{F_n})\to H^1(F,\mathcal O_F)$ is an isomorphism. Here $H^2$ vanishes because all sheaves have one-dimensional support. The same filtration shows $H^1(F_n,I_F/I_F^n)=0$.

Every element of $\mathfrak m_y$ maps $\mathcal O_{F_n}$ into $I_F/I_F^n$, so its action on $H^1(F_n,\mathcal O_{F_n})$ is zero. The ideals $I_F$ and $\mathfrak m_y\mathcal O_G$ have the same radical near the proper fibre; their powers are cofinal. The [theorem on formal functions, Stacks Project Tag 02OC](https://stacks.math.columbia.edu/tag/02OC), therefore identifies the completed direct-image stalk with the above inverse limit. Coherence and faithful flatness of local completion then give (4). $\square$

This criterion addresses length, rather than only the number of generators of the Artin module.

## A smooth elliptic fibre has defect one

**Corollary.** Suppose the reduced first-image fibre is exactly the strict transform $C'$ of a witness satisfying (1). Then

$$
\boxed{(R^1b_*\mathcal O_G)_y=k(y),\qquad \ell((R^1b_*\mathcal O_G)_y)=1.}
\tag{5}
$$

**Proof.** Since $H|_C=\mathcal O_C(p)$ and all complete base points lie on its zero divisor, $C$ meets the complete base only at $p$. The ordinary graph is the smooth point blowup near this curve. In local coordinates $(t,u,v)$ with $C=(u=v=0)$, the chart containing $C'$ has coordinates $(t,u/t,v/t)$. Thus

$$
N_{C'/G}=N_{C/X}(-p),\qquad Q=N^*(p).
\tag{6}
$$

Every $\operatorname{Sym}^mN^*$ has a filtration with degree-zero line quotients, by the rank-two elliptic classification used in the inherited note. After tensoring with $\mathcal O_C(mp)$, all quotients have positive degree. Hence (3) holds. Since $h^1(C,\mathcal O_C)=1$, apply (4). $\square$

In particular, formal thickening of this reduced smooth fibre does not create extra length. This conclusion does not require an lc residual boundary, a torsion normal bundle, or reducedness of the scheme fibre.

## A nodal attachment criterion

**Proposition.** Suppose the reduced fibre $F$ is a nodal curve whose dual graph is a tree, with one smooth elliptic component $C'$ and all other components smooth rational. Put $Q=I_F/I_F^2$. Assume

* $Q|_{C'}$ is semistable of positive degree;
* $Q|_R$ is globally generated on every rational component $R$.

Then the conclusion (5) still holds.

**Proof.** In characteristic zero, a symmetric power of a semistable positive-degree bundle on an elliptic curve is semistable of positive slope, hence has zero $H^1$ by duality. This is a consequence of the elliptic tensor-product classification in [Atiyah, Part III](https://math.berkeley.edu/~nadler/atiyah.classification.pdf). On each rational component, $Q|_R$ splits into nonnegative line bundles, so every symmetric power has zero $H^1$ and surjects onto its fibre at any one point.

Apply the normalization sequence for $\operatorname{Sym}^mQ$ on $F$. Remove a rational leaf; its sections surject at the attaching node, so removal leaves $H^1$ unchanged. Repeating reduces the calculation to $C'$, whose $H^1$ vanishes. Thus (3) holds for every $m\ge1$. The tree has $h^1(F,\mathcal O_F)=1$, proving the proposition. $\square$

The rational components may meet additional exceptional planes, so this criterion is not restricted to a point lying on only one such plane. The actual conormal hypotheses must still be established in any application.

### One attachment to the elliptic core

There is a direct test for the elliptic conormal condition. Suppose $C'$ meets the rest of $F$ at exactly one node $q$, and

$$
N_{C/X}=P\oplus P^{-1},\qquad P^2\ne\mathcal O_C.
$$

At a transverse node, the local model $I_F=(z,xy)$ on the component $C'=(y=z=0)$ gives

$$
0\to Q|_{C'}\to P^{-1}(p)\oplus P(p)\longrightarrow k(q)\to0.
\tag{7}
$$

If the quotient is nonzero on both summands, its kernel is stable of degree one. Indeed, a destabilizing line subbundle would have degree at least one. A map from such a line into the degree-one direct sum forces degree one and equality with one summand; the summands are nonisomorphic because $P^2\ne\mathcal O_C$. Neither summand lies in the kernel when both quotient components are nonzero. This proves stability and supplies the first hypothesis of the nodal attachment proposition. In particular, it applies to the surviving nontrivial three-torsion normal data when the attachment satisfies this explicit condition.

### A sufficient rational conormal test

For a smooth rational component $R$ with $t$ attaching nodes, $Q|_R$ is obtained from $N_{R/G}^*$ by a length-one elementary transform at each node. If

$$
N_{R/G}^*=\mathcal O_{\mathbf P^1}(a)\oplus\mathcal O_{\mathbf P^1}(b),\qquad \min(a,b)\ge t,
\tag{8}
$$

then $Q|_R$ is globally generated, irrespective of the individual nonzero node quotients. To see this, twist its elementary-transform sequence by $\mathcal O(-1)$. Evaluation of $\mathcal O(a-1)\oplus\mathcal O(b-1)$ at all $t$ nodes is surjective, so $H^1(R,Q|_R(-1))=0$. Splitting on $\mathbf P^1$ now gives global generation. Condition (8) is sufficient, not necessary.

For example, the same criterion applies to any actual rational component with source normal bundle $\mathcal O(-1)^{\oplus2}$ meeting $k$ distinct reduced blown-up base points, provided its valence in $F$ is at most $k+1$: its graph conormal is $\mathcal O(k+1)^{\oplus2}$. This is a criterion on a supplied fibre, not an assertion that all rational attachments have this normal type.

## Odd residual index detects bounded odd torsion

For a semistable degree-zero rank-two normal bundle with determinant trivial and no sections, the inherited Atiyah classification gives

$$
N=P\oplus P^{-1}\quad\text{or}\quad N=\mathscr F_2\otimes P,\qquad P\ne\mathcal O_C,
$$

where the indecomposable case has $P^2=\mathcal O_C$. The inherited leading-root test already excludes the indecomposable case from every residual lc branch with coefficient $2/j$.

In the split case, an order-$j$ leading monomial $x^a y^{j-a}$ is available exactly when $P^{j-2a}=\mathcal O_C$. If $j>2$ is odd and a residual boundary is lc along $C'$, a nonzero leading term must exist. Nontorsion $P$ and even torsion order are impossible. Therefore

$$
\boxed{j>2\text{ odd and residual lc}\quad\Longrightarrow\quad
\operatorname{ord}(P)=n\text{ is odd},\quad3\le n\le j.}
\tag{9}
$$

This is the exact obstruction at the level of allowed leading forms. Conversely, for odd $n\le j$, the invariant form

$$
x^{(j-n)/2}y^{(j-n)/2}(x^n+y^n)
$$

has every root of multiplicity at most $j/2$, so the inherited necessary root-multiplicity test alone cannot exclude it. This does not prove that the form lifts to an actual section or that a residual pair is lc. In particular, simultaneous lc tests at several odd indices only force $n$ below their minimum; they do not force $n$ to divide their gcd.

The [formal neighborhood continuation](elliptic-formal-neighborhood.md) gives a complementary conclusion: finite normal holonomy and infinite Ueda type would yield a covering family of degree $n$ and $V\le27n^3$. Thus the high-volume cubic-lc branch must retain a nonzero formal obstruction; torsion alone cannot be promoted to a fibration.

## A sharper uniform jet cost

Define

$$
J_N(j)=\sum_{m=0}^{j-1}h^0(C,\operatorname{Sym}^mN^*).
$$

For split $P$ of exact finite order $n\ge2$, direct monomial counting gives

$$
J_N(j)=\left\lceil\frac j2\right\rceil+
2\sum_{k=1}^{\lfloor(j-1)/n\rfloor}
\left(\left\lfloor\frac{j-1-kn}{2}\right\rfloor+1\right).
\tag{10}
$$

For nontorsion split $P$, or indecomposable $\mathscr F_2\otimes P$ with nontrivial two-torsion $P$, it equals $\lceil j/2\rceil$. Comparing every summand of (10) with the $n=2$ case gives the uniform bound

$$
J_N(j)\le\left\lceil\frac j2\right\rceil^2.
\tag{11}
$$

Suppose every complete base point is reduced and has a smooth elliptic witness satisfying (1). Summing the actual leading-jet estimate (2) at those points, including the ordinary three-dimensional first-jet target for $j=0$, gives

$$
\boxed{\dim W_j\ge r-\Delta\left\{\frac{j(j+3)}2+\left\lceil\frac j2\right\rceil^2\right\}.}
\tag{12}
$$

For even $j=2k$, the cost is exactly the upper bound $3\Delta k(k+1)$. If $r/\Delta\ge48$, take

$$
k=\left\lfloor\sqrt{\frac r{3\Delta}}\right\rfloor-1,\qquad j=2k\ge4.
$$

Then $\dim W_j\ge2$ and $j\ge\sqrt{r/(3\Delta)}$. The inherited multiplier-support degree estimate and $r\ge V/6$ give

$$
\boxed{\sum_{C_i\subset\operatorname{Supp}C_j}H C_i\le\frac V{j^2}\le\frac{3V\Delta}{r}\le18\Delta.}
\tag{13}
$$

The sum is over distinct reduced multiplier-support curves. This improves the previous constant $24$ in a slightly smaller numerical range; it does not turn curve degree into complete movable-divisor volume. Formula (10), rather than the uniform bound (11), retains the improvement for large torsion order and nontorsion normal data.

## Remaining geometric step

The new formal-functions result removes nilpotent Artin length in a supplied positive-conormal fibre sector, and the odd-index test restricts the normal representation. Neither produces such a fibre in every residual case. Multiple elliptic cores, nonpositive conormal directions, singular witnesses, thick original base points, and finite Ueda type remain possible. A source-volume argument still needs an actual integral big movable divisor of smaller complete volume, or a valid recovery-threshold estimate.
