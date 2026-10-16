# Four-component integration of the stellar chain

Batch-forty advance: [the global cusp compatibility calculation](stellar-global-cusp-compatibility.md) integrates a compatible pair of transverse directions and merges two of the four components into one, giving degrees 48,12,4(k+1). The exact two-weight obstruction and flat family do not establish unrestricted global smoothability.

Date: 2026-10-16. Status: new explicit intrinsic flat family and local boundary model, pending independent mathematical review.

## Result

Let \(\Gamma_k\), \(k\ge1\), replace the cross-edge \(\{A_0,B_0\}\) in \(C_8*C_8\) by a path containing \(k\) new vertices, and put \(Y_k=\operatorname{Proj}\mathbf C[\Gamma_k]\). There is an explicit projective flat family over

\[
\mathbf A^{12+3k}
\tag{1}
\]

with exact central fiber \(Y_k\), integrating every vertex-square tangent direction at the twelve surviving old vertices and the \(k\) new vertices. Its general fiber has exactly four integral components, of degrees

\[
36,\qquad12,\qquad12,\qquad4(k+1).
\tag{2}
\]

Thus the sixty fixed coordinate \(\mathbf P^3\) components in [the earlier intrinsic family](stellar-chain-intrinsic-integration.md) merge into three moving integral components. Two added parameters change both those components and their intersection with the growing fourth component. This supplies an actual deformation of the complement and its gluing boundary.

The general fiber remains reducible. The construction does not establish a smooth Calabi–Yau fiber, Picard rank, fundamental group, or a Hodge bound uniform in \(k\). The accepted bound \(h^{2,1}\le69\) remains specific to exact \(\Gamma_1\).

The boundary also gives a precise growing-chain phenomenon. Put \(m=k+1\). At a general point of each of four boundary lines, the growing component has transverse singularity

\[
\frac1m(1,1),
\qquad\text{of canonical index }\frac{m}{\gcd(m,2)}.
\tag{3}
\]

This normalization germ admits a \(\mathbf Q\)-Gorenstein smoothing exactly for \(m=1,2,4\). Nevertheless the transverse germ of the **whole four-component fiber** is a degenerate cusp, which is smoothable for every \(m\). Consequently (3) obstructs smoothing that component separately in the \(\mathbf Q\)-Gorenstein category, but does not obstruct smoothing the whole reducible fiber. The remaining issue is global compatibility of component-merging deformations.

## Coordinate decomposition

Write the long paths in the two octagons as

\[
a_0=A_1,a_1=A_2,\ldots,a_5=A_6,a_6=A_7,
\qquad
b_0=B_1,b_1=B_2,\ldots,b_5=B_6,b_6=B_7.
\]

Write the subdivided cross-edge as

\[
y_0=u=A_0,\quad y_1,\ldots,y_{m-1},\quad y_m=v=B_0,
\qquad m=k+1.
\tag{4}
\]

The missing-edge ideal of \(\Gamma_k\) has the following complete description:

* All nonadjacent pairs in each of the three paths \((a_0,\ldots,a_6)\), \((b_0,\ldots,b_6)\), and \((y_0,\ldots,y_m)\).
* The products \(a_r y_i\), where \(1\le r\le5\) and \(0\le i\le m-1\).
* The products \(b_r y_i\), where \(1\le r\le5\) and \(1\le i\le m\).

The complex is flag, so these quadrics generate its full Stanley–Reisner ideal. It has \(60+4m=64+4k\) tetrahedra.

## Path polynomial

For a path \(x_0,\ldots,x_d\) and parameters \(q_1,\ldots,q_{d-1}\), set

\[
h_i=(\max(i-r,0))_{r=1}^{d-1}.
\]

For \(j-i\ge2\), let \(p=\lfloor(i+j)/2\rfloor\), \(q=\lceil(i+j)/2\rceil\), and define

\[
c_{ij}=\prod_{r=1}^{d-1}q_r^{(h_i+h_j-h_p-h_q)_r},
\qquad
G_{ij}=x_ix_j-c_{ij}x_px_q.
\tag{5}
\]

The exponents are nonnegative. These are the monic path relations from the accepted chain construction: balancing indices terminates, preserves degree and index sum, and has a unique normal monomial. The coefficients telescope independently of reduction order. Thus (5) is a Gröbner basis over the polynomial parameter ring. When all parameters are nonzero it defines a degree-\(d\) rational normal curve; at their common zero it defines the exact path face ring.

