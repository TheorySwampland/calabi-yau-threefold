# Nodal flat and the cost of a null-prime removal

Date: 2026-10-25. Status: new scoped deduction, pending separate mathematical review. For an existing projective nodal small contraction, every flat of its exceptional-curve matroid becomes a projective contraction after flops, and exactly the cyclic flats have smoothable targets. This supplies actual projective eligibility for any circuit carrying a nonzero null-prime label. It does not bound the cost by the number of null primes: the proposed quotient by orthogonal node directions can discard an arbitrarily large, nonsmoothable independent part.

## Geometric criterion

Let $X$ be a smooth strict projective Calabi–Yau threefold and let

$$
p:X\longrightarrow Z
\tag{1}
$$

be a projective small contraction whose singularities are exactly $N$ ordinary double points. Write $C_i$ for the exceptional curves and

$$
V=N_1(X/Z)_{\mathbf Q},\qquad c_i=[C_i]\in V.
\tag{2}
$$

The $c_i$ are nonzero and span $V$. Their rational vector matroid is denoted by $M$. For a subset $F\subseteq\{1,\ldots,N\}$, write $S_F=\operatorname{span}\{c_i:i\in F\}$ and $r(F)=\dim S_F$. The subset is a **flat** if

$$
F=\{i:c_i\in S_F\}.
\tag{3}
$$

A flat is **cyclic** if every one of its elements belongs to a circuit contained in it, or equivalently if the restriction $M|F$ has no coloop. These definitions refer to linear dependence of the actual global curve classes.

**Proposition.** Across the projective flop models over the fixed $Z$:

* The supports of projective small partial contractions are exactly the nonempty flats $F$ of $M$.
* Such a contraction has a smoothable target exactly when $F$ is cyclic.
* For a cyclic flat, the smoothing can be chosen projective, and its smooth fibre $T_F$ satisfies

$$
\boxed{
\Delta h^{1,1}=-r(F),\qquad
\Delta h^{2,1}=|F|-r(F),\qquad
\Delta S=|F|-2r(F),\quad S=h^{1,1}+h^{2,1}.
}
\tag{4}
$$

The proposition allows a flat that is not a union of matroid connected components. It therefore extends the projective exposure used in [nodal-matroid-geometric-factorization.md](nodal-matroid-geometric-factorization.md).

Suppose additionally that (1) is over a carried ample model $Y$ with null primes $E_1,\ldots,E_e$, and define

$$
\Lambda:V\longrightarrow\mathbf Q^e,\qquad
v\longmapsto(E_1v,\ldots,E_ev).
\tag{5}
$$

Then a cyclic flat with $\Lambda(S_F)\ne0$ gives an actual null-prime removal. In the scope of the [small-transition specialization theorem](small-transition-null-prime-decrease.md), the continued null-prime count satisfies

$$
e_{T_F}\le e-\operatorname{rank}(\Lambda|_{S_F}).
\tag{6}
$$

The same theorem supplies preservation of the carried Hilbert polynomial and, under its stated high-volume and nonfibred hypotheses, preservation of the actual minimum. No uniform upper bound for the loss $\max\{2r(F)-|F|,0\}$ follows from (6).

## Projective exposure of every flat

