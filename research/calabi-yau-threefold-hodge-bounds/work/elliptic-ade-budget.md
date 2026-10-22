# Chern budget for an elliptic ADE configuration

Research date: 2026-10-12. This note extends the disjoint smooth elliptic result in [type-iii-chern-budget.md](type-iii-chern-budget.md) to a class of **intersecting** exceptional divisors. Let $X$ be a smooth strict projective Calabi–Yau threefold, let $H$ be integral and very ample, and put $c=c_2(X)\cdot H$. For the configurations specified below, their total number $N$ of independent exceptional fibre classes satisfies

\[
\boxed{N\leq\left\lfloor\frac{4c}{9}\right\rfloor.}
\tag{1}
\]

In particular $N\leq5$ when $c=12$. The numerical argument is complete under the stated geometric assumptions and is recorded pending independent review. It does not treat general intersecting type-III divisors.

## Configuration

Assume the selected prime divisors form a disjoint union of connected configurations. In each connected configuration:

* The incidence graph is a finite ADE Dynkin tree $R$ with $r$ vertices.
* Each vertex corresponds to a smooth divisor $E_i$ that is a $\mathbf P^1$-bundle $p_i:E_i\to C$ over the same smooth elliptic curve $C$.
* Adjacent divisors meet transversely along one smooth curve mapping isomorphically to $C$ under both rulings. The two induced identifications with $C$ agree.
* Nonadjacent divisors are disjoint, and the intersection sections on any one $E_i$ are pairwise disjoint. There are no triple intersections or additional intersections in special fibres.
* Every ruling is a genuine smooth $\mathbf P^1$-bundle. Thus there are no reducible or multiple ruling fibres, and no monodromy identifying distinct vertices of $R$.

Write $F_i$ for a ruling fibre and set

\[
d_i=H\cdot F_i,\qquad M_i=H|_{E_i},\qquad
s_i=\frac{M_i^2}{d_i}.
\tag{2}
\]

