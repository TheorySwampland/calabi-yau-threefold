# Section-zero residual in the excess-two branch

Continuation status: the configuration isolated here is excluded in [excess-two-singular-fiber-exclusion.md](excess-two-singular-fiber-exclusion.md), together with [excess-two-zero-locus-fiber-bound.md](excess-two-zero-locus-fiber-bound.md). The resulting arbitrary-rank presentation theorem is [ample-bundle-arbitrary-rank-bound.md](ample-bundle-arbitrary-rank-bound.md). These later deductions remain pending independent review; the reduction below is retained as a proof dependency.

Date: 2026-10-14. Status: synthesis of the new deductions cited below, pending independent review. This note records the stronger remaining obstruction without assuming that a section with no divisorial zero is nowhere zero.

## Result

Consider the remaining ample-bundle presentation with $n=r+3\ge11$, $\operatorname{Pic}(Y)=\mathbf Z[H]$, $-K_Y=iH$, and minimum free anticanonical degree

$$
\ell=r+2=n-1.
$$

Let $V$ be the chosen proper dominating family of minimal free curves and let $d=H\cdot C>1$ for its members. The earlier comparison and fiber-type exclusion are inputs. The new maximal-fiber and join arguments imply that the second contraction is divisorial and that its prime exceptional divisor is a relative hyperplane. The cubic splitting type is impossible. Consequently every still-unresolved pair satisfies

$$
\boxed{d=2,\qquad i=\frac{n-1}{2},\qquad n\text{ odd},\qquad
E|_C=\mathcal O(2)^{\oplus2}\oplus\mathcal O(1)^{\oplus(r-2)}
\text{ for general }C\in V.}
\tag{1}
$$

Its exceptional divisor is defined by a nonzero section

$$
A\in|\xi-p^*H|,\qquad
t\in H^0(Y,E\otimes H^{-1}).
\tag{2}
$$

This section has a nonempty zero scheme $Z(t)$ with

$$
3\le\dim Z(t)\le n-2.
\tag{3}
$$

Moreover the pseudoindex is exactly $n-1$, by the arithmetic restriction in [the pseudoindex note](ample-bundle-excess-two-pseudoindex.md), since $i\ge5$ here. All rational curves therefore have anticanonical degree at least $n-1$. This is a pseudoindex conclusion, not an identification of the index with the minimum free degree.

## Contraction and splitting reduction

The [maximal-fiber section lemma](ample-bundle-maximal-fiber-section.md) proves that an $n$-dimensional contraction fiber produces a quotient line bundle of degree one on $C$. Thus $d>1$ excludes every such fiber.

The [join and small-contraction exclusion](excess-two-small-contraction-exclusion.md) then rules out a small second contraction. Its join argument also applies to a divisorial exceptional locus: the geometric generic fiber over $Y$ is closed under joining two general points and is consequently a linear subspace. In the divisorial case it is a reduced hyperplane, so its relative degree is one.

If the generic splitting were $\mathcal O(3)\oplus\mathcal O(1)^{r-1}$, the [linear-divisor argument](ample-bundle-excess-two-linear-divisor.md#consequence-for-the-cubic-splitting-type) would give

$$
E\simeq M^{\otimes3}\oplus M^{\oplus(r-1)},\qquad
M\cdot C=1.
$$

This contradicts $d>1$. Hence the generic splitting is the one in (1).

Write the relative hyperplane as $A\in|\xi-p^*L|$ and put $a=L\cdot C$. Negativity on a minimal lift gives $a\ge2$. Restricting its nonzero defining section to a general curve of splitting type (1) gives $a\le2$. Thus $a=2$. Writing $L=kH$ gives $kd=2$, and $d>1$ forces $d=2$, $k=1$. The equality $id=n-1$ proves the remaining assertions in (1) and (2).

## The zero scheme

Because $A$ is prime and dominates $Y$, $Z(t)$ has no divisor component. Otherwise the inverse image of such a component would be a vertical divisor contained in $A$. Thus its codimension is at least two.

If $t$ were nowhere zero, it would give a vector bundle quotient $Q$ in

$$
0\longrightarrow H\longrightarrow E\longrightarrow Q\longrightarrow0,
\qquad A\simeq\mathbf P_Y(Q).
$$

In particular $A$ would be smooth. The smooth-fiber argument in [the companion note](ample-bundle-excess-two-hyperplane-smooth-fiber.md) excludes this case: a general fiber has dimension $r$, $r+1$, or $r+2$, and the normalized quotient bundle is split in each case by the cited projective-space, quadric, or corank-three Mukai classification. Its big tautological morphism has dimension larger than the contraction center, a contradiction. Thus $Z(t)$ is nonempty.

Locally it is defined by the $r$ components of a section of a rank-$r$ bundle on an $(r+3)$-fold. Krull's height theorem gives dimension at least three for every irreducible component. Together with the absence of divisor components, this proves (3).

The section behavior along the chosen family is also precise. On a curve of splitting type $(2,2,1,\ldots,1)$, the section is a constant pair in the two trivial summands of $E|_C(-2)$; it is either nowhere zero or identically zero. On a curve of splitting type $(3,1,\ldots,1)$, a nonzero restriction is a section of $\mathcal O(1)$ and has exactly one simple zero. Therefore any member of $V$ not contained in $Z(t)$ which meets $Z(t)$ must have the latter jumping splitting type and meets the zero scheme at exactly one reduced point on its normalization.

This explains why the previous chain-propagation argument cannot remove $Z(t)$. Generic type $(2,2,1,\ldots,1)$ may specialize to $(3,1,\ldots,1)$, and such a jumping curve can leave the zero scheme after meeting it once. No global extension of a quotient vector bundle across $Z(t)$ is asserted.

## Boundedness consequence and remaining geometry

The generic cubic splitting branch is now bounded in all ranks: dimensions below eleven fall under the fixed-rank theorem, and dimensions at least eleven force $d=1$ and the displayed split bundle. The established [normalized del Pezzo bound](del-pezzo-nef-excess-two-bound.md) bounds those degree-one zero loci. All excess-one and the other previously completed branches remain unchanged.

The unresolved ample-bundle presentation is consequently the single configuration (1)–(3). Its general exceptional fiber may be singular. If it is smooth, the companion note further forces its dimension to be $r+2=n-1$ and forces it to meet $p^{-1}(Z(t))$ in dimension at least three. Neither smoothness of this fiber nor normality of all of $A$ has been established.

No arbitrary Calabi–Yau threefold has been supplied with an ample-bundle presentation. Even eliminating this remaining configuration would settle only the presentation subclass under study.
