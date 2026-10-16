# Global cusp compatibility and a three-component integration

Batch-forty-one integration: an [explicit further family](stellar-two-component-integration.md) merges the degree-12 and degree-4m components for every m≥2, leaving exactly two integral components of degrees 48 and 12+4m. It has the same squarefree initial ideal. The general former L₀₀ germ becomes a locally smoothable hypersurface, but its global smoothing remains open.

Date: 2026-10-16. Status: exact global flat family and a proved second-order compatibility equation, pending independent mathematical review.

## Result

Put \(m=k+1\ge2\). Start with the four-component fiber \(X_m\) in [the accepted intrinsic integration](stellar-four-component-integration.md), specialized to

\[
\eta_r=\theta_r=\tau_i=\alpha=\delta=1,
\qquad \beta_i=\gamma_i=0.
\]

There are two independent intrinsic graded tangent classes \(P,Q\) at \(X_m\) with the following exact compatibility property:

\[
sP+tQ\text{ lifts to second order}
\quad\Longleftrightarrow\quad s^2=t^2.
\tag{1}
\]

Here the initial tangent vector is restricted to this two-dimensional span; second-order corrections are unrestricted. Both compatible lines integrate globally. In fact an explicit projective flat family exists over

\[
\operatorname{Spec}\mathbf C[s,t]/(s^2-t^2).
\tag{2}
\]

Its origin is \(X_m\), and a nonzero point of either branch has exactly three reduced integral components, of degrees

\[
48,\qquad 12,\qquad4m.
\tag{3}
\]

The degree-48 component merges the two old components of degrees 36 and 12. Its construction uses the anticanonical ring of \(\mathbf P(1,1,2)\), with an explicit equation coupling its anticanonical coordinate to the other long rational normal curve. Thus this is a global deformation that merges components across a common line.

The same leading-term order gives a projective flat degeneration of a fiber in (3) to the exact Stanley–Reisner scheme \(Y_k=\operatorname{Proj}\mathbf C[\Gamma_k]\). Consequently the new three-component fiber is itself an explicit partial smoothing of the original stellar chain.

Equation (1) is a genuine global compatibility obstruction: the local cusp blowdown direction \(Q\) extends globally at first order, but does not extend to second order by itself. Its obstruction is canceled by \(P\). It is not an obstruction to every deformation of \(X_m\), and does not exclude cancellation involving tangent directions outside this span. The fibers (3) remain reducible; no smooth Calabi–Yau fiber, Picard conclusion, or uniform chain-length Hodge bound is established here.

## Equation

Use the coordinates of the preceding note:

\[
a_0,\ldots,a_6,\qquad b_0,\ldots,b_6,
\qquad y_0=u,y_1,\ldots,y_m=v.
\]

For any path \(x_0,\ldots,x_d\), its ordinary relations are

\[
x_ix_j=x_{\lfloor(i+j)/2\rfloor}x_{\lceil(i+j)/2\rceil}
\qquad(j-i\ge2).
\tag{4}
\]

The equations of \(X_m\) are the three sets of path relations, with the two endpoint relations replaced by

\[
a_0a_6=a_3^2+u^2,
\qquad b_0b_6=b_3^2+v^2,
\tag{5}
\]

and the cross-relations

\[
a_ry_i=0\quad(1\le r\le5, 0\le i<m),
\qquad b_ry_i=0\quad(1\le r\le5, 0<i\le m).
\tag{6}
\]

Write \(b=b_1\). Keep every equation except the following replacements:

\[
\begin{aligned}
a_0a_5&=a_2a_3+s a_1b,\\
a_0a_6&=a_3^2+u^2+2s a_2b,\\
a_1a_5&=a_3^2+s a_2b,\\
a_1a_6&=a_3a_4+2s a_3b+tbu,\\
a_2a_5&=a_3a_4+s a_3b,\\
a_2a_6&=a_4^2+2s a_4b+s^2b^2,\\
a_3a_5&=a_4^2+s a_4b,\\
a_3a_6&=a_4a_5+s a_5b,\\
a_ru&=t a_{r-1}b\qquad(1\le r\le4),\\
a_5u&=t a_4b+stb^2.
\end{aligned}
\tag{7}
\]

The linear coefficients of \(s\) and \(t\) define \(P\) and \(Q\), respectively. The only terms of parameter degree two are those displayed in the sixth and last equations. There are no undisplayed higher-order terms.

## Compatibility proof

Give the variables the following four-component multidegrees:

