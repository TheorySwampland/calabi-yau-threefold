# Intrinsic integration of the stellar chain

Date: 2026-10-16. Status: new explicit flat family and complete primary-obstruction calculation, pending independent mathematical review.

## Result

Let \(\Gamma_k\) be obtained from \(C_8*C_8\) by replacing one cross-edge \(\{u,v\}\) by a path with \(k\ge1\) new vertices, through repeated edge stellar subdivision. Its degree is \(64+4k\). There is an explicit projective flat family over \(\mathbf A^{3k}\), with exact central fiber

\[
Y_k=\operatorname{Proj}\mathbf C[\Gamma_k],
\]

whose Kodaira–Spencer map integrates all \(3k\) vertex-square tangent directions supported at the new vertices. A general fiber is smooth on the open subset where at least one new vertex coordinate is nonzero.

This is a partial smoothing. A general fiber has exactly \(61\) irreducible components: the same \(60\) coordinate \(\mathbf P^3\)'s, together with one integral threefold of degree \(4(k+1)\). Consequently this family supplies neither a smooth Calabi–Yau fiber nor growing smooth-fiber Hodge numbers.

There is a second, precise obstruction-theoretic conclusion for \(k=1\). The \(240\) coefficient quadrics from the sixteen octagon-edge charts in [the intrinsic obstruction note](stellar-intrinsic-obstruction-bound.md) are the **complete primary obstruction equations** on its \(145\)-dimensional intrinsic tangent space. They are necessary and sufficient for a given first-order direction to lift modulo \(\epsilon^3\). The global calculation finds no additional primary quadratic from another chart, and none involving a vertex-square coordinate.

This completeness concerns the primary obstruction only. It does not identify the full versal base. The reduced primary zero locus still has dimension \(89\), and the previously established bound \(h^{2,1}\le73\) for any actual smooth Calabi–Yau smoothing is unchanged. Any stricter dimension bound must use information beyond additional primary quadrics.

## Chain decomposition

Write the subdivided path in order as

\[
y_0=u,\quad y_1,\ldots,y_k,\quad y_{k+1}=v,
\qquad m=k+1.
\tag{1}
\]

The four-cycle link of the original edge has vertices \(a_-,a_+,b_-,b_+\) and missing pairs

\[
a_-a_+,\qquad b_-b_+.
\]

The closed replacement region is

\[
\operatorname{Path}_m*C_4.
\tag{2}
\]

Let \(B\) be the complement obtained by deleting all new vertices from \(\Gamma_k\). It is independent of \(k\): its facets are the \(60\) original tetrahedra not containing \(\{u,v\}\). The two pieces meet in the constant octahedral two-sphere

\[
D=\{u,v\}*C_4,
\qquad
\mathbf C[D]
=\frac{\mathbf C[u,v,a_-,a_+,b_-,b_+]}
 {(uv,a_-a_+,b_-b_+)}.
\tag{3}
\]

Here \(\{u,v\}\) denotes a zero-sphere, so \(uv\) is a missing edge. The subdivision replaces four tetrahedra by \(4m\) tetrahedra; hence

\[
f_3(\Gamma_k)=60+4m=64+4k.
\]

Each new vertex \(y_i\) has octahedral link with three opposite pairs

\[
\{y_{i-1},y_{i+1}\},\qquad
\{a_-,a_+\},\qquad
\{b_-,b_+\}.
\tag{4}
\]

## Rational normal curve family

Introduce parameters \(\tau_1,\ldots,\tau_k\). For \(0\le i\le m\), define the integer vector

\[
h_i=(\max(i-r,0))_{r=1}^{m-1}\in\mathbf Z^{m-1}.
\]

For \(0\le i<j\le m\) with \(j-i\ge2\), put

\[
p=\left\lfloor\frac{i+j}{2}\right\rfloor,
\qquad
q=\left\lceil\frac{i+j}{2}\right\rceil,
\qquad
c_{ij}=\prod_{r=1}^{k}\tau_r^{(h_i+h_j-h_p-h_q)_r}.
\tag{5}
\]

Each exponent is nonnegative, since each function \(i\mapsto\max(i-r,0)\) is convex. Define

\[
G_{ij}=y_i y_j-c_{ij}y_p y_q.
\tag{6}
\]

