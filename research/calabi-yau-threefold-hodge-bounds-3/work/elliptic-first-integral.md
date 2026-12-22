# Telescoping elliptic jet cost

Date: 2026-11-01. This second-batch deduction sharpens the actual high-jet dimension bound by retaining the evaluation defect of the next normal coefficient. The normal-invariant dimensions then telescope. In the reduced smooth-elliptic witness sector the uniform even-order cost has leading coefficient $1/2$, and the inherited multiplier-support estimate improves to $12\Delta$ once $r/\Delta\ge32$. These remain source-curve estimates, not a source-volume bound. Separate mathematical review is pending.

## Actual setup

Retain the strict smooth projective CY source, actual nef-big minimum selector $H$, finite complete base ideal $I$, and section atomicity from the [pinned elliptic-witness result](https://github.com/TheorySwampland/research-atlas-cache/blob/e2eebb6e4c082f76f1e357648eac7e90867335c5/problem/0002-calabi-yau-threefold-hodge-bound/attempt/20261028-source-recovery-threshold/work/elliptic-witness-jet-budget.md). Write

$$
V=H^3,\qquad r=h^0(X,H),\qquad
\Delta=\ell(V(I)),\qquad W_j=H^0(X,H I^{j+1}).
\tag{1}
$$

For the uniform statement below, assume the entire complete base is reduced and every base point $p$ is equipped with a smooth elliptic degree-one witness $C_p$, in the inherited range $r\ge10$. Thus

$$
H|_{C_p}=L_p:=\mathcal O_{C_p}(p),\qquad
N_p:=N_{C_p/X}\text{ is semistable of degree zero},
\qquad \det N_p=\mathcal O_{C_p},\qquad H^0(C_p,N_p)=0.
\tag{2}
$$

The inherited all-order result states that $W_j\subset H^0(X,H I_{C_p}^j)$ and that its degree-$j$ normal term is the canonical section $\sigma_p$ of $L_p$ times a section of $\operatorname{Sym}^jN_p^*$. Put

$$
d_{p,j}=h^0(C_p,\operatorname{Sym}^jN_p^*),\qquad d_{p,0}=1.
\tag{3}
$$

All conclusions below are about these actual sections. No invariant normal polynomial is assumed to extend to a holomorphic first integral or to an ambient section.

## The next normal coefficient removes a jet dimension

**Proposition.** At one reduced base point $p$ satisfying (2), the image of $W_j$ in its degree-$(j+1)$ point-jet space has dimension at most

$$
\boxed{j+2+d_{p,j}-d_{p,j+1}.}
\tag{4}
$$

This includes $j=0$.

**Proof.** Choose local coordinates $(t,x,y)$ at $p$ with $C_p=(x=y=0)$ and choose a local trivialization of $H$ for which $\sigma_p=t$ along $C_p$. By the inherited containment and normal-term theorem, the homogeneous degree-$(j+1)$ point jet of an actual section in $W_j$ has the form

$$
tF_j(x,y)+Q_{j+1}(x,y),
\tag{5}
$$

where $F_j$ is the evaluation of a global section of $\operatorname{Sym}^jN_p^*$. Projection of the actual jet image onto its $t$-coefficient therefore has rank at most $d_{p,j}$.

Evaluation on $H^0(C_p,\operatorname{Sym}^jN_p^*)$ is injective at $p$: a section vanishing there would belong to $\operatorname{Sym}^jN_p^*(-p)$, which has no sections because it has a filtration by negative-degree line bundles. Consequently, an actual jet in the kernel of that projection comes from an ambient section whose entire order-$j$ normal term is zero. That section lies in $H I_{C_p}^{j+1}$. Its next normal term is a global section of

$$
L_p\otimes\operatorname{Sym}^{j+1}N_p^*,
$$

and $Q_{j+1}$ is its evaluation at $p$.

For $E=\operatorname{Sym}^{j+1}N_p^*$, the exact sequence

$$
0\longrightarrow E\xrightarrow{\cdot\sigma_p}E(p)
\longrightarrow E(p)|_p\longrightarrow0
\tag{6}
$$

has $h^0(E)=d_{p,j+1}$, $h^0(E(p))=j+2$, and $H^1(E(p))=0$. The last two statements follow from its filtration by degree-one line bundles and Riemann–Roch on the elliptic curve. Therefore the evaluation image of $H^0(E(p))$ has dimension exactly $j+2-d_{p,j+1}$. This bounds the kernel of the projection in (5). Adding the image rank proves (4).

For $j=0$, the same argument uses the restriction to $C_p$ instead of a positive-order normal term. Since $d_{p,1}=h^0(N_p^*)=0$, it recovers the ordinary three-dimensional first-jet bound. $\square$

The term $-d_{p,j+1}$ is absent from the earlier estimate $j+2+d_{p,j}$. It records an actual evaluation cokernel, not a claim that the Ueda obstruction vanishes. A nonzero current normal term can force some of the next point-jet coefficients; it cannot make those coefficients independent parameters. The [obstruction calculation](elliptic-obstruction-geometry.md) describes this dependence explicitly in the cubic three-torsion sector.

## Telescoping across every base point

The kernel of the combined leading-point-jet map on $W_j$ is exactly $W_{j+1}$, since all complete base points are reduced. Applying (4) independently at the different points gives

$$
\dim W_j-\dim W_{j+1}
\le\Delta(j+2)+\sum_p(d_{p,j}-d_{p,j+1}).
\tag{7}
$$

Summing from $j=0$ through $j=k-1$ gives the main bound

$$
\boxed{\dim W_k\ge
r-\Delta\frac{k(k+3)}2-\sum_p(1-d_{p,k}).}
\tag{8}
$$

In particular,

$$
\dim W_k\ge r-\Delta\left\{\frac{k(k+3)}2+1\right\}
\tag{9}
$$

for every $k\ge0$.

For every even $k$, the inherited elliptic bundle classification gives $d_{p,k}\ge1$. In the split case the central monomial supplies a section; in the indecomposable case $N_p=\mathscr F_2\otimes P$ with nontrivial two-torsion $P$, and $\operatorname{Sym}^kN_p^*\simeq\mathscr F_{k+1}$ has one section. Hence

$$
\boxed{k\text{ even}\quad\Longrightarrow\quad
\dim W_k\ge r-\Delta\frac{k(k+3)}2.}
\tag{10}
$$

No disjointness of the witness curves is required. The independent jet targets are located at distinct original base points.

If only a subset $T$ of the complete base points is reduced and supplied with these witnesses, put $t=\#T$. Keeping the inherited unrestricted curvilinear budget at the remaining base gives the mixed form

$$
\dim W_k\ge r
-(\Delta-t)\left\{\binom{k+3}{3}-1\right\}
-t\frac{k(k+3)}2-\sum_{p\in T}(1-d_{p,k}).
\tag{11}
$$

Thus thick points and points without smooth elliptic witnesses keep their cubic contribution.

## The source curve budget

Assume the full reduced elliptic scope of (2), and put $R=r/\Delta$. If $R\ge32$, set

$$
q=\left\lfloor\sqrt{R/2}\right\rfloor,
\qquad j=2(q-1)\ge6.
\tag{12}
$$

Its even-order cost in (10) is

$$
\frac{j(j+3)}2=2q^2-q-1\le R-q-1.
$$

Therefore $\dim W_j\ge\Delta(q+1)\ge5$, so the inherited high-jet multiplier construction applies. Also $q\ge\sqrt{R/2}-1$ and $\sqrt{R/2}\ge4$, hence

$$
j\ge2\sqrt{R/2}-4\ge\sqrt{R/2}.
$$

The [pinned source-curve theorem, equation (1.10)](https://github.com/TheorySwampland/research-atlas-cache/blob/e2eebb6e4c082f76f1e357648eac7e90867335c5/problem/0002-calabi-yau-threefold-hodge-bound/attempt/20261028-source-recovery-threshold/work/high-jet-source-curves.md), together with $r\ge V/6$, now gives

$$
\boxed{\sum_{C_i\subset\operatorname{Supp}C_j}HC_i
\le\frac V{j^2}\le\frac{2V\Delta}{r}\le12\Delta.}
\tag{13}
$$

The sum runs over distinct reduced multiplier-support curves. It does not bound the full scheme multiplicities, the number or degree of other source curves, or the complete volume of any new movable divisor. The gain is a more efficient actual jet budget in the stated witness sector.
