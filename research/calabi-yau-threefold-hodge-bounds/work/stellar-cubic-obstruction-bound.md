# Cubic obstruction for the first stellar subdivision

Date: 2026-10-16. Status: new intrinsic higher-obstruction deduction and conditional Hodge bound, pending independent mathematical review.

## Result

Let \(Y=\operatorname{Proj}\mathbf C[\Gamma_1]\), where \(\Gamma_1\) is obtained from \(C_8*C_8\) by subdividing the edge \(\{A_0,B_0\}\), with new vertex \(w\). Every smooth strict Calabi–Yau threefold \(X\) obtained by a projective smoothing of this exact scheme satisfies

\[
\boxed{h^{2,1}(X)\le69.}
\tag{1}
\]

This improves the bound \(73\) in [the primary obstruction note](stellar-intrinsic-obstruction-bound.md). The improvement comes from genuine cubic initial equations involving four vertex-square parameters. It does not come from further primary equations: [the complete Taylor calculation](stellar-chain-intrinsic-integration.md#complete-primary-obstruction-at-the-first-step) already proves that the existing \(240\) quadrics are complete.

More precisely, the tangent cone to the miniversal polarized base has dimension at most \(85\), instead of the primary bound \(89\). Thirty-two cubic monomials suffice for this improvement. An explicit matching proves the dimension estimate without an optimization assumption.

No smoothing is constructed, and nonsmoothability is not proved. The new equations do not obstruct the previously constructed family integrating only the new-vertex square directions. Removal of its sixty-component complement remains open. The numerical bound here concerns \(\Gamma_1\), not every longer stellar chain.

## Tangent coordinate

Write the original octagon coordinates as \(A_0,\ldots,A_7\) and \(B_0,\ldots,B_7\), with indices read modulo eight. Retain the approved intrinsic tangent basis consisting of \(130\) edge-monomial maps and \(15\) vertex-square maps.

For \(i=2,4,6\) and every \(j\), let \(t_{ij}\) denote the tangent parameter

\[
A_{i-1}A_{i+1}\longmapsto A_iB_j.
\tag{2}
\]

Let \(s_i\), for \(i=3,5\), denote

\[
A_{i-1}A_{i+1}\longmapsto A_i^2.
\tag{3}
\]

Use \(\widetilde t_{ij}\) and \(\widetilde s_i\) for the maps obtained by interchanging the two octagons. All these maps survive the subdivision. The four square parameters in (3) and its exchanged version are among the twelve surviving old-vertex square parameters; none is a square parameter at \(w\).

The new initial equations are

\[
\begin{aligned}
s_3t_{2j}t_{4j}&=0,&
s_5t_{4j}t_{6j}&=0,\\
\widetilde s_3\widetilde t_{2j}\widetilde t_{4j}&=0,&
\widetilde s_5\widetilde t_{4j}\widetilde t_{6j}&=0,
\qquad 0\le j\le7.
\end{aligned}
\tag{4}
\]

Here “initial” refers to lowest ordinary parameter degree in an intrinsic miniversal presentation. Higher-degree terms in the corresponding full equations are not determined by this note.

## Explicit third-order obstruction

Fix \(j\), put \(z=B_j\), and restrict the first-order map to

\[
a=t_{2j},\qquad b=t_{4j},\qquad c=s_3.
\tag{5}
\]

Every primary quadric vanishes identically on this three-dimensional parameter space: the two edge directions have nonconsecutive centers in the same octagon, and the primary equations contain no square parameter. Thus this first-order family lifts modulo \((a,b,c)^3\).

Write the relevant deformed missing-edge equations as

\[
\begin{aligned}
F_{13}&=A_1A_3-aA_2z,\\
F_{35}&=A_3A_5-bA_4z,\\
F_{24}&=A_2A_4-cA_3^2.
\end{aligned}
\tag{6}
\]

The second-order equations forced by their Taylor relations are

\[
F_{14}=A_1A_4-acA_3z,
\qquad
F_{25}=A_2A_5-bcA_3z.
\tag{7}
\]

For example

\[
A_4F_{13}-A_3F_{14}=-azF_{24}.
\tag{8}
\]

The analogous relation forces the second equation in (7). Taking (6)–(7) and leaving every other missing-edge generator unchanged gives a flat lift through degree two. This also follows directly by reducing all \(1,275\) Taylor relations: their residuals have degree at least three, as checked in the certificate below.

At degree three, set

\[
F_{15}=A_1A_5-dz^2,
\tag{9}
\]

where \(d\) denotes the as-yet unknown multiple of \(abc\) in the relevant weight. The Taylor relation with least common multiple \(A_1A_4A_5\) gives

\[
A_5F_{14}-A_4F_{15}
=-aczF_{35}+(d-abc)A_4z^2.
\tag{10}
\]

Since \(A_4z^2\) is a standard face-ring monomial, flat lifting requires \(d=abc\).

Now use the exterior missing edge \(A_1A_6\). In the same weight its equation has no correction. The Taylor relation with least common multiple \(A_1A_5A_6\) has residual

\[
A_6F_{15}-A_5F_{16}=-dA_6z^2.
\tag{11}
\]

The monomial \(A_6z^2\) is standard for every \(j\), including \(j=0\). Hence this relation forces \(d=0\). Equations (10)–(11) therefore force

\[
abc=0.
\tag{12}
\]

In particular, the one-parameter tangent direction \(a=b=c=\epsilon\) lifts modulo \(\epsilon^3\) but cannot lift modulo \(\epsilon^4\). This is an actual higher obstruction to the intrinsic deformation problem.

Reflection \(A_i\mapsto A_{-i}\) preserves the subdivided complex and exchanges the centers \(3\) and \(5\). It gives the second family in (4); interchanging the octagons gives the remaining two families.

## Independence from the choice of lift

The weight argument is needed to pass from a restricted example to initial equations on the full miniversal base.

Let \(e_v\) be the exponent basis indexed by the seventeen vertices. Give a tangent map \(x_rx_s\mapsto x_px_q\) its usual vertex-torus weight

\[
W=e_p+e_q-e_r-e_s.
\tag{13}
\]

All maps and syzygy differentials preserve this grading. A complement to projective coordinate changes and the successive formal lifts can therefore be chosen weight by weight. This gives an intrinsic formal presentation with equations homogeneous in the vertex-torus weights.

For the three parameters (5), their total weight is

\[
D=-e_{A_1}-e_{A_5}+2e_{B_j}.
\tag{14}
\]

Inspection of the approved \(145\)-element tangent basis gives the following facts, also checked exactly below.

* No pair of tangent weights sums to \(D\).
* Exactly one unordered parameter triple has total weight \(D\): \(\{a,b,c\}\).
* No sum of two tangent weights is itself a tangent weight.

The first fact means that a quadratic base equation cannot occupy this weight. The second means that the only possible cubic initial term in this weight is a multiple of \(abc\). The third excludes a second-order intrinsic coordinate change in any of the relevant pair weights.

For completeness, the pair weights of \((a,c)\) and \((b,c)\) each have two distinct negative entries, while that of \((a,b)\) has still more negative support. None is a degree-zero ambient derivation weight \(e_p-e_q\). Thus there is no residual projective coordinate freedom in the two forced corrections (7). In weight (14), the only possible standard quadratic correction to a missing-edge generator is precisely \(z^2\) for \(A_1A_5\). This proves the uniqueness assertion used in (9)–(11).

Equivalently, changing a second-order intrinsic lift changes its third obstruction by the primary bilinear map with one first-order and one second-order tangent coordinate. Such a contribution in weight \(D\) would require a pair of tangent weights summing to \(D\), which does not exist. The contradiction (10)–(11) is therefore independent of the second-order lift.

It follows that the cubic initial equation \(abc\) belongs to the full intrinsic initial ideal, rather than merely to an arbitrarily restricted presentation. The same weight statements hold for all thirty-two members of (4). This establishes (4) on the full tangent cone.

## Dimension from an augmented matching

The radical of the approved primary quadratic ideal is the squarefree ideal of a graph with \(130\) edge-coordinate vertices and \(336\) edges. As in [the earlier matching proof](stellar-intrinsic-obstruction-bound.md#graph-and-matching), it splits into two isomorphic \(62\)-vertex parts and six isolated variables. Describe the part with negative pairs in the \(A\)-octagon.

Let \(R_{ij}\) denote the edge coordinate with positive monomial \(A_iB_j\). Its index set is

\[
\{0,\ldots,7\}^2
\setminus\bigl(\{(0,0)\}\cup\{(\pm1,\pm1)\}\bigr).
\tag{15}
\]

Its negative pair is normally \(\{A_{i-1},A_{i+1}\}\); for \(j=0\), \(i=\pm1\), replace the occurrence of \(A_0\) by \(w\). Add

\[
U_j:\quad A_{-1}A_1\longmapsto B_jw,
\qquad j=0,1,7.
\tag{16}
\]

The original graph is bipartite: there are \(28\) coordinates with odd \(i\), and \(34\) coordinates with even \(i\), including the three \(U_j\). A matching of size \(28\) pairs

\[
R_{ij}\longleftrightarrow R_{i+1,j}
\quad(i\text{ odd}),
\tag{17}
\]

except that \(R_{7,0}\) is paired with \(U_0\). Thus an independent support has at most \(34\) edge coordinates in this part.

Suppose \(s_3\) belongs to the support. The first family of (4) then adds conflict edges

\[
R_{2j}\longleftrightarrow R_{4j}
\quad(0\le j\le7).
\tag{18}
\]

Enlarge (17) by the following two disjoint alternating-path changes. For \((j,l)=(1,2)\) and \((7,6)\), replace the two matching edges

\[
(R_{3j},R_{4j}),\qquad(R_{1l},R_{2l})
\]

by the three edges

\[
(R_{2j},R_{4j}),\qquad
(R_{3j},R_{2l}),\qquad
(R_{1l},R_{0j}).
\tag{19}
\]

The first is a new edge from (18); the other two are original graph edges. Before each change \(R_{2j}\) and \(R_{0j}\) were unmatched. All twelve vertices used by the two changes are distinct. Consequently (19) gives a matching of size \(30\), and the active edge support now has size at most \(62-30=32\).

If \(s_5\) is active, reflect the same construction. Hence, including \(s_3,s_5\), this whole part contributes at most \(34\) coordinates: with neither square it contributes at most \(34\); with one it contributes at most \(32+1\); with both at most \(32+2\).

The exchanged graph part has the identical bound after including \(\widetilde s_3,\widetilde s_5\). The six isolated edge coordinates and the other eleven square coordinates remain unrestricted by this argument. Therefore

\[
\dim\operatorname{TC}(\operatorname{Def}_{Y,H})
\le34+34+6+11=85.
\tag{20}
\]

This is the dimension estimate for a squarefree monomial ideal: its coordinate supports must be independent in the primary graph and avoid the thirty-two forbidden triples. The support consisting of the two even graph parts, the six isolated edge coordinates and the eleven remaining square coordinates has size \(85\). Thus \(85\) is sharp for the particular initial equations used here; further obstruction equations could lower it.

## Hodge comparison

Retain the established automorphism and embedding calculation from [the intrinsic note](stellar-intrinsic-obstruction-bound.md#smooth-fiber-dimension):

\[
h^0(Y,T_Y)=16,
\qquad h^0(T_{\mathbf P^{16}}|_Y)=288,
\qquad H^1(T_{\mathbf P^{16}}|_Y)=0.
\]

The local Hilbert presentation has \(288-16=272\) formally smooth embedding coordinates over the intrinsic polarized base. Its component dimension is therefore at most

\[
272+85=357.
\]

At a smooth strict Calabi–Yau fiber, the same Hilbert scheme is smooth of dimension \(288+h^{2,1}(X)\). Comparison proves (1). The previously established extension of the central polarization also covers projective smoothings initially presented abstractly.

## Exact certificate

The following standard-library Python certificate uses the explicit facets of \(\Gamma_1\), not a numerical approximation or an optimizer. It checks the tangent weights, the thirty-two unique cubic weights, the augmented matching, and the stated second-order lift. Run it with `uv run <file.py>`.

The calculation was developed from the clean complete-primary computation in the preceding batch. No excluded construction-branch finding or temporary computation was read or used. Only this unit's approved intrinsic and chain notes supplied prior research input.

```python
from itertools import combinations, combinations_with_replacement
from collections import defaultdict, Counter
from functools import lru_cache

N = 17
F = {frozenset((i, (i+1)%8, 8+j, 8+(j+1)%8))
     for i in range(8) for j in range(8)}
F = {f for f in F if not {0, 8} <= f} | {
    frozenset((f-{r}) | {16}) for f in F if {0, 8} <= f for r in (0, 8)}
faces = {frozenset()}
for f in F:
    for d in range(1, 5):
        faces.update(map(frozenset, combinations(f, d)))
def link(s):
    s = frozenset(s)
    return {f for f in faces if not f & s and f | s in faces}
def suspension(L):
    vv = set().union(*L)
    return [tuple(sorted((a, b))) for a, b in combinations(sorted(vv), 2)
            if frozenset((a, b)) not in L
            and all(f | {a} in L or f | {b} in L for f in L)]
edges = sorted(tuple(sorted(f)) for f in faces if len(f) == 2)
ep = [(e, b) for e in edges for b in suspension(link(e))]
vp = [((i, i), b) for i in range(N) for b in suspension(link({i}))]
T = ep + vp
ix = {t: i for i, t in enumerate(T)}
def exponent(v):
    return tuple(v.count(i) for i in range(N))
def add(a, b):
    return tuple(x+y for x, y in zip(a, b))
def sub(a, b):
    return tuple(x-y for x, y in zip(a, b))
W = [sub(exponent(a), exponent(b)) for a, b in T]
P = defaultdict(list)
for a, b in combinations_with_replacement(range(len(T)), 2):
    P[add(W[a], W[b])].append((a, b))
assert not any(w in P for w in W)

G = set()
for e in edges:
    L = link(e)
    vv = set().union(*L)
    if len(vv) != 8:
        continue
    adj = {a: sorted(b for b in vv if b != a
                    and frozenset((a, b)) in L) for a in vv}
    cycle = [min(vv), adj[min(vv)][0]]
    while len(cycle) < 8:
        cycle.append(next(a for a in adj[cycle[-1]] if a != cycle[-2]))
    coeff = [[ix.get((tuple(sorted((a, r))), tuple(adj[r])))
              for a in e] for r in cycle]
    for r in range(8):
        G.update(tuple(sorted((a, b))) for a in coeff[r]
                 for b in coeff[(r+1)%8] if a is not None and b is not None)
assert (len(ep), len(vp), len(G)) == (130, 15, 336)

H = set()
for off, other in [(0, 8), (8, 0)]:
    for i in (3, 5):
        s = ix[((off+i, off+i), (off+i-1, off+i+1))]
        for j in range(8):
            a = ix[(tuple(sorted((off+i-1, other+j))), (off+i-2, off+i))]
            b = ix[(tuple(sorted((off+i+1, other+j))), (off+i, off+i+2))]
            p = tuple(sorted((a, b, s)))
            D = add(add(W[a], W[b]), W[s])
            assert not P[D]
            triples = {(a0, b0, c0) for a0 in range(len(T))
                       for b0, c0 in P[sub(D, W[a0])] if a0 <= b0}
            assert triples == {p}
            H.add(p)
assert len(H) == 32

# One graph part; the other follows by interchanging the octagons.
R = {}
for i in range(8):
    for j in range(8):
        if (i, j) == (0, 0) or (i in (1, 7) and j in (1, 7)):
            continue
        neg = {(i-1)%8, (i+1)%8}
        if j == 0 and i in (1, 7):
            neg = (neg-{0}) | {16}
        R[i, j] = ix[((i, 8+j), tuple(sorted(neg)))]
U = {j: ix[((8+j, 16), (1, 7))] for j in (0, 1, 7)}
def edge(a, b):
    return tuple(sorted((a, b)))
M = {edge(v, U[0] if (i, j) == (7, 0) else R[(i+1)%8, j])
     for (i, j), v in R.items() if i % 2}
assert len(M) == 28 and M <= G
s3 = ix[((3, 3), (2, 4))]
extra = {edge(a, b) for a, b, s in H if s == s3}
M2 = M.copy()
for j, l in [(1, 2), (7, 6)]:
    M2.remove(edge(R[3, j], R[4, j]))
    M2.remove(edge(R[1, l], R[2, l]))
    M2.update([edge(R[2, j], R[4, j]), edge(R[3, j], R[2, l]),
               edge(R[1, l], R[0, j])])
assert len(M2) == 30 and M2 <= G | extra
assert len({a for e in M2 for a in e}) == 60

# Direct second-order flatness check for a,b,c at z=B2.
missing = [e for e in combinations(range(N), 2) if frozenset(e) not in faces]
gens = list(map(exponent, missing))
gidx = {g: i for i, g in enumerate(gens)}
tails = defaultdict(list)
for neg, par, pos in [((1, 3), (0,), (2, 10)), ((3, 5), (1,), (4, 10)),
                       ((2, 4), (2,), (3, 3)), ((1, 4), (0, 2), (3, 10)),
                       ((2, 5), (1, 2), (3, 10))]:
    tails[gidx[exponent(neg)]].append((par, exponent(pos)))
@lru_cache(None)
def divisor(m):
    return next((j for j, g in enumerate(gens)
                 if all(x >= y for x, y in zip(m, g))), None)
@lru_cache(None)
def nf(m, cap):
    d = divisor(m)
    if d is None:
        return {((), m): 1}
    out = Counter()
    for p, n in tails[d]:
        if len(p) <= cap:
            for (q, r), c in nf(add(sub(m, gens[d]), n), cap-len(p)).items():
                out[tuple(sorted(p+q)), r] += c
    return {key: c for key, c in out.items() if c}
nonzero = 0
for g, h in combinations(range(len(gens)), 2):
    L = tuple(max(x, y) for x, y in zip(gens[g], gens[h]))
    out = Counter()
    for d, sign in [(g, -1), (h, 1)]:
        for p, n in tails[d]:
            for (q, r), c in nf(add(sub(L, gens[d]), n), 3-len(p)).items():
                out[tuple(sorted(p+q)), r] += sign*c
    out = {key: c for key, c in out.items() if c}
    assert all(p == (0, 1, 2) for p, m in out)
    nonzero += bool(out)
assert nonzero == 4
print('145 tangent weights; no pair sums to a tangent weight')
print('32 cubic weights: no pair and exactly one parameter triple each')
print('336 primary graph edges; matching enlarges from 28 to 30')
print('all 1275 Taylor relations lift to order two; four cubic residual rows')
print('tangent-cone dimension <= 85; conditional h21 <= 69')
```

Output:

```text
145 tangent weights; no pair sums to a tangent weight
32 cubic weights: no pair and exactly one parameter triple each
336 primary graph edges; matching enlarges from 28 to 30
all 1275 Taylor relations lift to order two; four cubic residual rows
tangent-cone dimension <= 85; conditional h21 <= 69
```
