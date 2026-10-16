# Two-component integration of the stellar chain

Batch-forty-two extension: the [short-chain integral family](stellar-integral-short-chain-family.md) merges the last two components for m=2,3,4,5. All nonzero fibres are integral Gorenstein threefolds of degrees 68,72,76,80 with trivial dualizing sheaf, but their endpoint vertices remain singular. This is not an all-length integration or a smooth Calabi–Yau family.

Date: 2026-10-16. Status: explicit all-order global family for every chain length, pending independent mathematical review.

## Result

Let \(m=k+1\ge2\), and let \(T_m\) be the three-component fiber on the branch \(s=t=1\) of [the accepted global cusp compatibility family](stellar-global-cusp-compatibility.md). There is an explicit projective flat family over \(\mathbf A^1_\varepsilon\) whose special fiber is exactly \(T_m\) and whose nonzero fibers have exactly two reduced integral components, of degrees

\[
48,\qquad 12+4m.
\tag{1}
\]

The degree-48 component stays fixed. The old degree-12 component and the degree-\(4m\) component merge globally into the second component of (1). The equations have parameter degree at most five and require no undisplayed higher-order corrections.

A common squarefree initial ideal is exactly \(I_{\Gamma_k}\). Thus every nonzero fiber in (1) also has a direct projective flat degeneration to the original stellar Stanley–Reisner scheme \(Y_k\). The total degree is unchanged:

\[
48+(12+4m)=64+4k.
\tag{2}
\]

At a general point of the former common line \(L_{00}=\mathbf P\langle a_0,b_0\rangle\), the new transverse germ has the hypersurface equation

\[
z(pu-\varepsilon z)=0.
\tag{3}
\]

This whole local germ admits the explicit smoothing \(z(pu-\varepsilon z)=\delta\). Its analytic form is independent of the chain length. The construction here does **not** extend \(\delta\) globally: the projective fibers still have two components, and no integral or smooth Calabi–Yau fiber, Picard conclusion, or uniform Hodge bound is claimed.

## Coordinate

Use

\[
a_0,\ldots,a_6,\qquad b_0,\ldots,b_6,
\qquad y_0=u,y_1,\ldots,y_m=v.
\]

For a path \(x_0,\ldots,x_d\), write its ordinary rational-normal equations as

\[
x_ix_j=x_{\lfloor(i+j)/2\rfloor}x_{\lceil(i+j)/2\rceil}
\qquad(j-i\ge2).
\tag{4}
\]

Keep all the \(y\)-path equations. Keep all the \(b\)-path equations except the endpoint equation, which remains

\[
b_0b_6=b_3^2+v^2.
\tag{5}
\]

Keep the zero relations

\[
b_ry_i=0\qquad(1\le r\le5, 1\le i\le m).
\tag{6}
\]

The only new ingredient in the weighted-projective core is the substitution

\[
c=b_1+\varepsilon y_1.
\tag{7}
\]

Here \(c\) is an abbreviation, not an additional projective coordinate.

## Core equation

Use all fifteen \(a\)-path equations (4), replacing the following eight:

\[
\begin{aligned}
a_0a_5&=a_2a_3+c a_1,\\
a_0a_6&=a_3^2+u^2+2c a_2,\\
a_1a_5&=a_3^2+c a_2,\\
a_1a_6&=a_3a_4+2c a_3+cu,\\
a_2a_5&=a_3a_4+c a_3,\\
a_2a_6&=a_4^2+2c a_4+c^2,\\
a_3a_5&=a_4^2+c a_4,\\
a_3a_6&=a_4a_5+c a_5.
\end{aligned}
\tag{8}
\]

The five core cross-relations are

\[
a_ru=c a_{r-1}\quad(1\le r\le4),
\qquad a_5u=c a_4+c^2.
\tag{9}
\]

These are the accepted anticanonical \(\mathbf P(1,1,2)\) equations with the new substitution (7).

For the remaining cross-relations, put

