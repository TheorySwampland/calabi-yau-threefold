# Two degree-four component mergers on the escaping family

## Result

The flat escaping arc in [flag-relative-obstruction.md](flag-relative-obstruction.md) extends to an explicit four-parameter family. Its general fiber has two irreducible complete-intersection threefold components of degree four, together with \(190\) unchanged coordinate \(\mathbf P^3\) components. Each degree-four component has six ordinary double points.

The diagonal arc through this family still cannot lift to the fixed stellar fourfold extension, including after finite ramification. Thus the mergers occur on a branch that has already escaped that extension. This is further component merging, not a smoothing; no obstruction to all possible further deformations is asserted.

## Family and flatness

Work at \(A=\mathbf C[\Delta_{30}]\), and abbreviate
\[
u=a_0,\quad v=b_0,\quad a=a_1,\quad b=b_1,
\quad d=b_{22},\quad x=b_2,\quad y=a_2.
\]
The preparation vertices are \(p,q\), and \(T\) is the final stellar vertex. Replace precisely four quadratic nonface equations by
\[
\begin{aligned}
G&=ab-rup,\\
H&=dp-sva,\\
K&=Tx-\ell up,\\
L&=Ty-mva.
\end{aligned}
\tag{1}
\]
Retain every other Stanley–Reisner generator, notably \(uv,uy,vx\). The parameters \(r,s,\ell,m\) have degree zero. Setting \(\ell=m=0\) recovers the preceding two-parameter escaping family.

The exact links
\[
\operatorname{lk}_{\Delta_{30}}\{u,p\}
=\{a,b\}*\{T,x\},\qquad
\operatorname{lk}_{\Delta_{30}}\{v,a\}
=\{p,d\}*\{T,y\}
\tag{2}
\]
show that each of the four individual corrections satisfies the shared-factor syzygy condition. Each two-point factor in (2) is a zero-sphere.

The four corrections are compatible to all orders, without any further equations. Choose weights
\[
u=v=x=y=1,\qquad a=b=p=2,\qquad d=3,\qquad T=4,
\]
extend them positively to the other variables, and refine by a monomial order. The leading terms in (1) are \(ab,dp,Tx,Ty\).

Every S-pair with an unchanged generator reduces through an unchanged generator, except for the following possible encounters with another changed equation: a correction to \(G\) or \(K\) can encounter \(H\), and a correction to \(H\) or \(L\) can encounter \(G\). The resulting remainders are multiples of \(uv\), which remains zero. The only shared-factor S-pair between changed leading monomials is
\[
yK-xL=-\ell uyp+m vxa,
\]
which reduces through the unchanged generators \(uy,vx\). All other pairs of changed leading monomials are relatively prime.

The equations are therefore a monic Gröbner basis over \(\mathbf C[r,s,\ell,m]\), with the original standard monomials. This proves flatness of the full four-parameter family. It also proves flatness of its diagonal
\[
r=s=\ell=m=t.
\tag{3}
\]
No truncated-order calculation is being substituted for this exact flatness argument.

## General component

Assume \(r,s,\ell,m\ne0\). Two three-dimensional components are
\[
\begin{aligned}
Y_1&\subset\mathbf P^5_{u,p,a,b,T,x},
&ab&=rup,&Tx&=\ell up,\\
Y_2&\subset\mathbf P^5_{v,a,p,d,T,y},
&dp&=sva,&Ty&=mva.
\end{aligned}
\tag{4}
\]
All coordinates not displayed in the relevant ambient space vanish. Restricting the full ideal to either space leaves exactly its two displayed equations.

Each ideal in (4) is prime. After rescaling coordinates its form is
\[
(X_1X_2-X_3X_4,\ X_5X_6-X_3X_4).
\tag{5}
\]
It is a complete intersection of dimension four as an affine ring. Its open part where all coordinates are nonzero is an irreducible torus of dimension four. On setting any coordinate to zero, all three pair-products vanish and the remaining locus has dimension at most three. Thus no irreducible component is contained in a coordinate hyperplane. The squarefree initial ideal of (5) makes the ring reduced, so this unique dense torus gives the unique minimal prime.

Consequently \(Y_1,Y_2\) are irreducible degree-four complete intersections of two quadrics. Adjunction gives \(\omega_{Y_i}\simeq\mathcal O_{Y_i}(-2)\). Their singular loci are exactly the six coordinate points: the two Jacobian rows become dependent only there. At any such point, one equation eliminates the opposite variable and the remaining equation has the form
\[
XY-ZW=0
\]
in four affine coordinates. Hence all six singularities are ordinary double points.