These equations are a monic Gröbner basis over \(\mathbf C[\tau]\), with leading monomials \(y_i y_j\) for nonadjacent path indices. Here is a direct proof. Replacing a nonadjacent pair by the balanced pair \((p,q)\) strictly decreases the sum of the squares of its indices and preserves both total degree and index sum. A monomial of degree \(d\) and index sum \(s\) therefore reduces to the unique monomial supported on the two consecutive indices \(\lfloor s/d\rfloor,\lceil s/d\rceil\), with multiplicities determined by \(d,s\). Its accumulated coefficient is

\[
\tau^{\sum h_{\text{initial index}}-\sum h_{\text{final index}}},
\]

independent of the reduction path. This proves confluence. Equivalently, independence of the normal monomials follows by mapping

\[
y_i\longmapsto\tau^{h_i}s^{m-i}t^i
\]

into \(\mathbf C[\tau,s,t]\): different normal monomials of a fixed degree have different index sums. The quotient by (6) is thus free over \(\mathbf C[\tau]\), with the path Stanley–Reisner monomials as basis.

When every \(\tau_i\ne0\), rescaling the \(y_i\) identifies this quotient with the degree-\(m\) rational normal curve ring. At \(\tau=0\), every \(c_{ij}\) vanishes, so its fiber is the exact path face ring. In particular

\[
c_{i-1,i+1}=\tau_i,
\tag{7}
\]

while \(c_{ij}\) has parameter degree at least two when \(j-i\ge3\).

## Global flat family

Add parameters \(\beta_1,\ldots,\beta_k,\gamma_1,\ldots,\gamma_k\), and set

\[
Q_A=a_-a_+-\sum_{i=1}^{k}\beta_i y_i^2,
\qquad
Q_B=b_-b_+-\sum_{i=1}^{k}\gamma_i y_i^2.
\tag{8}
\]

The homogeneous ideal of the family is obtained from the missing-edge ideal of \(\Gamma_k\) as follows:

* Replace each nonadjacent path generator \(y_i y_j\) by (6).
* Replace \(a_-a_+\) and \(b_-b_+\) by (8).
* Keep every other missing-edge generator unchanged.

These displayed quadrics form a monic Gröbner basis over the full polynomial parameter ring

\[
A=\mathbf C[\tau_1,\ldots,\tau_k,
             \beta_1,\ldots,\beta_k,
             \gamma_1,\ldots,\gamma_k].
\tag{9}
\]

Choose a monomial order refined from weights \(i^2+1\) on \(y_i\), and a sufficiently larger common weight on \(a_\pm,b_\pm\). Then (6) has its unbalanced monomial as leading term, while (8) has leading terms \(a_-a_+\) and \(b_-b_+\).

The path relations already form a Gröbner basis by the preceding argument. The two leading terms in (8) are relatively prime to each other and to every path leading term, so the product criterion handles those pairs. The only remaining critical pairs involve an unchanged missing edge sharing a variable with a changed generator:

* If an unchanged missing edge \(z y_i\) shares a path variable with (6), then \(z\) is outside the six vertices of (3). Every interior \(y_r\) satisfies the unchanged relation \(z y_r=0\). Both balanced indices in (6) are strictly between its endpoints, so its entire tail is killed by such a relation.
* If an unchanged missing edge \(z a_-\), for example, shares a variable with \(Q_A\), then \(z\) is again outside those six vertices: the chain endpoints and all path vertices are adjacent to \(a_-\), and the other link vertices cause no distinct missing edge involving \(a_-\). Each term \(z y_i^2\) in the tail is zero by the unchanged relation \(z y_i=0\). The other three cases are identical.

Thus every critical pair reduces to zero. The standard monomials are exactly the Stanley–Reisner monomials of \(\Gamma_k\), so the graded coordinate ring is free over \(A\). Taking Proj gives the asserted projective flat family with its exact central fiber and constant Hilbert polynomial.

The first-order part of the equations is

\[
\begin{aligned}
y_{i-1}y_{i+1}&\longmapsto\tau_i y_i^2,\\
a_-a_+&\longmapsto\beta_i y_i^2,\\
b_-b_+&\longmapsto\gamma_i y_i^2.
\end{aligned}
\tag{10}
\]

By (4) and the cotangent-cohomology description used in the approved intrinsic note, these are precisely the three independent vertex-square classes at \(y_i\). Hence the Kodaira–Spencer map is injective on the \(3k\) parameters. This is integration of actual intrinsic tangent directions, not merely a family of projective coordinate changes.