\[
d_{r,i}=\min(r,m-i),
\qquad
T_{r,i}=\varepsilon^{d_{r,i}}
 a_{r-d_{r,i}}y_{i+d_{r,i}}
\quad(1\le r\le5, 1\le i<m).
\tag{10}
\]

Replace their former zero equations by

\[
\begin{aligned}
a_ry_i&=T_{r,i} &&(1\le r\le4, 1\le i<m),\\
a_5y_i&=T_{5,i}+\varepsilon^2y_1y_{i+1}
 &&(1\le i<m).
\end{aligned}
\tag{11}
\]

Equations (4)–(11) are the complete construction. At \(\varepsilon=0\), (7) becomes \(c=b_1\), and (11) becomes the old zero relation. Thus the special fiber is exactly the previously accepted three-component fiber.

The formula reflects the local transport relation \(p y_i=\varepsilon y_{i+1}\). Applying it repeatedly either reaches \(y_m\) or exhausts the power of \(p\); this is the minimum in (10). The extra term in the second line of (11) comes from the core identity \(a_5=a_0p^5+cp\).

## Component construction

Fix \(\varepsilon\ne0\). The first integral subscheme is the unchanged component

\[
M_{48}=\operatorname{Proj}
\bigl((S\otimes R_B)/(c-b_1)\bigr),
\tag{12}
\]

where \(S\) is the fourth weighted Veronese ring of \(\mathbf C[X,Z,W]\), with weights \((1,1,2)\), and \(R_B\) is the degree-six rational-normal-curve ring. Its coordinates satisfy \(y_1=\cdots=y_m=0\). Its integrality and degree 48 were proved in the preceding note. Substitution into (4)–(11) shows that it remains contained in every fiber.

To construct the other integral subscheme, first define a projective integral surface \(\Sigma_{m,\varepsilon}\) as the closure of the following affine graph, in the \(a\)- and \(y\)-coordinates:

\[
\begin{aligned}
a_0&=1,&a_r&=p^r &&(1\le r\le4),\\
a_5&=p^5+p^2z,&a_6&=(p^3+z)^2,\\
y_i&=\varepsilon^{-i}p^i z &&(0\le i\le m).
\end{aligned}
\tag{13}
\]

The coordinates \(a_1,y_0\) recover \(p,z\), so this is an affine plane embedded as a graph. Let \(R_\Sigma\) be the homogeneous coordinate domain of its closure. Define

\[
N_{m,\varepsilon}
=\operatorname{Proj}
\frac{R_\Sigma[b_0,b_6]}{(b_0b_6-v^2)},
\tag{14}
\]

with \(b_1=\cdots=b_5=0\). Since \(v\ne0\) in \(R_\Sigma\), adjoining two variables with product equal to \(v^2\) gives a domain. Thus (14) is integral.

The equations of the family vanish on this subscheme. In the chart (13), the core has \(u=z\) and \(c=pz=\varepsilon y_1\). It is the chart of the accepted weighted-projective core with

\[
a_5=p^5+cp,
\qquad a_6=(p^3+u)^2.
\]

For (11), both sides of the first line equal \(\varepsilon^{-i}p^{r+i}z\). The two terms in the second line equal the two terms in

\[
(p^5+p^2z)\,\varepsilon^{-i}p^iz.
\]

All the remaining equations follow directly from the rational-normal parametrization and (14). Vanishing on the dense chart proves vanishing on its closure.

## Degree lower bound

Rescaling \(y_i\) by \(\varepsilon^i\) identifies the surfaces in (13) for nonzero \(\varepsilon\), so take \(\varepsilon=1\). Consider the two hyperplanes

\[
a_6+a_0=0,
\qquad y_m+a_5+\lambda a_0=0.
\tag{15}
\]

In the graph chart, put \(w=p^3+z\). The first equation gives \(w=\pm\mathrm i\). On either branch, the second becomes

\[
-p^{m+3}+w p^m+w p^2+\lambda=0.
\tag{16}
\]