Put $W=N^1(X/Z)_{\mathbf R}=V_{\mathbf R}^*$. Because $p$ is small, every relative divisor class is movable. The global divisor-MMP argument in [nonordinary-small-face-orthogonality.md](nonordinary-small-face-orthogonality.md#global-visibility-of-a-local-wall) gives a projective smooth flop model on which any rational class is nef and semiample over $Z$.

In the present nodal case, the complete relative fan is the hyperplane arrangement

$$
\{c_i^\perp\subset W:1\le i\le N\}.
\tag{7}
$$

This is the $A_1$ case of [Nabijou–Wemyss, Remark 2.4 and Theorem 4.4](https://arxiv.org/pdf/2109.13289). Restriction to the global divisor space determines which combinations of the local small resolutions are projective. Under the marking of $V$, changing the local resolution only replaces $c_i$ by $-c_i$, so the matroid and its flats do not change.

Fix a flat $F$. Choose a rational class

$$
D\in S_F^\perp\setminus\bigcup_{i\notin F}c_i^\perp.
\tag{8}
$$

Such a class exists: each excluded hyperplane is proper in $S_F^\perp$, by the flat property. If $F$ is the whole ground set, take $D=0$.

Run the global $D$-MMP over $Z$ and take the semiample contraction on its nef endpoint:

$$
X_D\xrightarrow{q_F}Z_F\longrightarrow Z.
\tag{9}
$$

The zero-degree curves are exactly those in $F$. Thus $q_F$ is small, has relative rank $r(F)$, and has exactly the nodes indexed by $F$. Both maps are projective, and $X_D$ is projective. This is a global construction; no arbitrary choice of local small resolutions is asserted to glue projectively.

Conversely, a projective partial contraction on any flop model has a supporting rational semiample class $D$. Its contracted index set is $F=\{i:Dc_i=0\}$. If $c_j\in S_F$, then $Dc_j=0$, so $j\in F$. Hence $F$ is a flat. This proves the first assertion.

## Smoothability and circuit closure

By the nodal smoothing criterion, the target of (9) smooths if and only if the relation space among its exceptional classes contains a vector with every coordinate nonzero. The criterion and unobstructedness are stated in [Rollenske–Thomas, Theorems 1.2–1.3 and the discussion preceding them](https://arxiv.org/pdf/0810.0141#page=2); a current general treatment is [Friedman–Laza, Theorems 0.1 and 0.8](https://arxiv.org/html/2203.04823v7).

Over $\mathbf Q$, a relation space contains such a vector exactly when none of its coordinate functionals is identically zero. That condition says precisely that $M|F$ has no coloop. Sign changes from flops have no effect on it. Projectivity of the smoothing follows by extending an ample line bundle on $Z_F$, using $H^2(Z_F,\mathcal O_{Z_F})=0$. Formula (4) is the conifold case of [Rossi, Theorem 3.1 and Remark 3.3](https://arxiv.org/pdf/1001.0457#page=10).

Now let $C$ be a circuit and set $F=\operatorname{cl}_M(C)$. Its rank is $|C|-1$. Each additional element $j\in F\setminus C$ belongs to the span of $C$, so a minimal expression of $c_j$ in that span gives a circuit containing $j$ and supported in $C\cup\{j\}$. Every element of $F$ therefore belongs to a circuit contained in $F$. Thus $F$ is cyclic and

$$
\Delta S=|F|-2(|C|-1)\ge 2-|C|.
\tag{10}
$$

If $\Lambda$ is nonzero on one class of $C$, this is an actual removal with additive Hodge cost at most $|C|-2$. The closure can improve the estimate by contributing further nodes at the same rank.

In particular, a removal over this fixed nodal target exists if and only if some nonzero-labelled node belongs to a circuit. Equivalently, failure of all such removals forces every node with $\Lambda(c_i)\ne0$ to be a coloop of $M$. This criterion concerns unrestricted Hodge cost; primitive and rank-two exhaustion alone only excludes the corresponding smaller circuits.

## Geometric meaning of matroid contraction

For a cyclic flat $F$, the transition (9) can be followed while retaining the remaining nodal curves. They lie in the smooth locus of $Z_F$, remain disjoint, and have normal bundle $\mathcal O_{\mathbf P^1}(-1)^{\oplus2}$. Since its $H^0$ and $H^1$ vanish, each curve persists uniquely in a sufficiently small smoothing.

The morphism $Z_F\to Z$ extends as in [the persistence argument for nodal factorization](nodal-matroid-geometric-factorization.md#the-remaining-contraction-persists). Specifically, extend the pullback of a sufficiently ample line bundle on $Z$. Vanishing of its first cohomology extends a generating set of sections, and generation remains open. The relative section algebra then gives a projective contraction on the smooth fibre, with exactly the remaining ordinary nodes. This argument uses disjointness of the selected nodes from the remaining curves, not the direct-sum hypothesis used elsewhere in that earlier note.

Nodal surgery identifies the new rational curve classes with their images in

$$
H_2(T_F,\mathbf Q)\simeq H_2(X_D,\mathbf Q)/S_F.
\tag{11}
$$

Consequently the relative configuration on the new smooth source represents the matroid contraction $M/F$. Flatness guarantees that no remaining column becomes zero. Thus contraction by a cyclic flat is an actual projective operation, possibly after preliminary flops. Contraction by an arbitrary independent set is a different matter: the corresponding nodal target is not smoothable.

## Circuit inside a mixed small contraction

The circuit-exposure implication also applies when the original small target has nonordinary cDV points. Suppose a circuit $C$ consists of curves over original ordinary nodes, and let $S$ be its span. Choose a generic rational divisor in $S^\perp$, avoiding every restricted local root hyperplane that does not contain $S^\perp$, and run its global divisor MMP. The resulting projective small contraction has exceptional curve space exactly $S$, by the [prescribed-rank argument](nonordinary-small-face-orthogonality.md#face-of-a-prescribed-numerical-rank).

It contracts all original node curves in $C$, with possible sign changes, and may contract additional nodes or nonordinary configurations. Every additional exceptional class lies in $S=\operatorname{span}C$. In particular, each additional node coordinate occurs in a relation with classes from $C$. The circuit itself supplies nonzero coefficients at its own nodes. A generic linear combination of these relations has nonzero coefficient at every node of the new target. The [mixed cDV quotient criterion](mixed-cdv-node-period-obstruction.md) therefore gives an actual projective smoothing.

Its relative rank is $|C|-1$, and its local topological charge is at least $|C|$, from the retained original nodes alone. Hence its Hodge loss is again at most $|C|-2$. Nonzero null-prime pairing on $S$ gives prime decrease. This extends circuit eligibility to a mixed ambient small face without asserting that all its nonordinary fibres can be omitted from the contraction.

## Bounded support of the nonzero label

There is a useful conditional reduction in the nodal case. Assume

$$
\ker\Lambda=\operatorname{span}\{c_j:\Lambda(c_j)=0\},
\qquad k=\operatorname{rank}\Lambda\le e,
\tag{11a}
$$

and fix a basis $c_j$, $j\in B_0$, of this kernel consisting of actual zero-labelled node classes. If a circuit with a nonzero label exists, the projected configuration of the nonzero-labelled columns in $\operatorname{im}\Lambda$ is dependent. Choose a circuit $T$ in that projected configuration. It has at most $k+1\le e+1$ elements.

Lift its relation to $V$ and express the result in the fixed zero-node basis:

$$
\sum_{i\in T}a_i c_i
=\sum_{j\in B_T}b_jc_j,
\qquad a_i,b_j\ne0,\qquad B_T\subseteq B_0.
\tag{11b}
$$

The support $C=T\cup B_T$ is itself a circuit. Indeed, any dependence supported there must use a member of $T$, because the zero-node basis is independent. Its image under $\Lambda$ is then a dependence on the projected circuit $T$, so it uses every member of $T$ and has coefficients proportional to the $a_i$. Uniqueness of the expression in the basis $B_0$ forces every member of $B_T$ as well.

Thus there is an actual circuit removal whose defining circuit contains at most $e+1$ nonzero-labelled nodes and whose remaining members are independent zero-labelled nodes. For $e\le5$, at most six labelled nodes are needed. Formula (10) bounds its loss by

$$
|T|+|B_T|-2\le e+|B_T|-1.
\tag{11c}
$$

The uncontrolled parameter is $|B_T|$. It cannot be replaced by the abstract vector-space dimension of the single right-hand side in (11b): a sum of node classes need not be the class of an exceptional curve. Flops over a fixed nodal target only change signs of the individual columns and create no new sum-class curve. The hypothesis (11a) is also additional; the orthogonality theorem for nonordinary fibres alone does not imply it.

## Why the null-prime rank does not bound the cost

The following is a linear-algebra obstruction to a rank-only argument, not a construction of a compact Calabi–Yau threefold. For any $q\ge3$, take

$$
c_1=e_1,\ldots,c_q=e_q,\qquad
c_0=e_1+\cdots+e_q\quad\text{in }\mathbf Q^q,
\qquad \Lambda=e_1^*.
\tag{12}
$$

These vectors admit a strictly positive functional and have the single circuit relation

$$
c_0-c_1-\cdots-c_q=0.
\tag{13}
$$

The pairing has rank one and takes only the values zero and one. Its nonzero support is the two-element set $\{0,1\}$, a minimal cocircuit. The matrix $[I_q\mid\mathbf1]$ is totally unimodular, its columns are primitive, and their integral span is saturated. Moreover

$$
\ker\Lambda=\operatorname{span}(c_2,\ldots,c_q),
\tag{14}
$$

so even the entire label kernel is generated by zero-labelled node classes.

Every proper flat is independent. The only nonempty cyclic flat is the whole ground set, of rank $q$ and size $q+1$. If such a configuration occurs in an actual nodal small contraction, the criterion above says that its only nontrivial smoothable partial contraction, across all flop models over that target, is the entire circuit. Its Hodge change is

$$
\Delta S=1-q.
\tag{15}
$$

Every primitive wall is a single node. Every rank-two flat contains exactly two independent nodes, so its transverse fan is a commuting square. Thus the algebraic data respect both lower-rank exhaustion conditions while leaving (15) unbounded.

Projecting by (14) makes $c_0,c_1$ equal and suggests a two-node rank-one smoothing. The projection has discarded the $q-1$ independent node classes $c_2,\ldots,c_q$. Their flat is not cyclic, so it cannot first be removed by a smoothing. Flops change signs and do not perform this quotient. At the infinitesimal level, the image of the global smoothing map at the nodes is the line generated by the coefficient vector in (13); imposing zero smoothing coordinates at $2,\ldots,q$ kills that line. This last observation is an infinitesimal statement, while the cyclic-flat criterion gives the exact obstruction to the proposed sequence of projective partial contractions and smoothings.

The two labelled classes in (12) span only a two-dimensional space; the unbounded quantity is the rank needed to remove them by a smoothing. For a separate obstruction to bounding the span of all nonzero-labelled classes, replace $\Lambda$ by $e_1^*+\cdots+e_q^*$. Its values are one on $c_1,\ldots,c_q$ and $q$ on $c_0$, so all columns are nonzero-labelled and span rank $q$, although the pairing still has rank one. Neither construction supplies the extra geometry of an effective exceptional divisor.

There is a further limitation of null-prime numerical data in the first configuration. If it occurs in an actual small contraction with a divisor $E$ supplying the label in (12), only the two labelled nodes contribute to the ordinary flop formulas. Across all flop models over this fixed target, the total range of $E^3$ is at most two and that of $c_2E$ is at most four, independently of $q$. These bounds follow from the corrections $-(EC)^3$ and $2EC$ recorded in the [primitive residual note](primitive-cdv-null-prime-finite-residual.md#what-remains-when-the-finite-test-fails). Thus this large conditional smoothing cost also escapes those chamberwise cubic and Chern data.

## Remaining geometric requirement

For a given actual nodal small contraction, the exact bounded-cost condition is the existence of a cyclic flat $F$ with

$$
\Lambda(S_F)\ne0,\qquad 2r(F)-|F|\le B.
\tag{16}
$$

The complete small-contraction fan proves that this condition is sufficient and geometrically realizable. A bound on $e$ or on $\operatorname{rank}\Lambda$ does not imply it by matroid linear algebra, even when the label kernel is generated by orthogonal node classes and the nonzero label support is a minimal two-element cocircuit.

A uniform theorem must therefore use additional geometry of the carried null primes to bound the relevant cyclic-flat deficit, or produce an eligible divisorial or differently targeted contraction. Under (11a), a more specific sufficient input is a bound on the number of zero-labelled nodes needed to lift a short labelled relation. Configuration (12) is an arbitrarily long series extension of its projected parallel pair and shows why this lifting parameter matters. The present result closes exposure and smoothability within an already given small contraction, while leaving that geometric cost bound open.