## General fiber

Let \(Z\) be the subscheme supported on the path coordinates and the four link coordinates, defined by (6) and (8). For nonzero \(\tau_i\), its coordinate ring is the rational normal curve ring with four variables added, followed by the two quadratic equations (8). It has dimension four as a graded ring and degree

\[
\deg Z=4m=4(k+1).
\tag{11}
\]

For general \(\beta,\gamma\), both right sides in (8) are nonzero in the rational normal curve domain. Adjoining a pair of variables with relation \(xy=f\) to a domain, with \(f\ne0\), again gives a domain: multiplication by \(x\) is injective in the usual normal form, and localization at \(x\) embeds the quotient in a Laurent polynomial domain. Applying this twice proves that \(Z\) is integral.

Setting all interior path variables to zero gives exactly (3), since the endpoint relation becomes \(uv=0\), and both tails in (8) vanish. Therefore \(Z\) meets the fixed complement \(B\) along the constant scheme \(D\). One can also express the whole coordinate ring as the graded fiber product

\[
A[B]\times_{A[D]} A[Z].
\tag{12}
\]

This gives another flatness proof: the surjective difference map to the constant flat ring \(A[D]\) has flat source and flat kernel.

The monic Gröbner basis has squarefree initial ideal, so every field fiber is reduced. On the open set where some interior \(y_i\ne0\), all coordinates outside the six-vertex boundary and the path vanish, and the family coincides with \(Z\). Its closure is the single integral component \(Z\). The closed complement is the fixed \(B\), whose \(60\) coordinate \(\mathbf P^3\)'s remain components. None is contained in \(Z\), because every facet of \(B\) contains a vertex outside the six-vertex boundary. Thus the general fiber has exactly \(61\) components.

To check smoothness on the new region, rescale the nonzero-\(\tau\) rational normal curve coordinates. On any interior chart, all interior charts coincide, the base coordinate \(z=t/s\) is invertible, and the equations become

\[
a_-a_+=f(z),\qquad b_-b_+=g(z),
\qquad z\in\mathbf G_m,
\tag{13}
\]

where \(f\) and \(g\) are general linear combinations of \(1,z^2,\ldots,z^{2k-2}\). For \(k=1\), they are nonzero constants and this open set is \((\mathbf G_m)^3\). For \(k\ge2\), choose them with simple roots in \(\mathbf G_m\) and with no common root. Such choices form a nonempty open set; for example \(z^{2k-2}-1\) and \(z^{2k-2}-2\) work. The Jacobian of (13) then has rank two everywhere. Hence the entire open set where at least one new vertex coordinate is nonzero is smooth for general parameters.

This reduces the remaining smoothing problem to the interaction with the persistent complement. Its scheme and boundary are fixed, but the attached degree-\(4(k+1)\) component varies with \(k\); no uniform bound for that remaining deformation problem follows from (12).

## Complete primary obstruction at the first step

For \(\Gamma_1\), the approved tangent basis has \(130\) edge-monomial directions and \(15\) vertex-square directions. The Stanley–Reisner ideal has \(51\) missing-edge generators \(g\). Write the chosen first-order lifts as

\[
F_g=g-\phi_g,
\]

where \(\phi_g\) is linear in the tangent parameters and quadratic in the vertex variables.

For each pair of generators \(g,h\), take the Taylor syzygy with least common multiple \(L\):

\[
\frac Lg e_g-\frac Lh e_h.
\]

There are \(\binom{51}{2}=1275\) such syzygies, and they generate the first syzygy module. Because \(\phi\) is a first-order deformation, the polynomial

\[
\frac Lg\phi_g-\frac Lh\phi_h
\]

lies in the original monomial ideal. Divide each monomial by a fixed original generator and use the resulting expression to lift this syzygy to first order. Substitution leaves a second-order residual \(R_{g,h}\) in the face ring.

Let \(D\in\mathbf Z^{17}\) be a sum of two tangent multidegrees. A possible second-order correction to generator \(g\), in this multidegree, is a scalar multiple of the unique monomial of exponent \(\deg(g)+D\), if that monomial is nonnegative and standard; otherwise there is no correction. On a Taylor relation, the coefficient equation is therefore

\[
Q_g-Q_h=R_{g,h},
\tag{14}
\]

