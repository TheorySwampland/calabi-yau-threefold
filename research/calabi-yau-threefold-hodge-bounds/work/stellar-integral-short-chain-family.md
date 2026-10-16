# Integral short-chain family

Batch-forty-three local description: the [degree-68 endpoint ring](stellar-endpoint-local-ring.md) shows that an entire line, not just its endpoints, remains singular. Its generic transverse full tangent cone is a degree-five genus-one cycle of a conic and three lines. Exact local equations are recorded, but smoothability is still undecided.

Date: 2026-10-16. Status: exact global families with integral nonzero fibers, pending independent mathematical review.

## Result

For

\[
2\le m=k+1\le5,
\tag{1}
\]

the local smoothing parameter of [the accepted two-component fiber](stellar-two-component-integration.md) extends to an explicit global family over \(\mathbf A^1_\delta\). Its equations have parameter degree at most two. The special fiber is exactly the accepted two-component fiber at \(\varepsilon=1\); every nonzero fiber is **integral**, projective, reduced, and Gorenstein, with

\[
\omega_X\simeq\mathcal O_X,
\qquad H^1(X,\mathcal O_X)=H^2(X,\mathcal O_X)=0.
\tag{2}
\]

The polarization degrees are

\[
H^3=60+4m\in\{68,72,76,80\}.
\tag{3}
\]

A common squarefree initial ideal is exactly \(I_{\Gamma_k}\), so each of these integral fibers has a direct projective flat degeneration to the original stellar Stanley–Reisner scheme.

These fibers are **singular**. The coordinate point \(a_6=1\) persists, and its Zariski tangent dimension is \(m+9>3\). Thus (2) does not supply a smooth Calabi–Yau threefold, a Picard-rank calculation, or a Hodge-number example. The construction and proof in this note cover exactly (1); no existence or nonsmoothability claim is made for \(m\ge6\).

## Global equation

Use the coordinates

\[
a_0,\ldots,a_6,\qquad b_0,\ldots,b_6,
\qquad y_0=u,y_1,\ldots,y_m=v.
\]

Begin with equations (4)–(11) of [the two-component integration](stellar-two-component-integration.md), specialized to \(\varepsilon=1\). In particular the \(a\)-core has

\[
c=b_1+y_1,
\qquad a_ru=c a_{r-1}\ (1\le r\le4),
\qquad a_5u=c a_4+c^2.
\tag{4}
\]

Put

\[
h=m-1\le4,
\qquad d=\delta a_h.
\tag{5}
\]

Retain every \(a\)-core equation. In the \(b\)-path, replace these eight equations:

\[
\begin{aligned}
b_0b_5&=b_2b_3+d b_1,\\
b_0b_6&=b_3^2+v^2+2d b_2,\\
b_1b_5&=b_3^2+d b_2,\\
b_1b_6&=b_3b_4+2d b_3+dv,\\
b_2b_5&=b_3b_4+d b_3,\\
b_2b_6&=b_4^2+2d b_4+d^2,\\
b_3b_5&=b_4^2+d b_4,\\
b_3b_6&=b_4b_5+d b_5.
\end{aligned}
\tag{6}
\]

All other \(b\)-path equations remain ordinary rational-normal relations. This is the same anticanonical \(\mathbf P(1,1,2)\) core that effected the earlier merger, now on the \(b\)-side and coupled through \(d=\delta a_h\).

For the \(y\)-path, keep every relation not involving \(y_0\), and replace

\[
y_0y_j
=y_{\lfloor j/2\rfloor}y_{\lceil j/2\rceil}
+\delta a_{j-2}b_0
\qquad(2\le j\le m).
\tag{7}
\]

For \(1\le i<m\), put \(e_{r,i}=\min(r,m-i)\). The transported \(a\)-cross equations become

\[
\begin{aligned}
a_ry_i&=a_{r-e_{r,i}}y_{i+e_{r,i}}
 &&(1\le r\le4),\\
a_5y_i&=a_{5-e_{5,i}}y_{i+e_{5,i}}
+y_1y_{i+1}+\delta a_i b_0.
\end{aligned}
\tag{8}
\]

Finally, replace the old zero \(b\)-cross equations by

\[
\begin{aligned}
b_ry_i&=\delta a_{i-1}b_{r-1}
 &&(1\le r\le4, 1\le i\le m),\\
b_5y_i&=\delta a_{i-1}b_4+\delta^2a_{i-1}a_h
 &&(1\le i\le m).
\end{aligned}
\tag{9}
\]

These are complete equations, with no omitted higher-order terms. Every index in (5), (7)–(9) lies in the pure-power part \(a_0,\ldots,a_4\) of the \(a\)-core; this is where the restriction \(m\le5\) enters. Setting \(\delta=0\) recovers the accepted two-component fiber exactly.

