# Null attachment and multiplicity of a one-section fixed component

Date: 2026-10-27. Status: new classification of the null attachment, with actual downstairs lci structure, pending separate mathematical review. In the established large-volume minimum-selector branch, every positive-degree fixed component with one intrinsic canonical section is an arithmetic-genus-one curve, isolated from the null locus or attached to the end of one $A_n$ chain. The three other attachment patterns produce actual nef genus-two cycles and are excluded by the ideal-power theorem. Neither the remaining chain length nor the fixed multiplicity is bounded here.

## Result

Let $X,H$ be the actual nonfibred minimum-selector source with $V=H^3\ge730$. Let $S\in|H|$ be a general normal Du Val member, and write

$$
\pi:\widetilde S\longrightarrow S,\qquad
K=K_{\widetilde S}=\pi^*(H|_S),\qquad
|K|=|M|+Z.
\tag{1}
$$

The moving divisor $M$ is nef and big. The [canonical-resolution theorem](atomic-canonical-resolution-transfer.md) makes the selected fixed components with $h^0(C,K|_C)=1$ a forest; each connected selected union has canonical degree at most two. All null fixed components belong to this selection.

Then every positive-degree selected component $E$ satisfies

$$
\boxed{KE=1,\qquad E^2=-1,\qquad p_a(E)=1.}
\tag{2}
$$

Its entire connected selected union consists of $E$ alone or of

$$
\boxed{E-R_1-R_2-\cdots-R_n,\qquad
R_i^2=-2,\quad KR_i=0,\quad n\ge1,}
\tag{3}
$$

with exactly the displayed transverse intersections of multiplicity one. In particular, $E$ meets at most one connected null configuration, and meets that configuration at an end.

Let $\overline E=\pi(E)\subset S\subset X$. Then

$$
\boxed{E\xrightarrow{\ \sim\ }\overline E,\qquad
\overline E\text{ is an integral lci curve in }X,\qquad
H\overline E=p_a(\overline E)=h^0(\overline E,H|_{\overline E})=1.}
\tag{4}
$$

The curve is a closed subscheme of the actual complete base. It is smooth at every singular point of $S$ that it meets; it can retain an intrinsic singularity elsewhere. Thus the downstairs arithmetic genus in (4) is justified, rather than replaced silently by that of a strict transform.