with nonexistent correction variables interpreted as zero. All rows with a standard target monomial must be imposed, including the rows whose residual is zero. Thus solvability is exactly a potential problem on a finite graph of correction variables: residuals must sum to zero around every cycle, and along every path between fixed zero nodes. There is no rank approximation in this calculation.

The certificate below performs this calculation in all \(452\) multidegrees with a nonzero residual. It obtains \(240\) independent quadrics: \(144\) monomials and \(96\) binomials. It then constructs the octagon-edge coefficient equations independently from the tangent restriction maps and checks exact equality of the two normalized polynomial sets. No vertex-square parameter occurs.

Lifting all generators of the first syzygy module is the ideal-theoretic flat lifting criterion over the square-zero extension \(\mathbf C[\epsilon]/(\epsilon^3)\to\mathbf C[\epsilon]/(\epsilon^2)\). Consequently these \(240\) equations are sufficient as well as necessary for a second-order lift. The established identification of the graded and intrinsic polarized tangent problem applies here, as in [the intrinsic note](stellar-intrinsic-obstruction-bound.md). This proves the primary-obstruction completeness asserted above.

The equations are used scheme-theoretically. Replacing them by the radical graph ideal is appropriate for the earlier dimension bound, but not for the universal second-order lifting statement.

## Exact certificate

Save the following code to a temporary Python file and run `uv run <file.py>`. It uses only standard-library exact arithmetic. The Taylor-syzygy calculation, rather than a comparison of tangent dimensions, supplies the completeness assertion.