Use parameter vectors \(\eta=(\eta_1,\ldots,\eta_5)\) for the \(a\)-path, \(\theta=(\theta_1,\ldots,\theta_5)\) for the \(b\)-path, and \(\tau=(\tau_1,\ldots,\tau_k)\) for the \(y\)-path. Write their endpoint coefficients as \(c^a_{06}\) and \(c^b_{06}\).

## Global equation

Introduce two further parameters \(\alpha,\delta\), together with the existing \(\beta_i,\gamma_i\), \(1\le i\le k\). Keep all three sets of path relations (5), except replace the two endpoint relations by

\[
\begin{aligned}
Q_A&=a_0a_6-c^a_{06}a_3^2-\alpha u^2-\sum_{i=1}^{k}\beta_i y_i^2,\\
Q_B&=b_0b_6-c^b_{06}b_3^2-\delta v^2-\sum_{i=1}^{k}\gamma_i y_i^2.
\end{aligned}
\tag{6}
\]

Keep the two collections of cross-products in the coordinate decomposition unchanged. The parameter count is

\[
5+5+k+2+k+k=12+3k.
\]

These equations form a monic Gröbner basis over the full parameter polynomial ring. To choose a common order, give \(y_i\) weight \((2i-m)^2+1\), and give \(a_i,b_i\) weight \(M+(2i-6)^2\), where \(M>2(m^2+1)\). Refine the weight order by any monomial order. Every original missing edge is the leading monomial of its displayed deformation.

The only new critical pairs beyond the three path bases are as follows.

* A path relation and an unchanged cross-product sharing a path variable reduce to zero: a balanced tail lies strictly between its endpoints, so it contains an interior variable killed by the same cross-product collection.
* A relation in the \(a\)-path sharing \(a_0\) or \(a_6\) with \(Q_A\) has its old path reduction unchanged. Its added residual is multiplied by an interior \(a_r\), and every term in \(\alpha u^2+\sum\beta_i y_i^2\) is killed by the relations \(a_r y_i=0\), \(i<m\). The \(b\)-path is identical, using \(i>0\).
* Leading monomials from distinct path systems are relatively prime. The product criterion handles these pairs, including \(Q_A,Q_B\).

This exhausts the critical pairs. Consequently the standard monomials are exactly those of \(\mathbf C[\Gamma_k]\), and the graded ring is free over the parameter ring. Taking Proj proves projective flatness and identifies the exact central fiber. Every field fiber is reduced because its initial ideal is the same squarefree Stanley–Reisner ideal.

## Intrinsic tangent map

The linear terms of the family are

\[
\begin{aligned}
a_{r-1}a_{r+1}&\longmapsto\eta_r a_r^2&& (1\le r\le5),\\
b_{r-1}b_{r+1}&\longmapsto\theta_r b_r^2&& (1\le r\le5),\\
a_0a_6&\longmapsto\alpha u^2+\sum\beta_i y_i^2,\\
b_0b_6&\longmapsto\delta v^2+\sum\gamma_i y_i^2,\\
y_{i-1}y_{i+1}&\longmapsto\tau_i y_i^2&& (1\le i\le k).
\end{aligned}
\tag{7}
\]

The endpoint path coefficients \(c^a_{06}\), \(c^b_{06}\) have parameter degree nine, so contribute no additional linear terms. The maps in (7) are independent intrinsic vertex-square classes by the suspension-link description of the tangent space.

The old vertices \(A_0,A_2,\ldots,A_6\) and \(B_0,B_2,\ldots,B_6\) each contribute one such class. The four excluded vertices \(A_{\pm1},B_{\pm1}\) have nonsuspension links for every positive chain length: after subdivision no pair of link vertices is adjacent to every other link vertex. Every new \(y_i\) has octahedral link and contributes the three opposite-pair classes in (7). Thus the family integrates all \(12+3k\) vertex-square directions, with injective Kodaira–Spencer map.

## General component

Take all \(\eta_r,\theta_r,\tau_i,\alpha,\delta\) nonzero. Let \(C_A,C_B\) be the degree-six rational normal curves defined by the ordinary \(a\)- and \(b\)-path relations, including their unmodified endpoint equations. Let

\[
Q_a=V(a_0a_6-\alpha u^2)\subset\mathbf P^2_{a_0,a_6,u},
\qquad
Q_b=V(b_0b_6-\delta v^2)\subset\mathbf P^2_{b_0,b_6,v}.
\tag{8}
\]