The [one-section base-curve theorem](one-section-base-curve-obstruction.md#result) consequently applies to every such $\overline E$. If its generic base multiplicity is one, its actual first normal-jet space has dimension two and its cokernel in $N^*_{\overline E/X}\otimes H|_{\overline E}$ has length exactly two. Higher generic multiplicity remains possible.

## Every adjacent null curve is fixed

An integral $K$-null curve $R$ on $\widetilde S$ is a smooth rational $(-2)$-curve, by nef-big Hodge index and adjunction. Its canonical restriction is trivial. If it meets any fixed component, every canonical section vanishes at that intersection point. Its restriction to $R$ is constant and hence zero. Therefore

$$
\boxed{R\cdot\operatorname{Supp}Z>0\quad\Longrightarrow\quad R\subset\operatorname{Supp}Z.}
\tag{5}
$$

The same argument propagates through an entire connected null configuration. All its components have one canonical section and are part of the selected forest.

The intersection form on the null lattice is negative definite. Its $(-2)$ roots are finite in number, and distinct null curves have distinct classes. The connected null configurations are the usual finite ADE trees. In particular, the forest theorem prevents a fixed positive component from meeting two vertices of the same connected null configuration: the null path between them would complete a cycle.

## The degree-two alternative is excluded

The [degree-two chain analysis](degree-two-fixed-chain-residual-vanishing.md) identifies a connected selected union of total canonical degree two as either one integral genus-two component or a chain joining two degree-one genus-one ends through null curves. Its reduced divisor is nef, one-connected, and has square zero. It is orthogonal to every Du Val exceptional curve, so it descends to an actual Cartier divisor on $S$.

The [nef genus-two cycle exclusion](atomic-nef-genus-two-cycle-exclusion.md) excludes every such cycle in this source range, including nonreduced cycles. The section requirement there is $h^0(X,H)\ge12$, whereas nef Riemann–Roch here gives $h^0(X,H)\ge V/6>12$. Thus every connected selected union with positive degree has degree exactly one, and contains one component $E$ as in (2). Its remaining components are null.

For comparison, the null-disjointness of an integral degree-two component can be seen directly. Such a component has $C^2=0$, $KC=2$. If a null curve $R$ met it, then

$$
(2C+R)^2=4CR-2\ge2,\qquad K(2C+R)=4,
\tag{6}
$$

contradicting Hodge index for $V>8$. Thus its image is already in the smooth locus of $S$, and the separate [integral genus-two obstruction](one-section-base-curve-obstruction.md#the-degree-two-fixed-component) applies.

## An inverse-Cartan bound

Consider the connected selected union containing the degree-one component $E$. Let $A$ be the block-diagonal positive Cartan matrix of all null configurations meeting $E$, and let $v_j=ER_j$. By the forest theorem, each nonzero entry of $v$ is one, and each connected Cartan block has at most one such entry.

Put $u=A^{-1}v$ and form the rational divisor

$$
P=E+\sum_j u_jR_j,\qquad
q=v^{\mathsf T}A^{-1}v.
\tag{7}
$$

It is orthogonal to every listed null curve, and

$$
KP=1,\qquad P^2=-1+q.
$$

Hodge index therefore gives

$$
\boxed{q\le1+\frac1V.}
\tag{8}
$$

The inverse matrices are recorded in [Bertsch–Gyenge–Szendrői, arXiv:2310.14361v4, Appendix A, p. 23](https://arxiv.org/pdf/2310.14361v4#page=23). The needed diagonal data are

$$
(A_n^{-1})_{jj}=\frac{j(n+1-j)}{n+1},
\qquad
(D_n^{-1})_{jj}=
\begin{cases}
j,&1\le j\le n-2,\\
n/4,&j=n-1,n.
\end{cases}
\tag{9}
$$

Here the $D_n$ chain $1,\ldots,n-2$ forks to the last two vertices. The least diagonal entries for $E_6,E_7,E_8$ are respectively $4/3,3/2,2$.

These data give a uniform gap: any sum of allowed attachment contributions exceeding one is at least $7/6$. Indeed an $A_n$ end contributes $n/(n+1)\ge1/2$; the smallest larger end contribution is $2/3$. A non-end $A_n$ contribution is one only at the middle of $A_3$, and otherwise is at least $6/5$. A $D_n$ contribution is one at the long end, including all three equivalent ends of $D_4$, and every other one is at least $5/4$. The exceptional types are larger still. Three attached configurations already contribute at least $3/2$.

Since $V>6$, (8) leaves precisely the following necessary possibilities.

| Null attachment to $E$ | $q$ | Intersection form of the full union |
| --- | --- | --- |
| None | $0$ | Negative definite |
| One $A_n$, at an end | $n/(n+1)$ | Negative definite |
| Two disjoint $A_1$ curves | $1$ | Negative semidefinite |
| One $A_3$, at its middle | $1$ | Negative semidefinite |
| One $D_n$, at the long end | $1$ | Negative semidefinite |

The table is a classification of necessary graph possibilities, not an existence assertion.

## The semidefinite graph produces an actual forbidden cycle

In each of the last three rows, twice the divisor in (7) is an integral primitive effective divisor $Q$. More explicitly,

$$
\begin{array}{c|l}
\text{Attachment}&Q\\ \hline
2A_1&2E+R_1+R_2\\
A_3\text{ middle}&2E+R_1+2R_2+R_3\\
D_n\text{ long end}&2E+2\sum_{i=1}^{n-2}R_i+R_{n-1}+R_n .
\end{array}
\tag{10}
$$

In the $A_3$ row, $E$ meets $R_2$. In the $D_n$ row it meets $R_1$, with indexing as in (9). Direct intersection gives

$$
Q E=Q R_i=0,\qquad
Q^2=0,\qquad KQ=2,\qquad p_a(Q)=2.
\tag{11}
$$

Every other integral curve meets $Q$ nonnegatively, so $Q$ is nef. Every null curve meeting its support belongs to the already included null configurations by (5); hence $Q$ is orthogonal to all null curves, including every $\pi$-exceptional curve.

The full intersection matrix in each row has one-dimensional kernel generated by the positive primitive coefficient vector of $Q$. For any proper nonzero integral subcycle $A<Q$, it follows that $A^2<0$: equality would make $A$ a rational multiple of $Q$, impossible for an integral proper subcycle when the kernel vector is primitive. Therefore

$$
A(Q-A)=-A^2>0\qquad(0<A<Q),
\tag{12}
$$

so $Q$ is one-connected, with its entire nonreduced structure retained.

The [Cartier descent theorem](degree-two-fixed-chain-residual-vanishing.md#cartier-descent) now produces an actual effective Cartier divisor $\overline Q$ on $S$, with $\pi^*\overline Q=Q$ and matching structure-sheaf cohomology. In particular $\overline Q$ is an lci curve in the smooth threefold $X$. The [nef genus-two cycle theorem](atomic-nef-genus-two-cycle-exclusion.md) excludes it. This eliminates all three semidefinite rows of the table independently of the multiplicity of $E$ in $Z$.

Only the empty attachment and the end of one $A_n$ chain remain, proving (3). The argument constructs the curve needed by the ideal-power obstruction; it does not substitute a numerical kernel vector for an ambient scheme.

## The end curve descends without a genus correction

The exceptional locus of $\pi$ that meets $E$ is either empty or an $A_k$ initial segment of the chain in (3). It cannot branch or meet $E$ more than once. The meeting is transverse at a smooth point of $E$ and away from the intersection of two exceptional curves, by the forest theorem.

An end chart of the minimal resolution of

$$
xy=z^{k+1}
$$

has smooth coordinates $(a,b)$ and map

$$
x=b,\qquad y=a^{k+1}b^k,\qquad z=ab,
\tag{13}
$$

with the end exceptional curve given by $b=0$. This chart covers that end away from its adjacent exceptional intersection; for $A_1$, the symmetric chart with $x,y$ exchanged covers the remaining point. One can check the chart directly in the usual resolution atlas

$$
x=u^{j+1}v^j,\qquad
y=u^{k-j}v^{k+1-j},\qquad z=uv,
\qquad0\le j\le k,
\tag{14}
$$

whose consecutive coordinate changes are $u'=v^{-1}$, $v'=uv^2$.

Transversality makes $b$ a local parameter on $E$. Equation (13) then makes the ambient coordinate $x$ a local parameter on its image. Thus that image is smooth and $E\to\overline E$ is locally an isomorphism at the contracted fibre. Away from these points, $\pi$ is already an isomorphism. This proves the global isomorphism in (4).

At a point of $\overline E$ where $S$ is smooth, the curve is Cartier on the smooth surface, hence lci in $X$. At a singular point of $S$ on $\overline E$, the curve itself is smooth by the preceding chart, and a smooth curve in a smooth threefold is lci. Therefore the lci statement holds everywhere. Canonical pullback identifies its line bundle and section space with $K|_E$, proving the numerical and cohomological assertions in (4).

Every ambient first section vanishes generically on $\overline E$ and hence on its whole integral scheme. Thus $\overline E$ is an actual closed subscheme of the complete base, and the first-jet theorem cited after (4) applies without an additional downstairs lci hypothesis.

## The remaining multiplicity inequality

The surviving chain does impose exact inequalities on its multiplicities, but these do not supply an absolute bound. Write

$$
Z=mE+\sum_{i=1}^n b_iR_i+Z_{\mathrm{out}},
\qquad m,b_i\in\mathbf Z_{>0},
\tag{15}
$$

where $Z_{\mathrm{out}}$ contains none of the listed components. Put $b_0=m$, $b_{n+1}=0$, $u_i=Z_{\mathrm{out}}R_i\ge0$, and $u_0=Z_{\mathrm{out}}E\ge0$. Nefness of $M=K-Z$ gives

$$
\boxed{
2b_i\ge b_{i-1}+b_{i+1}+u_i\quad(1\le i\le n),
\qquad b_1+u_0\le m+1.
}
\tag{16}
$$

In particular, inverse positivity for the $A_n$ Cartan matrix yields

$$
\boxed{
b_i\ge
\left\lceil\frac{m(n+1-i)}{n+1}\right\rceil.
}
\tag{17}
$$

Equivalently the integral slopes $b_{i-1}-b_i$ are nondecreasing along the chain, with successive increase at least $u_i$. This records the full null multiplicity forced by the actual fixed degree-one component; it does not replace the scheme by its reduced support.

The abstract inequalities allow arbitrarily large $m$ and $n$; for instance the numerical choice $b_i=m$ for all $i$, with $u_i=u_0=0$, satisfies (16). This is only a witness that these inequalities alone cannot finish the bound, not a claim of Calabi–Yau realizability.

## All-thickness cohomology on the surviving chain

There is an exact reason why further use of $K$-twisted vanishing on cycles supported inside this chain cannot bound its multiplicity. Let

$$
D=mE+\sum_{i=1}^n a_iR_i\ne0,\qquad
m,a_i\in\mathbf Z_{\ge0},\qquad a_{n+1}=0
\tag{18}
$$

be any effective cycle on the chain, without a nefness or fixed-part hypothesis. Direct expansion of the intersection matrix gives

$$
D^2=-\left((m-a_1)^2+
\sum_{i=1}^n(a_i-a_{i+1})^2\right).
\tag{19}
$$

Set $c_0=m-a_1$ and $c_i=a_i-a_{i+1}$ for $1\le i\le n$. They are arbitrary integers constrained by $\sum_i c_i=m$, and $KD=m$. Adjunction yields

$$
\boxed{
p_a(D)=1-\frac12\sum_{i=0}^n c_i(c_i-1)\le1.
}
\tag{20}
$$

Each integer summand $c_i(c_i-1)$ is nonnegative. If $m=0$, their sum cannot be zero unless all $c_i=0$, which would make $D=0$: zero summands would give $c_i\in\{0,1\}$, and their sum is zero. Thus a nonzero pure null cycle satisfies $p_a(D)\le0$.

Every nonzero effective subcycle $A\le D$ consequently satisfies

$$
KA>2p_a(A)-2.
\tag{21}
$$

For $KA>0$, use $p_a(A)\le1$; for $KA=0$, use $p_a(A)\le0$. The [all-subcurve duality criterion](thick-base-residual-section-comparison.md#a-criterion-retaining-every-thick-subcurve) therefore gives

$$
\boxed{H^1(D,K|_D)=0
\quad\text{for every effective cycle supported on the surviving chain}.}
\tag{22}
$$

This vanishing is now a consequence of the intersection form alone. It holds for all multiplicities, including cycles beyond the actual fixed divisor. The isolated case $n=0$ has the same calculation $D^2=-m^2$ and the same conclusion.

Equation (22) does not bound $H^1(D,\mathcal O_D)$: its Euler characteristic and its nilpotent global functions are different data. It also does not concern arbitrary ambient thickenings in the second normal direction. The classification removes every $D$ or exceptional-type attachment and every branching positive block; future progress must control the remaining $A_n$ chain, actual ambient base structure, or untwisted cohomology by an additional mechanism.

No bound for the number of disjoint chains, the full canonical moving defect, or the unrestricted Hodge sum is obtained here.
