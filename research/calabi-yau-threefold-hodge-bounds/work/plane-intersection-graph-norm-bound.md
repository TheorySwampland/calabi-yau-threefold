# Plane intersection graph and negative norm mass

Date: 2026-10-23. Status: a new target-side criterion, pending separate mathematical review. On a normal coordinate target, a negative-definite intersection graph of the relevant planes bounds their negative norm coefficients directly. The target may be non-klt away from those planes. No Cox finite generation or family chamber theorem is needed for this criterion. A curve of target singularities on a marked plane, or failure of the stated spectral inequality, remains outside its scope.

## Result

Let

$$
T=(2,A)\subset Q^4\subset\mathbf P^5,
\qquad 2\le A\le24,
\tag{1}
$$

be a normal integral threefold in a smooth quadric. Let $h=\mathcal O_T(1)$. Suppose effective rational Weil divisors $\Gamma_+$ and $\Gamma_-$ have disjoint supports and satisfy

$$
e\Gamma_+\sim e(4-A)h+e\Gamma_-,
\qquad 1\le e\le12,
\qquad e\Gamma_\pm\text{ integral}.
\tag{2}
$$

Write

$$
e\Gamma_-=\sum_{i=1}^N n_i\Pi_i+E,
\qquad n_i\in\mathbf Z_{>0},
\qquad E\ge0,
\qquad h^2E\le C,
\tag{3}
$$

where the $\Pi_i$ are distinct geometric planes, none is a component of $E$, and $N$ is bounded. Assume that

$$
\dim(\Pi_i\cap\operatorname{Sing}T)\le0
\quad\text{for every }i.
\tag{4}
$$

Define the symmetric zero-diagonal matrix $G$ by

$$
G_{ij}=
\begin{cases}
1,&\Pi_i\cap\Pi_j\text{ is a line},\\
0,&\text{otherwise}.
\end{cases}
\qquad(i\ne j).
\tag{5}
$$

If its spectral radius satisfies $\rho(G)<A-1$, then, with inequalities understood componentwise,

$$
\boxed{
n\le(C+24)\bigl((A-1)I-G\bigr)^{-1}\mathbf1.
}
\tag{6}
$$

For bounded $N$ and $C$, this is a uniform bound, since $A$ and the zero-one matrices $G$ have finitely many possibilities. A simpler sufficient hypothesis is that every marked plane meets at most $A-2$ other marked planes in a line. It gives

$$
\boxed{n_i\le C+24\quad\text{for every }i.}
\tag{7}
$$

If the marked planes meet one another only in finite sets, then the sharper bound is

$$
\boxed{n_i\le\frac{C+24}{A-1}.}
\tag{8}
$$

These statements concern the planes carrying the unbounded part of the negative divisor, not every plane on $T$.

## Bounded hypersurface replacement

We first justify a useful elementary replacement without a bound on the class group or on regularity. If $B\subset\mathbf P^5$ is an integral surface of degree $d$ and $p\notin B$, there is a homogeneous polynomial of degree at most $d$ which vanishes on $B$ and not at $p$.

Choose a linear projection to $\mathbf P^3$ with centre disjoint from $B$ and with the fibre through $p$ disjoint from $B$. Such a choice exists: a general two-plane through $p$ misses the two-dimensional $B$ in $\mathbf P^5$. The image of $B$ is an integral hypersurface, of degree at most $d$, and its defining polynomial pulls back to the required polynomial. The same choice can avoid any prescribed finite collection of points outside $B$, since each condition is open and nonempty in the irreducible projection parameter space.

Apply this to every prime component $B_j$ of $E=\sum m_jB_j$, choosing for each marked plane a point outside all the $B_j$. Multiply the resulting polynomials to the powers $m_j$. Their restriction to $T$ gives a Cartier divisor $F$ such that

$$
F\in|mh|,\qquad
F\ge E,\qquad
0\le m\le h^2E\le C,
\qquad \Pi_i\not\subset\operatorname{Supp}F.
\tag{9}
$$

The assertion $F\ge E$ is a codimension-one valuation statement on the normal $T$. It does not require $E$ to be Cartier. If $E=0$, take $F=0$.

Combining (2), (3) and (9) gives an effective integral Weil divisor

$$
D_0:=e\Gamma_++F-E
\sim\bigl(m+e(4-A)\bigr)h+\sum_i n_i\Pi_i,
\tag{10}
$$

with none of the $\Pi_i$ in its support. If the hyperplane coefficient in (10) is negative, add that many general hyperplanes to make it zero. The resulting effective $D$ still contains no $\Pi_i$, and

$$
D\sim kh+\sum_i n_i\Pi_i,
\qquad 0\le k\le C+24.
\tag{11}
$$

The upper bound uses $e\le12$ and $A\ge2$. This construction keeps all unbounded coefficients in the explicitly marked plane sum.

