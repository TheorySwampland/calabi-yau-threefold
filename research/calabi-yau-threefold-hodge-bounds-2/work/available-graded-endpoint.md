# An available Artinian target and its integral lifting obstruction

Date: 2026-10-28. Status: the graph construction and equivariant lifting obstruction below have complete elementary arguments, pending separate mathematical review. They produce an Artinian target in every specified residual Hilbert stratum. They do not produce an actual Calabi–Yau endpoint or a new Hodge bound.

The [fixed-stratum restriction](apolar-selector-geometry.md) excludes reducible inverse quartics in the remaining large standard sector. The [full multiplication framework](graded-endpoint-production.md) supplies actual projective families only after all multiplication equations and the prescribed-source condition are solved. Those results are baseline here. The present target is irreducible and has no minimal quartic annihilator generators, but its natural sign symmetry cannot survive an integral lift with four linear normalization parameters.

## A target in every residual Hilbert stratum

Fix integers

$$
a\ge70,\qquad 3a-2<b\le4a-24,
\qquad e=b-a.
\tag{1}
$$

Thus $2a-1\le e\le3a-24$. Choose a connected simple graph $G$ on $a$ vertices with exactly $e$ edges. Such a graph exists because this interval lies between $a-1$ and $\binom a2$.

In dual variables $y_1,\ldots,y_a$, consider

$$
F=\sum_{i=1}^a c_i y_i^4+
\sum_{\{i,j\}\in E(G)}c_{ij}y_i^2y_j^2.
\tag{2}
$$

Write $P=\mathbf C[u_1,\ldots,u_a]$, with $u_i$ acting as $\partial/\partial y_i$, and put $A_F=P/\operatorname{Ann}(F)$.

**Proposition.** For coefficients in a nonempty Zariski open subset of the coefficient space, the projective quartic $(F=0)$ is smooth and irreducible, $F$ is concise, and

$$
\boxed{h(A_F)=(1,a,b,a,1).}
\tag{3}
$$

**Proof.** Choose all $c_i$ and all edge coefficients nonzero. The distinct monomials $y_i^3$ in the first derivatives prove conciseness. The third derivatives span all $y_i$.

The diagonal second derivatives lie in the span of $y_1^2,\ldots,y_a^2$. Their coefficient matrix has diagonal entries $12c_i$ and edge entries $2c_{ij}$. Its determinant is not identically zero, as is seen by setting the edge coefficients to zero. It is therefore invertible on a nonempty open set.

For each edge, the mixed second derivative is $4c_{ij}y_iy_j$. These give $e$ independent monomials, independent of the diagonal-square space. All other mixed derivatives vanish. The second catalecticant consequently has rank $a+e=b$, proving (3).

The coefficient family contains smooth diagonal quartics. Smoothness is open, so its nonempty smooth locus meets the preceding nonempty open conditions in the irreducible coefficient space. A smooth projective hypersurface of positive dimension here is irreducible: two distinct hypersurface components would meet, giving a singular point. $\square$

The proposition concerns the inverse hypersurface in $\mathbf P^{a-1}$, not a smooth projective threefold. Its smoothness must not be confused with smoothness of a full section-ring lift.

## The annihilator needs no quartic generator

Set $c_{pq}=0$ when $\{p,q\}$ is a nonedge, and impose the additional nonempty open conditions

$$
c_{pq}^2\ne36c_pc_q\qquad(p\ne q).
\tag{4}
$$

**Proposition.** For these generic coefficients, $I=\operatorname{Ann}(F)$ satisfies

$$
\boxed{I_4=P_1I_3.}
\tag{5}
$$

**Proof.** Under the perfect differential pairing, the orthogonal complement of $P_1I_3$ in the space of quartics is

$$
W=\{Q:\partial_iQ\in\langle\partial_1F,\ldots,\partial_aF\rangle
\text{ for every }i\}.
$$