\[
\begin{aligned}
\deg a_i&=(m(6-i),mi,0,0),\\
\deg b_j&=(0,0,m(6-j),mj),\\
\deg y_i&=(3(m-i),3(m-i),3i,3i).
\end{aligned}
\tag{8}
\]

All equations of \(X_m\) are homogeneous. Every variable has coordinate-sum \(6m\), so this grading refines the ordinary projective grading. Both \(P,Q\) have shift

\[
D=(-2m,-4m,5m,m).
\tag{9}
\]

The only degree-zero ambient derivation of shift \(D\) is \(a_4\mapsto b_1\). It vanishes on both \(a_0a_5-a_2a_3\) and \(a_1u\). In contrast, \(P\) maps the first relation to \(a_1b_1\), while \(Q\) maps the second to \(a_0b_1\). These monomials are nonzero on the old join component. Thus \(P,Q\) are independent modulo ambient derivations.

For a first-order deformation in the span of \(P,Q\), the obstruction of interest has weight \(2D\). Every possible second-order correction at this weight is a linear combination of exactly three maps:

\[
a_2a_6\longmapsto b_1^2,
\qquad a_3a_5\longmapsto b_1^2,
\qquad a_5u\longmapsto b_1^2.
\tag{10}
\]

This is an exhaustive weight calculation in the degree-two quotient ring. For an \(a\)-path generator \(a_i a_j\), nonnegative first two coordinates after adding \(2D\) force \(i+j=8\), yielding the first two entries. For a cross-generator \(a_ry_i\), they force \(i=0,r=5\), yielding the third. Every \(b\)-path, \(y\)-path, or remaining cross-generator has a negative coordinate after adding \(2D\). The only standard quadratic output of the required weight is \(b_1^2\), since \(b_0b_2=b_1^2\).

Now work over \(\mathbf C[\epsilon]/(\epsilon^3)\), replacing \(s,t\) in the linear terms by \(\epsilon s,\epsilon t\). The following six relations receive no correction from (10):

\[
\begin{aligned}
a_0a_3&=a_1a_2,&
a_3a_6&=a_4a_5+\epsilon s a_5b,\\
a_1a_6&=a_3a_4+2\epsilon s a_3b+\epsilon tbu,&
a_0a_5&=a_2a_3+\epsilon s a_1b,\\
a_1a_4&=a_2a_3,&
a_2u&=\epsilon t a_1b.
\end{aligned}
\tag{11}
\]

The S-relation from \(a_0a_3\) and \(a_3a_6\), reduced using the other four equations, gives

\[
\begin{aligned}
0
&=-a_1a_2a_6+a_0a_4a_5+\epsilon s a_0a_5b\\
&=-\epsilon t a_2bu+\epsilon^2s^2a_1b^2\\
&=\epsilon^2(s^2-t^2)a_1b^2.
\end{aligned}
\tag{12}
\]

The residue \(a_1b^2\) is nonzero on \(X_m\). Flatness over the second-order base therefore forces \(s^2=t^2\). Arbitrary corrections of other multidegrees cannot change the \(2D\) component of this identity. This proves the necessity in (1), including unrestricted second-order corrections.

The exact flat family (7), proved below, establishes sufficiency and integrates every compatible direction to all orders.

## Weighted projective core

On the branch \(s=t\), set \(c=s b_1\). Consider weighted coordinates \(X,Z,W\) of weights \(1,1,2\), and the following nine forms of weighted degree four:

\[
\begin{aligned}
a_i&=X^{4-i}Z^i &&(0\le i\le4),\\
a_5&=Z^2W,&a_6&=W^2,\\
u&=X^2W-XZ^3,&c&=XZW-Z^4.
\end{aligned}
\tag{13}
\]

They form a basis of \(\mathbf C[X,Z,W]_4\): the two remaining ordinary monomials are \(X^2W=u+a_3\) and \(XZW=c+a_4\). Direct substitution verifies all fifteen \(a\)-path relations, including their modifications in (7), and all five relations involving \(a_ru\). Hence the core is the fourth weighted Veronese ring

\[
S=\bigoplus_{n\ge0}\mathbf C[X,Z,W]_{4n}.
\tag{14}
\]

For completeness, these twenty quadrics generate the kernel. Choose an order making their original missing-edge monomials leading terms. The corresponding monomial quotient is the octagon face ring with the variable \(c\) adjoined, with Hilbert series

\[
\frac{1+6z+z^2}{(1-z)^3}.
\tag{15}
\]

