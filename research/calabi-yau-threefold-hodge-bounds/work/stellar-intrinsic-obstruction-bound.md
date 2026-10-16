# Intrinsic obstruction bound for the first stellar subdivision

Batch-thirty-eight improvement: [a fresh third-order syzygy argument](stellar-cubic-obstruction-bound.md) gives thirty-two genuine cubic initial monomials. An augmented matching lowers the intrinsic tangent-cone bound to 85 and the conditional smooth-fibre bound for exact Γ1 to h21≤69. This supersedes the numerical bound 73 below without changing the accepted primary calculation.

Batch-thirty-seven advance: [the intrinsic chain calculation](stellar-chain-intrinsic-integration.md) proves that these 240 quadrics exhaust the complete primary obstruction map, sufficient for a second-order lift; all 1,275 Taylor syzygies are included. The bound h21≤73 is unchanged. The same note integrates all new-vertex directions along the growing chain, but its general fibre still has sixty-one components.

Date: 2026-10-16. Status: new intrinsic deformation calculation and conditional Hodge bound, pending independent mathematical review. The result applies to every smoothing component of the exact Stanley–Reisner scheme below. It neither constructs a smooth fiber nor proves nonsmoothability.

## Result

Let \(A_0,\ldots,A_7\) and \(B_0,\ldots,B_7\) be two disjoint cyclically ordered octagons. Subdivide the cross-edge \(\{A_0,B_0\}\) of \(C_8*C_8\), introducing a vertex \(w\), and denote the resulting three-sphere by \(\Gamma\). Put

\[
Y=\operatorname{Proj}\mathbf C[\Gamma]\subset\mathbf P^{16}.
\]

Then every smooth strict Calabi–Yau threefold \(X\) arising as a smoothing of this exact polarized scheme satisfies

\[
\boxed{h^{2,1}(X)\le73.}
\tag{1}
\]

No assumption on \(\rho(X)\), \(\pi_1(X)\), or \(\chi_{\mathrm{top}}(X)\) is used. In particular this is not conditional on preserving the toric or unprojection presentations considered in [the previous obstruction note](stellar-unprojection-smoothing-obstruction.md).

More precisely, the abstract and polarized first-order deformation spaces of \(Y\) both have dimension \(145\). Sixteen coordinate-edge charts give an explicit set of primary quadratic obstruction equations whose reduced common zero locus has dimension \(89\). Thus every local deformation component has dimension at most \(89\). Accounting for the sixteen-dimensional infinitesimal automorphism group gives the stronger bound (1) on smooth fibers.

The degree is \(68\), and the Hilbert polynomial forces \(c_2(X)H=H^3=68\). The [class-group note](reducible-smoothing-class-group.md) already proves that this degree forces free primitivity of \(H\), while any smoothing total space retaining the exact reducible central fiber is non-\(\mathbf Q\)-factorial. Neither that result nor (1) forces Picard rank one or determines the Euler characteristic. The existence of a smooth fiber remains open.

## Tangent coordinate

All indices on \(A\) and \(B\) are modulo eight. The complex is flag, with

\[
(f_0,f_1,f_2,f_3)=(17,85,136,68).
\]

Its edge links have the following lengths:

| Link | Number of edges |
| --- | ---: |
| \(C_4\) | 65 |
| \(C_5\) | 4 |
| \(C_8\) | 16 |

The \(C_8\) links are exactly those of the sixteen original cycle edges. The four \(C_5\) links belong to \(\{A_{\pm1},B_{\pm1}\}\). The other cross-edges, except the removed edge, and the six new edges incident to \(w\), have link \(C_4\).

