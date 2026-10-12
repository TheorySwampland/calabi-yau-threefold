# A further merger across the coefficient-format restriction

## Result

The three-term family in [flag-nonbinomial-continuation.md](flag-nonbinomial-continuation.md) has an exact flat continuation that changes \(ac=0\). Introduce a new degree-zero parameter \(\tau\), and replace three more quadratic nonedges by
\[
ac=-\rho\tau u^2,\qquad
pc=-\rho\tau ub,\qquad
aq=\tau ud.
\tag{1}
\]
Retain every other equation of that family. This is flat over the full polynomial parameter ring \(\mathbf k[\delta,\sigma,\rho,\tau]\), with the same squarefree initial ideal as the original sphere. At \(\tau=0\) it is exactly the preceding three-term family.

For \(\rho\tau\ne0\), the continuation merges the two \(a/c\) branches on each of the open sets \(uTb\ne0\) and \(uTd\ne0\). This is an actual further component merger. It passes beyond the earlier coefficient format by allowing the coefficients of \(pc\) and \(aq\) to differ.

The family retains \(uv=0\) and remains reducible. In particular it does not contradict the full first-order obstruction along the \(v\)-side quadric in [flag-generic-ac-obstruction.md](flag-generic-ac-obstruction.md): its correction to \(ac\) is supported on the other side, where \(u\ne0\).

## Equation

The coordinate names are
\[
u=a_0,\quad v=b_0,\quad a=a_1,\quad b=b_1,\quad
c=a_7,\quad d=b_{22},\quad x=b_2,\quad y=a_2,
\]
with preparation vertices \(p,q\) and recurrence vertex \(T\). Put \(k=\delta\sigma\). The nine central equations now read
\[
\begin{array}{lll}
ac=-\rho\tau u^2,&pc=-\rho\tau ub,&ab=(u-kv)p,\\
aq=\tau ud,&pq=0,&pd=va,\\
cd=-(\rho u+\sigma v)q,&bq=\delta vc,&bd=-kv^2.
\end{array}
\tag{2}
\]
The rolling equations and the retained separating nonedge are
\[
Tx=up,\qquad Ty=va,\qquad uv=0.
\tag{3}
\]
Every other original nonedge stays zero, including \(uy,vx,cy\).

No localization of the parameter ring is needed for flatness. The assumption \(\rho\ne0\) is used only when describing the second merger chart below.

## Central reduction

Give \(a,p,b,c,q,d\) weight two, give \(u,v,x,y\) weight one, and give \(T\) weight four. The leading terms of (2)–(3) are their original nonedges. Parameters have weight zero. The new right-hand monomials \(u^2,ub,ud\) have weights two, three, three, respectively, strictly below their leading terms of weight four.

The central relations, together with \(uv\), form a monic Gröbner basis over \(\mathbf Z[\delta,\sigma,\rho,\tau]\). A bounded exact certificate is [flag-ac-continuation-calculation.py](flag-ac-continuation-calculation.py): its dependency-free polynomial reducer checks all \(\binom{10}{2}=45\) S-pairs, including the relatively prime pairs, over that polynomial coefficient ring. Every remainder is zero. Reproduce it from the repository root with

```sh
uv run python research/calabi-yau-threefold-deformation-finiteness/work/flag-ac-continuation-calculation.py
```

The coefficient choice in (1) has a direct explanation. The new shared-factor reductions involving \(ac\) and the two unequal coefficients of \(u\) in \(ab\) and \(cd\) give
\[
\begin{aligned}
p(ac)-a(pc)
&\rightsquigarrow-\rho\tau u^2p+\rho\tau uab
\rightsquigarrow-\rho k\tau uvp,\\
q(ac)-c(aq)
&\rightsquigarrow-\rho\tau u^2q-\tau ucd
\rightsquigarrow\sigma\tau uvq,\\
d(pc)-c(pd)
&\rightsquigarrow-\rho\tau ubd-vac
\rightsquigarrow\rho k\tau uv^2+\rho\tau u^2v,\\
b(aq)-a(bq)
&\rightsquigarrow\tau ubd-\delta vac
\rightsquigarrow-k\tau uv^2+\delta\rho\tau u^2v.
\end{aligned}
\tag{4}
\]
These vanish through the retained \(uv\). The previous tied-coefficient format required the same multiplier for \(pc\) and \(aq\); (1) supplies the unequal multipliers required by the two \(u\)-coefficients. Thus its old format obstruction is respected within that format and does not obstruct the present equations.

## Exterior reduction

The only new tails, relative to the already proved three-term family, are \(u^2,ub,ud\). For a coordinate \(w\) outside the six central link coordinates, the prepared sphere has the following elementary neighbor implications:

| New leading pair | When an outside shared-factor S-pair occurs | Unchanged relation killing its new tail |
|---|---|---|
| \(ac\) | \(wa\) or \(wc\) is an unchanged nonedge | \(wu=0\) |
| \(pc\) | \(wp\) or \(wc\) is an unchanged nonedge | \(wu=0\) or \(wb=0\) |
| \(aq\) | \(wa\) or \(wq\) is an unchanged nonedge | \(wu=0\) or \(wd=0\) |