At \(\ell=m=0\), each component in (4) splits into two rank-four quadric threefolds. Thus these are the two announced mergers of the four quadratic components of the previous escaping family.

## Remaining component

The sphere \(\Delta_{30}\) has \(198\) tetrahedral facets. Exactly four contain the edge \(\{u,p\}\), and exactly four contain \(\{v,a\}\), by (2). These two sets are disjoint because \(uv\) is a nonedge. The corresponding eight coordinate \(\mathbf P^3\) components are replaced by (4).

Every other facet supports an unchanged coordinate \(\mathbf P^3\): neither right-hand monomial \(up\) nor \(va\) is supported on that facet, so all four modified equations restrict to zero. There are \(190\) such facets.

This is the complete list of general-fiber components. For every specialization of the parameters, the initial ideal is the original squarefree Cohen–Macaulay Stanley–Reisner ideal. The specialized ring is therefore reduced and Cohen–Macaulay, and is pure of dimension four. The listed components have total degree
\[
190+4+4=198,
\]
equal to the degree fixed by flatness. No additional component can occur.

The family has thus reduced the four quadratic components to two irreducible degree-four components; it has not merged the \(190\) remaining planes or removed the nodes of the new components.

## Escape from the original extension

Recall the auxiliary charge used in the non-lifting proof:
\[
\operatorname{ch}(\text{old vertex})=0,
\qquad\operatorname{ch}(T)=1,
\qquad\operatorname{ch}(z)=-1.
\]
The \(G,H\) corrections have charge zero, while the new \(K,L\) corrections have charge minus one. Thus the charge-zero part of the diagonal arc (3) is exactly the earlier escaping arc.

Every alternative lift to the fixed stellar extension differs by vertical classes of strictly negative charge, as proved in [flag-relative-obstruction.md](flag-relative-obstruction.md). The charge-zero second-order obstruction from \(G,H\), with its incompatible requirements \(\lambda=1\) and \(\lambda=0\), is unchanged by the rolling corrections \(K,L\) or by those vertical choices. The diagonal family therefore still has no lift to that fourfold, already at second order. The same charge filtration and parameter-order argument from the cited note applies after finite ramification.

This assertion concerns deformations of that fixed central extension. It does not rule out unrelated fourfold extensions of a general fiber.

## A restriction on the next merger

The following is only a tangent restriction at the general point of the family (1), not a criterion for all smoothing components. Rescale the coordinates to normalize \(r=s=\ell=m=1\). The two components (4) meet along the coordinate plane
\[
\Pi=\mathbf P^2_{a,p,T}.
\]
Let an arbitrary first-order deformation of this general fiber correct the equation \(uv=0\) by a quadratic \(M\). Other equations may deform simultaneously and freely.

The exact syzygies
\[
u(Ty-va)-T(uy)+a(uv)=0,
\]
\[
v(Tx-up)-T(vx)+p(uv)=0
\]
imply the necessary conditions
\[
aM\in(T,u),\qquad pM\in(T,v)
\tag{6}
\]
in the general-fiber ring. Restriction to \(\Pi\) forces \(M|_\Pi\) to be divisible by \(T\). In particular the tempting correction \(uv\mapsto ap\) cannot occur, even with arbitrary accompanying corrections to the other equations.

There is one more restriction. If \(N\) is the correction to \(bd\), differentiation of
\[
dG-a(bd)+uH+a(uv)=0
\]
and restriction to \(\Pi\) gives \(N|_\Pi=M|_\Pi\). Meanwhile the fixed syzygy
\[
q(bd)-d(bq)=0
\]
restricted to the coordinate line \(\mathbf P^1_{q,T}\) forces \(N|_{\mathbf P^1_{q,T}}=0\). Its \(T^2\) coefficient is therefore zero. Consequently every such tangent correction satisfies
\[
M|_\Pi\in\operatorname{span}_{\mathbf C}\{Ta,Tp\}.
\tag{7}
\]
These are necessary candidate directions only. Their sufficiency, integrability, and capacity to merge further components have not been established.

## Scope

This batch supplies an exact larger family, two explicit irreducible nodal components, and a restriction on a subsequent merger. It leaves global smoothability and non-smoothability of the flag candidates open. No repeated tangent enumeration, large computer algebra calculation, or independent review was used; the decisive claims have the elementary Gröbner and syzygy proofs above.

By [flag-binomial-bound.md](flag-binomial-bound.md), further mergers defined solely by homogeneous binomial equations and retaining the same squarefree initial sphere cannot yield an integral fiber. Continuation using nonbinomial equations remains open.