We use the multigraded description of cotangent cohomology in [Altmann–Christophersen, *Deforming Stanley–Reisner schemes*, Theorems 4.6, 5.5, 5.7 and 6.1](https://arxiv.org/pdf/0901.2502). In this flag three-sphere, a degree-zero basis is indexed by pairs

\[
(x_i^2,\{r,s\})
\quad\text{or}\quad
(x_ix_j,\{r,s\}),
\tag{2}
\]

where \(\{r,s\}\) is a suspension pair in the link of \(i\), or in the link of \(\{i,j\}\), respectively. The basis map sends the missing-edge generator \(x_rx_s\) to the displayed positive monomial and sends other missing-edge generators to zero. There are no other degree-zero basis elements.

For an edge with link \(C_4\), the two pairs of opposite link vertices give two directions. This yields \(130\) edge directions. The links of \(A_i\) and \(B_i\), for \(i\notin\{-1,1\}\), are suspensions of octagons and contribute one direction each. The four excluded vertex links are not suspensions and contribute none. The link of \(w\) is an octahedron and contributes three directions. Thus the number of vertex-square directions is

\[
6+6+3=15,
\qquad
\dim T^1_Y=130+15=145.
\tag{3}
\]

Here there is no extra locally trivial tangent direction: \(H^1(Y,\Theta_Y)=H^2(\Gamma,\mathbf C)=0\). Also \(H^1(Y,\mathcal O_Y)=H^2(Y,\mathcal O_Y)=0\), so extending the polarization introduces no tangent direction or obstruction.

## Eight-cycle obstruction

Let \(Z=\operatorname{Spec}K[C_8]\), over any characteristic-zero field \(K\), with cyclic coordinates \(z_0,\ldots,z_7\). Its cotangent module has no piece below degree \(-1\). The degree-\(-1\) basis consists of

\[
\phi_i:z_{i-1}z_{i+1}\longmapsto z_i.
\]

If a first-order deformation has negative-degree part \(\sum_i\tau_i\phi_i\) and extends to second order, then

\[
\boxed{\tau_i\tau_{i+1}=0\quad\text{for every }i.}
\tag{4}
\]

These are primary obstruction equations, not assertions that the complete versal base has only these equations. Directions of nonnegative degree cannot cancel (4): the obstruction component has degree \(-2\), and there is no degree-\(-2\) first-order direction to pair with a degree-zero direction.

Here is a direct syzygy proof. Work modulo \(\epsilon^3\). In the degree-\(-2\) part of a possible second-order lifting, write the deformed missing-edge generators as

\[
\begin{aligned}
F_{i-1,i+1}&=z_{i-1}z_{i+1}-\epsilon\tau_i z_i
                    +\epsilon^2c_{i-1,i+1},\\
F_{r,s}&=z_rz_s+\epsilon^2c_{r,s}
\quad\text{if the cyclic distance of }r,s\text{ is }3\text{ or }4.
\end{aligned}
\]

Terms in other degrees have been omitted. Reduce

\[
z_{i+2}F_{i-1,i+1}-z_{i+1}F_{i-1,i+2}
\]

using \(z_iz_{i+2}=\epsilon\tau_{i+1}z_{i+1}\) to the required order. Flatness and independence of the surviving linear monomials force

\[
c_{i-1,i+1}=0,
\qquad c_{i-1,i+2}=-\tau_i\tau_{i+1}.
\tag{5}
\]

Both \(\{i-1,i+2\}\) and \(\{i-1,i+4\}\) have cyclic distance three in the octagon. The relation

\[
z_{i+4}F_{i-1,i+2}-z_{i+2}F_{i-1,i+4}
\]

has no first-order term. Its second-order linear part therefore forces \(c_{i-1,i+2}=0\). Together with (5), this proves (4). The same argument is valid when the coefficients lie in the function field of a coordinate edge of \(Y\).

## Global quadratic equation

Let \(e=\{a,b\}\) be any of the sixteen edges with link \(C_8\), and order its link vertices cyclically as \(r_0,\ldots,r_7\). The affine projective chart is

\[
D_+(x_ax_b)\simeq\operatorname{Spec}\mathbf C[C_8]\times\mathbf G_m.
\]

Over the function field of the coordinate line of \(e\), the negative-degree coefficient of \(\phi_{r_i}\) is the linear form

\[
\ell_{e,i}=p_{a,i}x_a+p_{b,i}x_b,
\tag{6}
\]

up to a common invertible chart coordinate. Here \(p_{a,i}\) is the edge tangent coordinate with positive monomial \(x_ax_{r_i}\) and negative pair \(\{r_{i-1},r_{i+1}\}\), if that basis direction exists, and is zero otherwise. The definition of \(p_{b,i}\) is analogous. The fifteen vertex-square directions restrict to degree-zero directions and do not enter the obstruction component (4).

Every second-order lifting of a global first-order deformation must therefore satisfy the polynomial identities

\[
\ell_{e,i}\ell_{e,i+1}=0
\quad\text{in}\quad \mathbf C[x_a,x_b]_2.
\tag{7}
\]

Writing \(\ell_{e,i}=ax_a+bx_b\) and \(\ell_{e,i+1}=cx_a+dx_b\), its three coefficient equations are

\[
ac=0,\qquad ad+bc=0,\qquad bd=0.
\tag{8}
\]

They have reduced zero locus

\[
ac=ad=bc=bd=0.
\tag{9}
\]

For example, modulo (8), \((ad)^2=-abcd=0\), and likewise \((bc)^2=0\). Thus passing to the radical loses no point and replaces every adjacent pair of coefficient groups in (7) by all pairwise zero-product equations.

The sixteen charts give \(240\) distinct nonzero coefficient quadrics after duplicate removal. Their radical is the squarefree edge ideal of a graph on the \(130\) edge tangent coordinates, with \(336\) edges. A graph edge joins two tangent coordinates exactly when they occur as coefficients of adjacent link vertices in some chart. The graph description, including zeros for missing tangent coordinates, defines the complete set used here without a choice of lift of \(Y\).

These are necessary primary equations. Higher obstruction equations, and primary equations from other chart components, may impose further restrictions. We do not identify the full tangent cone with their zero locus.

## Graph and matching

The dimension of the zero locus of a squarefree graph ideal is the independence number of the graph. For this calculation the graph splits into two parts interchanged by \(A\leftrightarrow B\), together with six isolated variables.

Describe the first part as follows. For each surviving cross-edge \(\{A_i,B_j\}\) with link \(C_4\), let \(P_{ij}\) be the direction with positive monomial \(x_{A_i}x_{B_j}\) and negative pair on the \(B\)-side of its link. The index set is

\[
\{0,\ldots,7\}^2
\setminus\bigl(\{(0,0)\}\cup\{(\pm1,\pm1)\}\bigr).
\tag{10}
\]

There are \(59\) such variables. Usually the negative pair is \(\{B_{j-1},B_{j+1}\}\). For \(i=0\), \(j=\pm1\), the occurrence of \(B_0\) in that pair is replaced by \(w\). Add the three variables

\[
U_i:\quad x_{A_i}x_w\,/\,(x_{B_{-1}}x_{B_1}),
\qquad i=0,\pm1.
\tag{11}
\]

The slash denotes the multidegree of a tangent map as in (2), not a rational function on \(Y\).

Along each \(A\)-cycle edge not incident to \(A_0\), the link has its original \(B\)-octagon order. Along the two edges incident to \(A_0\), \(B_0\) is replaced in that order by \(w\). The graph on the variables (10)–(11) is therefore bipartite, with

\[
\begin{array}{c|c|c}
\text{part}&\text{variables}&\text{size}\\ \hline
\text{even}&P_{ij}\ (j\text{ even}),\ U_{-1},U_0,U_1&34\\
\text{odd}&P_{ij}\ (j\text{ odd})&28.
\end{array}
\tag{12}
\]

There is a matching saturating the odd part. Match

\[
P_{ij}\longleftrightarrow P_{i,j+1}
\quad (j\text{ odd}),
\tag{13}
\]

except that \(P_{0,7}\) is matched with \(U_0\). Every indicated target exists; the absent variables at \(i=\pm1\), \(j=\pm1\) simply give no matching requirement. The pairs in (13) are edges because their two coefficients occur at the same endpoint of an \(A\)-cycle edge, at consecutive vertices of its link. The replacement pair \(P_{0,7},U_0\) has the same property in either modified octagon. All targets are distinct.

An independent set therefore contains at most \(62-28=34\) variables, while the even part itself is an independent set of size \(34\). The independence number of this part is exactly \(34\). The exchanged \(B\)-side graph has the same number.

The remaining six edge tangent variables are

\[
\begin{gathered}
x_{A_0}x_w/(x_{A_{-1}}x_{A_1}),
\qquad x_{B_0}x_w/(x_{B_{-1}}x_{B_1}),\\
x_{A_{\pm1}}x_w/(x_{A_0}x_{B_0}),
\qquad x_{B_{\pm1}}x_w/(x_{A_0}x_{B_0}).
\end{gathered}
\tag{14}
\]

They restrict to zero in the negative-degree parts used in (6), so are isolated for this set of primary equations. Consequently the reduced quadratic zero locus has edge-coordinate dimension

\[
34+34+6=74.
\]

Adding all fifteen vertex-square directions gives

\[
\dim\operatorname{TC}(\operatorname{Def}_{Y,H})
\le74+15=89.
\tag{15}
\]

Here \(\operatorname{TC}\) denotes the tangent cone of a miniversal base; its dimension equals the dimension of that base. Equation (15) is an upper bound, since further obstructions have not been imposed.

## Smooth-fiber dimension

The automorphism correction is needed to turn (15) into a Hodge bound. The Euler sequence for a Stanley–Reisner manifold from Altmann–Christophersen gives

\[
0\longrightarrow\mathcal O_Y
\longrightarrow\bigoplus_{i=1}^{17}\mathcal O_{S_i}
\longrightarrow\Theta_Y\longrightarrow0,
\]

where each \(S_i\) is the connected projective closed star of a vertex. Since \(H^1(Y,\mathcal O_Y)=0\),

\[
h^0(Y,\Theta_Y)=17-1=16.
\tag{16}
\]

The ambient Euler sequence and the Cohen–Macaulay vanishings give

\[
h^0(T_{\mathbf P^{16}}|_Y)=17^2-1=288,
\qquad H^1(T_{\mathbf P^{16}}|_Y)=0.
\]

Hence forgetting the projective embedding is formally smooth, with \(288-16=272\) embedding tangent directions at \(Y\). Equivalently, after separating projective coordinate changes, a local Hilbert presentation has \(272\) free formal coordinates and a miniversal polarized base. The intrinsic primary equations pull back along this smooth presentation. Every Hilbert-scheme component through \([Y]\) consequently has dimension at most

\[
272+89=361.
\tag{17}
\]

Let \(X\) be a smooth strict Calabi–Yau fiber on one of these components. Its abstract deformations are unobstructed by the Bogomolov–Tian–Todorov theorem, of dimension \(h^1(T_X)=h^{2,1}(X)\); see [Todorov, Theorem 1](https://archive.mpim-bonn.mpg.de/3095/1/preprint_1987_33.pdf#page=4). The polarization extends uniquely because \(H^1(X,\mathcal O_X)=H^2(X,\mathcal O_X)=0\). Kodaira vanishing gives the required lifting of the embedding. Also

\[
H^0(X,T_X)=H^0(X,\Omega_X^2)=0.
\]

Thus the Hilbert scheme is smooth at \([X]\), of dimension

\[
288+h^{2,1}(X).
\]

Comparison with (17) proves \(h^{2,1}(X)\le73\).

The statement also covers a projective smoothing initially given abstractly with central fiber \(Y\). The central vanishings of \(H^1(\mathcal O)\) and \(H^2(\mathcal O)\) uniquely extend \(\mathcal O_Y(1)\) formally; after the usual local algebraization, very ampleness and the seventeen-dimensional space of sections persist. Such a smoothing therefore enters the same local Hilbert problem. No extension of a different generic Picard class is asserted.

## Exact calculation

A Python calculation using only finite sets, integer counters, and bipartite augmenting paths produced the following output. No numerical rank tolerance, optimization relaxation, or finite-field specialization is used.

```text
f-vector: (17, 85, 136, 68)
edge-link lengths: C4:65, C5:4, C8:16
vertex tangent directions: 15
edge tangent directions: 130
eight-cycle charts: 16
distinct nonzero primary quadrics: 240
conflict graph: 130 vertices, 336 edges
nontrivial components: (62 vertices; parts 34,28; matching 28), twice
isolated vertices: 6
independence number: 74
reduced primary zero-locus dimension: 89
smooth-fiber h21 bound: 73
all assertions passed
```

The following compact code reproduces the essential face, tangent and graph calculation. Run it with `uv run <file.py>`. The explicit matching (13) proves the critical numerical bound independently of the augmenting-path routine.

```python
from itertools import combinations
from collections import Counter

facets = {
    frozenset((a, (a + 1) % 8, b, 8 + (b - 7) % 8))
    for a in range(8) for b in range(8, 16)
}
old = facets
facets = {f for f in old if not {0, 8} <= f} | {
    frozenset((f - {r}) | {16})
    for f in old if {0, 8} <= f for r in (0, 8)
}
faces = {frozenset()}
for f in facets:
    for k in range(1, 5):
        faces.update(map(frozenset, combinations(f, k)))

def link(s):
    s = frozenset(s)
    return {f for f in faces if not f & s and f | s in faces}

def suspension_pairs(L):
    vertices = set().union(*L)
    return [
        tuple(sorted((i, j)))
        for i, j in combinations(sorted(vertices), 2)
        if frozenset((i, j)) not in L
        and all(f | {i} in L or f | {j} in L for f in L)
    ]

edges = sorted(tuple(sorted(f)) for f in faces if len(f) == 2)
vp = [((i, i), b) for i in range(17)
      for b in suspension_pairs(link({i}))]
ep = [(e, b) for e in edges for b in suspension_pairs(link(e))]
index = {p: i for i, p in enumerate(ep)}
graph = {i: set() for i in range(len(ep))}
quadrics = set()
charts = 0

def polynomial(terms):
    terms = (tuple(sorted(p)) for p in terms if None not in p)
    return tuple(sorted(Counter(terms).items()))

for e in edges:
    L = link(e)
    vertices = set().union(*L)
    if len(vertices) != 8:
        continue
    charts += 1
    adj = {r: sorted(s for s in vertices if s != r
                     and frozenset((r, s)) in L) for r in vertices}
    cycle = [min(vertices), adj[min(vertices)][0]]
    while len(cycle) < 8:
        cycle.append(next(s for s in adj[cycle[-1]] if s != cycle[-2]))
    coefficients = [
        [index.get((tuple(sorted((a, r))), tuple(sorted(adj[r]))))
         for a in e] for r in cycle
    ]
    for i in range(8):
        p, q = coefficients[i], coefficients[(i + 1) % 8]
        for x in p:
            for y in q:
                if x is not None and y is not None:
                    graph[x].add(y)
                    graph[y].add(x)
        for terms in ([(p[0], q[0])],
                      [(p[0], q[1]), (p[1], q[0])],
                      [(p[1], q[1])]):
            equation = polynomial(terms)
            if equation:
                quadrics.add(equation)

seen, data = set(), []
for root in graph:
    if root in seen:
        continue
    color, todo = {root: 0}, [root]
    seen.add(root)
    while todo:
        a = todo.pop()
        for b in graph[a]:
            if b not in seen:
                seen.add(b)
                color[b] = 1 - color[a]
                todo.append(b)
            assert color[b] != color[a]
    left = [a for a in color if color[a] == 0]
    right = [a for a in color if color[a] == 1]
    matching = {}

    def augment(a, visited):
        for b in sorted(graph[a]):
            if b in visited:
                continue
            visited.add(b)
            if b not in matching or augment(matching[b], visited):
                matching[b] = a
                return True
        return False

    for a in left:
        augment(a, set())
    data.append((len(color), max(len(left), len(right)),
                 min(len(left), len(right)), len(matching)))

assert [sum(len(f) == k for f in faces) for k in range(1, 5)] == [17, 85, 136, 68]
assert Counter(len(set().union(*link(e))) for e in edges) == {4: 65, 5: 4, 8: 16}
assert (len(vp), len(ep), charts, len(quadrics)) == (15, 130, 16, 240)
assert sum(map(len, graph.values())) // 2 == 336
assert sorted(data) == sorted([(62, 34, 28, 28)] * 2 + [(1, 1, 0, 0)] * 6)
alpha = sum(n - matching for n, _, _, matching in data)
assert (alpha, alpha + len(vp), alpha + len(vp) - 16) == (74, 89, 73)
print("all assertions passed; h21 <= 73 for every smooth CY smoothing")
```

## Scope

This is an obstruction on the intrinsic deformation space of the exact degree-68 stellar scheme. It excludes a dense set of first-order directions from lifting even to second order and bounds the dimension of every possible smooth component. It goes beyond an obstruction to one chosen toric or nodal lift.

The primary zero locus is only an outer approximation to the actual versal base. Its coordinate subspaces are not asserted to be deformation components, and points satisfying the displayed quadrics are not asserted to integrate. In particular the calculation neither proves nor disproves smoothability of \(Y\). It also gives no unbounded family or universal Hodge bound for Calabi–Yau threefolds outside this fixed degeneration problem.
