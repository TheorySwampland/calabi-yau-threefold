# Curve effectivity and incidence for an atomic selector

Date: 2026-10-27. Status: new all-degree deductions from section-atomic cohomology, pending separate mathematical review. An actual conormal quotient excludes a positive-degree integral lci curve on which the selector has no intrinsic section. The resulting arithmetic-genus bound applies to every lci complete-base component, without a degree cutoff. A separate full-union argument makes the intrinsic zero schemes of all one-section curves pairwise disjoint and bounds the dimension of their families. A double of a reduced union also excludes every cycle in the intersection graph of one-section base components lying in the smooth locus of an actual Du Val member.

The subsequent [canonical-resolution transfer](atomic-canonical-resolution-transfer.md) proves the forest and connected degree-two conclusion on the full Du Val resolution, removing the smooth-neighborhood restriction for that upstairs statement. It does not identify the arithmetic genus of a strict transform with that of its downstairs image. The source and free-multiple statements below retain their stated scope.

## Result

Let $X$ be a smooth strict projective Calabi–Yau threefold and let $H$ be an integral nef-big line bundle such that

$$
h^0(X,H-E)\le1\quad\text{for every nonzero effective divisor }E,
\qquad r=h^0(X,H)\ge4.
\tag{1}
$$

Assume that a general member of $|H|$ is normal. These hypotheses hold for the actual nonfibred minimum selector in the established range $H^3\ge730$, at every Chern ratio, by the [section exclusion](minimum-selector-positive-prime-degree.md#restriction-to-an-arbitrary-prime) and the [all-Chern normal-section theorem](all-chern-canonical-section-normality.md). Write $B=\operatorname{Bs}|H|$ for the complete base scheme.

For every integral lci curve $C\subset X$ of positive degree $e=HC$, one has

$$
\boxed{h^0(C,H|_C)\ge1.}
\tag{2}
$$

If in addition the actual restriction rank satisfies

$$
q_C:=\dim\operatorname{im}\bigl[H^0(X,H)\longrightarrow H^0(C,H|_C)\bigr],
\qquad 2q_C<r-1,
\tag{3}
$$

then

$$
\boxed{H^1(C,H|_C)=0,\qquad p_a(C)\le HC.}
\tag{4}
$$

In particular (4) holds for every positive-degree integral lci curve contained in the complete base, regardless of its degree or the base's generic multiplicity. This removes the $HC<H^3/8$ restriction from that part of the earlier [double-curve theorem](minimum-selector-double-curve-production.md#result). The effectivity statement (2) does not assert vanishing of $H^1(C,H|_C)$ for an arbitrary curve outside the rank range (3).

There is a separate incidence conclusion, requiring $r\ge6$ but no lci hypothesis. For every integral curve $C$ with

$$
HC>0,\qquad h^0(C,H|_C)=1,
\tag{5}
$$

let $\Delta_C$ be the zero scheme of its unique intrinsic section, up to scale. It is a nonempty effective Cartier divisor on $C$, with length $HC$. Then

$$
\boxed{\Delta_C\subset B,\qquad
C_1\ne C_2\ \Longrightarrow\
\operatorname{Supp}\Delta_{C_1}\cap\operatorname{Supp}\Delta_{C_2}=\varnothing.}
\tag{6}
$$

Consequently every finite-type algebraic family of pairwise distinct integral curves satisfying (5) has dimension at most one. If the complete base is finite, all curves satisfying (5), across all degrees, obey the stronger total-degree budget

$$
\boxed{\sum_C HC\le\operatorname{length}(B).}
\tag{7}
$$

In particular there are only finitely many such curves in that case. The base length is not bounded uniformly here.

There is also a configuration statement already for $r\ge4$. Suppose an actual normal Du Val member $S\in|H|$ is smooth on a neighborhood of a finite union of distinct integral complete-base components $C_i$, and each satisfies $h^0(C_i,H|_{C_i})=1$. Their surface intersection graph is a forest, with every edge having intersection weight one. Thus intersecting components meet once, transversely at smooth points of both curves, and no three components meet. For every reduced subunion $D$ one has

$$
\boxed{h^0(D,H|_D)=\#\{\text{connected components of }D\}.}
\tag{7a}
$$

Null components are allowed in this statement. The unique section on a connected union need not be nonzero on every component; no effective Cartier zero scheme for that reducible union is inferred.

In the actual minimum-selector range $H^3\ge730$, the established all-Chern fixed-degree estimate further makes every connected union in this forest have total $H$-degree at most two. If $r\ge6$ and some $|qH|$ is free, a very general smooth member of $|qH|$ contains no positive-degree integral curve with only one intrinsic $H$-section. Every positive-degree integral curve on that member therefore has at least two such sections.

## The cohomological input

The [section-atomic Serre theorem](section-atomic-serre-cohomology.md#result) gives the following implication for every closed subscheme $Z\subset X$ of dimension at most one:

$$
2\dim\operatorname{im}\bigl[H^0(X,H)\longrightarrow H^0(Z,H|_Z)\bigr]<r-1
\quad\Longrightarrow\quad H^1(Z,H|_Z)=0.
\tag{8}
$$

It retains all nonreduced and embedded structure. In particular it applies to every closed subscheme of the complete base. Neither a bound on $H[Z]_1$ nor a Chern-ratio condition occurs in (8).

The argument below uses (8) first on an integral curve and then on an actual embedded double of that curve. The double need not lie in $B$. Its intrinsic section count bounds its actual ambient restriction rank.

## A curve with no intrinsic section gives an actual double

Suppose an integral lci curve $C$ of degree $e>0$ violates (2). Put $L=H|_C$. Then every ambient section of $H$ vanishes on $C$, so $C\subset B$ as a closed subscheme. Equation (8) implies $H^1(C,L)=0$. Riemann–Roch on the integral curve therefore gives

$$
h^0(C,L)=h^1(C,L)=0,
\qquad p_a(C)=e+1.
\tag{9}
$$

Choose a general normal member $S\in|H|$. It contains $C$ and is regular at the generic point of $C$, since that point has codimension one in the normal surface. Its defining section consequently has a nonzero first normal jet

$$
L^{-1}\longrightarrow N^*_{C/X}.
\tag{10}
$$

The lci hypothesis makes $N^*_{C/X}=I_C/I_C^2$ a rank-two vector bundle on $C$. The map in (10) is injective because $C$ is integral. Saturating its image gives an exact sequence

$$
0\longrightarrow K\longrightarrow N^*_{C/X}\longrightarrow J\longrightarrow0,
\qquad K/L^{-1}\text{ has finite length},
\tag{11}
$$

where $K$ and $J$ are torsion-free rank-one sheaves on $C$. At a singular point of $C$ they need not be invertible. No smoothness of $S$ along the entire curve is used.

For a torsion-free sheaf $F$ on the integral curve, use $\deg F=\chi(F)-\operatorname{rank}(F)\chi(\mathcal O_C)$. Lci adjunction and (9) give

$$
\det N_{C/X}\simeq\omega_C,
\qquad \deg N^*_{C/X}=-2e,
\qquad \deg K\ge-e.
\tag{12}
$$

Degree is additive in (11), hence

$$
\boxed{\deg J\le-e<0,\qquad\deg(J\otimes L)\le0.}
\tag{13}
$$

Use the actual quotient in (11) to define

$$
I_D=\ker\bigl[I_C\longrightarrow I_C/I_C^2\longrightarrow J\bigr].
\tag{14}
$$

It is an ideal sheaf containing $I_C^2$. The resulting embedded double has the exact structure sequence

$$
0\longrightarrow J\longrightarrow\mathcal O_D\longrightarrow\mathcal O_C\longrightarrow0,
\qquad J^2=0.
\tag{15}
$$

Both outer terms are Cohen–Macaulay of dimension one, so the depth lemma makes $D$ a pure Cohen–Macaulay curve. Generically its ideal has the form $(y,x^2)$ for a regular pair of conormal coordinates, and its cycle is $[D]=2[C]$. This is an actual finite algebraic double; no higher-neighborhood extension or subcanonical trivialization is assumed.

## The double contradicts the section threshold

A torsion-free rank-one sheaf of nonpositive degree on an integral projective curve has at most one section. Indeed, a nonzero section gives an injection of $\mathcal O_C$ with finite-length cokernel; negative degree excludes it, and degree zero makes the map an isomorphism. By (9), (13) and the $H$-twist of (15),

$$
h^0(D,H|_D)=h^0(C,J\otimes L)\le1.
\tag{16}
$$

On the other hand,

$$
\begin{aligned}
\chi(D,H|_D)
&=\chi(C,L)+\chi(C,J\otimes L)\\
&=0+\deg J+e+1-p_a(C)
=\deg J\le-e<0.
\end{aligned}
\tag{17}
$$

Thus $H^1(D,H|_D)\ne0$. But the actual restriction rank on $D$ is at most one by (16), so $2q_D\le2<r-1$ when $r\ge4$. Equation (8) gives the opposite conclusion. This proves (2).

The lci assumption has two specific uses: it gives the locally free conormal bundle in (10)–(11), and adjunction computes its determinant in (12). Removing that assumption requires control of the singular conormal correction. The argument does not infer the same result for an arbitrary non-lci curve.

For a curve satisfying (3), equation (8) gives $H^1(C,L)=0$, and (2) gives $h^0(C,L)\ge1$. Riemann–Roch now yields $p_a(C)=e+1-h^0(C,L)\le e$, proving (4).

## Distinct one-section curves cannot share an intrinsic zero

Let $C$ satisfy (5). Its unique nonzero section is regular at every generic point, since $C$ is integral, and therefore cuts out an effective Cartier divisor $\Delta_C$ of length $HC>0$. Every section of $H$ on $X$ restricts to a scalar multiple of this intrinsic section, possibly zero. Every such restriction vanishes on $\Delta_C$, proving the scheme inclusion $\Delta_C\subset B$.

Suppose distinct curves $C_1,C_2$ satisfying (5) have a common intrinsic zero $p$. Their intersection $T=C_1\cap C_2$ is a nonempty finite scheme, and their scheme-theoretic union $D=C_1\cup C_2$ has

$$
0\longrightarrow\mathcal O_D(H)
\longrightarrow\mathcal O_{C_1}(H)\oplus\mathcal O_{C_2}(H)
\longrightarrow\mathcal O_T(H)\longrightarrow0.
\tag{18}
$$

The map on global sections to $H^0(T,H|_T)$ misses the residue field at $p$: both one-dimensional intrinsic section spaces vanish there. Consequently its cokernel is nonzero and injects into $H^1(D,H|_D)$. Thus

$$
H^1(D,H|_D)\ne0,
\qquad h^0(D,H|_D)\le2.
\tag{19}
$$

There is no transversality, lci, or reducedness hypothesis on $T$. When $r\ge6$, the actual restriction rank on the full union is at most two, and $2q_D\le4<r-1$. Equation (8) contradicts (19), proving (6).

The same proof gives a more general incidence test. If two distinct integral curves have intrinsic section dimensions $a_1,a_2$ and share a point at which both complete intrinsic systems vanish, then

$$
\boxed{2(a_1+a_2)\ge r-1.}
\tag{20}
$$

Equation (6) is the case $a_1=a_2=1$. This test concerns intrinsic basepoints; a point where only the ambient restricted subsystem vanishes does not suffice for the cokernel argument.

## Algebraic family and finite-base budget

Consider an irreducible reduced finite-type parameter space $T$ for pairwise distinct embedded integral curves satisfying (5). Work with its flat family $p:\mathcal C\to T$ inside $X\times T$; equivalently, use a locally closed reduced Hilbert-scheme stratum. The degree $e=HC_t>0$ is constant. Shrink to a nonempty dense open when needed for base change. Since the fibre dimension of $H^0(C_t,H|_{C_t})$ is constantly one, cohomology and base change give a line bundle

$$
\mathcal L=p_*\bigl(H|_{\mathcal C}\bigr)
\tag{21}
$$

whose evaluation on each fibre is its unique intrinsic section. The evaluation $p^*\mathcal L\to H|_{\mathcal C}$ is fibrewise a nonzerodivisor. Its zero scheme $\mathcal D$ is therefore a relative effective Cartier divisor, flat over $T$, with every fibre of length $e$. Properness and finite fibres make $\mathcal D\to T$ finite, and it is surjective because $e>0$.

All ambient sections vanish on $\mathcal D$, so the projection to $X$ factors through $B$. By (6) and the absence of repeated embedded curves, each point of $B$ belongs to the support of at most one fibre $\Delta_{C_t}$. The finite-type map $\mathcal D\to B$ is therefore quasifinite. As (1) excludes a fixed divisor, $\dim B\le1$, and

$$
\dim T=\dim\mathcal D\le\dim B\le1.
\tag{22}
$$

This proves the family assertion for each irreducible component. It does not assert that infinitesimal Hilbert-scheme directions integrate or that the set of one-dimensional family components is bounded.

If $B$ is zero dimensional, take any finite collection of curves satisfying (5). Their schemes $\Delta_C$ are closed subschemes of $B$ with disjoint supports. Their disjoint union is again a closed subscheme of $B$, so

$$
\sum_C HC=\sum_C\operatorname{length}(\Delta_C)\le\operatorname{length}(B).
\tag{23}
$$

Every summand is a positive integer. Thus there cannot be infinitely many such curves, and (7) follows for the entire collection.

## A forest of one-section base components

Assume the additional surface hypothesis stated after (7). Put $e_i=HC_i\ge0$. Every $C_i$ and every reduced subunion $D$ are actual closed subschemes of $B$, so (8) gives vanishing of their first cohomology after twisting by $H$. Since $h^0(C_i,H|_{C_i})=1$, Riemann–Roch and adjunction on the smooth surface neighborhood give

$$
p_a(C_i)=e_i,\qquad C_i^2=e_i-2.
\tag{24}
$$

These are arithmetic genera; the individual components need not be smooth away from their intersections.

For a reduced subunion $D=\sum_{i\in I}C_i$, let $t=|I|$, $f=HD$, and $E=\sum_{i<j,\ i,j\in I}C_iC_j$. The number $E$ counts edges with their full intersection weights. Adjunction gives

$$
D^2=f-2t+2E,\qquad
\chi(D,H|_D)=\frac{HD-D^2}{2}=t-E.
\tag{25}
$$

Here $K_S=H|_S$; alternatively all intersections can be computed on the minimal Du Val resolution, which is an isomorphism near $D$. Vanishing of $H^1(D,H|_D)$ implies

$$
\boxed{E\le t\quad\text{for every reduced subunion}.}
\tag{26}
$$

Regard an intersection of weight $w$ as $w$ parallel edges in a multigraph. If this multigraph has a cycle, choose a connected reduced subunion whose induced graph has weighted valence at least two at every vertex, for instance the vertices of a cycle. Then $2E\ge2t$, while (26) gives the reverse inequality. Consequently

$$
E=t,\qquad
\sum_{j\ne i}C_iC_j=2\quad\text{for each chosen }i,
\qquad h^0(D,H|_D)=0,
\qquad D^2=f.
\tag{27}
$$

Equations (24) and (27) also give

$$
\deg\bigl((H-D)|_{C_i}\bigr)
=e_i-(e_i-2)-2=0
\quad\text{for every component of }D.
\tag{28}
$$

A line bundle of degree zero on every component of a connected reduced projective curve has at most one section. To see this, a section nonzero on one integral component is nowhere zero on that component. At an intersection point its value forces nonzero restriction on every adjacent component. Connectivity propagates this to all components, so such a section trivializes the line bundle globally. The section space then consists of constants. Thus (28) gives $h^0(D,(H-D)|_D)\le1$.

The divisor $D$ is Cartier on $S$: its support is in the smooth locus, and it is empty near every singular point. Therefore $2D\subset S\subset X$ is an actual lci curve with the exact sequence

$$
0\longrightarrow\mathcal O_D(H-D)
\longrightarrow\mathcal O_{2D}(H)
\longrightarrow\mathcal O_D(H)\longrightarrow0.
\tag{29}
$$

Equations (25), (27) and (29) give

$$
\boxed{h^0(2D,H|_{2D})\le1,\qquad
\chi(2D,H|_{2D})=2\chi(D,H|_D)-D^2=-f.}
\tag{30}
$$

If $f>0$, this forces $H^1(2D,H|_{2D})\ne0$, while its actual ambient restriction rank is at most one. Since $r\ge4$, (8) gives a contradiction. The double need not lie in the complete base; its intrinsic section bound supplies the required restriction bound.

If $f=0$, let $\widetilde S\to S$ be the minimal Du Val resolution. Its canonical divisor is the pullback of $H|_S$, hence nef and big, with square $H^3>0$. The nonzero effective divisor $D$ has $K_{\widetilde S}D=0$ but $D^2=f=0$. This contradicts the negative definiteness of the intersection form on the orthogonal complement of a nef-big class. Thus the zero-degree cycle is also excluded.

The multigraph is therefore a forest. In particular no edge can have weight at least two, since two parallel edges form a cycle. Intersection length one on a smooth surface forces the local equations of the two components to be a regular parameter pair. Thus every meeting is a single transverse intersection of smooth branches. A point on three components would give a triangle, so it is excluded as well.

For an arbitrary reduced subunion, the forest identity is $E=t-b_0(D)$, where $b_0(D)$ is its number of connected components. Combining this with (25) and $H^1(D,H|_D)=0$ proves (7a).

This argument uses an actual member smooth near the entire chosen configuration. A fixed divisor on a Du Val resolution that contains exceptional curves is not automatically an actual subscheme of the ambient complete base. No assertion about such a configuration, or about a union meeting the singular locus of every containing member, follows from this proof.

For the actual minimum selector with $V=H^3\ge730$, combine this with the [all-Chern fixed-degree estimate](low-chern-quartic-ring-interface.md#the-defect-and-fixed-degree-estimate). If $a$ is the canonical fixed degree and $\beta$ the moving defect, it gives $a\le3\beta/5\le3V/10+6$. A connected reduced union $D$ from the forest has degree $f=HD\le a$, because each of its components occurs with positive multiplicity in the actual canonical fixed divisor. Equations (25) and (7a) give $D^2=f-2$. Hodge index on the Du Val resolution therefore gives $f^2\ge V(f-2)$.

But $f\le3V/10+6<V-2$. If the integer $f$ were at least three, it would lie in $[3,V-3]$, on which the convex polynomial $f^2-Vf+2V$ is at most its endpoint value $9-V<0$. This is impossible. Hence

$$
\boxed{HD\le2\quad\text{for every connected reduced one-section base union in this scope}.}
\tag{31}
$$

This bounds the total positive degree in each such connected configuration, including all its degree-zero components. It does not bound the number of disjoint configurations or the size of an attached null tree.

## A free multiple has no one-section curve

Suppose $r\ge6$ and $|qH|$ is free for some positive integer $q$. Then a very general smooth member $T\in|qH|$ satisfies

$$
\boxed{h^0(C,H|_C)\ge2
\quad\text{for every integral curve }C\subset T\text{ with }HC>0.}
\tag{32}
$$

To prove this, first consider all integral curves in $X$ satisfying (5). They lie in a countable collection of finite-type locally closed Hilbert-scheme strata on which the curves are integral, the positive degree is constant, and $h^0(C,H|_C)=1$. Use the reduced strata and separate their irreducible components. The family theorem above gives dimension at most one for every such stratum.

For a fixed curve $C$ in one of these strata, the ambient restriction map for $qH$ has rank at least two. Its image globally generates $(qH)|_C$ because $|qH|$ is free. A one-dimensional generating image would trivialize this line bundle, contradicting its positive degree $qHC$. Therefore the linear subspace of $|qH|$ consisting of members containing $C$ has codimension at least two.

The incidence correspondence over any one of the strata consequently has dimension at most $\dim|qH|-1$. Its image has proper closure in $|qH|$. Avoiding the countably many such closures excludes every curve satisfying (5); Bertini also makes the chosen member smooth. This is a very-general assertion, not a single Zariski-open assertion across all curve degrees.

Every integral curve on the smooth surface $T$ is Cartier on $T$, hence lci in $X$. The effectivity theorem (2) excludes zero intrinsic sections, and the incidence argument excludes exactly one. This proves (32).

In the actual minimum-selector range, the [small reduced-curve vanishing](minimum-selector-double-curve-production.md#vanishing-on-a-small-reduced-curve) adds a genus consequence within its original degree scope:

$$
\boxed{C\subset T,\qquad0<e=HC<V/8
\quad\Longrightarrow\quad p_a(C)\le e-1.}
\tag{33}
$$

Indeed $H^1(C,H|_C)=0$ in that range, and (32) supplies at least two sections. Outside that range no first-cohomology vanishing, and hence no corresponding genus inequality, is inferred here. The free double $|2H|$ is an available choice of $|qH|$ in the established all-Chern source setting. If an additional hypothesis makes $H|_T$ ample, (32) applies to every integral curve on $T$; otherwise its positive-degree qualification remains essential.

## Scope

The all-degree theorem controls intrinsic sections and the arithmetic genus of positive-degree lci base components. The incidence theorem controls every integral one-section curve through its actual intrinsic zero scheme, with no degree or lci assumption, and excludes those curves from a very general free multiple. The forest theorem controls the complete weighted intersection graph in the stated smooth-neighborhood scope, including null components; the all-Chern fixed-degree budget then bounds each connected union's positive degree by two. These conclusions use actual embedded schemes required by the cohomological threshold.

These statements do not force the complete base to be empty, bound its total curve degree or point length, remove an isolated genus-two degree-two equality case, or produce a competing movable polarization. Configurations at unavoidable singular points, non-lci base components, larger intrinsic section spaces, and the growing canonical moving defect remain separate issues. No absolute Hodge bound or unbounded-Hodge Calabi–Yau sequence is obtained here.
