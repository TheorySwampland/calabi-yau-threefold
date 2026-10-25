# Curve-slice specialization of a null prime

Date: 2026-10-25. Status: new deduction from effective-cycle specialization and surface intersection, pending separate mathematical review. The count decrease after a joint smoothing requires only that the surviving null primes meet the central singular locus over finitely many points of the carried ample model. Complete disjointness is unnecessary. A contraction removing every null prime over its chosen centre curves therefore satisfies the count hypothesis automatically, even when different centre curves meet at special points.

## Result

Let $X$ be a smooth strict projective Calabi–Yau threefold with a nef-big Cartier divisor and its full-ring morphism

$$
f:X\longrightarrow Y,\qquad H=f^*A,
\qquad \dim f^{-1}(y)\le1,
\tag{1}
$$

where $A$ is ample Cartier. Suppose a projective crepant contraction factors it as

$$
X\xrightarrow{g}Z\xrightarrow{h}Y,
\qquad H=g^*D,\quad D=h^*A,
\tag{2}
$$

with $Z$ normal and canonical. Let $P_1,\ldots,P_b$ be the exceptional prime divisors of $h$. Assume

$$
\boxed{\dim h\bigl(P_j\cap\operatorname{Sing}(Z)\bigr)\le0
\quad\text{for every }j.}
\tag{3}
$$

An empty image is allowed. Let $Z\rightsquigarrow T$ be an actual projective smoothing, carrying the continued nef-big Cartier divisor $D_t$. On a sufficiently general smooth fibre, write $e_t$ for the number of exceptional primes of its full-ring morphism. Then

$$
\boxed{e_t\le b.}
\tag{4}
$$

If $f$ has $e$ exceptional primes and $g$ contracts exactly $a$ of them, then $b=e-a$, so $e_t\le e-a$. Additional small exceptional curves are allowed, and $g$ need not be primitive.

This strengthens [nonprimitive-null-prime-specialization.md](nonprimitive-null-prime-specialization.md), whose sufficient hypothesis was $P_j\cap\operatorname{Sing}(Z)=\varnothing$. Here the generic divisor closures become Cartier only near one surface section. That is sufficient to compare their intersection matrices; Cartierness on the whole smoothing total space is not asserted.

## Effective specialization

Use the continued line bundle $\mathcal D$ on a sufficiently small proper smoothing family $\mathcal Z\to\Delta$. Its full section ring extends $h$. The property that every fibre of the carried contraction has dimension at most one persists after shrinking.

After one finite base change, define all exceptional primes $F_{1,\eta},\ldots,F_{s,\eta}$ of the geometric generic carried morphism, and take their reduced closures $\mathcal F_i$. The effective-cycle argument in the preceding note applies without a Cartier assumption: these integral horizontal closures are flat over the base curve, their central fibres have pure two-dimensional support, and

$$
D^2[\mathcal F_{i,0}]=0.
\tag{5}
$$

Every prime surface whose image under $h$ is a surface has strictly positive $D^2$-degree. Consequently

$$
[\mathcal F_{i,0}]=\sum_{j=1}^{b}v_{ij}[P_j],
\qquad v_{ij}\in\mathbf Z_{\ge0},
\qquad
\operatorname{Supp}(\mathcal F_{i,0})\subseteq\bigcup_jP_j.
\tag{6}
$$

The support assertion includes the whole central fibre of the closure, not only its fundamental cycle. Embedded structure does not add support outside its two-dimensional irreducible components. If $b=0$, (6) already excludes every generic exceptional prime.

## A surface avoiding the incidence

By properness and (3), the set

$$
B=\bigcup_jh\bigl(P_j\cap\operatorname{Sing}(Z)\bigr)\subset Y
\tag{7}
$$

is finite. Choose a sufficiently large $q$ and a general $Q\in|qA|$ avoiding $B$ and containing none of the centre curves $h(P_j)$. The Cartier surface $S_0=h^{-1}(Q)\in|qD|$ then satisfies

$$
S_0\cap P_j\cap\operatorname{Sing}(Z)=\varnothing
\quad\text{for every }j.
\tag{8}
$$

The surface may meet $\operatorname{Sing}(Z)$ elsewhere; all $\mathcal F_{i,0}$ are absent at those points. Nef-big vanishing and base change extend the chosen section of $qD$ to a relative section of $q\mathcal D$. A general extension gives a proper flat relative Cartier surface $\mathcal S\subset\mathcal Z$ with central fibre $S_0$ and a general smooth surface $S_\eta\in|qD_\eta|$ on the smooth generic threefold.

