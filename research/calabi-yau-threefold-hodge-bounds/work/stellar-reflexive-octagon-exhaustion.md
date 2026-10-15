# Exhaustion of the reflexive octagon stellar lift

Date: 2026-10-16. Status: new construction obstruction with an exact finite certificate, pending independent mathematical review.

## Result

Let \(\Gamma_1\) be the first cross-edge stellar subdivision of \(C_8*C_8\). Consider the following class of toric lifts:

1. Realize each octagon as the primitive boundary subdivision of a two-dimensional reflexive lattice polygon with eight boundary lattice points.
2. Take the free sum of these polygons in the direct-sum lattice \(M=\mathbf Z^2\oplus\mathbf Z^2\).
3. Choose a boundary lattice point \(u\) in the first factor and \(v\) in the second, and insert \(w=u+v\).
4. Require the exact stellar triangulation \(\Gamma_1\), with these lattice positions, to be a boundary triangulation of the convex hull \(P\).

Every lift satisfying these conditions gives a nonsmoothable general anticanonical threefold in the toric variety of \(P\). In every case there are two disjoint complete rational curves along which the transverse singularity is everywhere \(A_1\), with no enhanced point. On either curve the smoothing sheaf is \(\mathcal O_{\mathbf P^1}(-4)\).

There are three possible polygon types. Among the \(3^2\cdot8^2=576\) ordered choices of types and subdivision endpoints, exactly \(64\) satisfy condition 4. Thus changing either square in [the earlier toric construction](stellar-unprojection-smoothing-obstruction.md) to another reflexive octagon does not remove its obstruction.

Moreover, none of those \(64\) lattice realizations can be extended by the same convex, unimodular construction to a second stellar subdivision of \(\{u,w\}\) or \(\{v,w\}\), with new ray respectively \(2u+v\) or \(u+2v\). The prescribed boundary triangulation already fails convexity at this second step.

These statements concern this explicitly defined toric construction class. They do not prove nonsmoothability of the exact Stanley–Reisner scheme \(\operatorname{Proj}\mathbf C[\Gamma_1]\), do not classify its deformation components, and do not constrain its Picard rank, fundamental group or Euler characteristic.

## Polygon reduction

Up to a lattice automorphism, the reflexive polygons with eight boundary lattice points are the following three. Coordinates are listed in counterclockwise order:

\[
\begin{aligned}
P^{(0)}&=\operatorname{conv}\{(-1,-1),(1,-1),(1,1),(-1,1)\},\\
P^{(1)}&=\operatorname{conv}\{(-1,-1),(0,-1),(2,1),(-1,1)\},\\
P^{(2)}&=\operatorname{conv}\{(-1,-1),(3,1),(-1,1)\}.
\end{aligned}
\tag{1}
\]