## Surface intersection matrix

Take a general hyperplane section $S=T\cap H$. It is a normal surface: Bertini gives smoothness away from the singular locus of $T$, a general section meets that locus in finitely many points, and the complete-intersection surface is Cohen–Macaulay. By (4), $H$ can avoid every point of $\Pi_i\cap\operatorname{Sing}T$. Consequently

$$
C_i:=\Pi_i\cap H\simeq\mathbf P^1
\tag{12}
$$

lies in the smooth locus of $S$. Resolve $S$ without changing a neighborhood of these lines. All the intersection computations below take place in that neighborhood and are therefore unaffected by the singularities elsewhere.

Adjunction gives $K_S=(A-3)h|_S$. Adjunction again, now for the smooth line $C_i$, yields

$$
C_i^2=-2-K_SC_i=1-A.
\tag{13}
$$

Distinct planes in $\mathbf P^5$ intersect in at most a line. If their intersection is finite, a general $H$ misses it and $C_iC_j=0$. If they intersect in a line, their hyperplane sections are distinct lines meeting at one point in the smooth surface. Their distinct tangent lines make that intersection transverse, hence $C_iC_j=1$. Thus

$$
\bigl(C_iC_j\bigr)=G-(A-1)I.
\tag{14}
$$

No marked line is a component of $D|_S$. Indeed, for a general hyperplane this would force the corresponding plane to be a component of $D$, contrary to (11). On a neighborhood of $C_i$ the Weil divisor $D|_S$ is Cartier and effective. Restricting (11) there and taking degree therefore gives

$$
0\le D|_S\cdot C_i
=k-(A-1)n_i+\sum_jG_{ij}n_j.
\tag{15}
$$

This is a direct intersection inequality for the signed norm relation; no finite-cover envelope or pullback of a non-Cartier plane is used.

## Coefficient bound

Set $B=(A-1)I-G$. Under $\rho(G)<A-1$, its inverse is entrywise nonnegative by the convergent geometric series

$$
B^{-1}=\frac1{A-1}\sum_{q\ge0}
\left(\frac G{A-1}\right)^q.
\tag{16}
$$

Inequality (15) is $Bn\le k\mathbf1$. Multiplying by $B^{-1}$ proves (6). When the maximum row sum of $G$ is at most $A-2$, choose an index where $n_i$ is maximal. Equation (15) gives

$$
(A-1)n_i\le k+(A-2)n_i,
$$

and hence $n_i\le k\le C+24$. This proves (7). If $G=0$, (15) proves (8) directly.

## Application to the minimum selector

Use the actual-relation source hypotheses of [the null-curve charge theorem](null-curve-nonplane-charge-bound.md): a free birational high-Chern minimum selector, three-dimensional genuine rank-six coordinate image, generically lci positive-degree base curves, and $\gamma=0$. Null base curves may be arbitrary. The [Gorenstein discrepancy budget](gorenstein-rees-discrepancy-bound.md) gives the decomposition (3) with

$$
C=546838,\qquad N\le27648,
\qquad \deg B_{\mathrm{total}}\le757956+\sum_i n_i.
\tag{17}
$$

Here the marked planes are those in the negative norm support with a point-centred inverse Rees prime. All other negative contributions go into the bounded $E$. If (4) and the spectral condition hold, (6) bounds the complete branch support. The established [tame-cover compactification](bounded-tame-cover-compactification.md) and [birational Hodge injection](birational-calabi-yau-low-degree-hodge-injection.md) then bound both Hodge numbers of the source.

In the maximum-valence subcase, an explicit complete branch bound is

$$
\deg B_{\mathrm{total}}
\le757956+27648\cdot546862.
\tag{18}
$$

The target need not be klt: a non-klt curve disjoint from the marked planes is allowed. For a normal non-klt target not already covered by the preceding results, this removes the sector with finite marked-plane singular intersection and negative-definite line graph. A remaining target must have a singular curve on at least one negatively marked plane, or a graph with spectral radius at least $A-1$. Neither alternative is excluded here, and no inference from plane rigidity alone to the spectral inequality is made.

## The spectral boundary

The strict spectral inequality cannot be dropped from this matrix argument. For $A=3$, take $G$ to be the adjacency matrix of a four-cycle. Then $G\mathbf1=2\mathbf1$, so every vector $n=t\mathbf1$, with $t$ an arbitrarily large positive integer, satisfies

$$
\bigl(2I-G\bigr)n=0\le k\mathbf1
$$

for every fixed $k\ge0$. The plane-intersection inequality alone therefore gives no coefficient bound at spectral radius two. This is only an obstruction to extending the estimate from those inequalities; it is not a construction of a signed norm boundary from a Calabi–Yau source, or a claim that such a source exists.