## Flatness certificate

The four values of \(m\) in (1) form a finite claimed range. The exact certificate below proves the monic Gröbner-basis assertion for every value in that range, over the full polynomial ring \(\mathbf C[\delta]\), with no truncation in \(\delta\).

Here is the common-order construction used in the certificate. The two-component fiber has the strict positive weight order \(w_0\) from the preceding note. It also has the auxiliary grading

\[
\begin{aligned}
W(a_i)&=12-2i,\\
W(b_j)&=m+3+(1-m)j,\\
W(y_i)&=6-2i.
\end{aligned}
\tag{10}
\]

Every term of the base equations has the weight of its leading monomial. A new term multiplied by \(\delta^r\) has auxiliary weight

\[
W(\text{leading monomial})+r(m+7).
\tag{11}
\]

Therefore an order with variable weights

\[
w=C-LW+w_0
\tag{12}
\]

works for all equations: choose \(L\) larger than the finitely many ratios of increases in \(w_0\) to the positive increases in (11), and then choose \(C\) so every variable weight is positive. The original missing-edge monomial is then strictly leading in every quadratic equation.

For each of the four values of \(m\), the certificate reduces every S-pair with shared leading variables to zero using integer polynomial arithmetic in \(\delta\). Pairs with relatively prime leading monomials satisfy the product criterion. Thus all the displayed equations form a monic Gröbner basis with exact initial ideal \(I_{\Gamma_k}\). Their standard monomials give a free module over \(\mathbf C[\delta]\), proving projective flatness. Squarefreeness of the initial ideal proves reducedness of every field fiber.

The initial ring is the Gorenstein face ring of a triangulated three-sphere, with \(a\)-invariant zero. Gröbner degeneration preserves its Hilbert series, and the deformed ring is Cohen–Macaulay; upper semicontinuity of the last Betti number gives type one. Hence the deformed ring is Gorenstein with the same \(a\)-invariant. This proves the dualizing-sheaf statement in (2). Arithmetic Cohen–Macaulayness gives the two intermediate structure-sheaf cohomology vanishings.

Finally, weight-homogenization under (12), for any fixed nonzero \(\delta\), gives the asserted direct flat degeneration to exact \(Y_k\).

## Exact smoothing chart

Work on the projective chart

\[
a_0=1,
\qquad b_0\ne0,
\]

and write \(p=a_1\), \(z=y_1\). The unchanged \(a\)-core and transported equations eliminate the other \(a\)- and \(y\)-coordinates:

\[
\begin{aligned}
a_i&=p^i &&(0\le i\le4),\\
a_5&=p^5+p^2u,&a_6&=(p^3+u)^2,\\
y_i&=p^{i-1}z &&(1\le i\le m),\\
b_1&=pu-z.
\end{aligned}
\tag{13}
\]

The first equation of (9) with \(r=i=1\) is exactly

\[
z(pu-z)=\delta b_0.
\tag{14}
\]

Set \(q=b_1/b_0\). The deformed \(b\)-core eliminates its remaining coordinates as

\[
\begin{aligned}
b_i&=b_0q^i &&(1\le i\le4),\\
b_5&=b_0q^5+dq,\\
b_6&=(b_0q^3+v)^2/b_0,
\qquad d=\delta p^{m-1},\quad v=p^{m-1}z.
\end{aligned}
\tag{15}
\]

Conversely, substitutions (13)–(15) satisfy all global equations using only \(qz=\delta\), which is equivalent to (14). In particular the modified \(y_0y_j\) relations and the extra term in \(a_5y_i\) are precisely the multiples of (14) needed for compatibility. Thus the entire open family is exactly

\[
\operatorname{Spec}
\frac{\mathbf C[p,u,z,b_0,b_0^{-1},\delta]}
 {\bigl(z(pu-z)-\delta b_0\bigr)}.
\tag{16}
\]

This proves that the local smoothing parameter is genuinely global and integrated to all orders. For \(\delta\ne0\), solving for \(b_0\) identifies (16) with

\[
\operatorname{Spec}
\mathbf C\bigl[p,u,z,1/\bigl(z(pu-z)\bigr)\bigr].
\tag{17}
\]

It is a smooth integral open threefold.

## Global integrality

The special fiber has exactly two integral components, by the accepted construction. Both meet the open chart \(a_0b_0\ne0\): there they are the two components \(z=0\) and \(pu-z=0\) of (14) at \(\delta=0\). Consequently the complement \(a_0b_0=0\) has dimension at most two in the special fiber.