These are smooth conics. The three components replacing the old complement are

\[
J_{00}=\operatorname{Join}(C_A,C_B),\qquad
J_{10}=\operatorname{Join}(Q_a,C_B),\qquad
J_{01}=\operatorname{Join}(C_A,Q_b).
\tag{9}
\]

Their degrees are \(36,12,12\), respectively.

The fourth component \(Z_m\) is supported on the \(y\)-path and the four coordinates \(a_0,a_6,b_0,b_6\). Its equations are the \(y\)-path relations and

\[
a_0a_6=\alpha u^2+\sum\beta_i y_i^2,
\qquad
b_0b_6=\delta v^2+\sum\gamma_i y_i^2.
\tag{10}
\]

The rational normal curve ring is a domain. Adjoining two variables with equation \(xy=f\), where \(f\ne0\) in a domain, again gives a domain; apply this twice to (10). Therefore \(Z_m\) is integral. The two quadrics are a regular sequence over the rational normal curve ring with four variables added, giving

\[
\deg Z_m=4m.
\tag{11}
\]

To see that the four listed components exhaust the fiber, distinguish whether an interior \(a_r\), an interior \(b_r\), or neither is nonzero. If both types occur, all \(y\)-coordinates vanish and the point lies in \(J_{00}\). If only an interior \(a_r\) occurs, the cross-relations leave only \(v\) among the \(y\)-coordinates, giving \(J_{01}\); the other case gives \(J_{10}\). If neither occurs, the equations are exactly those of \(Z_m\). Each component has a nonempty open subset absent from the others, and the whole fiber is reduced. This proves the exact component count (2).

For general \(\beta,\gamma\), the open region where an interior \(y_i\ne0\) is smooth. After rescaling the rational normal curve and setting \(u=1\), put \(z=t/s\in\mathbf G_m\). Equations (10) become

\[
a_0a_6=f(z),\qquad b_0b_6=g(z),
\]

where \(f=\alpha+\sum\beta_i z^{2i}\) and \(g=\delta z^{2m}+\sum\gamma_i z^{2i}\). General choices have simple, disjoint roots on \(\mathbf G_m\), so the Jacobian has rank two. For example \(f=1+z^{2m-2}\), \(g=z^2(z^{2m-2}+2)\) suffice.

## Moving boundary

Let \(M=J_{00}\cup J_{10}\cup J_{01}\). Its scheme-theoretic intersection with \(Z_m\), in the six boundary coordinates, is

\[
D_{\alpha,\delta}
=V\bigl(uv,\ a_0a_6-\alpha u^2,\ b_0b_6-\delta v^2\bigr)
\subset\mathbf P^5.
\tag{12}
\]

For nonzero \(\alpha,\delta\), this is the union of four quadric cones: two copies of the cone over \(Q_a\), with vertices \(b_0,b_6\), and two copies of the cone over \(Q_b\), with vertices \(a_0,a_6\). At \(\alpha=\delta=0\), it is the old eight-plane octahedral boundary.

Thus \(\alpha,\delta\) genuinely deform the common boundary, simultaneously changing \(M\) and \(Z_m\). The long-path parameters also deform the three components of \(M\). This is stronger than attaching a varying component to a fixed complement.

## Local boundary model

There are four lines

\[
L_{rs}=\mathbf P\langle a_r,b_s\rangle,
\qquad r,s\in\{0,6\},
\tag{13}
\]

contained in all four components. Work at a general point where both displayed coordinates are nonzero. By symmetry consider \(a_0b_0\ne0\). Normalize \(a_0=1\), and retain the invertible ratio \(\lambda=b_0/a_0\).

The long-path equations eliminate their interior coordinates in terms of one local parameter \(p\) on \(C_A\) and one parameter \(q\) on \(C_B\). Equations (6) then eliminate \(a_6,b_6\). After rescaling the nonzero path parameters, the remaining transverse ring is

\[
R_m=
\frac{\mathbf C[p,q,y_0,\ldots,y_m]}
 {\bigl(I_{\mathrm{RNC}_m},\ p y_0,\ldots,p y_{m-1},\ q y_1,\ldots,q y_m\bigr)}.
\tag{14}
\]

The threefold is locally \(\operatorname{Spec}R_m\times\mathbf G_m\), with \(\lambda\) the second factor. In particular this transverse type depends on \(m\), while the coefficients in (6) disappear from it.