The numbers $d_i,s_i$ are positive integers. Moreover $s_i\geq3$ for a very ample $H$, by the ruled-surface argument in [type-iii-chern-budget.md, Elliptic cost](type-iii-chern-budget.md#elliptic-cost). Every actual intersection section $C_{ij}$ is a smooth elliptic curve, so $H\cdot C_{ij}\geq3$ as well. These statements require only very ampleness, not projective normality.

## Cartan correction

Let $\mathsf C_R$ be the Cartan matrix of $R$: its diagonal entries are two, and an edge gives off-diagonal entries minus one. Adjunction and the section assumptions give

\[
E_i\cdot F_j=-(\mathsf C_R)_{ij}.
\]

Choose the positive rational vector

\[
\boldsymbol t=\mathsf C_R^{-1}\boldsymbol d,
\qquad D=H+\sum_i t_iE_i,
\tag{3}
\]

with the sum taken over all connected configurations. Positivity of the inverse is the elementary finite ADE Cartan-matrix property; for example, the adjacency matrix has spectral radius less than two, so the geometric-series inverse of $2I-\operatorname{Adj}(R)$ has nonnegative entries, strictly positive on a connected tree.

Equation (3) gives $D\cdot F_i=0$. Thus $D|_{E_i}$ is numerically a pullback from $C$. Its degree on $C$ is a common number $\ell$ within a connected configuration, since adjacent $E_i$ share a section. The next two calculations show that $\ell>0$, with an explicit lower bound.

For curves outside the selected divisors, positivity of the coefficients $t_i$ gives $D\cdot\Gamma\geq H\cdot\Gamma>0$. Once $\ell>0$ is established, $D$ is therefore nef, with precisely the ruling fibres as its null curves. It is big because it is ample plus effective. Basepoint freeness produces a crepant birational contraction $f:X\to Y$ and an ample rational Cartier class $A$ with $D=f^*A$. Each connected configuration contracts onto its common curve $C$, and $A\cdot C=\ell$.

Every $E_i$ is ruled over an elliptic curve, so $c_2(X)\cdot E_i=0$. Hence

\[
c_2(X)\cdot D=c.
\tag{4}
\]

The fibre classes are independent because their pairing with the $E_i$ is the invertible block Cartan matrix. Thus their number is also the relative Picard rank of $f$.

## Chain

Suppose $R=A_r$ with $r\geq2$, and label the chain consecutively. Let $C_i=E_i\cap E_{i+1}$ and $u_i=H\cdot C_i$ for $1\leq i\leq r-1$.

For a section shared by two divisors, the two self-intersection numbers add to $\deg K_C=0$: its normal bundle in $X$ is the sum of its normal bundles in the two surfaces, and adjunction on $X$ has trivial canonical bundle. On a ruled surface, two disjoint sections have opposite self-intersection numbers. Consequently there is a single integer $k$ such that a left intersection section has self-intersection $k$ and a right intersection section has self-intersection $-k$ on every applicable $E_i$.

Introduce numerical endpoint values

\[
u_0=u_1+kd_1,\qquad
u_r=u_{r-1}-kd_r.
\]

They need not be degrees of actual curves. Ruled-surface intersection gives

\[
u_i-u_{i-1}=-kd_i,
\qquad s_i=u_{i-1}+u_i
\qquad(1\leq i\leq r).
\tag{5}
\]

The Cartan equations are $2t_i-t_{i-1}-t_{i+1}=d_i$, with $t_0=t_{r+1}=0$. On an actual shared section,

\[
D\cdot C_i=u_i+k(t_i-t_{i+1}).
\]

Using (5), this expression is independent of $i$, including the two formally defined endpoints. Summing it gives

\[
\boxed{\ell=\frac{u_0+u_1+\cdots+u_r}{r+1}.}
\tag{6}
\]

If $k\geq0$, the $u_i$ form a decreasing sequence. Therefore $u_0,\ldots,u_{r-2}\geq3$, while $u_{r-1}+u_r=s_r\geq3$. Their sum is at least $3r$. If $k<0$, reverse the chain and use $u_0+u_1=s_1\geq3$ instead. Thus

\[
\boxed{\ell\geq\frac{3r}{r+1}.}
\tag{7}
\]

For the isolated case $A_1$, (3) is $D=H+(d_1/2)E_1$ and $D|_{E_1}\equiv(s_1/2)F_1$. Hence $\ell=s_1/2\geq3/2$, which is exactly (7) with $r=1$.

## Branching tree

For $R=D_r,E_6,E_7,E_8$, there is a trivalent vertex. Three disjoint sections on a ruled surface all have self-intersection zero: writing the other two numerical section classes as translates of the first by fibre classes and imposing the three zero pairings proves this immediately.

The zero self-intersections propagate across every edge by elliptic adjunction and along each bivalent vertex by the opposite-self-intersection relation. Therefore every intersection section has self-intersection zero on both incident surfaces. For such a section $C_{ij}$, all $E_k\cdot C_{ij}$ vanish, using the absence of triple intersections. Thus

\[
\boxed{\ell=D\cdot C_{ij}=H\cdot C_{ij}\geq3.}
\tag{8}
\]

This completes nefness of the correction in all ADE cases.

## Orbifold charge

The generic transverse resolution of the image curve is the minimal resolution of the ADE singularity with graph $R$. Apply the orbifold localization formula from [type-iii-chern-budget.md](type-iii-chern-budget.md#orbifold-localization): a transverse singularity of rank $r$ and finite subgroup $G_R\subset\operatorname{SL}_2(\mathbf C)$ contributes

\[
\left(r+1-\frac1{|G_R|}\right)(A\cdot C),
\]

and the remaining orbifold second Chern term is nonnegative. The underlying primary references are [Roulleau, §2.5](https://doi.org/10.1090/tran/7507) for the surface correction and [Graf–Kirschner, Proposition 6.9](https://www.numdam.org/item/10.5802/aif.3326.pdf#page=25) for positivity. Rational Cartier polarizations suffice.

For $A_r$, the group has order $r+1$, so (7) gives the charge

\[
\left(r+1-\frac1{r+1}\right)\ell
\geq\frac{3r^2(r+2)}{(r+1)^2}
=3r\left(1-\frac1{(r+1)^2}\right)
\geq\frac94r.
\tag{9}
\]

For a branching tree, (8) gives charge greater than $3r$, hence also greater than $9r/4$. Summing over the disjoint connected configurations and using (4) yields

\[
c\geq\frac94N,
\]

which proves (1). The result controls independent numerical rank for the specified intersecting elliptic configurations. Monodromy, nonnormal components, singular ruling fibres, and intersections supported over special base points remain outside this statement.

## Further continuation

The [full finite-small extension](finite-small-wilson-chern-budget.md) now proves the same very-ample constant for every finite-small configuration. Uniform geometry removes special-point enhancements; the elliptic monodromy image is cyclic of order at most three, and the split formal cover retains the required degree charges for all folded and nonnormal cases. An integral ample polarization gives the weaker general constant $4/3$.