On the other hand \(\dim S_n=(2n+1)^2\), which gives the same series. The displayed surjection onto \(S\), together with the monomial upper bound (15), forces equality in every degree. It proves both the kernel assertion and the monic Gröbner-basis assertion.

Geometrically \(\operatorname{Proj}S\) is \(\mathbf P(1,1,2)\) in its anticanonical polarization. The section \(c=0\) factors as

\[
Z(XW-Z^3)=0.
\tag{16}
\]

Its components are the conic \(Q_a\) and the degree-six rational normal curve \(C_A\). Equation \(c=s b_1\) is precisely the global coupling that merges their joins with \(C_B\).

## Flatness proof

There is one leading-term order for the complete family (7). Let

\[
M_B=m^2+1,
\qquad U=m^2+1+100m,
\qquad M_A=2U+100,
\]

and assign weights

\[
\begin{aligned}
w(a_i)&=M_A+(2i-6)^2,\\
w(b_i)&=M_B+(2i-6)^2,\\
w(y_i)&=(2i-m)^2+1+100(m-i).
\end{aligned}
\tag{17}
\]

Every displayed leading monomial has strictly greater weight than every term on its right. In particular, the new cross-term inequality is

\[
w(a_ru)-w(a_{r-1}b_1)=100m+8r-44>0
\quad(1\le r\le5).
\]

The quadratic path weights remain strictly convex. The remaining inequalities follow from \(M_A>M_B+100\) and \(M_A>U\). Refine these weights by any monomial order.

On the branch \(s=t\), the weighted-projective core just proved is a Gröbner basis after substituting \(c=s b_1\). Its mixed critical pairs with the remaining equations reduce as follows.

* The unchanged mixed reductions are those of the accepted four-component family.
* A new core tail multiplied by an interior \(y_i\), \(i>0\), contains \(b_1y_i\), which is an unchanged zero relation.
* A new tail in \(a_ru\), paired with a \(y\)-path relation involving \(u\), is multiplied by some \(y_i\), \(i>0\), and is killed by the same relation.
* Leading monomials supported on disjoint path systems are relatively prime, so their S-pairs satisfy the product criterion.

Together with the core pairs, these exhaust the new shared-leading critical pairs. Thus the complete family is monic with initial ideal exactly \(I_{\Gamma_k}\). The branch \(t=-s\) follows by changing \(u\) to \(-u\) and scaling \(y_i\) by \(\rho^{m-i}\), where \(\rho^m=-1\); this preserves the rational-normal path equations and \(v\).

For the two-parameter equations (7), reduction terminates under the same order. Every coefficient of every S-remainder vanishes on both lines \(t=s\) and \(t=-s\). Consequently each coefficient is divisible by \(s^2-t^2\). The equations are therefore a monic Gröbner basis over the ring in (2), and their standard monomials give a free module over that ring. This proves projective flatness.

The initial ideal is squarefree, so every field fiber is reduced. Finally, fixing a nonzero point of a branch and homogenizing the equations with respect to (17) gives a flat Gröbner degeneration with special fiber exactly \(Y_k\). This proves the partial-smoothing assertion directly, without needing to concatenate two unrelated deformation families.

## Component proof

Take \(s=t\ne0\). Let \(R_B\) be the degree-six rational-normal-curve ring in the \(b\)-coordinates, with its ordinary endpoint equation. The component containing points with an interior \(b_i\ne0\) has homogeneous ring

\[
R_{48}=(S\otimes_{\mathbf C}R_B)/(c-s b_1).
\tag{18}
\]

It is integral. Indeed \(S\) is flat over \(\mathbf C[c]\), because it is torsion-free over that polynomial PID. Hence (18) is flat over the domain \(R_B\). Over its fraction field \(K\), the ring is the invariant subring of

\[
K[X,Z,W]/(XZW-Z^4-sb_1)
\]

for the order-four action with weights \((1,1,2)\). The polynomial is primitive and linear in \(W\), with \(\gcd(XZ,Z^4+sb_1)=1\), since \(sb_1\ne0\) in \(K\). Thus this generic fiber is a domain. Flatness embeds (18) into that generic fiber, proving the assertion. Its degree is \(8\cdot6=48\), by the Hilbert series and the regular linear equation in (18).

The remaining components are

\[
J_{01}=\operatorname{Join}(C_A,Q_b)
\quad\text{of degree }12,
\]

and the unchanged integral component