For \(\lambda\) outside a finite set, each of these two degree-\(m+3\) polynomials has simple roots. The corresponding \(2m+6\) points in the graph chart are distinct transverse intersections of the hyperplanes with the surface. They persist under a general small perturbation of the hyperplanes, regardless of any intersection on the boundary of this particular chart. Hence

\[
\deg\Sigma_{m,\varepsilon}\ge2m+6.
\tag{17}
\]

The equation in (14) is a regular quadratic equation after adjoining two degree-one variables. Its Hilbert series therefore gives

\[
\deg N_{m,\varepsilon}
=2\deg\Sigma_{m,\varepsilon}
\ge4m+12.
\tag{18}
\]

This lower bound will force equality and simultaneously prove flatness of the entire proposed family.

## Initial ideal proof

Give the variables the following positive weights:

\[
\begin{aligned}
M_B&=m^2+1,&U&=m^2+1+100m^2,&M_A&=2U+100,\\
w(a_r)&=M_A+(2r-6)^2,\\
w(b_r)&=M_B+(2r-6)^2,\\
w(y_i)&=(2i-m)^2+1+100m(m-i).
\end{aligned}
\tag{19}
\]

Every original missing-edge monomial has strictly greater weight than every term on its deformed right side. For the new transported term in (10), with \(d=d_{r,i}\), the weight difference is

\[
w(a_ry_i)-w(a_{r-d}y_{i+d})
=d\bigl(104m+8r-8i-8d-24\bigr)>0.
\tag{20}
\]

Here \(i+d\le m\), \(r\ge1\), and \(m\ge2\). The extra term \(y_1y_{i+1}\) in (11) has smaller weight because of the large \(a\)-weight. The core inequalities follow from \(M_A>U\) and from \(w(u)-w(y_1)=100m+4m-4\); ordinary path balancing decreases the strictly convex quadratic part. Thus, refining (19) by a monomial order, the initial ideal contains \(I_{\Gamma_k}\) at every parameter value.

The latter is the reduced union of \(60+4m\) coordinate three-planes. Consequently the fiber has dimension at most three and degree at most \(60+4m\). But it contains the two distinct integral threefolds (12) and (14), whose total degree is at least

\[
48+(4m+12)=60+4m.
\tag{21}
\]

The dimension and degree are therefore equal to these bounds.

This forces equality of initial ideals, not merely equality of their top Hilbert coefficients. Indeed, if a homogeneous ideal strictly contains the radical equidimensional ideal of a union of coordinate three-planes, some new element is nonzero on at least one of those planes. That component disappears in the quotient, and the multiplicity drops by at least one. Thus no strict containment of \(I_{\Gamma_k}\) can have its full multiplicity. We conclude that, for every \(\varepsilon\ne0\),

\[
\operatorname{in}I_\varepsilon=I_{\Gamma_k}.
\tag{22}
\]

This also proves equality in (17) and (18), giving the claimed degree \(4m+12\).

At \(\varepsilon=0\), the equality of initial ideals was already proved for the accepted three-component fiber. To pass from the individual fibers to the whole parameter ring, reduce every S-pair of (4)–(11) by their monic equations under (19). Each coefficient of each remainder is a polynomial in \(\varepsilon\). It vanishes at every nonzero complex parameter by (22), hence vanishes identically. The equations are a monic Gröbner basis over \(\mathbf C[\varepsilon]\), and their standard monomials give a free module over this ring. Taking Proj proves the asserted projective flatness.

Squarefreeness of the initial ideal proves reducedness. The initial ring is Cohen–Macaulay, since \(\Gamma_k\) triangulates a three-sphere; the deformed homogeneous rings are consequently Cohen–Macaulay and equidimensional. The two distinct integral subschemes (12), (14) exhaust the degree and hence exhaust the irreducible components. This proves the exact component count (1).

Finally, weight-homogenizing a fixed nonzero fiber using (19) gives a direct flat degeneration to exact \(Y_k\). No assertion about composing deformation paths is needed.

## Local hypersurface