Every irreducible component of the geometric generic fiber must meet this same open chart. Otherwise its closure, after a finite base change to a discrete valuation ring if necessary, would be contained in \(a_0b_0=0\). Properness gives a nonempty special fiber of that closure. Since the closure is a horizontal integral family of threefolds, its special fiber has dimension three. This contradicts the preceding dimension bound for the boundary of the special fiber.

But the geometric generic open chart (17) is integral, and so cannot meet two different generic irreducible components. Thus the geometric generic projective fiber is irreducible. It is reduced by the squarefree initial ideal, hence integral.

This conclusion applies to every nonzero complex parameter, not merely a sufficiently general parameter. Equations (10)–(11) give a torus action with variable weights \(W\) and parameter weight \(-(m+7)\). It acts transitively on the nonzero parameter values over \(\mathbf C\). Equivalently, a finite power base change trivializes the family over \(\mathbf G_m\). Hence every nonzero fiber is isomorphic to an integral fiber.

## Persistent singularity

Let \(P_a\) be the coordinate point \(a_6=1\), with every other coordinate zero. It belongs to every fiber. At this point the nonzero linear parts of the equations span exactly

\[
a_0,a_1,a_2,a_3,a_4.
\tag{18}
\]

All terms containing \(\delta\) have zero linear part there. The ambient projective dimension is \(m+14\), so the Zariski tangent dimension is

\[
\dim T_{P_a}X=m+14-5=m+9.
\tag{19}
\]

The point is therefore singular for all the nonzero fibers in (1). The certificate checks (18) directly as well as flatness. The next global problem is smoothing the remaining endpoint singularities on this already integral threefold; smoothing the former common-line germ alone has not done so.

For the degree-68 and degree-76 cases, \(H\) is primitive modulo torsion: any divisibility \(H=rL\) modulo torsion would imply \(r^3\mid H^3\), and these two degrees are cube-free. This argument says nothing about Picard rank. No primitivity conclusion is drawn here for the degrees 72 and 80, and no Hodge number is assigned to these singular fibers.

## Certificate

The following standard-library code constructs the exact equations and checks all four values in the asserted range. It uses a terminating monomial order and full polynomial normal forms; the test is not a finite-order deformation calculation. Run with `uv run <file.py>`.

No completed primary or cubic obstruction computation at \(\Gamma_1\) was rerun. No excluded construction-branch finding or temporary computation was read or used.