The four normalization components of (14) are

\[
\mathbf A^2_{p,q},\quad
\mathbf A^2_{p,v},\quad
\mathbf A^2_{q,u},\quad
\operatorname{Spec}\mathbf C[s,t]^{\mu_m},
\tag{15}
\]

where \(\mu_m\) acts on \((s,t)\) with weights \((1,1)\) and \(y_i=s^{m-i}t^i\). They meet cyclically along their coordinate axes. This proves the quotient description (3) for the fourth component.

The ring (14) is obtained by matching functions on these reduced axes. It is weakly normal: if an element of its total quotient ring has square and cube in \(R_m\), normality puts it in each normalization component, and equality of its square and cube on every reduced gluing axis forces equality of its restrictions there. Thus it already lies in \(R_m\).

Resolve the last normalization component by the line bundle \(\mathcal O_{\mathbf P^1}(-m)\), and blow up the origin in each of the other three planes. Glue the strict transforms of the conductor axes. The exceptional curves form a cycle of four rational curves; each exceptional \((-1)\)-curve meets the conductor. This is a weakly minimal improvement, so (14) is a degenerate cusp in the standard sense.

[Stevens, §3.4](https://arxiv.org/pdf/alg-geom/9512014), proves that every degenerate cusp deforms to \(T_{23\infty}\) and is smoothable. Applying that theorem shows that the entire transverse germ (14) is smoothable for every \(m\). This is a local statement; it supplies no compatible global deformation along the four complete lines or their endpoints.

## Normalization obstruction

The index in (3) follows directly from the character of \(ds\wedge dt\): a generator of \(\mu_m\) multiplies it by \(\zeta^2\). This also gives an elementary description of the \(\mathbf Q\)-Gorenstein smoothing restriction.

If \(m\) is odd, the canonical cover of \(\frac1m(1,1)\) is the smooth plane. Its equivariant deformation is locally trivial. For \(m>1\) the residual group still has a fixed point, so the quotient cannot become smooth.

If \(m=2r\), the canonical cover is the \(A_1\) surface

\[
xy=z^2,
\]

and the residual \(\mu_r\) acts with weight one on each of \(x,y,z\). Its smoothing parameter in \(xy-z^2=\varepsilon\) has character two. A deformation over an invariant base can smooth it only if \(r\mid2\). The only possibilities are \(m=2,4\). They both work: for \(m=2\) this is the ordinary \(A_1\) smoothing, and for \(m=4\) the residual involution acts freely on a nonzero smoothing fiber. The case \(m=1\) was already smooth.

For other \(m\), any first nonzero smoothing coefficient at any formal order would have the same forbidden character, so the obstruction is not merely first-order. The same argument applies after product with the smooth line factor in the threefold chart.

This restriction concerns a \(\mathbf Q\)-Gorenstein deformation of the normalization component itself. A smoothing of the whole fiber can merge components and need not induce such a deformation of its normalization. The preceding degenerate-cusp smoothing theorem demonstrates exactly why the growing normalization index is not a nonsmoothability proof for \(Y_k\).

## Certificate

The following standard-library Python code checks the new global equations at four chain lengths. It verifies the exact central ideal, a common leading-term order, every nontrivial shared critical pair, the number of distinct linear square directions, and the degree count. The proof above applies to every \(k\); these finite cases are a computation certificate for the formula, not a replacement for that proof. Run with `uv run <file.py>`.

No completed primary or cubic obstruction certificate was rerun. The excluded construction-branch findings and temporary computation were not read or used.

```python
from itertools import combinations
from collections import Counter
from functools import lru_cache

def check(k):
    m=k+1;N=16+k;P=12+3*k
    A=list(range(7));B=list(range(7,14));Y=list(range(14,N))
    zpar=(0,)*P
    def mon(v):return tuple(v.count(i) for i in range(N))
    def add(a,b):return tuple(x+y for x,y in zip(a,b))
    def sub(a,b):return tuple(x-y for x,y in zip(a,b))
    def param(i):return tuple(int(j==i) for j in range(P))
    gens=[];tails=[]
    def path(V,offset):
        length=len(V)-1
        h=[tuple(max(i-r,0) for r in range(1,length)) for i in range(length+1)]
        for i in range(length+1):
            for j in range(i+2,length+1):
                p=(i+j)//2;q=(i+j+1)//2
                co=[0]*P
                co[offset:offset+length-1]=[x+y-z-w for x,y,z,w in zip(h[i],h[j],h[p],h[q])]
                assert min(co)>=0
                tail=[(tuple(co),mon([V[p],V[q]]))]
                if (i,j)==(0,length) and V==A:
                    tail += [(param(10),mon([Y[0],Y[0]]))]
                    tail += [(param(12+k+r-1),mon([Y[r],Y[r]])) for r in range(1,m)]
                if (i,j)==(0,length) and V==B:
                    tail += [(param(11),mon([Y[m],Y[m]]))]
                    tail += [(param(12+2*k+r-1),mon([Y[r],Y[r]])) for r in range(1,m)]
                gens.append(mon([V[i],V[j]]));tails.append(tail)
    path(A,0);path(B,5);path(Y,12)
    for a in A[1:-1]:
        for y in Y[:-1]:gens.append(mon([a,y]));tails.append([])
    for b in B[1:-1]:
        for y in Y[1:]:gens.append(mon([b,y]));tails.append([])
    assert len(set(gens))==len(gens)
    # Exact central Stanley-Reisner ideal.
    Ac=[Y[0]]+A;Bc=[Y[-1]]+B
    F={frozenset((Ac[i],Ac[(i+1)%8],Bc[j],Bc[(j+1)%8])) for i in range(8) for j in range(8)}
    F={f for f in F if not {Y[0],Y[-1]}<=f}
    F|={frozenset((Y[i],Y[i+1],a,b)) for i in range(m) for a in [A[0],A[-1]] for b in [B[0],B[-1]]}
    E=set().union(*[set(combinations(sorted(f),2)) for f in F])
    assert set(gens)=={mon(list(e)) for e in combinations(range(N),2) if e not in E}
    assert len(F)==64+4*k
    # A common weight order for every parameter specialization.
    M=2*(m*m+1)+1
    weights=[M+(2*i-6)**2 for i in range(7)]*2+[(2*i-m)**2+1 for i in range(m+1)]
    def weight(e):return sum(a*b for a,b in zip(e,weights))
    assert all(weight(gens[g])>weight(n) for g,ts in enumerate(tails) for c,n in ts)
    @lru_cache(None)
    def divisor(e):return next((g for g,u in enumerate(gens) if all(x>=y for x,y in zip(e,u))),None)
    @lru_cache(None)
    def nf(e):
        g=divisor(e)
        if g is None:return {(zpar,e):1}
        fac=sub(e,gens[g]);out=Counter()
        for p,n in tails[g]:
            for (q,r),c in nf(add(fac,n)).items():out[add(p,q),r]+=c
        return {key:c for key,c in out.items() if c}
    checked=0
    for g,h in combinations(range(len(gens)),2):
        if not any(x and y for x,y in zip(gens[g],gens[h])):continue
        L=tuple(max(x,y) for x,y in zip(gens[g],gens[h]));out=Counter()
        for d,sign in [(g,1),(h,-1)]:
            fac=sub(L,gens[d])
            for p,n in tails[d]:
                for (q,r),c in nf(add(fac,n)).items():out[add(p,q),r]+=sign*c
        assert not any(out.values()),(k,g,h,out)
        checked+=1
    # Distinct first-order maps are exactly the claimed square directions.
    linear=[(g,p,n) for g,ts in enumerate(tails) for p,n in ts if sum(p)==1]
    assert len(linear)==P
    assert len({p for g,p,n in linear})==P
    assert all(2 in n and sum(n)==2 for g,p,n in linear)
    print('k',k,'parameters',P,'quadrics',len(gens),'shared critical pairs',checked,
          'degree',len(F),'component degrees',[36,12,12,4*m],flush=True)

for k in [2,3,7,12]:check(k)
print('all exact family assertions passed')
```

Output:

```text
k 2 parameters 18 quadrics 63 shared critical pairs 402 degree 72 component degrees [36, 12, 12, 12]
k 3 parameters 21 quadrics 76 shared critical pairs 574 degree 76 component degrees [36, 12, 12, 16]
k 7 parameters 33 quadrics 138 shared critical pairs 1672 degree 92 component degrees [36, 12, 12, 32]
k 12 parameters 48 quadrics 238 shared critical pairs 4192 degree 112 component degrees [36, 12, 12, 52]
all exact family assertions passed
```