For clarity, the relevant exterior vertices are the remaining \(A\)-cycle vertices \(a_2,\ldots,a_6\), the remaining \(B\)-cycle vertices \(b_2,\ldots,b_{21}\), and \(T\). A vertex from the first set is killed by \(u\). For \(pc\), a vertex from the second set that is not adjacent to \(p\) is killed by \(b=b_1\); the sole possible adjacent exceptional vertex is \(x=b_2\), which is adjacent to both \(p\) and \(c\), so gives no shared-factor pair. For \(aq\), the analogous exceptional vertex is \(b_{21}\), adjacent to both \(a\) and \(q\); every other required second-set tail is killed by \(d=b_{22}\). The vertex \(T\) is adjacent to all six central coordinates. The coordinates \(u,v\) cause no extra shared-factor pair with these central leading monomials. This verifies the table directly, and every killing equation remains unchanged in (2)–(3).

The two rolling relations require a separate check because \(Tx,Ty\) have changed. Let \(K=Tx-up\) and \(L=Ty-va\). A shared-factor pair of \(K\) with an unchanged \(xw\) leaves \(upw\). At \(w=d\), it reduces through \(pd=va\) to \(uva=0\); at \(w=q,v\), it is killed by \(pq,uv\). The only newly changed central annihilator of \(upw\) could be \(pc\), when \(w=c\), but \(xc\) is an edge, so this case produces no S-pair. All remaining such pairs use the unchanged exterior annihilators of \(up\).

A shared-factor pair of \(L\) with an unchanged \(yw\) leaves \(vaw\). The newly relevant cases are now
\[
vac=-\rho\tau vu^2=0,\qquad
vaq=\tau vud=0,
\]
using \(uv\); the case \(w=u\) also uses \(uv\). The pairs \(yb,yd,yp\) are edges, and every other case uses an unchanged annihilator of \(va\).

Pairs with unchanged \(Tw\) are dealt with by the original outside annihilator inclusions for \(up\) and \(va\). Such a \(w\) is outside the central link, so none of the new equations in (1) can replace the needed annihilator. Finally the rolling pair itself has remainder
\[
yK-xL=-upy+vax=0
\]
through \(uy,vx\). Their leading monomials are relatively prime to all nine central leading monomials.

This completes the full-ring Buchberger argument. Therefore the original Stanley–Reisner standard monomials form a free basis over the four-parameter coefficient ring. Every fiber has dimension four as a homogeneous ring, degree \(198\), and the same squarefree Cohen–Macaulay initial ideal. In particular the fibers are reduced and Cohen–Macaulay.

## Actual merger chart

Fix \(\delta,\sigma,\rho\), with \(\rho\ne0\), and vary \(\tau\). On \(uTb\ne0\), equations \(uv=0\), \(bd=-kv^2\), and \(bq=\delta vc\) give \(v=d=q=0\). The rolling relation and \(ab=up\) give
\[
p=ab/u,\qquad x=ab/T,\qquad y=0.
\]
All other exterior coordinates vanish because \(T\) is invertible. The exact localized family ring is consequently
\[
\mathbf k[\tau,u^{\pm1},b^{\pm1},T^{\pm1},a,c]
/(ac+\rho\tau u^2).
\tag{5}
\]
For \(\tau=0\), it has the two branches \(a=0\), \(c=0\). For \(\tau\ne0\), it is an integral smooth Laurent polynomial ring, after eliminating \(c=-\rho\tau u^2/a\); \(a\) is then automatically invertible. This proves an actual local merger, rather than merely a permissible tangent correction.

On \(uTd\ne0\), one instead has \(v=b=p=x=y=0\) and
\[
q=-cd/(\rho u).
\]
The same argument gives
\[
\mathbf k[\tau,u^{\pm1},d^{\pm1},T^{\pm1},a,c]
/(ac+\rho\tau u^2).
\tag{6}
\]
Thus a second pair of \(a/c\) branches merges. The two mergers belong to the different \(b\)- and \(d\)-sides of \(u\ne0\); they are not a claim that the entire threefold becomes irreducible.

On \(v\ne0\), the retained equation \(uv=0\) gives \(u=0\), so every correction in (1) vanishes. This particular continuation preserves the persistent double locus \(Q\). The full tangent calculation at \(\tau\ne0\) requires new syzygies, because the \(pc\) equation has changed; [flag-post-merger-q-obstruction.md](flag-post-merger-q-obstruction.md) supplies that calculation and proves generic tangent vanishing when \(1+\rho\delta\ne0\).

## Scope

The universal four-parameter family is exactly flat and supplies further component merging beyond the tied-coefficient format. The persistent relation \(uv=0\), with both degree-one classes nonzero, still precludes an integral fiber; the Cohen–Macaulay homogeneous ideal is saturated, so this conclusion also holds projectively. No claim is made that the three-term presentation is inequivalent to every binomial presentation under arbitrary coordinate changes. This batch does not establish a complete smoothing or an all-order obstruction to one.
