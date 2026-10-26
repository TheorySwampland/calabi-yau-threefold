# Atomic cohomology on the canonical resolution

Date: 2026-10-27. Status: new transfer to every effective cycle on the actual Du Val resolution, with an all-resolution forest and fixed-component genus consequence, pending separate mathematical review. The image algebra retains the finite discrepancy between a resolution cycle and its actual downstairs scheme. No smooth-neighborhood or lci condition on the downstairs curve is imposed. Downstairs arithmetic genus and an absolute Hodge bound are not inferred.

## Result

Let $X$ be a smooth strict projective Calabi–Yau threefold, and let $H$ be integral nef and big, with

$$
r=h^0(X,H)\ge2,\qquad
h^0(X,H-A)\le1\quad(A>0\text{ effective}).
\tag{1}
$$

Let $S\in|H|$ be integral normal Du Val, and let

$$
\pi:\widetilde S\longrightarrow S,\qquad
K=K_{\widetilde S}=\pi^*(H|_S),\qquad K^2=V=H^3.
\tag{2}
$$

For every effective divisor $W$ on $\widetilde S$, define the rank of actual ambient restriction by

$$
\rho_W=\dim\operatorname{im}
\bigl[H^0(X,H)\longrightarrow H^0(W,K|_W)\bigr].
\tag{3}
$$

Then

$$
\boxed{2\rho_W<r-1\quad\Longrightarrow\quad H^1(W,K|_W)=0.}
\tag{4}
$$

In particular, $2h^0(W,K|_W)<r-1$ is sufficient. The divisor $W$ can be nonreduced, can contain exceptional components, and can meet every exceptional locus of $\pi$.

Assume $r\ge4$. Every positive-degree integral curve $C\subset\widetilde S$ satisfies

$$
\boxed{KC>0\quad\Longrightarrow\quad h^0(C,K|_C)\ge1.}
\tag{5}
$$

Write $|K|=|M|+Z$ for the complete canonical moving part and exact fixed divisor. Every positive-degree integral fixed component satisfies

$$
\boxed{C\subset\operatorname{Supp}Z,\quad KC>0
\quad\Longrightarrow\quad p_a(C)\le KC.}
\tag{6}
$$

Select any distinct integral fixed components $C_i$ with $h^0(C_i,K|_{C_i})=1$. Their intersection multigraph on $\widetilde S$ is a forest, every edge has weight one, and no three selected components meet. Every reduced subunion $D$ satisfies

$$
\boxed{h^0(D,K|_D)=b_0(D),}
\tag{7}
$$

where $b_0(D)$ is its number of connected components. All null fixed components are eligible for this selection.

For an actual nonfibred minimum selector in the established range $V\ge730$, every connected reduced union of selected components further satisfies

$$
\boxed{KD\le2.}
\tag{8}
$$

Thus a fixed integral component of degree at least three satisfies the stronger $p_a(C)\le KC-1$. These assertions concern the actual curves and arithmetic genera on $\widetilde S$. A strict transform can partially normalize its downstairs image, so (6) is not a statement about the downstairs arithmetic genus.

## The image algebra of an arbitrary cycle

Du Val singularities are rational, so

$$
\pi_*\mathcal O_{\widetilde S}=\mathcal O_S,\qquad
R^1\pi_*\mathcal O_{\widetilde S}=0.
\tag{9}
$$

