# Primitive degree bound from a clean quadric vertex

Date: 2026-10-16. Status: new deduction, pending separate mathematical review. This note combines the clean spinor calculation, its canonical section bound, and the Serre-curve estimate with an elementary count of planes. It bounds the original degree in the clean finite rank-six case; it does not prove that such a quadric exists for every threefold in the numerical regime.

## Theorem

Let $X\subset\mathbf P^{r-1}$ be a smooth strict complex projective Calabi–Yau threefold in the complete embedding of a primitive very ample divisor $H$, with $\operatorname{Pic}(X)=\mathbf ZH$. Put

$$
d=H^3,\qquad c=c_2(X)H,\qquad r=h^0(X,H)=\frac{2d+c}{12}.
$$

Assume $c\ge2d$ and that a rank-six quadric containing $X$ has vertex meeting $X$ in a finite reduced scheme of $N$ points. Then

$$
\boxed{d\le1\,327\,152.}
\tag{1}
$$

An empty vertex intersection is allowed. The constant is deliberately coarse. The stronger intermediate conclusion is that the resolved projection has degree at most $48$:

$$
\boxed{0<d-N\le48.}
\tag{2}
$$

The input is the [clean-vertex spinor defect calculation](clean-vertex-spinor-defect.md), the [canonical four-section theorem](clean-vertex-canonical-section-bound.md), and the [Serre-curve section estimate](clean-vertex-spinor-section-bound.md). Each is used with its stated clean finite-intersection hypothesis.

## Bounded projection degree

Blow up the vertex intersection and resolve its projection:

$$
\pi:Y=\operatorname{Bl}_Z X\longrightarrow X,\qquad
f:Y\longrightarrow Q^4=\operatorname{Gr}(2,4),\qquad
L=f^*\mathcal O_{Q^4}(1)=\pi^*H-\sum_{p\in Z}D_p.
$$

Each exceptional divisor $D_p\simeq\mathbf P^2$ maps isomorphically onto a maximal plane in $Q^4$. The canonical section theorem proves that the image $T=f(Y)$ is a nondegenerate integral threefold, and that

$$
k:=\frac{d-N}{4}\in\mathbf Z_{>0}.
$$

Use the spinor labels $E,F$, $n_+,n_-$ of the defect calculation. The section estimate proves

$$
u:=h^0(E)-4\ge0,\qquad v:=h^0(F)-4\ge0,\qquad
n_+\ge3u,\qquad n_-\ge3v,
$$

and $b=h^1(E)=h^1(F)\ge0$. Put

$$
w_+=n_+-3u,\qquad w_-=n_--3v,\qquad
t=d-3(r-4)=\frac{2d-c+48}{4}.
$$

Riemann–Roch, including both point defects, gives the exact identity

$$
\boxed{k+3b+w_++w_-=t.}
\tag{3}
$$

All terms on the left are nonnegative integers and $k\ge1$. Since $c\ge2d$, one has $t\le12$. Consequently $k\le12$, proving (2). No near-Castelnuovo classification of curves is used in this step; only the classical genus bound enters the linked section estimate.

Since $\operatorname{Pic}(Q^4)=\mathbf ZH_{Q^4}$, write $T\sim mH_{Q^4}$. Let $e$ be the generic degree of $f$. Then

$$
\deg T=2m,\qquad L^3=2em=4k,\qquad em=2k\le24.
\tag{4}
$$

In particular $m\le24$. Nondegeneracy excludes $m=1$, although that improvement is not needed below.

## Finite plane locus

The canonical section theorem already proves that each maximal-plane locus of $T$ is finite. The argument can also be stated directly here.

Suppose a curve of distinct maximal planes of one chirality is contained in $T$. Its planes sweep $T$. Choose two general distinct planes $\Pi_1,\Pi_2$ from this curve, avoiding the finite set of images of the exceptional divisors $D_p$. Two maximal planes of the same chirality in $Q^4$ meet in one point, so their span is a $\mathbf P^4\subset\mathbf P^5$.

Because $T$ is nondegenerate, this hyperplane does not contain $T$. Its equation pulls back to a nonzero section of $L$ on $Y$, and then to a nonzero section of $H$ on $X$. Over a general point of each $\Pi_i$, the map $f$ is finite. Thus the pullback divisor contains a prime divisor dominating $\Pi_i$. Its pushforward to $X$ is nonzero, by the choice of the planes. The two pushforward divisors are distinct.