\[
Z_m:
\quad I_{\mathrm{RNC}_m},
\quad a_0a_6=u^2,
\quad b_0b_6=v^2
\quad\text{of degree }4m.
\tag{19}
\]

These exhaust the fiber. If an interior \(b_i\) is nonzero, the unchanged cross-relations set \(y_1,\ldots,y_m\) to zero, and the remaining equations are (18). If every interior \(b_i\) vanishes, then \(c=sb_1=0\), and the core splits back into \(C_A\cup Q_a\). An interior \(a_i\ne0\) leaves only \(v\) among the \(y\)-coordinates, giving \(J_{01}\); otherwise the equations are (19). Each listed component has a nonempty open subset absent from the others. Reducedness and the degree identity

\[
48+12+4m=64+4k
\]

complete the exact component count.

## Local meaning and scope

At a general point of a common line with \(a_0b_0\ne0\), put \(p=a_1/a_0\), \(q=b_1/b_0\). The first-order class \(Q\) changes \(pu=0\) into

\[
pu=t b_0 q
\]

on the chart \(a_0=1\). This is a local component-merging direction of the whole degenerate-cusp germ. Equation (12) shows why extending that direction globally is more restrictive than its local existence.

On a nonzero compatible branch, \(q\) can be eliminated. The remaining transverse ring is

\[
\frac{\mathbf C[p,y_0,\ldots,y_m]}
 {\bigl(I_{\mathrm{RNC}_m},\ p y_1,\ldots,p y_{m-1}\bigr)}.
\tag{20}
\]

It has three normalization components: the two planes with coordinates \((p,u)\), \((p,v)\), and the rational-normal cone. Thus the local merger matches the proved global component count. No claim that (20) has been smoothed globally is made.

This batch does not repeat the completed primary or cubic calculation at \(\Gamma_1\). It does not use the excluded construction-branch finding or its temporary computation. The result concerns a new specified four-component fiber, its global deformation slice, and the explicit three-component branch.

## Certificate

The following standard-library Python certificate checks the new equations for four chain lengths. It verifies all twenty weighted-projective core identities, a common leading-term order, every shared-leading S-pair over \(\mathbf C[s,t]/(s^2-t^2)\), the exhaustive second-order correction list (10), and the unique ambient derivation of weight \(D\). The proof above applies to every \(m\ge2\); these finite checks certify the formula rather than replace that proof. Run with `uv run <file.py>`.

