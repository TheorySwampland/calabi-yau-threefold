# Reduced conductor in a smooth primitive contraction

Date: 2026-10-27. Status: a new conductor inequality for the reduced-conductor subclass, pending separate mathematical review. Smoothness of the ambient threefold enters through intersections of its local Cartier surface branches. The estimate permits the ordinary triple centre and gives the linear cube growth needed by the contraction-finiteness argument. It does not treat every nonreduced conductor over a non-Gorenstein centre.

Followup: [the cDV centre-type theorem](cdv-centre-type-two.md) makes Cohen–Macaulay type at most two automatic and restores $c_2(X)E\ge4(g-1)+2\Delta\ge-4$ for the entire vertical generic-$A_1$ branch, without reduced conductor. The stronger margin $\Delta+4M\ge15\delta/2$ proved here still has its stated subclass hypothesis; a uniform margin above six remains open for arbitrary nonreduced conductor. The horizontal generic-$A_2$ case is separate.

## Result

Use the setup and notation of [the full-fibre conductor theorem](vertical-type-iii-full-fibre-conductor.md#result). Thus

$$
f:X\longrightarrow Y,\qquad E\longrightarrow B,
\qquad \nu:S=E^\nu\longrightarrow E,
\qquad q:S\longrightarrow\widetilde B
\tag{1}
$$

come from a primitive type-III contraction of a smooth projective Calabi–Yau threefold, with general transverse type $A_1$, vertical nonnormality and $-E$ relatively ample. The normalization $S$ is a Du Val conic surface. Its conductor is

$$
D=q^*A,\qquad A=\sum_a m_a a,\qquad M=\deg A.
\tag{2}
$$

Let $g=g(\widetilde B)$, $\delta=p_a(B)-g$, and let $\Delta$ be the singular-conic charge in that theorem.

Suppose that $D$ is reduced. Then

$$
\boxed{\Delta+4M\ge\frac{15}{2}\delta.}
\tag{3}
$$

More precisely, every singular centre germ is seminormal with either two or three branches. A three-branch germ has

$$
\delta_b=2,\qquad M_b=3,\qquad \Delta_b\ge3.
\tag{4}
$$

The assertion allows the two-branch numerical alternative; no exclusion of it is needed for (3). The numerical consequences are

$$
\boxed{
c_2(X)E\ge4(g-1)+3\delta\ge-4,
\qquad
-E^3\le\frac52c_2(X)E+2-2g.
}
\tag{5}
$$

For each fixed polarized threefold $(X,H)$, these imply the required estimate

$$
\boxed{(-E^3)_+\le C_{X,H}H^2E}
\tag{6}
$$

for all exceptional divisors in this subclass. The constant depends on $(X,H)$; this is not a uniform Hodge bound.

The same conclusions hold with a mixture of local centre germs: at each singular point of $B$, it suffices that either the conductor over that point is reduced, or the centre germ is Gorenstein, or the local conductor data already satisfy $\Delta_b+4M_b\ge15\delta_b/2$. In particular, the exact Brown–Wemyss germ can be included in such a mixture.

## Reduced conductor gives a seminormal surface

The exceptional surface $E$ is an integral Cartier divisor in the smooth threefold, so it is Gorenstein and $S_2$. At the generic point of a conductor curve, pass to the algebraic closure of the residue field and complete transversely. This gives a reduced plane-curve singularity. Let $r$ be the number of its branches and $\delta_\perp$ its delta invariant.

Every normalized conductor exponent is one because $D$ is reduced. Gorenstein conductor duality therefore gives

$$
2\delta_\perp=r.
\tag{7}
$$

Every reduced curve singularity satisfies $\delta_\perp\ge r-1$. Thus $r\le2$. The case $r=1$ is incompatible with (7), and consequently

$$
r=2,\qquad \delta_\perp=1.
\tag{8}
$$

The two branches are smooth and meet transversely. Hence $E$ is nodal in codimension one, including the possibility that the two branches are exchanged over the original residue field.

An $S_2$ reduced scheme that is seminormal in codimension one is seminormal. In this situation this can be seen directly: an element of the normalization whose square and cube belong to $\mathcal O_E$ belongs to every height-one localization, by the nodal calculation; the $S_2$ intersection property then puts it in $\mathcal O_E$. This uses the square-and-cube criterion for seminormality, stated in [Stacks, Definition 29.48.1](https://stacks.math.columbia.edu/tag/0EUL). Therefore

$$
\boxed{E\text{ is seminormal}.}
\tag{9}
$$

This step uses the reducedness of the actual normalization conductor, not just its support. A tangential double curve with larger conductor exponent is excluded from the hypothesis.

## Seminormality descends to the actual centre

Put $p=f|_E$. The full-fibre theorem proves

$$
p_*\mathcal O_E=\mathcal O_B.
\tag{10}
$$

Let $B^{\mathrm{sn}}\to B$ be the finite seminormalization. Functoriality of seminormalization gives a factorization

$$
E\longrightarrow B^{\mathrm{sn}}\longrightarrow B,
\tag{11}
$$

because $E$ is seminormal; see [Stacks, Lemma 29.48.7](https://stacks.math.columbia.edu/tag/0EUS). Pushing forward functions in (11) embeds $\mathcal O_{B^{\mathrm{sn}}}$ into $p_*\mathcal O_E=\mathcal O_B$, and the composite with the natural inclusion from $\mathcal O_B$ is the identity. Thus

$$
\boxed{B^{\mathrm{sn}}=B.}
\tag{12}
$$

The same argument works over a neighbourhood of one centre point, so no reducedness assumption at other points is needed for this local conclusion.

For a seminormal complex curve germ with $r_b$ branches, its completed ring is

$$
\widehat{\mathcal O}_{B,b}
=\left\{(f_1,\ldots,f_{r_b})\in
\bigoplus_{i=1}^{r_b}\mathbf C[[s_i]]:
f_1(0)=\cdots=f_{r_b}(0)\right\}.
\tag{13}
$$

In particular,

$$
\delta_b=r_b-1.
\tag{14}
$$

These are the multicross curve singularities of [Stacks, Lemma 53.16.3](https://stacks.math.columbia.edu/tag/0C1X). The three-branch case is the nonplanar union of three coordinate axes, with delta invariant two. It is not the plane ordinary triple point, whose delta invariant is three.

If $r_b\ge2$, the conductor of the curve germ has exponent one on every normalization branch. The pointwise conductor inclusion from the full-fibre theorem then gives $m_{a_i}\ge1$ at every $a_i\in\beta^{-1}(b)$. Reducedness of $D$ forces

$$
m_{a_i}=1,
\qquad F_i=q^{-1}(a_i)\text{ is reduced},
\qquad M_b=r_b.
\tag{15}
$$

Thus every $F_i$ is either a smooth conic or a reduced split conic. With $L=-\nu^*E$, the degree on a smooth whole conic is two, while the degree on each component of a split conic is one.

## The graph of the normalization branches

Work over a sufficiently small analytic neighbourhood of a singular centre point $b$. The normalization discs of the branches of $B$ give local surface branches $E_i$ of $E$, whose normalizations contain the compact conics $F_i$. The images of the $F_i$ cover the fibre of $p$ over $b$.

Two distinct surface branches $E_i,E_j$ that meet at a point meet along a curve. Indeed, they are Cartier divisors in the smooth threefold, so their local intersection has dimension at least one. Such an intersection curve is vertical because the corresponding centre branches intersect only at $b$. Consequently, connectedness of the fibre in (10) implies connectedness of the graph whose vertices are the centre branches and whose edges are their common conductor curves.

At a generic point of an edge curve $C$, the two normalized branches map birationally to $C$, by (8). The line bundle $-E$ is Cartier and relatively ample, so

$$
(-E)C\in\mathbf Z_{>0}.
\tag{16}
$$

A component $R\subset F_i$ mapping to an edge satisfies

$$
LR=(-E)C.
\tag{17}
$$

Each vertex therefore has at most two incident edges, counted with multiplicity. There are two useful refinements.

* If $F_i$ is smooth and shares its image with another branch, then $(-E)C=2$. Equation (17) forces the partner fibre to be a smooth whole conic as well. The two vertices use their entire conductor fibres and form a connected component of the graph.
* If the smooth $F_i$ supplies both normalized sheets over its image, its map to that image has degree two. This uses the whole fibre for a self-identification. That vertex cannot meet a different centre branch, because a point of meeting would force a common curve and a third sheet generically.

It follows that whenever $r_b\ge3$, all $F_i$ are split, every component maps birationally to a conductor curve shared with a different centre branch, and the connected graph is a cycle. A component of a split conic cannot supply a degree-two self-identification: its $L$-degree is one, contradicting (16).

Suppose this cycle had at least four vertices. At one vertex $i$, let $j,k$ be its two neighbours. The two components of the conic $F_i$ meet at a point. Their image is a point of all three surface branches $E_i,E_j,E_k$. Since $E_j$ and $E_k$ are Cartier divisors in a smooth threefold, they must also share a vertical curve. This curve cannot be either of the two original edges, because (8) allows only two sheets at its generic point. It supplies a new edge between $j$ and $k$, contradicting valency two in a cycle of length at least four.

Therefore

$$
\boxed{r_b\le3.}
\tag{18}
$$

This graph argument uses the smooth ambient threefold. It would fail if distinct local Weil surface branches could meet only at an isolated singular point of the ambient space.

## The local numerical charge

For $r_b=2$, equations (14)–(15) give $\delta_b=1$, $M_b=2$, and hence

$$
\Delta_b+4M_b\ge8>\frac{15}{2}\delta_b.
\tag{19}
$$

For $r_b=3$, all three normalized conics are split. Each split fibre contributes at least one to the singular-conic charge, including when its normal surface has a Du Val singularity at the component intersection. Thus

$$
\delta_b=2,\qquad M_b=3,\qquad\Delta_b\ge3,
\qquad
\Delta_b+4M_b\ge15=\frac{15}{2}\delta_b.
\tag{20}
$$

At a smooth centre point, $\delta_b=0$ and both charges are nonnegative. Summing (19)–(20) proves (3).

The [ordinary triple-centre primitive contraction](ordinary-triple-centre-primitive-contraction.md) has exactly

$$
(\Delta_b,M_b,\delta_b)=(3,3,2).
\tag{21}
$$

It attains the local ratio in (3), while $\Delta_b+4M_b-8\delta_b=-1$. Thus the stronger coefficient-eight conductor inequality cannot be substituted for (3), even in this reduced-conductor smooth primitive setting. That example is projective over an affine target and is not asserted to occur on a compact Calabi–Yau threefold.

## Chern and cube consequence

Set $x=\Delta+4M$. The exact formulas from the full-fibre theorem are

$$
E^3=8(1-g)-x,
\qquad
c_2(X)E=4(g-1)+2x-12\delta.
\tag{22}
$$

Using $x\ge15\delta/2$ gives

$$
c_2(X)E\ge4(g-1)+3\delta.
\tag{23}
$$

Also,

$$
E^3+\frac52c_2(X)E
=2g-2+4x-30\delta
\ge2g-2.
\tag{24}
$$

This proves (5). For a fixed integral ample $H$, compactness of the pseudoeffective slice $H^2D=1$ supplies a constant $C_0$ such that $|c_2(X)D|\le C_0H^2D$ for effective $D$. Since $H^2E$ is a positive integer, (24) yields

$$
(-E^3)_+\le\left(\frac52C_0+2\right)H^2E,
\tag{25}
$$

which is (6). Hence these divisors satisfy the growth hypothesis used in [the positive-sign finiteness reduction](type-iii-positive-sign-finiteness.md), without imposing the stronger coefficient-two cube inequality.

## Mixed local scope

The argument for (20) is local over one centre point. At a Gorenstein centre germ, the earlier conductor inequality $M_b\ge2\delta_b$ gives

$$
\Delta_b+4M_b\ge8\delta_b\ge\frac{15}{2}\delta_b.
\tag{26}
$$

The exact Brown–Wemyss germ has $(\Delta_b,M_b,\delta_b)=(1,4,2)$ and also satisfies the last inequality. Therefore the global estimate holds if every singular centre point is covered by one of these local classes, even when the conductor is nonreduced at the Gorenstein or exact Brown–Wemyss points.

The remaining uncontrolled case is a nonreduced conductor over a non-Gorenstein centre outside the explicitly computed class. Neither seminormal descent nor the graph calculation applies to that case: the exceptional surface can have tangential or cuspidal transverse conductor structure, and its centre can have nontrivial unibranch delta invariant. No assertion that every smooth primitive contraction lies in the covered mixture is made here.