Consider $x\in S_0$. If $x\in\mathcal F_{i,0}$, (6) and (8) put it in the smooth locus of $Z$. A flat family is smooth near a smooth point of a fibre, so its total space is regular at $x$, also after the finite base change. The height-one prime $\mathcal F_i$ is Cartier there. If $x\notin\mathcal F_{i,0}$, the closed set $\mathcal F_i$ is absent near $x$.

Thus $\mathcal F_i$ is Cartier on a neighbourhood of all $S_0$. Properness of $\mathcal S\to\Delta$ permits a common shrinking for the finitely many $i$ such that their restrictions to the whole $\mathcal S$ are Cartier. Put

$$
\mathcal G_i=\mathcal F_i|_{\mathcal S}.
\tag{9}
$$

Likewise each $P_j$ is Cartier near $S_0$: its support there lies in the smooth locus of $Z$, and it is absent elsewhere. Set $R_j=P_j|_{S_0}$. Restriction in this regular neighbourhood gives the central Cartier-divisor identity

$$
G_{i,0}=\sum_jv_{ij}R_j.
\tag{10}
$$

No Cartier equation is needed at a point excluded by the surface, or elsewhere outside $\mathcal S$ in the total space.

## Surface intersection

The generic intersection matrix is

$$
\bigl(G_{i,\eta}\cdot G_{k,\eta}\bigr)_{i,k}
=q\bigl(D_\eta F_{i,\eta}F_{k,\eta}\bigr)_{i,k}.
\tag{11}
$$

It is negative definite. A general carried surface cuts every exceptional prime in a nonzero sum of exceptional curves of a surface resolution. Distinct primes give independent sums in the negative-definite exceptional curve lattice. This is the surface argument used in the preceding count theorem.

Intersection numbers of Cartier line bundles in a proper flat surface family are constant. Thus (9) identifies (11) with $(G_{i,0}\cdot G_{k,0})_{i,k}$. A linear dependence between the coefficient vectors $(v_{ij})_j$ would, by (10), give a nonzero kernel vector for this matrix. The coefficient vectors are therefore independent in $\mathbf Q^b$. Hence $s\le b$, proving (4) on the geometric generic fibre and on a sufficiently general smooth fibre.

All intersection products used in this specialization are between actual Cartier divisors on $\mathcal S$ and its fibres. Products of non-Cartier Weil divisors on the singular threefold are unnecessary.

## A centre-curve block

Suppose $g$ contracts every $f$-exceptional prime over a chosen collection of centre curves in $Y$, and no other prime. It may also contract finitely many small curves. Every one-dimensional component of $\operatorname{Sing}(Z)$ comes from a divisorial exceptional locus of $g$: a small exceptional locus has only finitely many image points, while $g$ is an isomorphism elsewhere. The images under $h$ of these singular curves are consequently among the chosen centre curves.

Every surviving $P_j$ maps to a different centre curve. Distinct integral projective curves have finite intersection. It follows that $h(P_j\cap\operatorname{Sing}(Z))$ is finite, so (3) holds automatically. In particular, contracting the sole null prime over its centre curve meets the count hypothesis even when other null primes meet it over finitely many special points.

The possible failure is confined to a surviving null prime containing a component of $\operatorname{Sing}(Z)$ that maps onto the same centre curve. In the transverse surface picture this is incidence between retained and contracted components of one generic ADE configuration. Finite intersections between different centre curves no longer obstruct the argument.

For a normal rational conic-blowup contraction of one prime, combine (4) with [nonprimitive-conic-smoothing-hodge-cost.md](nonprimitive-conic-smoothing-hodge-cost.md). Every actual smoothing then has $S(X)\le S(T)+4$ and removes at least one null prime whenever (3) holds. The continued minimum remains $V>48$ in the stated nonfibred scope by [reflexive-floor-polarization-transport.md](reflexive-floor-polarization-transport.md). Starting with at most five null primes, any chain of such admissible steps has length at most five and total additive Hodge cost at most twenty.

Actual smoothing existence, the conic-blowup geometry, and partial contraction inside one generic ADE configuration remain separate issues. No uniform bound on the final small model or its Hodge numbers follows from this theorem alone.