```python
from itertools import combinations,combinations_with_replacement
from collections import Counter
from functools import lru_cache

def check(m):
    N=m+15;A=list(range(7));B=list(range(7,14));Y=list(range(14,N));b=B[1];u=Y[0]
    def mon(v):return tuple(v.count(i) for i in range(N))
    def add(a,b):return tuple(x+y for x,y in zip(a,b))
    def sub(a,b):return tuple(x-y for x,y in zip(a,b))
    def coeff(a,b):return (a+b-b%2,b%2) # t^2=s^2
    gens=[];tails=[]
    def path(V):
        for i in range(len(V)):
            for j in range(i+2,len(V)):
                terms=[((0,0),mon([V[(i+j)//2],V[(i+j+1)//2]]),1)]
                if V==A and (i,j)==(0,6):terms.append(((0,0),mon([u,u]),1))
                if V==B and (i,j)==(0,6):terms.append(((0,0),mon([Y[-1],Y[-1]]),1))
                gens.append(mon([V[i],V[j]]));tails.append(terms)
    path(A);path(B);path(Y)
    for a in A[1:-1]:
        for y in Y[:-1]:gens.append(mon([a,y]));tails.append([])
    for c in B[1:-1]:
        for y in Y[1:]:gens.append(mon([c,y]));tails.append([])
    def extra(pair,target,power,mult=1):
        tails[gens.index(mon(pair))].append((power,mon(target),mult))
    for i in range(4):extra([i,5],[i+1,b],(1,0))
    for i in range(3):extra([i,6],[i+2,b],(1,0),2)
    extra([3,6],[5,b],(1,0));extra([1,6],[b,u],(0,1))
    extra([2,6],[b,b],(2,0))
    for i in range(1,6):extra([i,u],[i-1,b],(0,1))
    extra([5,u],[b,b],(1,1))
    small=m*m+1;large=2*(small+100*m)+100
    order=[large+(2*i-6)**2 for i in range(7)]+[small+(2*i-6)**2 for i in range(7)]+[(2*i-m)**2+1+100*(m-i) for i in range(m+1)]
    def wt(e):return sum(a*b for a,b in zip(e,order))
    assert all(wt(gens[g])>wt(n) for g,ts in enumerate(tails) for p,n,c in ts)
    @lru_cache(None)
    def divisor(e):return next((g for g,v in enumerate(gens) if all(x>=y for x,y in zip(e,v))),None)
    @lru_cache(None)
    def nf(e):
        g=divisor(e)
        if g is None:return {((0,0),e):1}
        fac=sub(e,gens[g]);out=Counter()
        for p,n,c in tails[g]:
            for (q,r),d in nf(add(fac,n)).items():out[coeff(p[0]+q[0],p[1]+q[1]),r]+=c*d
        return {key:c for key,c in out.items() if c}
    checked=0
    for g,h in combinations(range(len(gens)),2):
        if not any(x and y for x,y in zip(gens[g],gens[h])):continue
        L=tuple(max(x,y) for x,y in zip(gens[g],gens[h]));out=Counter()
        for d,sign in [(g,1),(h,-1)]:
            fac=sub(L,gens[d])
            for p,n,c in tails[d]:
                for (q,r),e in nf(add(fac,n)).items():out[coeff(p[0]+q[0],p[1]+q[1]),r]+=sign*c*e
        assert not any(out.values()),(m,g,h,out)
        checked+=1
    weights=[(m*(6-i),m*i,0,0) for i in range(7)]+[(0,0,m*(6-i),m*i) for i in range(7)]+[(3*(m-i),3*(m-i),3*i,3*i) for i in range(m+1)]
    def multideg(e):return tuple(sum(c*w[j] for c,w in zip(e,weights)) for j in range(4))
    D=(-2*m,-4*m,5*m,m)
    standard=[mon(list(pair)) for pair in combinations_with_replacement(range(N),2) if divisor(mon(list(pair))) is None]
    possible={(g,n) for g,e in enumerate(gens) for n in standard if sub(multideg(n),multideg(e))==tuple(2*d for d in D)}
    assert possible=={(gens.index(mon(pair)),mon([b,b])) for pair in [[2,6],[3,5],[5,u]]}
    ambient=[(i,j) for i in range(N) for j in range(N) if sub(weights[j],weights[i])==D]
    assert ambient==[(4,b)]
    print('m',m,'quadrics',len(gens),'shared pairs',checked,'second-order corrections',len(possible),'degree',48+12+4*m,flush=True)

def core():
    # Weighted-degree-four forms in X,Z,W, with weights 1,1,2.
    def p(*terms):return {e:c for e,c in terms}
    def mul(a,b):
        out=Counter()
        for e,c in a.items():
            for f,d in b.items():out[tuple(x+y for x,y in zip(e,f))]+=c*d
        return {e:c for e,c in out.items() if c}
    a=[p(((4-i,i,0),1)) for i in range(5)]+[p(((0,2,1),1)),p(((0,0,2),1))]
    u=p(((2,0,1),1),((1,3,0),-1));c=p(((1,1,1),1),((0,4,0),-1))
    def identity(lhs,terms):
        out=Counter(lhs)
        for factor,term in terms:
            for e,co in term.items():out[e]-=factor*co
        assert not any(out.values()),out
    correction={(i,5):[(1,mul(c,a[i+1]))] for i in range(4)}
    correction.update({(i,6):[(2,mul(c,a[i+2]))] for i in range(3)})
    correction[3,6]=[(1,mul(c,a[5]))]
    correction[0,6]+=[(1,mul(u,u))]
    correction[1,6]+=[(1,mul(c,u))]
    correction[2,6]+=[(1,mul(c,c))]
    for i in range(7):
        for j in range(i+2,7):identity(mul(a[i],a[j]),[(1,mul(a[(i+j)//2],a[(i+j+1)//2]))]+correction.get((i,j),[]))
    for i in range(1,6):identity(mul(a[i],u),[(1,mul(c,a[i-1]))]+([(1,mul(c,c))] if i==5 else []))
    print('all 20 weighted-projective core equations passed')

core()
for m in [2,4,7,13]:check(m)
print('all global compatibility assertions passed')
```

Output:

```text
all 20 weighted-projective core equations passed
m 2 quadrics 51 shared pairs 265 second-order corrections 3 degree 68
m 4 quadrics 76 shared pairs 574 second-order corrections 3 degree 76
m 7 quadrics 121 shared pairs 1330 second-order corrections 3 degree 88
m 13 quadrics 238 shared pairs 4192 second-order corrections 3 degree 112
all global compatibility assertions passed
```