Work near a general common-line point with \(a_0b_0\ne0\), normalize \(a_0=1\), and set \(p=a_1\). The core equations eliminate the other \(a\)-coordinates. The equation \(pu=c=b_1+\varepsilon y_1\) eliminates \(b_1\), and the long \(b\)-path equations eliminate the other interior \(b\)-coordinates. The essential transported relations are

\[
p y_i=\varepsilon y_{i+1}
\qquad(1\le i<m).
\tag{23}
\]

For \(\varepsilon\ne0\), put \(z=y_1\); then

\[
y_i=(p/\varepsilon)^{i-1}z
\qquad(i\ge1).
\]

Every rational-normal path equation reduces to a multiple of

\[
z(pu-\varepsilon z)=0.
\tag{24}
\]

Conversely (24), together with these eliminations, implies all the local equations. The nonzero longitudinal coordinate \(b_0/a_0\) gives a smooth factor. Thus the entire transverse germ is exactly (3), independently of \(m\).

Its two normalization components are smooth. Their common locus has two branches: on \(z=0\), equation \(pu=0\) is the union of the two coordinate axes. The local smoothing

\[
z(pu-\varepsilon z)=\delta
\tag{25}
\]

is smooth for \(\delta\ne0\): the derivatives are \(zu,zp,pu-2\varepsilon z\), and their simultaneous vanishing is incompatible with (25). This is a smoothing of the whole transverse germ, with no normalization-wise \(\mathbf Q\)-Gorenstein restriction imposed.

The remaining question is whether a parameter like \(\delta\) extends over the two complete projective components and across the ends of their common curves. The all-order family proved here stops at (1); local smoothing (25) alone does not answer that global question.

## Certificate

The following standard-library certificate checks only the new family. It verifies a common leading-term order and every shared-leading S-pair over the full polynomial parameter ring at five chain lengths. The degree argument above proves the formula for all \(m\ge2\); these finite checks are an exact certificate for its transcription. Run with `uv run <file.py>`.

The completed primary and cubic computations at \(\Gamma_1\) were not rerun. No excluded construction-branch finding or temporary computation was read or used.

```python
from itertools import combinations
from collections import Counter
from functools import lru_cache

def check(m):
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
 small=m*m+1;U=small+100*m*m;large=2*U+100
 weights=[large+(2*i-6)**2 for i in range(7)]+[small+(2*i-6)**2 for i in range(7)]+[(2*i-m)**2+1+100*m*(m-i) for i in range(m+1)]
 def wt(e):return sum(x*y for x,y in zip(e,weights))
 assert all(wt(gens[g])>wt(n) for g,ts in enumerate(tails) for p,n,c in ts)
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
 count=0;failed=[]
 for g,h in combinations(range(len(gens)),2):
  if not any(x and y for x,y in zip(gens[g],gens[h])):continue
  L=tuple(max(x,y) for x,y in zip(gens[g],gens[h]));out=Counter()
  for d,sign in [(g,1),(h,-1)]:
   fac=sub(L,gens[d])
   for p,n,c in tails[d]:
    for (q,r),e in nf(add(fac,n)).items():out[p+q,r]+=sign*c*e
  out={key:c for key,c in out.items() if c}
  if out:failed.append((g,h,out))
  count+=1
 print('m',m,'quadrics',len(gens),'shared pairs',count,'failed',len(failed),flush=True)
 if failed:
  def label(e):return '*'.join(('a'+str(i) if i<7 else 'b'+str(i-7) if i<14 else 'y'+str(i-14))+('^'+str(c) if c>1 else '') for i,c in enumerate(e) if c)
  for g,h,out in failed[:8]:print(label(gens[g]),label(gens[h]),[(p,label(e),c) for (p,e),c in out.items()])
 assert not failed

for m in [2,3,4,7,13]:check(m)
```

Output:

```text
m 2 quadrics 51 shared pairs 265 failed 0
m 3 quadrics 63 shared pairs 402 failed 0
m 4 quadrics 76 shared pairs 574 failed 0
m 7 quadrics 121 shared pairs 1330 failed 0
m 13 quadrics 238 shared pairs 4192 failed 0
```