Every fibre of $\pi$ has dimension at most one. [Stacks, Lemma 69.22.9](https://stacks.math.columbia.edu/tag/0A4T) gives vanishing of a proper coherent higher direct image in degrees above the fibre dimension. Applied here, it gives $R^2\pi_*\mathcal O_{\widetilde S}(-W)=0$. Pushing forward

$$
0\longrightarrow\mathcal O_{\widetilde S}(-W)
\longrightarrow\mathcal O_{\widetilde S}
\longrightarrow\mathcal O_W\longrightarrow0
\tag{10}
$$

therefore gives

$$
\boxed{R^1\pi_*\mathcal O_W=0.}
\tag{11}
$$

The proper pushforward $F_W=\pi_*\mathcal O_W$ is a coherent $\mathcal O_S$-algebra. Define an actual closed subscheme $Z_W\subset S\subset X$ by its image algebra:

$$
\mathcal O_{Z_W}
=\operatorname{im}\bigl[\mathcal O_S\longrightarrow F_W\bigr].
\tag{12}
$$

Its defining ideal is the kernel of this algebra map. The scheme has dimension at most one, since the map is zero outside $\pi(W)$. Over the smooth locus of $S$, $\pi$ is an isomorphism and the map in (12) is surjective. Consequently

$$
0\longrightarrow\mathcal O_{Z_W}
\longrightarrow F_W\longrightarrow T_W\longrightarrow0,
\qquad\dim\operatorname{Supp}T_W=0.
\tag{13}
$$

The finite module $T_W$ is retained; it is not assumed to vanish. Twisting by $H|_S$, projection formula and (11) give

$$
\begin{aligned}
H^0(Z_W,H|_{Z_W})&\hookrightarrow H^0(W,K|_W),\\
H^1(Z_W,H|_{Z_W})&\twoheadrightarrow H^1(W,K|_W).
\end{aligned}
\tag{14}
$$

For the second statement, the long sequence of (13) is surjective onto $H^1(S,F_W\otimes H|_S)$ because $T_W$ has no first cohomology. Leray and (11) identify that target with $H^1(W,K|_W)$.

The ambient restriction map factors through the first injection in (14), so its rank on $Z_W$ is exactly $\rho_W$. The [section-atomic scheme theorem](section-atomic-serre-cohomology.md#result) makes the source of the second map in (14) zero when $2\rho_W<r-1$. This proves (4).

This construction uses a quotient of the actual structure sheaf of $S$. It neither treats $W$ itself as an embedded curve in $X$ nor assumes that a fixed cycle on the resolution has descended unchanged.

## Fixed-subcycle vanishing

Strictness and nef-big vanishing give $H^1(S,\mathcal O_S)=0$ from the divisor sequence. Rationality then gives $q(\widetilde S)=0$. The same divisor sequence identifies

$$
H^0(X,H)/\mathbf C s
\simeq H^0(S,K_S)
\simeq H^0(\widetilde S,K),
\tag{15}
$$

where $s$ defines $S$. Thus every ambient section vanishes on every divisor $D\le Z$, with its full multiplicity. Its rank $\rho_D$ is zero, and (4) gives

$$
\boxed{H^1(D,K|_D)=0\qquad(0\le D\le Z).}
\tag{16}
$$

This also follows directly on the regular surface: $h^0(\widetilde S,D)=1$ for a fixed subcycle, so the sequence for $D$ gives $H^0(D,\mathcal O_D(D))=0$, which is dual to the group in (16). The transfer is needed below for doubles which need not remain in the canonical fixed part.

## Effectivity from an actual double upstairs

Let $C\subset\widetilde S$ be integral with $e=KC>0$, and suppose $h^0(C,K|_C)=0$. Its actual restriction rank is then zero, so (4) gives $H^1(C,K|_C)=0$. Riemann–Roch and adjunction on the smooth surface imply

$$
p_a(C)=e+1,\qquad C^2=e.
\tag{17}
$$

The actual double $2C$ on $\widetilde S$ has

$$
0\longrightarrow\mathcal O_C(K-C)
\longrightarrow\mathcal O_{2C}(K)
\longrightarrow\mathcal O_C(K)\longrightarrow0.
\tag{18}
$$

The left line bundle has degree $e-C^2=0$. A degree-zero line bundle on an integral projective curve has at most one section: a nonzero section is injective from $\mathcal O_C$, and its zero-dimensional cokernel has length equal to the degree. Hence

$$
h^0(2C,K|_{2C})\le1,\qquad
\chi(2C,K|_{2C})
=\frac{2KC-(2C)^2}{2}=-e<0.
\tag{19}
$$

Thus its first cohomology is nonzero. But $2h^0(2C,K|_{2C})\le2<r-1$ for $r\ge4$, contradicting (4). This proves (5), without any lci hypothesis on the downstairs image of $C$.

For a positive-degree integral fixed component, combine (5) with (16). Riemann–Roch gives $p_a(C)=e+1-h^0(C,K|_C)\le e$, proving (6). An integral null component has $C^2<0$ by Hodge index and $p_a(C)=1+C^2/2\ge0$ by adjunction. Therefore it is a smooth rational $(-2)$-curve, and its degree-zero canonical restriction has one section. Such components may all be included in the selected configuration.

## The full-resolution forest

Let $C_i$ be the selected fixed components, and put $e_i=KC_i\ge0$. Equations (16) and $h^0(C_i,K|_{C_i})=1$ give

$$
p_a(C_i)=e_i,\qquad C_i^2=e_i-2.
\tag{20}
$$

For a reduced subunion $D=\sum_{i\in I}C_i$, write

$$
t=|I|,\qquad f=KD,\qquad
E=\sum_{\substack{i<j\\i,j\in I}}C_iC_j.
$$

The full intersection multiplicities are retained. Adjunction and (16) give

$$
D^2=f-2t+2E,\qquad
h^0(D,K|_D)=\chi(D,K|_D)=t-E\ge0.
\tag{21}
$$

Regard an intersection of weight $w$ as $w$ parallel edges. If the multigraph had a cycle, take the vertices of that cycle and their induced connected subgraph. Every weighted valence is at least two, so $E\ge t$. Equation (21) forces equality and hence weighted valence exactly two at each vertex. Thus

$$
h^0(D,K|_D)=0,\qquad D^2=f,\qquad
\deg((K-D)|_{C_i})=e_i-(e_i-2)-2=0.
\tag{22}
$$

A line bundle of degree zero on every component of a connected reduced projective curve has at most one section. A section nonzero on one integral component is nowhere zero there; agreement at intersection points forces nonzero restriction on each adjacent component, and connectivity propagates this to all components. The section then trivializes the line bundle.

The double sequence for $D$, together with (22), therefore gives

$$
h^0(2D,K|_{2D})\le1,\qquad
\chi(2D,K|_{2D})=\frac{2KD-4D^2}{2}=-f.
\tag{23}
$$

If $f>0$, its first cohomology is nonzero, contradicting (4) because $r\ge4$. If $f=0$, (22) gives a nonzero effective divisor with $KD=D^2=0$, contradicting negative definiteness on the orthogonal complement of the nef-big class $K$. Both cases exclude the cycle.

The multigraph is a forest. A weight of at least two would give parallel-edge cycles. Intersection length one on a smooth surface makes the two local equations a regular parameter pair, so every meeting is a transverse intersection at smooth points of both components. Three components through one point would create a triangle. Finally $E=t-b_0(D)$ for every subforest, and (21) proves (7).

This extends the [previous forest proof](atomic-selector-curve-effectivity.md#a-forest-of-one-section-base-components) across the entire Du Val exceptional locus. The double is used on the resolution and tested through its actual image algebra (12); it is not asserted to descend as a Cartier double.

## Degree of a connected configuration

In the actual nonfibred minimum-selector range $V\ge730$, the [all-Chern fixed-degree estimate](low-chern-quartic-ring-interface.md#the-defect-and-fixed-degree-estimate) gives

$$
a=KZ\le\frac{3\beta}{5}\le\frac{3V}{10}+6.
\tag{24}
$$

For a connected reduced selected union $D$, one has $0\le f=KD\le a$ and, by (21), $D^2=f-2$. Hodge index yields

$$
f^2\ge V(f-2).
\tag{25}
$$

But (24) gives $f<V-2$. If the integer $f$ were at least three, it would belong to $[3,V-3]$. The convex polynomial $f^2-Vf+2V$ is at most its endpoint value $9-V<0$ on this interval, contradicting (25). Thus $f\le2$, proving (8).

In particular, a single fixed integral component with $h^0(C,K|_C)=1$ has degree at most two. For degree at least three, (5) then improves to $h^0(C,K|_C)\ge2$, and (16) gives $p_a(C)\le KC-1$.

The forest may have arbitrarily many disjoint connected configurations, and its null trees have no rank bound here. Components with two or more intrinsic canonical sections are outside the selected forest. The result controls actual resolution geometry without bounding the full canonical moving defect or the unrestricted Hodge sum.