```python
from itertools import combinations
from collections import Counter
from functools import lru_cache

def build(m):
 N=m+15;A=list(range(7));B=list(range(7,14));Y=list(range(14,N));b=B[1];u=Y[0]
 def mon(v):return tuple(v.count(i) for i in range(N))
 def add(a,b):return tuple(x+y for x,y in zip(a,b))
 def sub(a,b):return tuple(x-y for x,y in zip(a,b))
 gens=[];tails=[]
 def path(V):
  for i in range(len(V)):
   for j in range(i+2,len(V)):
    ts=[(0,mon([V[(i+j)//2],V[(i+j+1)//2]]),1)]
    if V==A and (i,j)==(0,6):ts.append((0,mon([u,u]),1))
    if V==B and (i,j)==(0,6):ts.append((0,mon([Y[-1],Y[-1]]),1))
    gens.append(mon([V[i],V[j]]));tails.append(ts)
 path(A);path(B);path(Y)
 for r in range(1,6):
  for i in range(m):
   terms=[]
   if i>0:
    d=min(r,m-i);terms.append((d,mon([A[r-d],Y[i+d]]),1))
    if r==5:terms.append((2,mon([Y[1],Y[i+1]]),1))
   gens.append(mon([A[r],Y[i]]));tails.append(terms)
 for r in range(1,6):
  for y in Y[1:]:gens.append(mon([B[r],y]));tails.append([])
 c=[(0,b),(1,Y[1])]
 def extra(pair,other,mult=1):
  ts=tails[gens.index(mon(pair))]
  for degree,var in c:ts.append((degree,mon([var,other]),mult))
 def square(pair):
  ts=tails[gens.index(mon(pair))]
  for degree,var in c:
   for order,other in c:ts.append((degree+order,mon([var,other]),1))
 for i in range(4):extra([i,5],i+1)
 for i in range(3):extra([i,6],i+2,2)
 extra([3,6],5);extra([1,6],u);square([2,6])
 for i in range(1,6):extra([i,u],i-1)
 square([5,u])
 return gens,[[n for degree,n,c in ts for repeat in range(c)] for ts in tails]

def verify(m):
 N=m+15;A=list(range(7));B=list(range(7,14));Y=list(range(14,N));h=m-1
 def mon(v):return tuple(v.count(i) for i in range(N))
 def add(a,b):return tuple(x+y for x,y in zip(a,b))
 def sub(a,b):return tuple(x-y for x,y in zip(a,b))
 gens,base=build(m);tails=[[(0,n,1) for n in ts] for ts in base]
 def extra(pair,target,degree=1,mult=1):tails[gens.index(mon(pair))].append((degree,mon(target),mult))
 for i in range(4):extra([B[i],B[5]],[A[h],B[i+1]])
 for i in range(3):extra([B[i],B[6]],[A[h],B[i+2]],mult=2)
 extra([B[3],B[6]],[A[h],B[5]])
 extra([B[1],B[6]],[A[h],Y[m]])
 extra([B[2],B[6]],[A[h],A[h]],degree=2)
 for j in range(2,m+1):extra([Y[0],Y[j]],[A[j-2],B[0]])
 for i in range(1,m):extra([A[5],Y[i]],[A[i],B[0]])
 for r in range(1,6):
  for i in range(1,m+1):
   extra([B[r],Y[i]],[A[i-1],B[r-1]])
   if r==5:extra([B[r],Y[i]],[A[i-1],A[h]],degree=2)
 # A new common order: keep the old strict order at parameter degree zero,
 # and dominate its change by the positive multigrading shift of each new term.
 MB=m*m+1;U=MB+100*m*m;MA=2*U+100
 old=[MA+(2*i-6)**2 for i in range(7)]+[MB+(2*i-6)**2 for i in range(7)]+[(2*i-m)**2+1+100*m*(m-i) for i in range(m+1)]
 W=[12-2*i for i in range(7)]+[m+3+(1-m)*i for i in range(7)]+[6-2*i for i in range(m+1)]
 def weight(e,w):return sum(x*y for x,y in zip(e,w))
 D=m+7
 assert all(weight(n,W)-weight(gens[g],W)==p*D for g,ts in enumerate(tails) for p,n,c in ts)
 L=1+max([0]+[(weight(n,old)-weight(gens[g],old))//(p*D) for g,ts in enumerate(tails) for p,n,c in ts if p])
 raw=[a-L*b for a,b in zip(old,W)];C=1-min(raw);order=[a+C for a in raw]
 assert all(weight(gens[g],order)>weight(n,order) for g,ts in enumerate(tails) for p,n,c in ts)
 @lru_cache(None)
 def divisor(e):return next((g for g,v in enumerate(gens) if all(x>=y for x,y in zip(e,v))),None)
 @lru_cache(None)
 def nf(e):
  g=divisor(e)
  if g is None:return {(0,e):1}
  fac=sub(e,gens[g]);out=Counter()
  for p,n,c in tails[g]:
   for (q,r),d in nf(add(fac,n)).items():out[p+q,r]+=c*d
  return {key:c for key,c in out.items() if c}
 count=0
 for g,hg in combinations(range(len(gens)),2):
  if not any(x and y for x,y in zip(gens[g],gens[hg])):continue
  common=tuple(max(x,y) for x,y in zip(gens[g],gens[hg]));out=Counter()
  for d,sign in [(g,1),(hg,-1)]:
   fac=sub(common,gens[d])
   for p,n,c in tails[d]:
    for (q,r),e in nf(add(fac,n)).items():out[p+q,r]+=sign*c*e
  assert not any(out.values()),(m,g,hg,out)
  count+=1
 # At the coordinate point a6=1, all polynomial values vanish and the only
 # nonzero linear parts span a0,...,a4, for every parameter value.
 linear=[]
 for g,ts in enumerate(tails):
  row=Counter()
  for n,c in [(gens[g],1)]+[(n,-c) for p,n,c in ts]:
   assert n[6]!=2
   if n[6]==1:
    j=next(i for i,c in enumerate(n) if c and i!=6);row[j]+=c
  row={j:c for j,c in row.items() if c}
  if row:linear.append(row)
 assert {tuple(sorted(row.items())) for row in linear}=={((i,1),) for i in range(5)}
 print('m',m,'degree',60+4*m,'quadrics',len(gens),'exact S-pairs',count,'vertex tangent dimension',N-6,flush=True)

for m in [2,3,4,5]:verify(m)
print('all full polynomial family assertions passed; no truncation used')
```

Output:

```text
m 2 degree 68 quadrics 51 exact S-pairs 265 vertex tangent dimension 11
m 3 degree 72 quadrics 63 exact S-pairs 402 vertex tangent dimension 12
m 4 degree 76 quadrics 76 exact S-pairs 574 vertex tangent dimension 13
m 5 degree 80 quadrics 90 exact S-pairs 784 vertex tangent dimension 14
all full polynomial family assertions passed; no truncation used
```