```python
from itertools import combinations, combinations_with_replacement
from collections import defaultdict,Counter
from functools import lru_cache
from fractions import Fraction

N=17
F={frozenset((i,(i+1)%8,8+j,8+(j+1)%8)) for i in range(8) for j in range(8)}
F={f for f in F if not {0,8}<=f}|{frozenset((f-{r})|{16}) for f in F if {0,8}<=f for r in (0,8)}
faces={frozenset()}
for f in F:
 for k in range(1,5):faces.update(map(frozenset,combinations(f,k)))
def link(s):
 s=frozenset(s)
 return {f for f in faces if not f&s and f|s in faces}
def suspension(L):
 vv=set().union(*L)
 return [tuple(sorted((a,b))) for a,b in combinations(sorted(vv),2) if frozenset((a,b)) not in L and all(f|{a} in L or f|{b} in L for f in L)]
edges=sorted(tuple(sorted(f)) for f in faces if len(f)==2)
vp=[((i,i),b) for i in range(N) for b in suspension(link({i}))]
ep=[(e,b) for e in edges for b in suspension(link(e))]
T=ep+vp
missing=[f for f in combinations(range(N),2) if frozenset(f) not in faces]
def exponent(vertices):return tuple(vertices.count(i) for i in range(N))
def plus(a,b):return tuple(x+y for x,y in zip(a,b))
def minus(a,b):return tuple(x-y for x,y in zip(a,b))
gens=list(map(exponent,missing));gidx={g:i for i,g in enumerate(gens)}
phi=defaultdict(list)
weights=[]
for p,(positive,negative) in enumerate(T):
 pos=exponent(positive);neg=exponent(negative)
 phi[gidx[neg]].append((p,pos));weights.append(minus(pos,neg))
@lru_cache(None)
def standard(m):return min(m)>=0 and frozenset(i for i,x in enumerate(m) if x) in faces
syzygy=[]
R=defaultdict(lambda:defaultdict(Counter))
for g,h in combinations(range(len(gens)),2):
 L=tuple(max(x,y) for x,y in zip(gens[g],gens[h]));a=minus(L,gens[g]);b=minus(L,gens[h])
 s=len(syzygy);syzygy.append((g,h,L))
 D1=Counter()
 for p,m in phi[g]:D1[p,plus(a,m)]+=1
 for p,m in phi[h]:D1[p,plus(b,m)]-=1
 for (p,m),co in D1.items():
  if not co:continue
  assert not standard(m),(s,p,m)
  j=next(j for j,gg in enumerate(gens) if all(x>=y for x,y in zip(m,gg)))
  factor=minus(m,gens[j])
  for q,n in phi[j]:
   out=plus(factor,n)
   if standard(out):
    pair=tuple(sorted((p,q)));D=plus(weights[p],weights[q])
    assert out==plus(L,D)
    R[D][s][pair]+=co
for D in list(R):
 for s in list(R[D]):
  R[D][s]=Counter({p:c for p,c in R[D][s].items() if c})
  if not R[D][s]:del R[D][s]
 if not R[D]:del R[D]
print('generators',len(gens),'tangent',len(T),'Taylor syzygies',len(syzygy),'nonzero multidegrees',len(R),flush=True)

def padd(a,b,sign=1):
 c=a.copy()
 for p,v in b.items():
  c[p]=c.get(p,0)+sign*v
  if not c[p]:del c[p]
 return c

def normal(poly):
 if not poly:return ()
 lead=min(poly);v=poly[lead]
 return tuple(sorted((p,Fraction(c,v)) for p,c in poly.items()))
all_equations=set();byD={};blockinfo=[]
for num,(D,RR) in enumerate(R.items()):
 possible={g for g,m in enumerate(gens) if standard(plus(m,D))}
 adjacency=defaultdict(list)
 eq=[]
 for s,(g,h,L) in enumerate(syzygy):
  if not standard(plus(L,D)):continue
  a=g if g in possible else -1;b=h if h in possible else -1
  r=dict(RR.get(s,{}))
  if a==b:
   if r:eq.append(r)
  else:
   adjacency[a].append((b,r))
   adjacency[b].append((a,{p:-c for p,c in r.items()}))
 # relation Q_a - Q_b = r; if Q_a=P_a, assign P_b=P_a-r.
 potential={}
 for root in adjacency:
  if root in potential:continue
  potential[root]={};todo=[root]
  while todo:
   a=todo.pop()
   for b,r in adjacency[a]:
    val=padd(potential[a],r,-1)
    if b not in potential:potential[b]=val;todo.append(b)
    else:
     residual=padd(val,potential[b],-1)
     if residual:eq.append(residual)
 # independent equations by sparse exact row elimination
 piv={}
 for poly in eq:
  row={p:Fraction(c) for p,c in poly.items()}
  while row:
   p=min(row)
   if p not in piv:
    co=row[p];row={q:v/co for q,v in row.items()};piv[p]=row;break
   row=padd(row,{q:v*row[p] for q,v in piv[p].items()},-1)
 es=[normal(row) for row in piv.values()]
 all_equations.update(es)
 byD[D]=es
 blockinfo.append((len(possible),len(eq),len(es)))
print('independent global quadrics',len(all_equations),'term lengths',Counter(map(len,all_equations)),flush=True)
assert len(all_equations)==240
assert Counter(map(len,all_equations))=={1:144,2:96}
assert not any(a>=len(ep) or b>=len(ep)
               for eq in all_equations for (a,b),c in eq)

index={p:i for i,p in enumerate(ep)}
local=set()
for e in edges:
    L=link(e); vertices=set().union(*L)
    if len(vertices)!=8:
        continue
    adjacent={r:sorted(s for s in vertices if s!=r
                       and frozenset((r,s)) in L) for r in vertices}
    cycle=[min(vertices),adjacent[min(vertices)][0]]
    while len(cycle)<8:
        cycle.append(next(s for s in adjacent[cycle[-1]] if s!=cycle[-2]))
    coeff=[[index.get((tuple(sorted((a,r))),tuple(sorted(adjacent[r]))))
            for a in e] for r in cycle]
    for i in range(8):
        p,q=coeff[i],coeff[(i+1)%8]
        terms=[[(p[0],q[0])],[(p[0],q[1]),(p[1],q[0])],[(p[1],q[1])]]
        for row in terms:
            poly=Counter(tuple(sorted(pair)) for pair in row if None not in pair)
            if poly:
                local.add(normal(poly))
assert all_equations==local
print('exact equality with the 240 octagon-chart equations; no vertex-square term')
print('all assertions passed')
```

Output:

```text
generators 51 tangent 145 Taylor syzygies 1275 nonzero multidegrees 452
independent global quadrics 240 term lengths Counter({1: 144, 2: 96})
exact equality with the 240 octagon-chart equations; no vertex-square term
all assertions passed
```

## Scope

The new family integrates all new-vertex square directions along the unbounded stellar chain and smooths its entire new open region. Its general fiber remains reducible with exactly 61 components. The complete primary calculation identifies a precise limit of the earlier quadratic method: it already accounts for every primary obstruction at the first step. Neither result decides smoothability of an exact positive stellar fiber, computes the Picard lattice of a smooth fiber, or proves a uniform Hodge bound. Higher intrinsic obstruction equations and a deformation that removes the persistent complement remain unresolved.