For $Q\in W$, the independent first derivatives of $F$ give a unique constant matrix $B$ with $\nabla Q=B\nabla F$. Equality of mixed derivatives, comparing the coefficients of $y_p^2$ and $y_q^2$, gives

$$
2c_{pq}B_{pq}=12c_pB_{qp},
\qquad
12c_qB_{pq}=2c_{pq}B_{qp}.
$$

Condition (4) forces $B_{pq}=B_{qp}=0$. Thus $B$ is diagonal. For each edge, comparison of the $y_py_q$ coefficient now gives $B_{pp}=B_{qq}$. Connectivity makes $B$ scalar, hence $Q$ is a scalar multiple of $F$. Therefore $W=\mathbf CF$.

Both $P_1I_3$ and $I_4$ have codimension one in $P_4$, and the former is contained in the latter. This proves (5). $\square$

Thus this target passes three elementary filters: the exact residual Hilbert vector, irreducibility of its inverse form, and absence of minimal quartic annihilator generators. None of these filters solves the full lifting equations.

## The full sign action cannot lift integrally

The form (2) has a faithful sign action

$$
\Gamma=(\mathbf Z/2\mathbf Z)^a
$$

on $(A_F)_1$. Suppose that $R$ is a standard graded integral algebra, finite free over

$$
S=\mathbf C[x_0,x_1,x_2,x_3],
\qquad R/S_+R\simeq A_F,
$$

with the four parameters having degree one. Its $S$-rank is

$$
d=\operatorname{length}A_F=2a+b+2\le6a-22.
\tag{6}
$$

**Theorem.** There is no graded action of the entire group $\Gamma$ on $R$ which preserves the reduction ideal $S_+R$ and induces the prescribed sign action on $A_F$.

**Proof.** Preservation of the reduction ideal preserves its degree-one part $S_1$. A representation of an elementary abelian two-group on the four-dimensional complex vector space $S_1$ is a sum of four characters. Its kernel $K$ therefore has order at least $2^{a-4}$ and fixes $S$ pointwise.

The action on $R$ is faithful because its induced action on $(A_F)_1$ is faithful. Hence $K$ acts faithfully on $L=\operatorname{Frac}(R)$ over $\operatorname{Frac}(S)$. The fixed-field degree theorem gives

$$
|K|=[L:L^K]\mid[L:\operatorname{Frac}(S)]=d.
$$

It follows that $2^{a-4}\mid d$, contradicting $2^{a-4}>6a-22\ge d$ for $a\ge70$. $\square$

More generally, a rank-$r$ sign subgroup can lift under these hypotheses only if

$$
\boxed{2^{\max\{0,r-4\}}\mid d.}
\tag{7}
$$

This obstruction already applies to an integral full algebra, before requiring smoothness or canonical singularities of its projective spectrum. It does not assert that automorphisms of an Artinian reduction automatically lift. Rather, it proves that a prospective integral realization must break almost all of the displayed sign symmetries or fail to preserve this normalization ideal.

## The remaining geometric step

For an actual standard Picard-one source, the numerical relation is $b=4a+22-c/2$, where $c=c_2(X)H$. Outside the already bounded sector, $c>90$ and the integral Hilbert data give $b\le4a-24$; the residual analysis also requires $b>3a-2$. Thus (1) is the relevant remaining range, and (2) is an available Artinian target there rather than a forbidden reducible target.

Two separate existence assertions remain unproved:

* A non-equivariant full four-parameter $S$-free lift of this target whose projective spectrum is integral and smooth, or normal canonical with the additional geometry required for a controlled transition.
* Incidence of such a lift with the actual full graded deformation component through the prescribed source $R$.

The connecting obstruction and local lifting criterion in [graded-endpoint-production.md](graded-endpoint-production.md) still govern that second requirement. The universal lift $S\otimes A_F$ remains nonreduced. The graph construction does not remove either problem, and the sign-action theorem shows why its visible Artinian symmetry cannot be used as an automatic symmetry of a Calabi–Yau endpoint. No actual transition, bounded endpoint, or unrestricted Hodge estimate is asserted.