Every nonzero effective divisor on $X$ has class a positive integral multiple of $H$. A divisor of class $H$ cannot contain these two divisors. This contradiction proves finiteness of both plane loci.

## Number of planes

Identify $Q^4$ with the Plücker quadric of $\operatorname{Gr}(2,V)$, where $\dim V=4$. Choose a homogeneous polynomial $P$ of degree $m$ in its six Plücker coordinates whose restriction cuts out $T$. Such a polynomial exists because the quadric is a projectively normal hypersurface.

One family of maximal planes is parametrized by $[a]\in\mathbf P(V)\simeq\mathbf P^3$, with

$$
\Pi_a=\{[a\wedge z]:z\in V\}.
$$

Substitute $a\wedge z$ into $P$ and expand in monomials in $z$. Every coefficient is a homogeneous polynomial of degree $m$ in $a$. Their common zero set is exactly the locus of planes of this family contained in $T$.

This locus is finite. Three general linear combinations of the coefficient polynomials therefore cut out a zero-dimensional complete intersection in $\mathbf P^3$ containing it. Bézout gives at most $m^3$ distinct planes in this family. For the other family, use a volume form to identify the dual Plücker description; the same substitution with $a\in V^*$ gives the identical bound. Hence

$$
\#\{\text{maximal planes contained in }T\}\le2m^3.
\tag{5}
$$

The argument counts distinct planes and remains valid when their parameter scheme is nonreduced.

## Exceptional planes over one image plane

Fix one maximal plane $\Pi\subset T$. The target $T$ need not be normal along $\Pi$, so the generic degree $e$ alone is not a valid bound on the number of exceptional divisors mapping onto it. We retain the possible normalization branches.

Let $\nu:T^\nu\to T$ be the normalization. At the generic point of $\Pi$, let $q$ be the number of branches in $T^\nu$. The one-dimensional local ring of the hypersurface $T$ is Cohen–Macaulay, and its number of normalization branches is at most its multiplicity. The usual projective multiplicity bound gives

$$
q\le\operatorname{mult}_{\Pi}T\le\deg T=2m.
\tag{6}
$$

For completeness, the first inequality follows by taking a general parameter in the one-dimensional local ring: its colength equals the multiplicity, and after normalization each branch contributes at least one to that colength. The second follows by taking a general transverse linear section and comparing its local intersection multiplicity with its total degree.

Since $Y$ is normal, $f$ factors through $T^\nu$. A prime divisor of $Y$ dominating $\Pi$ determines a divisorial valuation of $\mathbf C(Y)$ extending one of the $q$ codimension-one valuations of $\mathbf C(T)$ above $\Pi$. The degree of the field extension is $e$. The fundamental inequality for extensions of discrete valuations therefore bounds the number of such divisors over each branch by $e$.

Each $D_p$ whose image is $\Pi$ is one of these distinct divisors. Consequently

$$
\#\{p\in Z:f(D_p)=\Pi\}\le eq\le2em\le48.
\tag{7}
$$

This estimate allows nonnormality of the projected image. It uses only the clean local model on the source.

## Original degree

Combining (5) and (7) yields

$$
N\le(2m^3)(2em)=4em^4.
$$

By (4), $em\le24$ and $m\le24$, so

$$
N\le4(em)m^3\le4\cdot24^4=1\,327\,104.
$$

Finally $d=N+4k$ and $k\le12$, giving

$$
d\le1\,327\,104+48=1\,327\,152.
$$

This proves (1).

## Remaining geometric requirement

The theorem is a bound for threefolds admitting one containing rank-six quadric with a clean finite vertex intersection. The earlier [low-rank quadric reduction](primitive-low-rank-quadric-bound.md) forces many rank-five or rank-six quadrics in the large-degree near-Castelnuovo strip, but does not ensure that one of them has this clean finite intersection.

Thus a sequence in the strip with $d\to\infty$ would eventually have no clean finite rank-six vertex intersection. Every containing rank-six quadric would have a nonreduced or positive-dimensional vertex intersection, unless its vertex is disjoint from $X$, which is already excluded by the stronger vertex-free bound. Rank-five quadrics also remain outside the present local calculation. The theorem supplies no bound in those remaining cases.