Completeness of this list follows from the sixteen-polygon classification; see [Dais, Theorem 1.17 and table (1.9), entries 13–15](https://arxiv.org/pdf/1806.08351#page=5). The representatives in (1) have the same three classes. Each has the origin as its unique interior lattice point. Consecutive boundary lattice points \(a_i,a_{i+1}\) satisfy \(\det(a_i,a_{i+1})=1\).

Let \(a_0,\ldots,a_7\) and \(b_0,\ldots,b_7\) denote the full boundary lists, starting at the first listed corner and traversing the edges in (1). The original tetrahedra are

\[
\{a_i,a_{i+1},b_j,b_{j+1}\},\qquad i,j\pmod8.
\tag{2}
\]

Their cones from the origin are unimodular. Replacing \(u\) or \(v\) by \(w=u+v\) in an incident tetrahedron preserves the absolute determinant. Hence all \(68\) tetrahedra in the prescribed stellar triangulation still have unimodular cones.

More generally, if the inserted ray lies in the relative interior of \(\mathbf R_{\ge0}u+\mathbf R_{\ge0}v\), write it as \(au+bv\). Unimodularity of both new cones forces \(a=b=1\). Thus the ray-sum rule in condition 3 is forced within this smooth fan subdivision format.

For each stellar tetrahedron \(F\), let \(n_F\) be the unique solution of

\[
\langle n_F,p\rangle=-1\qquad(p\in F).
\tag{3}
\]

The determinant calculation makes \(n_F\) integral. Condition 4 is equivalent to the finite set of inequalities

\[
\langle n_F,p\rangle\ge-1
\quad\text{for every prescribed tetrahedron }F
\text{ and all seventeen boundary points }p.
\tag{4}
\]

Indeed the star-subdivided cones form a complete fan. If (4) holds, every radial boundary tetrahedron supports the convex hull, so their union is its full boundary. Conversely each genuine boundary tetrahedron must have a supporting plane. The polar has exactly the distinct \(n_F\) as its vertices. In particular every valid hull is reflexive.

The original smooth complete fan is a product of smooth projective surface fans, and its star subdivision is again projective. Its strictly convex rational support function gives coherent heights for this origin-star triangulation. The \(68\) unimodular simplices also prove that the lattice points of \(P\) are exactly the seventeen boundary points and the origin. Consequently the usual toric initial-ideal degeneration and the hyperplane construction in the earlier note apply: the resulting exact Stanley–Reisner fiber is \(\Gamma_1\), of degree \(68\).

## Enumeration

The valid subdivision endpoints in the two-dimensional boundary indexing above are

\[
S_0=\{1,3,5,7\},\qquad
S_1=\{2,7\},\qquad
S_2=\{1,7\}.
\tag{5}
\]

For polygon types \((i,j)\), condition (4) holds exactly for \((u,v)\in S_i\times S_j\). These are precisely the midpoints of edges of lattice length two in the respective polygons. The finite certificate below verifies both directions of this assertion, rather than assuming it from the midpoint description.

Write \(Q=P^\circ\). The geometric profile of every valid choice is as follows; exchanging the two factors gives the omitted ordered rows.

| Polygon type | Valid endpoint pair | Vertex of \(Q\) | Edge of \(Q\) with length two | Pure rational \(A_1\) edge |
| --- | ---: | ---: | ---: | ---: |
| \((0,0)\) | 16 | 15 | 2 | 2 |
| \((0,1)\) | 8 | 15 | 2 | 2 |
| \((0,2)\) | 8 | 12 | 5 | 2 |
| \((1,1)\) | 4 | 15 | 2 | 2 |
| \((1,2)\) | 4 | 12 | 5 | 2 |
| \((2,2)\) | 4 | 10 | 6 | 2 |

Here “pure rational \(A_1\) edge” means an edge satisfying the exact lattice conditions in the next section. No conclusion is drawn from the additional length-two edges, which can have enhanced adjacent strata.

## Local singularity certificate

For each valid \(P\), the calculation selects two edges \(E=[q_a,q_b]\) of \(Q\) with the following properties:

* \(q_a-q_b\) has coordinate gcd two, and \(m=(q_a+q_b)/2\), \(\delta=(q_a-q_b)/2\) are integral.
* Every two-face of \(Q\) containing \(E\) is a triangle \(\operatorname{conv}(q_a,q_b,q_c)\). There are exactly three such triangles.
* For each such third vertex \(q_c\), the \(3\times4\) matrix with rows \(m,\delta,q_c\) has gcd one among its maximal minors.
* The dual two-face

    \[
    F_E=\{p\in P:\langle q_a,p\rangle=\langle q_b,p\rangle=-1\}
    \tag{6}
    \]

    has exactly four lattice points and no interior lattice point. It is a triangle with one boundary midpoint.
* The two selected dual faces meet only at \(w\).

The minor condition says that \(m,\delta,q_c\) form a basis of the saturated rank-three lattice in their real span. In this basis, the cone over the triangle is

\[
\operatorname{cone}(m+\delta,m-\delta)\times\mathbf R_{\ge0}q_c.
\tag{7}
\]

Its affine chart in the four-dimensional toric variety is therefore

\[
(\text{surface }A_1)\times\mathbf A^1\times\mathbf G_m.
\tag{8}
\]

The same transverse surface singularity holds along the two-dimensional orbit of \(E\). Thus no enhanced transverse singularity occurs along the adjacent one-dimensional orbits. A general anticanonical section avoids the zero-dimensional toric orbits and meets the one-dimensional orbits transversely.

Let \(S_E\) be the orbit-closure surface of \(E\). Its intersection \(C_E\) with the general anticanonical section has Newton polygon \(F_E\). The four-point triangle has a primitive lattice basis in which its points are \((-1,0),(0,0),(1,0),(0,1)\): its normalized area is two by Pick’s formula, so the direction of the length-two edge and the remaining height-one direction form a basis. The torus equation is therefore

\[
\alpha s+\beta s^{-1}+\gamma t+\delta_0=0,
\qquad \gamma\ne0.
\tag{9}
\]

It is rational and irreducible. Nondegeneracy and (8) give a smooth compactification, so \(C_E\simeq\mathbf P^1\). Because the two selected dual faces meet only at \(w\), the corresponding surfaces meet only at the toric fixed point indexed by \(w\), which a general section avoids. The two rational singular curves are disjoint.

The general anticanonical threefold \(X_P\) is normal and has trivial dualizing sheaf. For a complete curve with an everywhere transverse \(A_1\) singularity in such a threefold, the local quadratic-cone calculation gives

\[
\mathcal T^1_{X_P}|_{C_E}\simeq\omega_{C_E}^{\otimes2}
\simeq\mathcal O_{\mathbf P^1}(-4).
\tag{10}
\]

For completeness, if the quadratic normal cone is a nondegenerate form in a rank-three bundle \(E\) with values in \(L\), then \((\det E)^2=L^3\), while adjunction gives \(\det E=\omega_C\otimes L\). Thus \(L=\omega_C^2\), and the hypersurface Jacobian calculation identifies \(L\) with \(\mathcal T^1|_C\).

Equation (10) obstructs all orders. At the first nonzero order of a transverse smoothing, the local Morse smoothing coefficients glue to a nonzero section of the central \(\mathcal T^1|_C\). Its space of sections is zero. Inductively the transverse singularity persists formally, so an algebraic or analytic smoothing is impossible. This is the same local argument proved in [the earlier obstruction note](stellar-unprojection-smoothing-obstruction.md#smoothing-sheaf-and-all-order-obstruction), now applied to every valid polygon choice.

## Failure of the next chain step

This additional obstruction needs no deformation theory. Fix a valid pair \((u,v)\). Let \(\alpha\) be the facet normal of the length-two edge in the first polygon whose midpoint is \(u\); hence \(\alpha(u)=-1\).

For every eligible midpoint \(v\) in each polygon in (1), the dual polygon has a vertex \(\beta\) satisfying \(\beta(v)=0\). This follows directly from the three coordinate lists. For type 0, use either normal of an adjacent side; for type 1, both midpoint choices likewise have such adjacent side normals; for type 2, use the normal \((0,-1)\) of the horizontal side, for which both eligible midpoints have second coordinate zero.

Choose a primitive interval of the \(\beta\)-facet of the second polygon and a primitive interval containing \(u\) on the \(\alpha\)-facet of the first. Their join is one of the original tetrahedra \(T\) in (2). Since \(\beta(v)=0\), this tetrahedron does not contain \(v\); it survives the first stellar subdivision. It also does not contain \(w\), so it survives a second subdivision of \(\{u,w\}\).

The unique normal of \(T\) is \((\alpha,\beta)\). But the proposed new point \(w'=u+w=2u+v\) satisfies

\[
\langle(\alpha,\beta),w'\rangle
=2\alpha(u)+\beta(v)=-2.
\tag{11}
\]

This violates (4) for the surviving tetrahedron \(T\). Thus the prescribed second subdivision is not the boundary of its convex hull. Interchanging the factors proves the same assertion for subdivision of \(\{v,w\}\). The same check was run over all \(128\) second-step choices, and all fail; equation (11) supplies the general certificate.

This does not prohibit later subdivisions elsewhere, a different lattice realization of the resulting abstract sphere, nonreflexive ambient geometry, or nontoric smoothing.

## Exact calculation

The following self-contained certificate uses integer matrices and exact rational linear algebra. Save the code to a temporary Python file and run `uv run --with sympy <file.py>`. There is no floating-point hull computation or finite-field specialization. The point-incidence test for an interior lattice point of a dual face is valid because the unimodular triangulation already lists every lattice point of \(P\).

```python
from itertools import combinations, product
from collections import Counter
from functools import reduce, lru_cache
from math import gcd
import sympy as S

def dot(a,b):
    return sum(x*y for x,y in zip(a,b))

def boundary(corners):
    out=[]
    for a,b in zip(corners,corners[1:]+corners[:1]):
        d=tuple(y-x for x,y in zip(a,b))
        g=reduce(gcd,map(abs,d))
        out.extend(tuple(a[j]+r*d[j]//g for j in range(2)) for r in range(g))
    assert len(out)==8
    assert all(a[0]*b[1]-a[1]*b[0]==1 for a,b in zip(out,out[1:]+out[:1]))
    return out

polygons=[boundary(c) for c in [
    [(-1,-1),(1,-1),(1,1),(-1,1)],
    [(-1,-1),(0,-1),(2,1),(-1,1)],
    [(-1,-1),(3,1),(-1,1)],
]]
facets=[frozenset((a,(a+1)%8,8+b,8+(b+1)%8)) for a,b in product(range(8),repeat=2)]

@lru_cache(None)
def normal(rows):
    M=S.Matrix(rows)
    assert abs(M.det())==1
    return tuple(map(int,M.inv()*S.Matrix([-1]*4)))

def affine_rank(points):
    return S.Matrix([[x-y for x,y in zip(p,points[0])] for p in points[1:]]).rank()

def check(i,j,u,v):
    P=[p+(0,0) for p in polygons[i]]+[(0,0)+p for p in polygons[j]]
    P.append(tuple(x+y for x,y in zip(P[u],P[8+v])))
    e={u,8+v}
    F=[f for f in facets if not e<=f]+[(f-{r})|{16} for f in facets if e<=f for r in e]
    Q=set()
    for f in F:
        q=normal(tuple(sorted(P[a] for a in f)))
        if any(dot(q,p)<-1 for p in P):
            return None
        Q.add(q)
    Q=sorted(Q)
    active=[{a for a,q in enumerate(Q) if dot(q,p)==-1} for p in P]
    pure=[];singular=0
    for a,b in combinations(range(len(Q)),2):
        dual=[z for z in range(17) if {a,b}<=active[z]]
        if len(dual)<3 or affine_rank([P[z] for z in dual])!=2:
            continue
        length=reduce(gcd,(abs(x-y) for x,y in zip(Q[a],Q[b])))
        if length==1:
            continue
        singular+=1
        assert length==2
        if any(active[z]=={a,b} for z in dual):
            continue
        m=tuple((x+y)//2 for x,y in zip(Q[a],Q[b]))
        d=tuple((x-y)//2 for x,y in zip(Q[a],Q[b]))
        assert all(x+y==2*z for x,y,z in zip(Q[a],Q[b],m))
        adjacent=set()
        for c in range(len(Q)):
            if c in (a,b):
                continue
            primal=[z for z in range(17) if {a,b,c}<=active[z]]
            if len(primal)>=2 and affine_rank([P[z] for z in primal])==1:
                adjacent.add(frozenset(r for r in range(len(Q)) if all(dot(Q[r],P[z])==-1 for z in primal)))
        good=True
        for face in adjacent:
            if len(face)!=3:
                good=False
                break
            c=next(iter(face-{a,b}))
            M=S.Matrix([m,d,Q[c]])
            if reduce(gcd,(abs(int(M[:,cols].det())) for cols in combinations(range(4),3)))!=1:
                good=False
                break
        if good:
            assert len(adjacent)==3 and len(dual)==4
            assert any(all(2*P[z][t]==P[x][t]+P[y][t] for t in range(4))
                       for z in dual for x,y in combinations(set(dual)-{z},2))
            pure.append((a,b,dual))
    assert len(pure)==2
    assert set(pure[0][2])&set(pure[1][2])=={16}
    return len(Q),singular,len(pure)

counts=Counter();profiles={}
eligible=[{1,3,5,7},{2,7},{1,7}]
for i,j,u,v in product(range(3),range(3),range(8),range(8)):
    result=check(i,j,u,v)
    assert (result is not None)==(u in eligible[i] and v in eligible[j])
    if result is not None:
        counts[i,j]+=1
        profiles.setdefault((i,j),set()).add(result)
assert sum(counts.values())==64
assert [counts[i,j] for i in range(3) for j in range(3)]==[16,8,8,8,4,4,8,4,4]
assert all(len(p)==1 for p in profiles.values())
for i in range(3):
    for j in range(i,3):
        print((i,j),'valid',counts[i,j],'(dual vertices, length-two edges, pure rational A1 edges)',next(iter(profiles[i,j])))
print('576 choices; 64 valid; every valid choice has two disjoint pure rational A1 curves')
```

Output:

```text
(0, 0) valid 16 (dual vertices, length-two edges, pure rational A1 edges) (15, 2, 2)
(0, 1) valid 8 (dual vertices, length-two edges, pure rational A1 edges) (15, 2, 2)
(0, 2) valid 8 (dual vertices, length-two edges, pure rational A1 edges) (12, 5, 2)
(1, 1) valid 4 (dual vertices, length-two edges, pure rational A1 edges) (15, 2, 2)
(1, 2) valid 4 (dual vertices, length-two edges, pure rational A1 edges) (12, 5, 2)
(2, 2) valid 4 (dual vertices, length-two edges, pure rational A1 edges) (10, 6, 2)
576 choices; 64 valid; every valid choice has two disjoint pure rational A1 curves
```

## Remaining issue

The enumeration removes the obvious alternative reflexive octagons from the first stellar toric route and shows that its simplest repeated ray-sum extension stops immediately. It gives no intrinsic nonsmoothability theorem for the Stanley–Reisner fiber. An actual smooth component would still have to be constructed outside these nonsmoothable general toric lifts, or excluded by further intrinsic obstruction equations. The necessary primary equations in [the intrinsic calculation](stellar-intrinsic-obstruction-bound.md) have not been promoted to a versal-base description here.
